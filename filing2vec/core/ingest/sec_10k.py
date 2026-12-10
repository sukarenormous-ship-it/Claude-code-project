"""ถอดไฟล์ 10-K ฉบับเดียวเป็นข้อความรายหัวข้อ: Item 1 (Business), Item 1A (Risk Factors), Item 7 (MD&A)

รับ 3 รูปแบบ
  .htm/.html  เอกสารหลักของ 10-K (inline XBRL) — ตัดแท็ก ix: ส่วนที่ซ่อน และตารางตัวเลข
  .txt        ไฟล์ submission เต็ม — ใช้ <DOCUMENT> ที่ <TYPE> เป็น 10-K และอ่าน SEC-HEADER
  .pdf        ถอดข้อความด้วย pdfplumber (ต้องมีชั้นข้อความ ไม่รองรับภาพสแกน)

คืน (meta, sections)
  meta      company, period (วันสิ้นงวดบัญชี YYYY-MM-DD), cik, ticker, form, source
            ช่องที่หาไม่ได้เป็นสตริงว่างให้หน้าจอถามผู้ใช้  meta["guessed"] = ช่องที่เดาจากชื่อไฟล์ (ควรให้ผู้ใช้ยืนยัน)
  sections  item1, item1a, item7, full — หัวข้อที่หาไม่เจอหรือสั้นกว่า MIN_SECTION_CHARS เป็นสตริงว่าง

ข้อจำกัด: สารบัญและการอ้างอิงข้ามหัวข้อใช้คำว่า "Item 1A" ซ้ำ จึงเลือกตำแหน่งที่ให้เนื้อหายาวที่สุด
ซึ่งเป็นการคาดคะเน ไม่ใช่การอ่านโครงสร้างจริง  PDF เสี่ยงผิดมากกว่า HTML เพราะบรรทัดถูกตัดตามหน้ากระดาษ
และบริษัทที่ไม่ใช้หัวข้อ "Item …" ในเนื้อหา (ใช้ดัชนีอ้างอิงท้ายเล่มแทน) จะได้หัวข้อว่าง — ให้ตรวจความยาวก่อนใช้เสมอ
"""
from __future__ import annotations

import io
import re

import lxml.html
import pandas as pd
from dateutil import parser as dateparser
from lxml import etree

from ..text import normalize_docs

SECTIONS = {"item1": "Item 1 — Business", "item1a": "Item 1A — Risk Factors", "item7": "Item 7 — MD&A"}
MIN_SECTION_CHARS = 400  # สั้นกว่านี้ถือว่าเป็นบรรทัดในสารบัญหรือ "ไม่มีข้อมูล"
META_KEYS = ("company", "period", "cik", "ticker", "form", "source")

_BLOCK = {"p", "div", "br", "tr", "li", "table", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "hr",
          "title", "section", "article", "blockquote", "pre", "center", "dd", "dt", "caption", "page"}
_SKIP = {"script", "style", "head", "ix:header", "ix:hidden", "noscript"}
_HIDDEN = re.compile(r"display\s*:\s*none", re.I)
_SPACES = re.compile(r"[\xa0\u1680\u2000-\u200b\u202f\u205f\u3000\ufeff\t\r\f\v ]+")  # ช่องว่างทุกชนิดยกเว้นขึ้นบรรทัดใหม่
_NOISE_LINE = re.compile(r"^(?:\d{1,3}|table of contents|index to financial statements)$", re.I)
_INLINE_TAGS = re.compile(r"</?(?:font|b|i|u|em|strong|small|big|tt)(?:\s[^<>]*)?>", re.I)
_IS_HTML = re.compile(r"<(?:html|body|div|font|span)\b", re.I)  # ไฟล์ข้อความล้วนรุ่นเก่ามีแค่ <PAGE>, <TABLE>
_DOC_TYPE = re.compile(r"<DOCUMENT>\s*<TYPE>([^\s<]+)", re.I)
_TEXT_BLOCK = re.compile(r"<TEXT>(.*?)(?:</TEXT>|\Z)", re.S | re.I)
# หัวข้อ: ขึ้นต้นบรรทัดด้วย "Item 1A" (อาจมี "Part I," นำหน้า หรือ "Items 1 and 2") ตามด้วยชื่อหัวข้อบนบรรทัดเดียวกันหรือไม่มีก็ได้
_HEAD = re.compile(
    r"^[ ]*(?:part[ ]+[iv]{1,3}[ ,.:;—–-]*)?items?[ ]*\n?[ ]*(\d{1,2})([abc])?"
    r"(?:[ ]*(?:and|&|,)[ ]*\d{1,2}[abc]?)*(?![a-z0-9]|\.\d)[ ]*[.:;—–\-|]*[ ]*([^\n]*)",
    re.I | re.M,
)
_TITLE = {
    "item1": r"business",
    "item1a": r"risk\s+factors",
    "item7": r"management[’']?s\s+discussion\s+and\s+analysis"
             r"(?:\s+of\s+financial\s+condition\s+and\s+results\s+of\s+operations?)?",
}
_KEY = {"item1": (1, ""), "item1a": (1, "a"), "item7": (7, "")}
_HEADER_FIELDS = {
    "company": r"COMPANY CONFORMED NAME:\s*(.+)",
    "cik": r"CENTRAL INDEX KEY:\s*(\d+)",
    "period": r"CONFORMED PERIOD OF REPORT:\s*(\d{8})",
    "form": r"CONFORMED SUBMISSION TYPE:\s*(\S+)",
}
_DEI = {"entityregistrantname": "company", "documentperiodenddate": "period",
        "entitycentralindexkey": "cik", "tradingsymbol": "ticker", "documenttype": "form"}
_COVER_NAME = re.compile(r"([^\n]{2,120})\n+\(?exact name of registrant", re.I)
_COVER_PERIOD = re.compile(
    r"for the (?:fiscal |transition )?(?:year|period) ended:?\s*([A-Za-z]{3,9}\.?\s+\d{1,2},?\s+\d{4})", re.I)
_FILENAME = re.compile(r"^([a-z]{1,6})-(\d{8})(?:x?10-?k)?\.html?$", re.I)


def _decode(data: bytes | str) -> str:
    if isinstance(data, str):
        return data
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")  # ไฟล์ EDGAR รุ่นเก่า


def _date(s: str) -> str:
    """แปลงวันที่เป็น YYYY-MM-DD ถ้าอ่านไม่ออกคืนสตริงว่าง"""
    s = _SPACES.sub(" ", s or "").strip()
    if not s:
        return ""
    try:
        if re.fullmatch(r"\d{8}", s):
            return pd.Timestamp(year=int(s[:4]), month=int(s[4:6]), day=int(s[6:])).strftime("%Y-%m-%d")
        return dateparser.parse(s, default=pd.Timestamp(2000, 1, 1).to_pydatetime()).strftime("%Y-%m-%d")
    except (ValueError, OverflowError):
        return ""


def _clean(text: str) -> str:
    """รวมช่องว่างทุกชนิด (รวม &nbsp;) เป็นช่องว่างเดียว ตัดบรรทัดว่าง บรรทัดเลขหน้า และลิงก์กลับสารบัญ"""
    text = _SPACES.sub(" ", text.replace("\xad", ""))
    lines = (ln.strip() for ln in text.split("\n"))
    text = "\n".join(ln for ln in lines if not _NOISE_LINE.match(ln))
    return re.sub(r"\n{2,}", "\n", text).strip()


def _numeric_table(el) -> bool:
    """ตารางงบการเงิน: ตัวเลขเป็นสัดส่วนมากของตัวอักษร (ตารางสารบัญและตารางจัดหน้าไม่เข้าเกณฑ์)"""
    t = "".join(el.itertext())
    digits = sum(c.isdigit() for c in t)
    letters = sum(c.isalpha() for c in t)
    return digits >= 20 and digits >= 0.2 * (digits + letters)


def html_to_text(html: str, drop_numeric_tables: bool = True) -> tuple[str, dict]:
    """HTML/inline XBRL -> (ข้อความ, ค่า dei: ที่พบ)  แท็ก ix: ถูกลอกออกเหลือแต่ข้อความข้างใน

    แท็กระดับบล็อกกลายเป็นขึ้นบรรทัดใหม่ แท็กในบรรทัด (b, span, font, ix:…) ต่อกันตรง ๆ
    หัวข้อที่ถูกแบ่งไว้หลายแท็กหรือหลายช่องตารางจึงกลับมาอยู่บรรทัดเดียวกัน
    """
    # ไฟล์รุ่นเก่ามักเปิด <font>/<b> แล้วไม่ปิด ซ้อนกันเป็นพันชั้น libxml2 จะตัดเนื้อหาทิ้งเงียบ ๆ ที่ความลึก 2048
    # แท็กพวกนี้ไม่มีผลต่อข้อความ จึงลอกออกก่อน และถ้ายังลึกเกินให้แจ้งแทนที่จะคืนข้อความไม่ครบ
    parser = lxml.html.HTMLParser(encoding="utf-8", huge_tree=True)
    root = lxml.html.fromstring(_INLINE_TAGS.sub("", html).encode("utf-8"), parser=parser)
    if any("Excessive depth" in e.message for e in parser.error_log):
        raise ValueError("HTML ของไฟล์นี้ซ้อนแท็กลึกเกินกว่าที่ตัวอ่านรับได้ ข้อความจะไม่ครบ — ลองใช้ไฟล์ .txt หรือ PDF แทน")
    etree.strip_elements(root, etree.Comment, etree.ProcessingInstruction, with_tail=False)
    dei: dict = {}
    for el in root.iter():
        name = el.get("name", "") if isinstance(el.tag, str) and el.tag.startswith("ix:") else ""
        field = _DEI.get(name.lower().removeprefix("dei:")) if name.lower().startswith("dei:") else None
        if field and field not in dei:
            value = _SPACES.sub(" ", "".join(el.itertext())).strip()
            if value:
                dei[field] = value
    out: list[str] = []
    skip = pre = 0  # skip = ความลึกภายในส่วนที่ข้าม (iterwalk ไม่ใช้ recursion จึงทนแท็กซ้อนลึกของไฟล์เก่าได้)
    for event, el in etree.iterwalk(root, events=("start", "end")):
        tag = el.tag if isinstance(el.tag, str) else ""
        start = event == "start"
        if start and skip:
            skip += 1
        elif start and (tag in _SKIP or _HIDDEN.search(el.get("style", "")) or (
                drop_numeric_tables and tag == "table" and _numeric_table(el))):
            skip = 1
        elif not start and skip:
            skip -= 1
        if skip:
            continue
        pre = max(pre + (tag == "pre") * (1 if start else -1), 0)
        chunk = (el.text if start else el.tail) or ""
        # ขึ้นบรรทัดใหม่ในซอร์ส HTML เป็นแค่ช่องว่าง (ยกเว้นใน <pre>) บรรทัดจริงมาจากแท็กระดับบล็อกเท่านั้น
        out.append("\n" if tag in _BLOCK else " " if start and tag in ("td", "th") else "")
        out.append(chunk if pre > 0 else chunk.replace("\n", " "))
    return "".join(out), dei


def _pdf_text(data: bytes) -> str:
    import pdfplumber

    with pdfplumber.open(io.BytesIO(data)) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)


def _submission(text: str) -> tuple[dict, str]:
    """ไฟล์ submission เต็ม -> (meta จาก SEC-HEADER, เนื้อหาใน <TEXT> ของเอกสารชนิด 10-K)"""
    meta = {}
    header = text[: text.find("</SEC-HEADER>")] if "</SEC-HEADER>" in text else text[:20000]
    for key, pat in _HEADER_FIELDS.items():
        m = re.search(pat, header)
        if m:
            meta[key] = m.group(1).strip()
    docs = [(m.group(1).upper(), m.start()) for m in _DOC_TYPE.finditer(text)]
    pick = next((d for d in docs if d[0] == "10-K"), None) or next((d for d in docs if d[0].startswith("10-K")), None)
    if pick is None:
        found = sorted({d[0] for d in docs})
        raise ValueError(f"ไม่พบเอกสารชนิด 10-K ในไฟล์ submission นี้ (ชนิดที่พบ: {found})")
    end = text.find("</DOCUMENT>", pick[1])
    block = text[pick[1]: end if end > 0 else len(text)]
    m = _TEXT_BLOCK.search(block)
    meta.setdefault("form", pick[0])
    return meta, m.group(1) if m else block


def find_sections(text: str) -> dict[str, str]:
    """ตัดข้อความ (ที่ผ่าน _clean แล้ว) เป็น item1 / item1a / item7

    หัวข้อแต่ละตัวปรากฏหลายครั้ง (สารบัญ, เนื้อหาจริง, การอ้างอิง) เนื้อหาของแต่ละครั้งนับถึง
    หัวข้อถัดไปที่ลำดับสูงกว่า (เช่น 1A -> 1B, 1C หรือ 2) แล้วเลือกครั้งที่เนื้อหายาวที่สุด
    """
    heads = []
    for m in _HEAD.finditer(text):
        rest = m.group(3).lstrip(" ,.;:()[]\"'“‘")
        if rest[:1].islower():  # "Item 8 of this Form 10-K", "Item 7, including…" เป็นการอ้างอิง ไม่ใช่หัวข้อ
            continue
        heads.append(((int(m.group(1)), (m.group(2) or "").lower()), m.start(), m.start(3)))
    out = {}
    for name, key in _KEY.items():
        best = ""
        for i, (k, _start, body_start) in enumerate(heads):
            if k != key:
                continue
            end = next((s for kk, s, _ in heads[i + 1:] if kk > key), len(text))
            if end - body_start > len(best):
                best = text[body_start:end]
        best = re.sub(rf"^\W*{_TITLE[name]}\W*", "", best.strip(), flags=re.I).strip()
        out[name] = best if len(best) >= MIN_SECTION_CHARS else ""
    return out


def parse_10k(data: bytes | str, filename: str = "", drop_numeric_tables: bool = True) -> tuple[dict, dict[str, str]]:
    """ถอด 10-K หนึ่งฉบับ ดูรูปแบบที่รับและความหมายของค่าที่คืนในคำอธิบายโมดูล"""
    meta = {k: "" for k in META_KEYS}
    meta["guessed"] = []
    found: dict = {}
    is_pdf = data[:5] == b"%PDF-" if isinstance(data, bytes) else False
    if is_pdf or (isinstance(data, bytes) and filename.lower().endswith(".pdf")):
        meta["source"] = "pdf"
        raw = _pdf_text(data)
        if not raw.strip():
            raise ValueError("PDF นี้ไม่มีชั้นข้อความ (น่าจะเป็นภาพสแกน) — ใช้ไฟล์ .htm จาก EDGAR แทน")
    else:
        raw = _decode(data)
        meta["source"] = "html"
        if _DOC_TYPE.search(raw) or "<SEC-HEADER>" in raw[:5000]:
            meta["source"] = "submission"
            found, raw = _submission(raw)
        if _IS_HTML.search(raw):
            raw, dei = html_to_text(raw, drop_numeric_tables)
            found = {**dei, **found}  # SEC-HEADER ชนะ dei: เมื่อมีทั้งคู่
        elif meta["source"] == "html":
            meta["source"] = "text"
    text = _clean(raw)
    cover = text[:6000]
    if "company" not in found and (m := _COVER_NAME.search(cover)):
        found["company"] = m.group(1)
    if not _date(found.get("period", "")) and (m := _COVER_PERIOD.search(cover)):
        found["period"] = m.group(1)
    for key in ("company", "ticker", "form"):
        meta[key] = _SPACES.sub(" ", found.get(key, "")).strip()
    meta["ticker"] = meta["ticker"].upper()
    meta["period"] = _date(found.get("period", ""))
    cik = re.sub(r"\D", "", found.get("cik", ""))
    meta["cik"] = cik.zfill(10) if cik else ""
    if m := _FILENAME.match(filename.rsplit("/", 1)[-1]):  # รูปแบบชื่อไฟล์ของ EDGAR เช่น aapl-20240928.htm
        for key, value in (("ticker", m.group(1).upper()), ("period", _date(m.group(2)))):
            if not meta[key] and value:
                meta[key] = value
                meta["guessed"].append(key)
    sections = find_sections(text)
    sections["full"] = text
    return meta, sections


def to_docs(meta: dict, sections: dict[str, str], market: str = "us_10k", entity: str | None = None,
            include_full: bool = False) -> pd.DataFrame:
    """แปลงผลของ parse_10k เป็นตารางเอกสาร (text.DOC_COLS) หนึ่งแถวต่อหัวข้อที่ไม่ว่าง

    entity ค่าเริ่มต้น = ticker ถ้าไม่มีใช้ชื่อบริษัท  "full" ซ้ำกับหัวข้อย่อย จึงใส่เฉพาะเมื่อสั่ง
    หรือเมื่อหาหัวข้อย่อยไม่เจอเลย (เอกสารจะได้ไม่หายไปทั้งฉบับ)
    """
    entity = entity or meta.get("ticker") or meta.get("company") or ""
    rows = [{"section": s, "text": sections.get(s, "")} for s in SECTIONS]
    if include_full or not any(r["text"] for r in rows):
        rows.append({"section": "full", "text": sections.get("full", "")})
    df = pd.DataFrame(rows)
    df["entity"] = entity
    df["period"] = meta.get("period", "")
    return normalize_docs(df, market)
