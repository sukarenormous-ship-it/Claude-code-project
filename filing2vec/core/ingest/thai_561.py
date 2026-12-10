"""ถอดแบบ 56-1 One Report (รายงานประจำปีของบริษัทจดทะเบียนไทย) ฉบับเดียวเป็นข้อความรายหัวข้อ

รับ 2 รูปแบบ
  .pdf  ถอดทีละหน้าด้วย pdfplumber (ต้องมีชั้นข้อความ — ภาพสแกนจะแจ้งข้อผิดพลาด ไม่คืนข้อความขยะ)
  .txt  ข้อความล้วน (UTF-8 หรือ TIS-620/cp874) ตัวแบ่งหน้า \\f ถ้ามีจะถูกใช้ตรวจหัว/ท้ายกระดาษ

คืน (meta, sections)
  meta      company, symbol, year (ค.ศ.), period (วันสิ้นรอบบัญชี YYYY-MM-DD), source, pages, thai_ratio
            ช่องที่หาไม่ได้เป็นสตริงว่าง  meta["guessed"] = ช่องที่เดาจากชื่อไฟล์ (ควรให้ผู้ใช้ยืนยัน)
  sections  business  ส่วนที่ 1 การประกอบธุรกิจ / 1. โครงสร้างและการดำเนินงานของกลุ่มบริษัท
            risk      2. การบริหารจัดการความเสี่ยง / ปัจจัยความเสี่ยง
            mda       4. การวิเคราะห์และคำอธิบายของฝ่ายจัดการ (MD&A)
            full      ทั้งฉบับ   หัวข้อที่หาไม่เจอหรือสั้นกว่า MIN_SECTION_CHARS เป็นสตริงว่าง

วิธีหาหัวข้อ: บรรทัดที่ (เมื่อลบช่องว่าง) เป็นชื่อหัวข้อทั้งบรรทัด อาจมีเลขข้อนำหน้าและเลขหน้าต่อท้าย
เนื้อหาของหัวข้อนับถึงหัวข้อ "ชนิดอื่น" ถัดไป (หัวข้ออื่นของ One Report อยู่ในตาราง _HEADINGS เป็นตัวหยุด)
สารบัญและหัวกระดาษทำให้ชื่อหัวข้อปรากฏหลายครั้ง จึงเลือกครั้งที่เนื้อหายาวที่สุด — เป็นการคาดคะเน ไม่ใช่การอ่านโครงสร้างจริง

ข้อจำกัด
  - รายงานที่ออกแบบเป็นรูปเล่มและใช้ชื่อหัวข้อของตัวเอง หรือฝังหัวข้อเป็นรูปภาพ จะได้เฉพาะ "full"
  - หน้าที่จัดสองคอลัมน์ pdfplumber อ่านข้ามคอลัมน์ทีละบรรทัด ข้อความจะสลับกัน
  - บรรทัดที่ถูกตัดตามความกว้างกระดาษถูกต่อกลับเฉพาะบรรทัดที่ยาวถึงขอบขวา (ไฟล์ .txt ไม่มีข้อมูลนี้ จึงไม่ต่อ)
  - หัวกระดาษ/ท้ายกระดาษ = บรรทัดที่ซ้ำ (ไม่นับตัวเลข) ที่ตำแหน่งเดียวกันใน EDGE_LINES บรรทัดบนสุดหรือล่างสุด
    ของหน้าตั้งแต่ MIN_REPEAT_PAGES หน้า (ไม่ต้องซ้ำเกินครึ่งเล่ม เพราะหัวกระดาษมักเปลี่ยนตามส่วน/บท)
    เก็บไว้เฉพาะครั้งแรก เพราะหัวกระดาษมักเป็นชื่อหัวข้อเอง ครั้งถัด ๆ ไปถ้าไม่ตัดจะไปตัดเนื้อหาของหัวข้ออื่นกลางคัน
  - ยังไม่ได้ทดสอบกับไฟล์ One Report จริง (ทดสอบกับ PDF ที่สร้างเองเท่านั้น) รายการชื่อหัวข้อมาจากโครงสร้างแบบ 56-1
    ของ ก.ล.ต. ไม่ได้มาจากการสำรวจไฟล์จริง — ตรวจความยาวของแต่ละหัวข้อก่อนใช้เสมอ
"""
from __future__ import annotations

import io
import re
from collections import Counter
from collections.abc import Callable, Iterator

import pandas as pd

from ..tokenize_th import normalize_th, thai_ratio

SECTIONS = {
    "business": "โครงสร้างและการดำเนินงานของกลุ่มบริษัท",
    "risk": "การบริหารจัดการความเสี่ยง",
    "mda": "การวิเคราะห์และคำอธิบายของฝ่ายจัดการ (MD&A)",
}
MIN_SECTION_CHARS = 400  # สั้นกว่านี้ถือว่าเป็นบรรทัดในสารบัญ
MIN_CHARS_PER_PAGE = 80  # ตัวอักษรเฉลี่ยต่อหน้าต่ำกว่านี้ถือว่าเป็นภาพสแกน (หน้าข้อความจริงมีหลักพัน)
MIN_REPEAT_PAGES = 3
EDGE_LINES = 3  # จำนวนบรรทัดบนสุด/ล่างสุดของหน้าที่ตรวจหาหัว/ท้ายกระดาษ
WRAP_TOLERANCE = 0.08  # บรรทัดที่จบห่างขอบขวาไม่เกินสัดส่วนนี้ของความกว้างข้อความ ถือว่าย่อหน้ายังไม่จบ
META_KEYS = ("company", "symbol", "year", "period", "source")

Line = tuple[str, bool]  # (ข้อความ, บรรทัดนี้ยาวถึงขอบขวา = ต่อกับบรรทัดถัดไป)

_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
_NUM = r"(?:(?:ส่วนที่|บทที่|หัวข้อที่|ข้อ)?\d{1,3}(?:\.\d{1,2})?[.)]?)?"
_TAIL = r"[:\-–—]*(?:\([^)]{0,70}\)|md&a)?[.…·_:\-–—]*(?:หน้า)?\d{0,3}"  # วงเล็บภาษาอังกฤษ จุดไข่ปลาและเลขหน้าในสารบัญ
# เรียงตามลำดับในแบบ 56-1 One Report (และแบบ 56-1 เดิมก่อนปี 2564)  "other" = หัวข้ออื่น ใช้เป็นตัวหยุดเท่านั้น
_HEADINGS = [
    ("business", r"การประกอบธุรกิจ(?:และผลการดำเนินงาน)?|โครงสร้างและการดำเนินงานของกลุ่มบริษัท"
                 r"|นโยบายและภาพรวมการประกอบธุรกิจ|ลักษณะการประกอบธุรกิจ"),
    ("risk", r"(?:นโยบายและแผน)?การบริหาร(?:จัดการ)?ความเสี่ยง(?:และปัจจัย(?:ความ)?เสี่ยง)?"
             r"|ปัจจัย(?:ความ)?เสี่ยง(?:ต่อการดำเนินธุรกิจ.{0,30})?"),
    ("mda", r"(?:(?:การ|บท)?วิเคราะห์และคำอธิบาย|คำอธิบายและ(?:การ|บท)?วิเคราะห์)"
            r"(?:ของฝ่าย(?:จัดการ|บริหาร)|ฐานะ(?:ทาง)?การเงินและผลการดำเนินงาน)"
            r"|management['’]?s?discussion(?:and|&)analysis|md&a"),
    ("other", r"ส่วนที่[2-9]|สารบัญ|การขับเคลื่อนธุรกิจเพื่อความยั่งยืน|ข้อมูลทั่วไปและข้อมูลสำคัญอื่น"
              r"|(?:นโยบาย|การจัดการและ)?การกำกับดูแลกิจการ|โครงสร้างการกำกับดูแลกิจการ.{0,120}"
              r"|รายงานผลการดำเนินงานสำคัญด้านการกำกับดูแลกิจการ|การควบคุมภายใน(?:และรายการระหว่างกัน)?|รายการระหว่างกัน"
              r"|งบการเงิน|รายงานของผู้สอบบัญชี(?:รับอนุญาต)?|การรับรองความถูกต้องของข้อมูล"
              r"|เอกสารแนบ(?:ที่)?\d{0,2}(?:รายละเอียด.{0,100})?|ทรัพย์สินที่ใช้ในการประกอบธุรกิจ|ข้อพิพาททางกฎหมาย"
              r"|ข้อมูลหลักทรัพย์และผู้ถือหุ้น|โครงสร้างการจัดการ|ความรับผิดชอบต่อสังคม|ข้อมูลทางการเงินที่สำคัญ"),
]
# สระอำที่นิคหิตหายตอนถอด PDF อาจเหลือเป็นสระอา จึงยอมรับทั้งสองรูปในชื่อหัวข้อ
_HEAD_RE = [(key, re.compile(f"{_NUM}(?:{pat}){_TAIL}".replace("ำ", "[ำา]"))) for key, pat in _HEADINGS]
_PAGE_NO = re.compile(r"(?:หน้า(?:ที่)?)?[\s|\-–—]*[\d๐-๙]{1,4}(?:\s*/\s*[\d๐-๙]{1,4})?[\s|\-–—]*")
_LIST_ITEM = re.compile(r"[•●○▪■◦·*\-–—]\s|\(?[\d๐-๙]{1,2}(?:\.[\d๐-๙]{1,2})*[.)]?\s|\(?[ก-ฮ][.)]\s")
_THAI_EDGE = re.compile(r"[ก-๎]")
_MONTHS = ("มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
           "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม")
_COMPANY = re.compile(r"(บริษัท|ธนาคาร)\s*((?:(?!บริษัท|ธนาคาร)[^\n()]){2,60}?)\s*จำกัด\s*\(\s*มหาชน\s*\)")
_SYMBOL = re.compile(r"(?:ชื่อย่อ(?:หลักทรัพย์|หุ้น)?|สัญลักษณ์(?:หลักทรัพย์|หุ้น)?)(?:ที่ใช้)?(?:ในการซื้อขาย)?"
                     r"\s*[:：]?\s*[“\"'(]?\s*([A-Z][A-Z0-9&\-]{0,9})(?![A-Za-z])")
_YEAR = re.compile(r"(?:ประจำปี|one\s*report)\s*(?:พ\.?\s*ศ\.?)?\s*(\d{4})(?!\d)", re.I)
_FYE = re.compile(rf"สิ้นสุด\s*(?:ณ\s*)?วันที่\s*(\d{{1,2}})\s*({'|'.join(_MONTHS)})\s*(?:พ\.?\s*ศ\.?)?\s*(\d{{4}})(?!\d)")
_FILE_SYMBOL = re.compile(r"([A-Za-z][A-Za-z0-9]{1,7})[-_ ]")
_FILE_YEAR = re.compile(r"(?<!\d)(25[4-9]\d|20[0-4]\d)(?!\d)")
_NOT_SYMBOL = {"ONE", "REPORT", "ONEREPORT", "FORM", "AR", "OR", "ANNUAL", "TH", "THAI", "EN", "FINAL", "SCAN", "NEW"}


def _squeeze(line: str) -> str:
    return re.sub(r"\s+", "", line).lower().translate(_DIGITS)


def heading_key(line: str) -> str:
    """ชนิดหัวข้อของบรรทัด: "business" / "risk" / "mda", "other" = หัวข้ออื่นของแบบ 56-1, สตริงว่าง = ไม่ใช่หัวข้อ"""
    sq = _squeeze(line)
    if not 4 <= len(sq) <= 220:
        return ""
    return next((key for key, pat in _HEAD_RE if pat.fullmatch(sq)), "")


def _year(y: str | int) -> str:
    """ปี พ.ศ. หรือ ค.ศ. -> ค.ศ. (สตริงว่างถ้าไม่สมเหตุสมผล)"""
    y = int(y)
    y = y - 543 if y >= 2400 else y
    return str(y) if 1990 <= y <= 2100 else ""


# ---- ถอดข้อความทีละหน้า ----------------------------------------------------
def _decode(data: bytes | str) -> str:
    if isinstance(data, str):
        return data
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp874", errors="replace")  # ไฟล์ข้อความไทยรุ่นเก่า (TIS-620)


def iter_pages(data: bytes) -> Iterator[tuple[int, int, list[Line]]]:
    """ถอด PDF ทีละหน้า: yield (เลขหน้าเริ่มที่ 1, จำนวนหน้าทั้งหมด, บรรทัดของหน้านั้น)

    ไฟล์ 200-400 หน้าใช้เวลาเป็นนาที ผู้เรียกจึงวนเองเพื่อแสดงความคืบหน้าได้ (หรือส่ง progress ให้ parse_561)
    """
    import pdfplumber

    try:
        pdf = pdfplumber.open(io.BytesIO(data))
    except Exception as e:
        raise ValueError(f"เปิดไฟล์ PDF ไม่ได้ ({type(e).__name__}) — ไฟล์อาจเสียหรือถูกตั้งรหัสผ่าน") from e
    with pdf:
        n = len(pdf.pages)
        for i, page in enumerate(pdf.pages, 1):
            rows = page.extract_text_lines(return_chars=False)
            page.close()  # คืนหน่วยความจำของหน้า ไม่เช่นนั้นไฟล์ใหญ่จะสะสมจนเต็ม
            left = min((r["x0"] for r in rows), default=0.0)
            right = max((r["x1"] for r in rows), default=0.0)
            edge = right - WRAP_TOLERANCE * (right - left)
            wide = 0.5 * float(page.width)  # บรรทัดสั้นกลางหน้า (ปก หน้าคั่น) ไม่นับว่าถูกตัดบรรทัด
            yield i, n, [(r["text"], r["x1"] >= edge and r["x1"] - r["x0"] >= wide) for r in rows]


def _normalize_page(lines: list[Line]) -> list[Line]:
    """normalize_th ทั้งหน้าในครั้งเดียว (เร็วกว่าทีละบรรทัดมาก) แล้วทิ้งบรรทัดว่างและบรรทัดเลขหน้า"""
    texts = normalize_th("\n".join(t for t, _ in lines)).split("\n")
    if len(texts) != len(lines):
        texts = [normalize_th(t).replace("\n", " ") for t, _ in lines]
    out = [(t.strip(), wrap) for t, (_, wrap) in zip(texts, lines)]
    return [(t, wrap) for t, wrap in out if t and not _PAGE_NO.fullmatch(t)]


def _drop_repeated(pages: list[list[Line]]) -> list[Line]:
    """รวมทุกหน้าเป็นรายการบรรทัดเดียว ตัดหัว/ท้ายกระดาษที่ซ้ำออกโดยเก็บครั้งแรกไว้ (ดูคำอธิบายโมดูล)

    นับซ้ำแยกตามตำแหน่งบรรทัด (ที่ 1-3 จากบน หรือจากล่าง) บรรทัดในสารบัญที่ข้อความตรงกับหัวกระดาษจึงไม่ถูกนับรวม
    """
    def keys(lines: list[Line], i: int) -> list[tuple]:
        text = re.sub(r"\d+", "#", _squeeze(lines[i][0]))
        return [(side, pos, text) for side, pos in (("top", i), ("bottom", len(lines) - 1 - i)) if pos < EDGE_LINES]

    count = Counter(k for lines in pages for i in range(len(lines)) for k in keys(lines, i))
    seen: set[tuple] = set()
    out = []
    for lines in pages:
        for i, (text, wrap) in enumerate(lines):
            repeated = [k for k in keys(lines, i) if count[k] >= MIN_REPEAT_PAGES]
            if repeated:
                if seen.issuperset(repeated):
                    continue
                seen.update(repeated)
                wrap = False
            out.append((text, wrap))
    return out


# ---- หัวข้อ ---------------------------------------------------------------
def _join(lines: list[Line], heads: set[int], offset: int = 0) -> str:
    """ต่อบรรทัดที่ถูกตัดตามความกว้างกระดาษกลับเป็นย่อหน้า: ไทยต่อไทยไม่เว้นวรรค นอกนั้นเว้นหนึ่งช่อง"""
    out = []
    for i, (text, wrap) in enumerate(lines):
        out.append(text)
        if i + 1 == len(lines):
            break
        nxt = lines[i + 1][0]
        if not wrap or offset + i in heads or offset + i + 1 in heads or _LIST_ITEM.match(nxt):
            out.append("\n")
        elif not (_THAI_EDGE.fullmatch(text[-1]) and _THAI_EDGE.fullmatch(nxt[0])):
            out.append(" ")
    return "".join(out)


def find_sections(lines: list[Line] | str) -> dict[str, str]:
    """ตัดบรรทัด (ที่ผ่าน normalize_th แล้ว) เป็น business / risk / mda และ full

    เนื้อหาของหัวข้อแต่ละครั้งนับจากบรรทัดถัดจากหัวข้อ ถึงหัวข้อชนิดอื่นถัดไป แล้วเลือกครั้งที่ยาวที่สุด
    (หัวข้อย่อยชนิดเดียวกัน เช่น 2.1, 2.2 ภายใต้ 2. และหัวกระดาษที่ซ้ำชื่อหัวข้อ จึงไม่ตัดเนื้อหา)
    """
    if isinstance(lines, str):
        lines = [(t.strip(), False) for t in lines.split("\n") if t.strip()]
    heads = [(i, key) for i, (text, _) in enumerate(lines) if (key := heading_key(text))]
    head_idx = {i for i, _ in heads}
    out = {}
    for name in SECTIONS:
        best = ""
        for n, (i, key) in enumerate(heads):
            if key != name:
                continue
            end = next((j for j, k in heads[n + 1:] if k != name), len(lines))
            body = _join(lines[i + 1:end], head_idx, i + 1)
            if len(body) > len(best):
                best = body
        out[name] = best if len(best) >= MIN_SECTION_CHARS else ""
    out["full"] = _join(lines, head_idx)
    return out


# ---- meta -----------------------------------------------------------------
def _meta(text: str, filename: str) -> dict:
    """ชื่อบริษัท ชื่อย่อ ปี และวันสิ้นรอบบัญชี จากข้อความช่วงต้นเล่ม (ชื่อย่อหาทั้งเล่ม) ถ้าไม่พบลองเดาจากชื่อไฟล์"""
    meta: dict = {k: "" for k in META_KEYS}
    meta["guessed"] = []
    head = text[:50000].translate(_DIGITS)
    names: Counter = Counter()
    shown: dict[str, str] = {}
    for m in _COMPANY.finditer(head):
        k = _squeeze(m.group(2))
        names[k] += 1
        shown.setdefault(k, f"{m.group(1)} {' '.join(m.group(2).split())} จำกัด (มหาชน)")
    if names:
        meta["company"] = shown[names.most_common(1)[0][0]]
    if m := _SYMBOL.search(text):
        meta["symbol"] = m.group(1)
    fye = Counter(m.groups() for m in _FYE.finditer(head))
    years = Counter(y for m in _YEAR.finditer(head) if (y := _year(m.group(1))))
    if fye:
        day, month, year = fye.most_common(1)[0][0]
        if _year(year) and 1 <= int(day) <= 31:
            meta["period"] = f"{_year(year)}-{_MONTHS.index(month) + 1:02d}-{int(day):02d}"
    meta["year"] = years.most_common(1)[0][0] if years else meta["period"][:4]
    name = filename.replace("\\", "/").rsplit("/", 1)[-1]
    guesses = {"symbol": m.group(1).upper() if (m := _FILE_SYMBOL.match(name)) else "",
               "year": _year(m.group(1)) if (m := _FILE_YEAR.search(name.translate(_DIGITS))) else ""}
    for k, value in guesses.items():
        if not meta[k] and value and value not in _NOT_SYMBOL:
            meta[k] = value
            meta["guessed"].append(k)
    return meta


def parse_561(data: bytes | str, filename: str = "",
              progress: Callable[[int, int], None] | None = None) -> tuple[dict, dict[str, str]]:
    """ถอดแบบ 56-1 One Report หนึ่งฉบับ ดูรูปแบบที่รับและความหมายของค่าที่คืนในคำอธิบายโมดูล

    progress(หน้าที่ถอดเสร็จ, จำนวนหน้าทั้งหมด) ถูกเรียกหลังถอดแต่ละหน้าของ PDF
    เช่น  bar = st.progress(0.0); parse_561(data, name, lambda i, n: bar.progress(i / n))
    """
    is_pdf = isinstance(data, bytes) and (data[:1024].lstrip()[:5] == b"%PDF-" or filename.lower().endswith(".pdf"))
    if is_pdf:
        pages = []
        for i, n, lines in iter_pages(data):
            pages.append(lines)
            if progress:
                progress(i, n)
        raw = "\n".join(t for lines in pages for t, _ in lines)
        letters = sum(c.isalpha() for c in raw)
        if raw.count("(cid:") * 20 > letters:
            raise ValueError("ฟอนต์ใน PDF นี้ไม่มีตารางแปลงเป็นตัวอักษร ข้อความที่ถอดได้เป็นรหัส (cid:…) อ่านไม่ได้ "
                             "— ต้องทำ OCR ก่อน หรือใช้ไฟล์ฉบับอื่น")
        if letters < MIN_CHARS_PER_PAGE * max(len(pages), 1):
            raise ValueError(f"PDF นี้แทบไม่มีชั้นข้อความ (ถอดได้ {letters:,} ตัวอักษรจาก {len(pages):,} หน้า) "
                             "น่าจะเป็นภาพสแกน — ต้องทำ OCR ก่อน หรือดาวน์โหลดฉบับที่เป็นข้อความจากเว็บไซต์ ก.ล.ต./ตลท.")
    else:
        pages = [[(ln, False) for ln in page.replace("\r", "\n").split("\n")] for page in _decode(data).split("\f")]
        if not any(ln.strip() for lines in pages for ln, _ in lines):
            raise ValueError("ไฟล์ข้อความว่างเปล่า")
    lines = _drop_repeated([_normalize_page(p) for p in pages])
    sections = find_sections(lines)
    meta = _meta(sections["full"], filename)
    meta.update(source="pdf" if is_pdf else "text", pages=len(pages), thai_ratio=round(thai_ratio(sections["full"]), 3))
    return meta, sections


def to_docs(meta: dict, sections: dict[str, str], market: str = "th_561", entity: str | None = None,
            include_full: bool = False) -> pd.DataFrame:
    """แปลงผลของ parse_561 เป็นตารางเอกสาร (text.DOC_COLS) หนึ่งแถวต่อหัวข้อที่ไม่ว่าง

    entity ค่าเริ่มต้น = ชื่อย่อหลักทรัพย์ ถ้าไม่มีใช้ชื่อบริษัท  period = วันสิ้นรอบบัญชี ถ้าไม่มีใช้ปี
    "full" ซ้ำกับหัวข้อย่อย จึงใส่เฉพาะเมื่อสั่ง หรือเมื่อหาหัวข้อย่อยไม่เจอเลย
    """
    from ..text import normalize_docs

    rows = [{"section": s, "text": sections.get(s, "")} for s in SECTIONS]
    if include_full or not any(r["text"] for r in rows):
        rows.append({"section": "full", "text": sections.get("full", "")})
    df = pd.DataFrame(rows)
    df["entity"] = entity or meta.get("symbol") or meta.get("company") or ""
    df["period"] = meta.get("period") or meta.get("year") or ""
    return normalize_docs(df, market)
