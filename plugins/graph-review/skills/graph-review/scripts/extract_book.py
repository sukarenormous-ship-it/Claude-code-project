#!/usr/bin/env python3
"""สร้างกราฟของหนังสือ HTML: หน้า · ศัพท์ · ลิงก์ · การอ้างอิง · การใช้ศัพท์

    python3 extract_book.py [--config tools/graph-review.json] [--out graph.json]

โหนด
  page:<stem>     ไฟล์ .html ใน docs_dir (บทของเล่มมี book และ order)
  term:<ชื่อ>      ศัพท์จากกล่องศัพท์ใหม่ของแต่ละบท
  ext:<stem>      เล่มภายนอกที่ประกาศไว้ใน config (ไม่อยู่ใน repo นี้)
  missing:<path>  ปลายทางที่ไม่มีอยู่จริง
เส้น
  links_to   <a href> ที่คลิกได้ (มี anchor และผลตรวจ anchor)
  refers_to  <code>stem</code> ที่อ้างถึงบทอื่นแบบไม่ใช่ลิงก์
  defines    บท → ศัพท์ที่อยู่ในกล่องศัพท์ของบทนั้น
  mentions   หน้า → ศัพท์ที่ถูกใช้ในเนื้อหน้า (ไม่นับกล่องที่ config ยกเว้น)

ทุกเส้นมีเลขบรรทัดเป็นหลักฐาน ใช้ได้ทั้งเป็นโมดูล (build) และรันเดี่ยวเพื่อดู graph.json
"""

import argparse
import glob
import html as htmllib
import json
import os
import re
import sys
from bisect import bisect_left

DEFAULT_CONFIG = os.path.join("tools", "graph-review.json")

THAI = re.compile(r"[\u0E00-\u0E7F]")
LATIN = re.compile(r"[A-Za-z]")
TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>")
OPEN_WITH_CLASS = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)\b[^>]*\bclass="([^"]*)"[^>]*>')
ANCHOR_HREF = re.compile(r'<a\b[^>]*\bhref="([^"]*)"', re.I)
CODE_REF = re.compile(r"<code>([^<]+)</code>")
STEM_LIKE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)+$")
IDS = re.compile(r'\b(?:id|name)="([^"]+)"')
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^//")


# ───────────────────────── config ─────────────────────────

CONFIG_NAMES = ["graph-review.json", ".graph-review.json", os.path.join(".claude", "graph-review.json"),
                DEFAULT_CONFIG]


def find_config(path=None, required=True):
    """หา config: ใช้ path ที่ให้มา หรือไล่ขึ้นจากโฟลเดอร์ปัจจุบันจนถึงรากของ git repo
    หาชื่อใน CONFIG_NAMES · required=False → ไม่เจอคืน None (โหมดไม่มี config ของการตรวจโค้ด)"""
    if path:
        return os.path.abspath(path)
    here = os.getcwd()
    while True:
        for name in CONFIG_NAMES:
            cand = os.path.join(here, name)
            if os.path.exists(cand):
                return cand
        parent = os.path.dirname(here)
        if parent == here or os.path.isdir(os.path.join(here, ".git")):
            if required:
                raise SystemExit(f"ไม่พบ config ({' / '.join(CONFIG_NAMES)}) — ระบุด้วย --config")
            return None
        here = parent


def load_config(path=None):
    path = find_config(path)
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    base = os.path.dirname(path)
    cfg["_path"] = path
    cfg["_docs"] = os.path.normpath(os.path.join(base, cfg.get("docs_dir", "docs")))
    cfg["_extra"] = [os.path.normpath(os.path.join(base, d)) for d in cfg.get("extra_dirs", [])]
    m = cfg.setdefault("mentions", {})
    m.setdefault("min_latin", 3)
    m.setdefault("min_thai", 4)
    m.setdefault("exclude_tags", ["script", "style", "head", "code", "pre", "nav"])  # nav = ป้ายลิงก์นำทาง ไม่ใช่เนื้อบท
    m.setdefault("exclude_box_titles", [])
    m.setdefault("exclude_classes", [])
    m.setdefault("exclude_regex", [])
    cfg.setdefault("glossary", {}).setdefault("box_title", "📖 ศัพท์ใหม่ในตอนนี้")
    cfg.setdefault("chapter_like", r"-(?:part|ch)\d+[a-z]?(?:-narrative)?$")
    cfg.setdefault("external", [])
    cfg.setdefault("books", [])
    cfg.setdefault("roots", ["index.html"])
    return cfg


# ───────────────────────── ข้อความและตำแหน่ง ─────────────────────────

def clean(fragment):
    """HTML → ข้อความล้วน ช่องว่างเดียว"""
    text = htmllib.unescape(re.sub(r"<[^>]+>", " ", fragment))
    return re.sub(r"\s+", " ", text).strip()


def natural_key(s):
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", s)]


def element_end(html, start, name):
    """ตำแหน่งท้ายแท็กปิดที่คู่กับแท็กเปิดชื่อ name ที่ start (นับชั้นซ้อน)"""
    depth = 0
    for m in TAG.finditer(html, start):
        if m.group(2).lower() != name:
            continue
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.end()
        elif not m.group(3):
            depth += 1
    return len(html)


def blank(text, spans):
    """แทนช่วงใน spans ด้วยช่องว่างยาวเท่าเดิม — ตำแหน่งตัวอักษร (จึงเลขบรรทัด) ไม่เลื่อน"""
    if not spans:
        return text
    out = []
    pos = 0
    for s, e in sorted(spans):
        if e <= pos:
            continue
        s = max(s, pos)
        out.append(text[pos:s])
        out.append(" " * (e - s))
        pos = e
    out.append(text[pos:])
    return "".join(out)


class Page:
    def __init__(self, path, stem):
        self.path = path
        self.stem = stem
        with open(path, encoding="utf-8") as fh:
            self.html = fh.read()
        self._nl = [i for i, c in enumerate(self.html) if c == "\n"]
        self.ids = set(IDS.findall(self.html))
        self.book = None
        self.order = None
        # html ที่ปิด comment/script/style แล้ว — ใช้หาลิงก์ (ลิงก์ใน comment ไม่นับ)
        dead = [m.span() for m in re.finditer(r"<!--.*?-->", self.html, re.S)]
        for tag in ("script", "style"):
            dead += [m.span() for m in re.finditer(rf"<{tag}\b.*?</{tag}>", self.html, re.S | re.I)]
        self.live = blank(self.html, dead)

    def line(self, offset):
        return bisect_left(self._nl, offset) + 1

    @property
    def rel(self):
        return os.path.relpath(self.path)


# ───────────────────────── กล่องและเนื้อหา ─────────────────────────

def boxes(page):
    """ทุกกล่อง .bx: (start, end, ชื่อกล่อง)"""
    out = []
    for m in OPEN_WITH_CLASS.finditer(page.live):
        if m.group(1).lower() != "div" or "bx" not in m.group(2).split():
            continue
        t = re.match(r'\s*<div class="bt">(.*?)</div>', page.live[m.end():], re.S)
        title = clean(t.group(1)) if t else ""
        out.append((m.start(), element_end(page.live, m.start(), "div"), title))
    return out


INLINE_TAGS = {"a", "abbr", "b", "strong", "em", "i", "u", "span", "sup", "sub", "small", "mark", "wbr"}
CELL_TAGS = {"td", "th"}  # ช่องในแถวเดียวกันยังเป็นบริบทเดียวกัน (คั่นด้วยช่องว่าง ไม่ใช่ขึ้นบรรทัด)
ENTITY = re.compile(r"&(?:[a-zA-Z]+|#\d+|#x[0-9a-fA-F]+);")


class BodyText:
    """ข้อความล้วนของหน้า พร้อมแผนที่กลับไปตำแหน่งใน HTML เดิม (เพื่อบอกเลขบรรทัด)

    แท็ก inline (<strong>, <abbr> …) ถูกลบทิ้งเฉย ๆ เพื่อไม่ให้คำไทยที่มีแท็กคั่นกลางขาดจากกัน
    แท็กอื่นและส่วนที่ยกเว้นกลายเป็นขึ้นบรรทัด (ขอบของย่อหน้า/ช่องตาราง) · entity เช่น &amp; ถูกถอดเป็นตัวอักษร
    """

    def __init__(self, html, drop_spans):
        events = []  # (start, end, แทนด้วย)
        for s, e in merge_spans(drop_spans):
            events.append((s, e, "\n"))
        k = 0
        merged = merge_spans(drop_spans)
        for m in TAG.finditer(html):
            while k < len(merged) and merged[k][1] <= m.start():
                k += 1
            if k < len(merged) and merged[k][0] <= m.start() < merged[k][1]:
                continue
            name = m.group(2).lower()
            events.append((m.start(), m.end(), "" if name in INLINE_TAGS else " " if name in CELL_TAGS else "\n"))
        for m in ENTITY.finditer(html):
            events.append((m.start(), m.end(), htmllib.unescape(m.group(0))))
        events.sort()
        pieces, starts, origs = [], [], []
        pos = n = 0
        for s, e, rep in events:
            if s < pos:
                continue
            for txt, orig in ((html[pos:s], pos), (rep, s)):
                if txt:
                    pieces.append(txt)
                    starts.append(n)
                    origs.append(orig)
                    n += len(txt)
            pos = e
        if pos < len(html):
            pieces.append(html[pos:])
            starts.append(n)
            origs.append(pos)
        self.text = "".join(pieces)
        self._starts = starts
        self._origs = origs

    def orig(self, i):
        k = bisect_left(self._starts, i + 1) - 1
        return self._origs[k] + (i - self._starts[k])


def block_window(text, s, e, window):
    """ช่วงรอบคำที่ s:e ไม่เกิน window ตัวอักษร และไม่ข้ามขอบย่อหน้า/ช่องตาราง"""
    lo = max(s - window, text.rfind("\n", 0, s) + 1)
    nxt = text.find("\n", e)
    hi = min(e + window, nxt if nxt >= 0 else len(text))
    return lo, hi


def merge_spans(spans):
    out = []
    for s, e in sorted(spans):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def body_text(page, cfg):
    """BodyText ของหน้า โดยตัดส่วนที่ไม่นับเป็น "การใช้ศัพท์" ตาม config ออก"""
    mcfg = cfg["mentions"]
    html = page.live
    spans = []
    for tag in mcfg["exclude_tags"]:
        spans += [m.span() for m in re.finditer(rf"<{tag}\b.*?</{tag}>", html, re.S | re.I)]
    for s, e, title in boxes(page):
        if any(title.startswith(p) for p in mcfg["exclude_box_titles"]):
            spans.append((s, e))
    excl = set(mcfg["exclude_classes"])
    if excl:
        for m in OPEN_WITH_CLASS.finditer(html):
            if excl & set(m.group(2).split()):
                spans.append((m.start(), element_end(html, m.start(), m.group(1).lower())))
    for rx in mcfg["exclude_regex"]:
        spans += [m.span() for m in re.finditer(rx, html, re.S)]
    return BodyText(html, spans)


# ───────────────────────── กล่องศัพท์ ─────────────────────────

def split_aliases(term, from_strong):
    """ชื่อเรียกอื่นของศัพท์: 'Implied vol (IV)' → IV, 'Derivative/อนุพันธ์' → ทั้งสองคำ

    วงเล็บนับเป็นชื่อเรียกเฉพาะรูปแบบ <strong>คำ (ชื่อย่อ)</strong> — ในรูปแบบ
    'คำ (นิยาม)' วงเล็บคือคำอธิบาย ไม่ใช่ชื่อ
    """
    out = [term]
    base = term
    m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", term)
    if m and from_strong and m.group(1).strip():
        base = m.group(1).strip()
        out.append(base)
        paren = m.group(2).strip()
        # วงเล็บนับเป็นชื่อเรียกเมื่อเป็นตัวย่อ/สัญลักษณ์ (ไม่มีช่องว่าง) หรือคำแปลอีกภาษาล้วน ๆ
        # เช่น (IV), (base rate), (ความได้เปรียบ) — ไม่ใช่คำขยายปนภาษาอย่าง (ของ edge)
        other_script = bool(THAI.search(paren)) != bool(THAI.search(base))
        pure = not (THAI.search(paren) and LATIN.search(paren))
        if " " not in paren or (other_script and pure):
            out.append(paren)
    parts = [p.strip() for p in base.split("/")]
    if len(parts) == 2 and all(parts):  # แยกเฉพาะคู่ — 'a/b/c' มักเป็นรายการ ไม่ใช่ชื่อพ้อง
        first, second = parts
        words = second.split()
        if " " not in first and len(words) == 2 and not THAI.search(base):
            # 'Local/Stochastic Vol' = Local Vol กับ Stochastic Vol — ไม่ใช่คำว่า 'Local' เดี่ยว ๆ
            out += [f"{first} {words[1]}", second]
        else:
            out += parts
    seen = []
    for a in out:
        if a and a not in seen:
            seen.append(a)
    return seen


GLOSS_BLOCK_SEP = re.compile(r"<br\s*/?>|</?(?:li|p|ul|ol)\b[^>]*>")
GLOSS_LABEL = re.compile(r"<strong>[^<]*:</strong>|<strong>\s*(?:3 คำที่ต้องจำก่อน|ที่เหลือ)\s*</strong>|🔴|⚪")
GLOSS_REFERENCE_TIER = re.compile(r"⚪|ไว้เปิดอ้างอิง")  # ชั้น "คำอื่นไว้เปิดอ้างอิง" — ไม่จำเป็นต้องโผล่ในเนื้อบท
GLOSS_POINTER = re.compile(r"[↩→]\s*<code>")  # รายการที่ชี้ไปบทที่เป็นบ้านของคำ
GLOSS_STRONG_DEF = re.compile(r"<strong>(.*?)</strong>\s*=", re.S)
GLOSS_ITEM_SEP = re.compile(r"\s·\s")
MAX_TERM_LEN = 40  # ยาวกว่านี้ = ประโยค ไม่ใช่ศัพท์ (เช่น "Part นี้ไม่มีศัพท์ใหม่ ...")


def spans_between(text, sep):
    """ช่วง (start, end) ของข้อความระหว่างตัวคั่น"""
    pos = 0
    for m in sep.finditer(text):
        yield pos, m.start()
        pos = m.end()
    yield pos, len(text)


def parse_glossary(inner, offset0, page):
    """ดึงศัพท์จาก HTML ในกล่องศัพท์ รองรับสามรูปแบบในคลังนี้

    1. <strong>คำ</strong> = นิยาม · ...               (math, pillars, nq — นิยามมี '·' ได้)
    2. 🔴 <strong>ป้าย:</strong> คำ (นิยาม) · ...       (theory, pillars)
    3. ⚪ <strong>ป้าย:</strong> คำ · คำ · ...          (ไม่มีนิยาม)
    แยกเป็นช่วงตาม <li>/<p>/<br> ก่อน ช่วงที่มี <strong>คำ</strong> = ใช้แท็กเป็นขอบศัพท์
    ช่วงอื่นแยกด้วย ' · ' คืน [(คำ, from_strong, บรรทัด, ชั้น)] — ชั้น "reference" คือรายการ ⚪
    """
    out = []
    for bs, be in spans_between(inner, GLOSS_BLOCK_SEP):
        tier = "reference" if GLOSS_REFERENCE_TIER.search(inner[bs:be]) else "core"
        blk = GLOSS_LABEL.sub(lambda m: " " * len(m.group(0)), inner[bs:be])
        defs = list(GLOSS_STRONG_DEF.finditer(blk))
        if defs:
            ends = [m.start() for m in defs[1:]] + [len(blk)]
            items = [(clean(m.group(1)), True, m.start(), blk[m.start():e]) for m, e in zip(defs, ends)]
        else:
            items = []
            for ss, se in spans_between(blk, GLOSS_ITEM_SEP):
                text = clean(blk[ss:se])
                cuts = [i for i in (text.find("("), text.find("=")) if i >= 0]
                lead = len(blk[ss:se]) - len(blk[ss:se].lstrip())
                items.append((text[:min(cuts) if cuts else len(text)].strip(), False, ss + lead, blk[ss:se]))
        for term, from_strong, at, seg in items:
            term = term.rstrip(":").strip()
            if term and len(term) <= MAX_TERM_LEN:
                # คำที่ชี้ไปบทอื่น (↩ ทบทวน / → ดูเต็ม) = บ้านของนิยามอยู่ที่บทนั้น ไม่ใช่นิยามซ้ำ (Write Once)
                out.append((term, from_strong, page.line(offset0 + bs + at),
                            "pointer" if GLOSS_POINTER.search(seg) else tier))
    return out


def glossary_terms(page, cfg):
    """[(คำ, from_strong, บรรทัด)] จากกล่องศัพท์ของหน้า หรือ None ถ้าไม่มีกล่อง"""
    title = cfg["glossary"]["box_title"]
    for s, e, t in boxes(page):
        if t.startswith(title):
            inner_start = page.live.find("</div>", s) + len("</div>")
            inner = page.live[inner_start:e - len("</div>")]
            return parse_glossary(inner, inner_start, page)
    return None


# ───────────────────────── การจับคำ ─────────────────────────

def is_matchable(alias, cfg):
    m = cfg["mentions"]
    if THAI.search(alias):
        return len(re.sub(r"\s", "", alias)) >= m["min_thai"]
    return len(LATIN.findall(alias)) >= m["min_latin"]


def case_sensitive(alias):
    """ตัวย่อ (ตัวใหญ่ ≥ 2 ตัว เช่น GARCH, VaR) จับแบบตรงตัว — คำทั่วไปไม่สนตัวพิมพ์"""
    return sum(c.isupper() for c in alias) >= 2


def norm(alias, ci=False):
    a = re.sub(r"\s+", " ", alias.strip())
    return a.lower() if ci else a


def trie_pattern(words):
    """รวมคำเป็น regex แบบ trie: เร็วกว่า a|b|c หลายร้อยคำ และจับคำที่ยาวที่สุดก่อนเสมอ
    ช่องว่างในคำจับช่องว่างกี่ตัวก็ได้"""
    trie = {}
    for w in words:
        node = trie
        for ch in w:
            node = node.setdefault(ch, {})
        node[""] = {}

    def build(node):
        end = "" in node
        alts = [(r"\s+" if ch == " " else re.escape(ch)) + build(node[ch]) for ch in sorted(k for k in node if k)]
        if not alts:
            return ""
        body = alts[0] if len(alts) == 1 else "(?:" + "|".join(alts) + ")"
        if end:
            return f"(?:{body})?"
        return body

    return build(trie)


class Matcher:
    """จับทุกศัพท์ในข้อความ — นับศัพท์ซ้อนด้วย ('Gaussian copula' เป็นการใช้ทั้งคำนั้นและ 'copula')

    ภาษาอังกฤษต้องตรงขอบคำ · ตัวย่อตรงตัวพิมพ์ · ภาษาไทยไม่มีขอบคำให้ตรวจ จึงพึ่ง min_thai
    คืน [(start, end, term_id)] เรียงตามตำแหน่ง
    """

    BOUND = r"[A-Za-z0-9]"

    def __init__(self, alias_to_term):
        self.lookup = {"ci": {}, "cs": {}, "th": {}}
        for alias, tid in alias_to_term.items():
            if THAI.search(alias):
                self.lookup["th"][norm(alias)] = tid
            elif case_sensitive(alias):
                self.lookup["cs"][norm(alias)] = tid
            else:
                self.lookup["ci"][norm(alias, ci=True)] = tid
        self.rx = {}
        for kind, table in self.lookup.items():
            if not table:
                continue
            body = trie_pattern(table)
            if kind == "th":
                self.rx[kind] = re.compile(f"(?=({body}))")
            else:
                flags = re.I if kind == "ci" else 0
                self.rx[kind] = re.compile(rf"(?<!{self.BOUND})(?=({body})(?!{self.BOUND}))", flags)

    def _prefix_terms(self, kind, word):
        """ศัพท์ที่เป็นส่วนต้นของคำที่จับได้และจบตรงขอบคำ เช่น 'Delta' ใน 'Delta-Gamma approximation'"""
        table = self.lookup[kind]
        for i in range(len(word) - 1, 0, -1):
            if kind != "th" and (re.match(self.BOUND, word[i]) and re.match(self.BOUND, word[i - 1])):
                continue
            tid = table.get(norm(word[:i], ci=(kind == "ci")))
            if tid:
                yield i, tid

    def find(self, text):
        hits = set()
        for kind, rx in self.rx.items():
            for m in rx.finditer(text):
                s, word = m.start(1), m.group(1)
                tid = self.lookup[kind].get(norm(word, ci=(kind == "ci")))
                if tid:
                    hits.add((s, s + len(word), tid))
                for i, ptid in self._prefix_terms(kind, word):
                    hits.add((s, s + i, ptid))
        # คำเดียวกันที่ซ้อนอยู่ในตัวเอง (เช่นจับ 'Sharpe ratio' แล้วไม่ต้องนับ 'Sharpe' ของศัพท์เดียวกันซ้ำ)
        out = []
        for s, e, tid in sorted(hits, key=lambda h: (h[0], -(h[1] - h[0]))):
            if any(o_tid == tid and o_s <= s and e <= o_e for o_s, o_e, o_tid in out[-8:]):
                continue
            out.append((s, e, tid))
        return out


# ───────────────────────── สร้างกราฟ ─────────────────────────

def group_by_shared_keys(key_sets):
    """union-find: รายการที่มี key ร่วมกันแม้แค่ตัวเดียวอยู่กลุ่มเดียวกัน (ต่อกันเป็นทอด ๆ ได้)
    คืน list ของกลุ่ม แต่ละกลุ่มเป็น index เรียงตามลำดับเดิม"""
    parent = list(range(len(key_sets)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    owner = {}
    for i, keys in enumerate(key_sets):
        for k in keys:
            if k in owner:
                parent[find(i)] = find(owner[k])
            else:
                owner[k] = i
    groups = {}
    for i in range(len(key_sets)):
        groups.setdefault(find(i), []).append(i)
    return list(groups.values())


class BookGraph:
    def __init__(self, cfg):
        self.cfg = cfg
        self.pages = {}
        self.books = []  # [{"id", "title", "order": [stem...], "not_in_toc": [...]}]
        self.terms = {}  # tid → {"label", "aliases", "matchable", "defined_at": [(stem, line, tier)]}
        self.edges = []  # dict ต่อเส้น
        self.nodes_extra = {}  # ext:/missing: → kind
        self.no_glossary = []  # บทที่ไม่มีกล่องศัพท์

    # ── หน้าและเล่ม ──
    def load_pages(self):
        for path in sorted(glob.glob(os.path.join(self.cfg["_docs"], "*.html")), key=natural_key):
            stem = os.path.basename(path)[:-5]
            self.pages[stem] = Page(path, stem)

    def link_order(self, stem):
        page = self.pages.get(stem.removesuffix(".html"))
        if not page:
            raise SystemExit(f"config: order_from ชี้ไป {stem} ซึ่งไม่มีอยู่")
        seen = []
        for href in ANCHOR_HREF.findall(page.live):
            target = href.split("#")[0]
            if target.endswith(".html"):
                s = os.path.basename(target)[:-5]
                if s not in seen:
                    seen.append(s)
        return seen

    def assign_books(self):
        for spec in self.cfg["books"]:
            pats = [re.compile(p) for p in spec["chapters"]]
            members = [s for s, p in self.pages.items()
                       if p.book is None and any(rx.search(s) for rx in pats)]
            if spec.get("order"):
                order = [s for s in spec["order"] if s in members]
            elif spec.get("order_from"):
                order = [s for s in self.link_order(spec["order_from"]) if s in members]
            else:
                order = []
            rest = sorted(set(members) - set(order), key=natural_key)
            not_in_toc = rest if (spec.get("order") or spec.get("order_from")) else []
            order += rest
            for i, s in enumerate(order):
                self.pages[s].book = spec["id"]
                self.pages[s].order = i
            self.books.append({"id": spec["id"], "title": spec.get("title", spec["id"]),
                               "order": order, "not_in_toc": not_in_toc,
                               "order_from": spec.get("order_from"),
                               "preview": [s for s in spec.get("preview", []) if s in members]})

    # ── ศัพท์ ──
    def load_terms(self):
        ignore = {norm(item["term"], ci=True) for item in self.cfg.get("ignore_terms", [])}

        raw = []  # (stem, term, aliases, line, tier)
        for stem in self._chapter_stems():
            found = glossary_terms(self.pages[stem], self.cfg)
            if found is None:
                self.no_glossary.append(stem)
                continue
            for term, from_strong, line, tier in found:
                if tier == "pointer":
                    continue
                raw.append((stem, term, split_aliases(term, from_strong), line, tier))

        # รวมศัพท์ที่มีชื่อเรียกร่วมกัน (union-find) → นิยามซ้ำจะเห็นเป็นโหนดเดียวที่มีหลายจุดนิยาม
        groups = group_by_shared_keys(
            [{norm(term, ci=True)} | {norm(a, ci=True) for a in aliases if is_matchable(a, self.cfg)}
             for _, term, aliases, _, _ in raw])
        for members in groups:
            first = raw[members[0]]
            tid = "term:" + norm(first[1])
            aliases = []
            for i in members:
                for a in raw[i][2]:
                    if a not in aliases:
                        aliases.append(a)
            matchable = [a for a in aliases if is_matchable(a, self.cfg)
                         and norm(a, ci=True) not in ignore]
            defined = []  # (stem, line, tier)
            for i in members:
                stem, _, _, line, tier = raw[i]
                if all((stem, line) != d[:2] for d in defined):
                    defined.append((stem, line, tier))
            self.terms[tid] = {"label": first[1], "aliases": aliases,
                               "matchable": matchable, "defined_at": defined}
            for stem, line, tier in defined:
                self.edges.append({"src": "page:" + stem, "dst": tid, "kind": "defines",
                                   "line": line, "tier": tier})

    def _chapter_stems(self):
        return [s for b in self.books for s in b["order"]]

    # ── การใช้ศัพท์ ──
    def load_mentions(self):
        alias_to_term = {}
        for tid, t in self.terms.items():
            for a in t["matchable"]:
                alias_to_term.setdefault(a, tid)
        matcher = Matcher(alias_to_term)
        mcfg = self.cfg["mentions"]
        pointer = re.compile(mcfg["forward_pointer"]) if mcfg.get("forward_pointer") else None
        window = mcfg.get("pointer_window", 150)
        for stem, page in self.pages.items():
            body = body_text(page, self.cfg)
            text = body.text
            per_term = {}
            for s, e, tid in matcher.find(text):
                rec = per_term.setdefault(tid, {"lines": [], "as": [], "pointed": 0, "first_pointed": None})
                rec["lines"].append(page.line(body.orig(s)))
                word = norm(text[s:e])
                if word not in rec["as"]:
                    rec["as"].append(word)
                # มีคำชี้ไปข้างหน้าอยู่ใกล้ ๆ ("เจอกันใน Part II", "การ์ดถัดไป") = ผู้เขียนตั้งใจอ้างล่วงหน้า
                near = bool(pointer and pointer.search(text, *block_window(text, s, e, window)))
                rec["pointed"] += near
                if rec["first_pointed"] is None:
                    rec["first_pointed"] = near
            for tid, rec in per_term.items():
                self.edges.append({"src": "page:" + stem, "dst": tid, "kind": "mentions",
                                   "line": rec["lines"][0], "lines": rec["lines"][:20],
                                   "count": len(rec["lines"]), "as": rec["as"][:5],
                                   "pointed": rec["pointed"], "first_pointed": rec["first_pointed"]})

    # ── ลิงก์และการอ้างอิง ──
    def _resolve_stem(self, stem):
        if stem in self.pages:
            return "page:" + stem, "page"
        for d in self.cfg["_extra"]:
            if os.path.exists(os.path.join(d, stem + ".html")):
                return "file:" + os.path.relpath(os.path.join(d, stem + ".html")), "file"
        for ext in self.cfg["external"]:
            if re.search(ext["pattern"], stem):
                return "ext:" + stem, "external"
        if re.search(self.cfg["chapter_like"], stem):
            return "missing:" + stem, "missing"
        return None, None

    def load_links(self):
        for stem, page in self.pages.items():
            for m in ANCHOR_HREF.finditer(page.live):
                href = htmllib.unescape(m.group(1)).strip()
                if not href or SCHEME.match(href):
                    continue
                path, _, frag = href.partition("#")
                line = page.line(m.start())
                if not path:
                    dst, kind, target = "page:" + stem, "page", page
                else:
                    full = os.path.normpath(os.path.join(os.path.dirname(page.path), path.split("?")[0]))
                    tstem = os.path.basename(full)[:-5] if full.endswith(".html") else None
                    if os.path.dirname(full) == self.cfg["_docs"] and tstem in self.pages:
                        dst, kind, target = "page:" + tstem, "page", self.pages[tstem]
                    elif os.path.exists(full):
                        dst, kind, target = "file:" + os.path.relpath(full), "file", None
                    else:
                        dst, kind, target = "missing:" + path, "missing", None
                edge = {"src": "page:" + stem, "dst": dst, "kind": "links_to", "line": line}
                if frag:
                    edge["anchor"] = frag
                    if target is not None:
                        edge["anchor_ok"] = frag in target.ids
                self._node(dst, kind)
                self.edges.append(edge)

            for m in CODE_REF.finditer(page.live):
                ref = m.group(1).strip()
                if not STEM_LIKE.match(ref):
                    continue
                dst, kind = self._resolve_stem(ref)
                if dst is None:
                    continue
                self._node(dst, kind)
                self.edges.append({"src": "page:" + stem, "dst": dst, "kind": "refers_to",
                                   "line": page.line(m.start()), "text": ref})

    def _node(self, nid, kind):
        if kind in ("external", "missing", "file"):
            self.nodes_extra[nid] = kind

    # ── ส่งออก ──
    def to_json(self):
        nodes = []
        for stem, p in self.pages.items():
            n = {"id": "page:" + stem, "kind": "page", "file": p.rel}
            if p.book:
                n.update(book=p.book, order=p.order)
            nodes.append(n)
        for tid, t in self.terms.items():
            nodes.append({"id": tid, "kind": "term", "label": t["label"], "aliases": t["aliases"],
                          "matchable": t["matchable"],
                          "defined_at": [{"page": s, "line": ln, "tier": tr} for s, ln, tr in t["defined_at"]]})
        for nid, kind in sorted(self.nodes_extra.items()):
            nodes.append({"id": nid, "kind": kind})
        return {"meta": {"config": os.path.relpath(self.cfg["_path"]),
                         "docs": os.path.relpath(self.cfg["_docs"]),
                         "books": self.books, "no_glossary": self.no_glossary},
                "nodes": nodes, "edges": self.edges}


def build(cfg):
    g = BookGraph(cfg)
    g.load_pages()
    g.assign_books()
    g.load_terms()
    g.load_mentions()
    g.load_links()
    return g


def main(argv=None):
    ap = argparse.ArgumentParser(description="สร้างกราฟหนังสือเป็น graph.json")
    ap.add_argument("--config")
    ap.add_argument("--out", default="-")
    args = ap.parse_args(argv)
    g = build(load_config(args.config))
    data = json.dumps(g.to_json(), ensure_ascii=False, indent=1)
    if args.out == "-":
        print(data)
    else:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(data)
        print(f"เขียน {args.out}: {len(g.pages)} หน้า · {len(g.terms)} ศัพท์ · {len(g.edges)} เส้น",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
