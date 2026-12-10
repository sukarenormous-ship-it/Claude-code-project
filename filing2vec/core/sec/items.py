"""แยก 10-K เป็น Item (1, 1A, 7, 8 ...) จากข้อความล้วนที่ได้จาก edgar.html_to_text

ปัญหาหลักคือคำว่า "Item 1A." ปรากฏหลายที่: สารบัญ, หัวข้อจริง, และการอ้างอิงในเนื้อหา
วิธีที่ใช้
  1) หาบรรทัดที่ "ขึ้นต้นด้วย Item <เลข>" และสั้นพอจะเป็นหัวข้อ (การอ้างอิงกลางประโยคจึงไม่ถูกนับ)
  2) ตัดสารบัญทิ้ง: ช่วงที่บรรทัด Item เรียงต่อกันถี่ ๆ ตามลำดับ เริ่มที่ Item 1/1A และไปถึง Item 7
     (เนื้อหาจริงไม่มีทางเป็นแบบนั้น เพราะ Item 1 และ 1A ยาวหลายหน้า)
  3) ให้คะแนนแต่ละบรรทัดว่าชื่อหัวข้อตรงกับ Item นั้นไหม (เช่น 1A ต้องมีคำว่า risk)
  4) เลือกชุดหัวข้อที่เรียงตามลำดับมาตรฐานด้วย dynamic programming: คะแนนรวมสูงสุดก่อน
     ถ้าเท่ากันเลือกตำแหน่งที่มาก่อน  เพราะหัวกระดาษซ้ำ (เช่น "PART II Item 7" ทุกหน้า)
     อยู่หลังหัวข้อจริงเสมอ

ไฟล์ที่ไม่มีหัวข้อ Item ในเนื้อหา (เช่น GE, Citi ที่ใช้ "cross-reference index" อ้างเลขหน้าแทน)
จะได้ผลว่างหรือขาดหลาย Item  ดู coverage() เพื่อรู้ว่าแยกได้ครบแค่ไหน
"""
from __future__ import annotations

import re
from dataclasses import dataclass

# ลำดับมาตรฐานของ 10-K (Regulation S-K) พร้อมคำที่ต้องเจอในชื่อหัวข้อ
ITEMS_10K: list[tuple[str, str, tuple[str, ...]]] = [
    ("1", "Business", ("business",)),
    ("1A", "Risk Factors", ("risk",)),
    ("1B", "Unresolved Staff Comments", ("unresolved", "staff comment")),
    ("1C", "Cybersecurity", ("cyber",)),
    ("2", "Properties", ("propert",)),
    ("3", "Legal Proceedings", ("legal",)),
    ("4", "Mine Safety Disclosures", ("mine", "safety", "submission of matters", "reserved")),
    ("5", "Market for Registrant's Common Equity", ("market",)),
    ("6", "[Reserved]", ("reserved", "selected")),
    ("7", "Management's Discussion and Analysis", ("management", "discussion")),
    ("7A", "Quantitative and Qualitative Disclosures About Market Risk", ("quantitative", "market risk")),
    ("8", "Financial Statements and Supplementary Data", ("financial statements",)),
    ("9", "Changes in and Disagreements with Accountants", ("disagreement", "changes in")),
    ("9A", "Controls and Procedures", ("controls",)),
    ("9B", "Other Information", ("other information",)),
    ("9C", "Disclosure Regarding Foreign Jurisdictions that Prevent Inspections", ("foreign jurisdiction", "inspection")),
    ("10", "Directors, Executive Officers and Corporate Governance", ("director",)),
    ("11", "Executive Compensation", ("compensation",)),
    ("12", "Security Ownership of Certain Beneficial Owners and Management", ("security ownership", "beneficial")),
    ("13", "Certain Relationships and Related Transactions", ("relationship", "related transaction")),
    ("14", "Principal Accountant Fees and Services", ("accountant", "accounting fees")),
    ("15", "Exhibits and Financial Statement Schedules", ("exhibit",)),
    ("16", "Form 10-K Summary", ("summary",)),
]
ORDER = {k: i for i, (k, _, _) in enumerate(ITEMS_10K)}
TITLES = {k: t for k, t, _ in ITEMS_10K}
KEYWORDS = {k: kw for k, _, kw in ITEMS_10K}
TENK_FORMS = {"10-K", "10-K/A", "10-KT", "10-KT/A", "10-K405"}

MAX_HEADING = 200   # บรรทัดยาวกว่านี้ถือเป็นเนื้อหา ไม่ใช่หัวข้อ
TOC_GAP = 2000      # บรรทัด Item ในสารบัญห่างกันไม่เกินนี้ (สารบัญบางฉบับมีหัวข้อย่อยแทรก)
TOC_MIN_ITEMS = 8
CORE = ("1", "1A", "7", "8")  # Item ที่ 10-K ทุกฉบับควรมีเนื้อหา

_HEAD = re.compile(
    r"^(?:part\s+[iv]+\s*[|,.:\-–—]?\s*)?"     # "PART II | Item 7." ในบางไฟล์
    r"items?\s+(\d{1,2})\s*\(?([a-c])?\)?"      # Item 1A / ITEM 1(a) / Items 1 and 2
    r"(?![0-9a-z])\s*(.*)$",
    re.I,
)


@dataclass
class Heading:
    item: str
    pos: int          # ตำแหน่งตัวอักษรเริ่มบรรทัด
    line: str
    score: float


def _title_score(item: str, title: str) -> float:
    t = title.lower()
    if any(k in t for k in KEYWORDS[item]):
        return 1.0
    return 0.3  # ขึ้นต้น Item ถูกแต่ชื่อไม่ตรง (อาจชื่อแปลก) ยังรับได้แต่คะแนนต่ำ


def find_headings(text: str) -> list[Heading]:
    out: list[Heading] = []
    lines = text.split("\n")
    pos = 0
    starts = []
    for ln in lines:
        starts.append(pos)
        pos += len(ln) + 1
    for i, ln in enumerate(lines):
        s = ln.strip()
        if not s or len(s) > MAX_HEADING:
            continue
        m = _HEAD.match(s)
        if not m:
            continue
        item = m.group(1).lstrip("0") + (m.group(2) or "").upper()
        if item not in ORDER:
            continue
        rest = m.group(3).strip(" .:-–—|\t")
        title = rest
        if not re.search(r"[a-z]", rest, re.I):  # ชื่อหัวข้ออยู่บรรทัดถัดไป
            nxt = next((x.strip() for x in lines[i + 1:i + 4] if x.strip()), "")
            title = nxt if len(nxt) <= MAX_HEADING else ""
        if rest and rest[0].islower():
            continue  # "Item 7 of this report ..." = การอ้างอิง ไม่ใช่หัวข้อ
        out.append(Heading(item, starts[i], s, _title_score(item, title)))
    return out


def drop_toc(heads: list[Heading]) -> list[Heading]:
    """ตัดช่วงสารบัญ: บรรทัด Item ที่ห่างกัน < TOC_GAP ลำดับไม่ถอยหลัง มีอย่างน้อย TOC_MIN_ITEMS Item
    เริ่มที่ Item 1 หรือ 1A และไปถึง Item 7 ขึ้นไป

    ต้องเริ่มที่ Item 1/1A เพราะบางบริษัท (เช่น Chevron) เขียน Item 4–9A เป็นประโยคสั้น ๆ อ้างไปส่วนการเงิน
    ด้านหลัง ทำให้หัวข้อจริงเรียงถี่เหมือนสารบัญ แต่ Item 1 กับ 1A ในเนื้อหาจริงยาวหลายหน้าเสมอ"""
    runs: list[list[Heading]] = []
    for h in heads:
        r = runs[-1] if runs else None
        if r and h.pos - r[-1].pos < TOC_GAP and ORDER[h.item] >= ORDER[r[-1].item]:
            r.append(h)
        else:
            runs.append([h])
    keep = []
    for r in runs:
        items = {ORDER[h.item] for h in r}
        is_toc = len(items) >= TOC_MIN_ITEMS and min(items) <= ORDER["1A"] and max(items) >= ORDER["7"]
        if not is_toc:
            keep.extend(r)
    return keep


def _choose(heads: list[Heading], end: int) -> list[Heading]:
    """dynamic programming หาชุดหัวข้อที่ดีที่สุดตามลำดับ (ดูคำอธิบายต้นไฟล์)"""
    n = len(heads)
    best: list[tuple] = [()] * n
    nxt: list[int] = [-1] * n
    for i in range(n - 1, -1, -1):
        h = heads[i]
        cand = ((h.score, -h.pos), -1)
        for j in range(i + 1, n):
            g = heads[j]
            if ORDER[g.item] <= ORDER[h.item] or g.pos <= h.pos:
                continue
            b = best[j]
            v = (round(h.score + b[0], 6), b[1] - h.pos)
            if v > cand[0]:
                cand = (v, j)
        best[i], nxt[i] = cand
    if not n:
        return []
    i = max(range(n), key=lambda k: best[k])
    chain = []
    while i != -1:
        chain.append(heads[i])
        i = nxt[i]
    return chain


_REF = re.compile(
    r"incorporated\s+(herein\s+)?by\s+reference|appears?\s+on\s+pages?|set\s+forth\s+(in|under|on)|"
    r"included\s+(in|under|immediately)|listed\s+(in|under)|\bsee\b|refer\s+to|found\s+(in|on|under)|"
    r"contained\s+(in|under)|presented\s+(in|on)|on\s+pages?\s+\d",
    re.I,
)
REF_MAX = 1500  # ส่วนที่สั้นกว่านี้และมีวลีอ้างอิง = เนื้อหาอยู่ที่อื่น

# ---- เศษหน้ากระดาษ (หัว/ท้ายกระดาษ เลขหน้า) ------------------------------------------
_PAGE_NO = re.compile(
    r"^(page\s+)?([a-z]{1,3}\s?-\s?)?\d{1,3}$"                           # 12 · K-34 · Page 5
    r"|^(?=[ivxlc]+$)c{0,3}(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$"          # เลขหน้าโรมัน
    r"|^table of contents$", re.I)
_RUNNING = re.compile(r"^(part\s+[iv]+|items?\s+\d{1,2}[a-c]?(\s*(,|and|&)\s*\d{1,2}[a-c]?)*)$", re.I)
_DIGITS = re.compile(r"\d+")
FOOTER_MIN_REPEAT = 8


def page_furniture(text: str, company: str = "") -> set[str]:
    """บรรทัดท้ายกระดาษที่ซ้ำทั้งเอกสาร เช่น "Bank of America 22", "NIKE, Inc. 2026 FORM 10-K 41"

    เงื่อนไขทั้งหมด (เข้มเพื่อไม่ให้ตัดหัวตารางที่ซ้ำได้จริง เช่น "December 31, 2025", "NOTE 5")
      - แทนตัวเลขด้วย # แล้วซ้ำ ≥ FOOTER_MIN_REPEAT ครั้ง และลงท้ายด้วยตัวเลข
      - ตัวเลขท้ายส่วนใหญ่ไม่ซ้ำกัน (เลขหน้าเพิ่มทีละหน้า ต่างจากปีที่ซ้ำเดิม)
      - มีชื่อบริษัท, "10-K" หรือ "Annual Report"
    """
    from collections import defaultdict

    tails: dict[str, list[str]] = defaultdict(list)
    for ln in text.split("\n"):
        s = ln.strip()
        if 3 < len(s) <= 80 and s[-1].isdigit():
            tails[_DIGITS.sub("#", s)].append(_DIGITS.findall(s)[-1])
    name = next((w.lower() for w in re.findall(r"[A-Za-z']{4,}", company)), None)
    out = set()
    for n, t in tails.items():
        low = n.lower()
        if len(t) < FOOTER_MIN_REPEAT or len(set(t)) < 0.6 * len(t):
            continue
        if "#-k" in low or "10-k" in low or "annual report" in low or (name and name in low):
            out.add(n)
    return out


def clean(body: str, footers: set[str]) -> str:
    """ตัดเลขหน้า, "Table of Contents", หัวกระดาษซ้ำ และท้ายกระดาษ  บรรทัดแรก (หัวข้อ) คงไว้เสมอ"""
    lines = body.split("\n")
    keep = [lines[0]]
    for ln in lines[1:]:
        s = ln.strip()
        if s and (_PAGE_NO.match(s) or _RUNNING.match(s) or _DIGITS.sub("#", s) in footers):
            continue
        keep.append(ln)
    text = "\n".join(keep)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def split_10k(text: str, company: str = "") -> list[dict]:
    """คืนรายการส่วน: item, title (ชื่อมาตรฐาน), heading (บรรทัดที่เจอจริง), start, end, chars, ref, text

    ref = True เมื่อส่วนนั้นสั้นและบอกว่าเนื้อหาอยู่ที่อื่น (เช่น "appears on pages 46–160",
    "incorporated by reference to the Proxy Statement")  ท่อข้อความไม่ควรนับเป็นเนื้อหาของ Item นั้น
    """
    chain = _choose(drop_toc(find_headings(text)), len(text))
    footers = page_furniture(text, company)
    out = []
    for k, h in enumerate(chain):
        end = chain[k + 1].pos if k + 1 < len(chain) else len(text)
        body = clean(text[h.pos:end].strip(), footers)
        ref = len(body) < REF_MAX and bool(_REF.search(body[len(h.line):]))
        out.append({"item": h.item, "title": TITLES[h.item], "heading": h.line, "start": h.pos, "end": end,
                    "chars": len(body), "ref": ref, "text": body})
    return out


def status(sections: list[dict]) -> str:
    """ok = Item หลัก (1, 1A, 7, 8) มีเนื้อหาครบ · partial = มีบางส่วน · none = หาหัวข้อ Item ไม่เจอ"""
    if not sections:
        return "none"
    got = {s["item"] for s in sections if not s["ref"]}
    return "ok" if all(k in got for k in CORE) else "partial"


STATUS_TH = {
    "ok": "แยกได้ครบ",
    "partial": "แยกได้บางส่วน",
    "none": "แยกไม่ได้ (ไม่มีหัวข้อ Item ในเนื้อหา เช่นรูปแบบ cross-reference index)",
}


def item_label(item: str) -> str:
    return f"Item {item} · {TITLES.get(item, '')}"
