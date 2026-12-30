#!/usr/bin/env python3
"""Build the graph of an HTML book: pages · terms · links · references · term uses

    python3 extract_book.py [--config tools/graph-review.json] [--out graph.json]

Nodes
  page:<stem>     .html file in docs_dir (a book's chapters have book and order)
  term:<name>     term from each chapter's glossary box
  ext:<stem>      external book declared in config (not in this repo)
  missing:<path>  target that does not exist
Edges
  links_to   clickable <a href> (with the anchor and its check result)
  refers_to  <code>stem</code> that refers to another chapter without a link
  defines    chapter → terms in that chapter's glossary box
  mentions   page → terms used in the page body (boxes ignored by config are not counted)

Every edge carries a line number as evidence. Usable as a module (build) or run on its own to view graph.json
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
    """Find the config: use the given path, or walk up from the current folder to the git repo root
    looking for the names in CONFIG_NAMES · required=False → return None if not found (the code checks' no-config mode)"""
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
                raise SystemExit(f"config not found ({' / '.join(CONFIG_NAMES)}) — pass it with --config")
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
    m.setdefault("exclude_tags", ["script", "style", "head", "code", "pre", "nav"])  # nav = navigation link labels, not chapter body
    m.setdefault("exclude_box_titles", [])
    m.setdefault("exclude_classes", [])
    m.setdefault("exclude_regex", [])
    cfg.setdefault("glossary", {}).setdefault("box_title", "📖 ศัพท์ใหม่ในตอนนี้")
    cfg.setdefault("chapter_like", r"-(?:part|ch)\d+[a-z]?(?:-narrative)?$")
    cfg.setdefault("external", [])
    cfg.setdefault("books", [])
    cfg.setdefault("roots", ["index.html"])
    return cfg


# ───────────────────────── text and positions ─────────────────────────

def clean(fragment):
    """HTML → plain text, single spaces"""
    text = htmllib.unescape(re.sub(r"<[^>]+>", " ", fragment))
    return re.sub(r"\s+", " ", text).strip()


def natural_key(s):
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", s)]


def element_end(html, start, name):
    """Position just past the closing tag that pairs with the opening tag `name` at start (counts nesting)"""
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
    """Replace the ranges in spans with spaces of the same length — character offsets (hence line numbers) do not shift"""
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
        # html with comments/script/style blanked — used to find links (links in comments do not count)
        dead = [m.span() for m in re.finditer(r"<!--.*?-->", self.html, re.S)]
        for tag in ("script", "style"):
            dead += [m.span() for m in re.finditer(rf"<{tag}\b.*?</{tag}>", self.html, re.S | re.I)]
        self.live = blank(self.html, dead)

    def line(self, offset):
        return bisect_left(self._nl, offset) + 1

    @property
    def rel(self):
        return os.path.relpath(self.path)


# ───────────────────────── boxes and body ─────────────────────────

def boxes(page):
    """Every .bx box: (start, end, box title)"""
    out = []
    for m in OPEN_WITH_CLASS.finditer(page.live):
        if m.group(1).lower() != "div" or "bx" not in m.group(2).split():
            continue
        t = re.match(r'\s*<div class="bt">(.*?)</div>', page.live[m.end():], re.S)
        title = clean(t.group(1)) if t else ""
        out.append((m.start(), element_end(page.live, m.start(), "div"), title))
    return out


INLINE_TAGS = {"a", "abbr", "b", "strong", "em", "i", "u", "span", "sup", "sub", "small", "mark", "wbr"}
CELL_TAGS = {"td", "th"}  # cells of one row are still one context (separated by a space, not a newline)
ENTITY = re.compile(r"&(?:[a-zA-Z]+|#\d+|#x[0-9a-fA-F]+);")


class BodyText:
    """Plain text of a page, with a map back to offsets in the original HTML (to report line numbers)

    Inline tags (<strong>, <abbr> …) are simply removed, so a Thai word with a tag in the middle is not split
    Other tags and ignored parts become newlines (paragraph/table-cell edges) · entities such as &amp; are decoded to characters
    """

    def __init__(self, html, drop_spans):
        events = []  # (start, end, replacement)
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
    """Range around the word at s:e, at most window characters and not crossing a paragraph/table-cell edge"""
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
    """BodyText of a page, with the parts that do not count as "term use" per config cut out"""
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


# ───────────────────────── glossary box ─────────────────────────

def split_aliases(term, from_strong):
    """Other names of a term: 'Implied vol (IV)' → IV, 'Derivative/อนุพันธ์' → both words

    Parentheses count as an alias only in the form <strong>term (short name)</strong> — in the form
    'term (definition)' the parentheses are an explanation, not a name
    """
    out = [term]
    base = term
    m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", term)
    if m and from_strong and m.group(1).strip():
        base = m.group(1).strip()
        out.append(base)
        paren = m.group(2).strip()
        # parentheses count as an alias when they hold an abbreviation/symbol (no space) or a pure translation in the other language
        # e.g. (IV), (base rate), (ความได้เปรียบ) — not a mixed-language qualifier like (ของ edge)
        other_script = bool(THAI.search(paren)) != bool(THAI.search(base))
        pure = not (THAI.search(paren) and LATIN.search(paren))
        if " " not in paren or (other_script and pure):
            out.append(paren)
    parts = [p.strip() for p in base.split("/")]
    if len(parts) == 2 and all(parts):  # split pairs only — 'a/b/c' is usually a list, not synonyms
        first, second = parts
        words = second.split()
        if " " not in first and len(words) == 2 and not THAI.search(base):
            # 'Local/Stochastic Vol' = Local Vol and Stochastic Vol — not the word 'Local' on its own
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
GLOSS_REFERENCE_TIER = re.compile(r"⚪|ไว้เปิดอ้างอิง")  # the "other terms kept for reference" tier — need not appear in the chapter body
GLOSS_POINTER = re.compile(r"[↩→]\s*<code>")  # item pointing to the chapter that is the term's home
GLOSS_STRONG_DEF = re.compile(r"<strong>(.*?)</strong>\s*=", re.S)
GLOSS_ITEM_SEP = re.compile(r"\s·\s")
MAX_TERM_LEN = 40  # longer than this = a sentence, not a term (e.g. "This Part has no new terms ...")


def spans_between(text, sep):
    """(start, end) ranges of the text between separators"""
    pos = 0
    for m in sep.finditer(text):
        yield pos, m.start()
        pos = m.end()
    yield pos, len(text)


def parse_glossary(inner, offset0, page):
    """Extract terms from the HTML inside a glossary box; supports the three formats in this repo

    1. <strong>term</strong> = definition · ...               (math, pillars, nq — the definition may contain '·')
    2. 🔴 <strong>label:</strong> term (definition) · ...       (theory, pillars)
    3. ⚪ <strong>label:</strong> term · term · ...          (no definition)
    Split into blocks by <li>/<p>/<br> first. A block with <strong>term</strong> = uses the tags as term boundaries
    Other blocks are split on ' · '. Returns [(term, from_strong, line, tier)] — tier "reference" is the ⚪ items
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
                # a term that points to another chapter (↩ review / → see in full) = the definition's home is that chapter, not a duplicate definition (Write Once)
                out.append((term, from_strong, page.line(offset0 + bs + at),
                            "pointer" if GLOSS_POINTER.search(seg) else tier))
    return out


def glossary_terms(page, cfg):
    """[(term, from_strong, line)] from the page's glossary box, or None if there is no box"""
    title = cfg["glossary"]["box_title"]
    for s, e, t in boxes(page):
        if t.startswith(title):
            inner_start = page.live.find("</div>", s) + len("</div>")
            inner = page.live[inner_start:e - len("</div>")]
            return parse_glossary(inner, inner_start, page)
    return None


# ───────────────────────── matching ─────────────────────────

def is_matchable(alias, cfg):
    m = cfg["mentions"]
    if THAI.search(alias):
        return len(re.sub(r"\s", "", alias)) >= m["min_thai"]
    return len(LATIN.findall(alias)) >= m["min_latin"]


def case_sensitive(alias):
    """Abbreviations (≥ 2 capitals, e.g. GARCH, VaR) match exactly — ordinary words ignore case"""
    return sum(c.isupper() for c in alias) >= 2


def norm(alias, ci=False):
    a = re.sub(r"\s+", " ", alias.strip())
    return a.lower() if ci else a


def trie_pattern(words):
    """Combine words into a trie-shaped regex: faster than a|b|c over hundreds of words and always matches the longest word first
    A space in a word matches any amount of whitespace"""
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
    """Match every term in a text — nested terms count too ('Gaussian copula' is a use of both that term and 'copula')

    English must match at word boundaries · abbreviations match case · Thai has no word boundaries to check, so it relies on min_thai
    Returns [(start, end, term_id)] sorted by position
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
        """Terms that are a prefix of the matched word and end at a word boundary, e.g. 'Delta' in 'Delta-Gamma approximation'"""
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
        # the same term nested in itself (e.g. after matching 'Sharpe ratio', do not count that term's 'Sharpe' again)
        out = []
        for s, e, tid in sorted(hits, key=lambda h: (h[0], -(h[1] - h[0]))):
            if any(o_tid == tid and o_s <= s and e <= o_e for o_s, o_e, o_tid in out[-8:]):
                continue
            out.append((s, e, tid))
        return out


# ───────────────────────── build the graph ─────────────────────────

def group_by_shared_keys(key_sets):
    """union-find: items sharing even one key are in the same group (links chain transitively)
    Returns a list of groups, each a list of indexes in the original order"""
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
        self.edges = []  # one dict per edge
        self.nodes_extra = {}  # ext:/missing: → kind
        self.no_glossary = []  # chapters without a glossary box

    # ── pages and books ──
    def load_pages(self):
        for path in sorted(glob.glob(os.path.join(self.cfg["_docs"], "*.html")), key=natural_key):
            stem = os.path.basename(path)[:-5]
            self.pages[stem] = Page(path, stem)

    def link_order(self, stem):
        page = self.pages.get(stem.removesuffix(".html"))
        if not page:
            raise SystemExit(f"config: order_from points to {stem}, which does not exist")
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

    # ── terms ──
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

        # merge terms that share an alias (union-find) → a duplicate definition shows as one node with several definition sites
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

    # ── term uses ──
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
                # a forward pointer nearby ("see you in Part II", "the next card") = the author means to reference ahead
                near = bool(pointer and pointer.search(text, *block_window(text, s, e, window)))
                rec["pointed"] += near
                if rec["first_pointed"] is None:
                    rec["first_pointed"] = near
            for tid, rec in per_term.items():
                self.edges.append({"src": "page:" + stem, "dst": tid, "kind": "mentions",
                                   "line": rec["lines"][0], "lines": rec["lines"][:20],
                                   "count": len(rec["lines"]), "as": rec["as"][:5],
                                   "pointed": rec["pointed"], "first_pointed": rec["first_pointed"]})

    # ── links and references ──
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

    # ── export ──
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
    ap = argparse.ArgumentParser(description="Build the book graph as graph.json")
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
        print(f"wrote {args.out}: {len(g.pages)} pages · {len(g.terms)} terms · {len(g.edges)} edges",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
