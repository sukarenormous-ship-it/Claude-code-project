"""เดาชนิดของไฟล์ที่อัปโหลดจากนามสกุลและเนื้อหา  ไม่ต้องให้ผู้ใช้เลือกเองทีละไฟล์"""
from __future__ import annotations

import io
import re
import zipfile

KINDS = {
    "13f_single": "13F ฉบับเดียว",
    "13f_zip": "13F ทั้งไตรมาส (SEC)",
    "10k": "10-K",
    "561": "56-1 One Report",
    "baskets_csv": "CSV ตะกร้าถือครอง",
    "prices_csv": "CSV ราคา (co-movement)",
    "sectors_csv": "CSV ตาราง sector",
    "benchmark_csv": "CSV น้ำหนักดัชนี",
    "zip_bundle": "zip รวมหลายไฟล์",
    "unknown": "ไม่รู้จัก",
}

_HOLDER = {"holder", "fund", "manager", "wallet", "owner", "shareholder", "portfolio", "กองทุน", "ผู้ถือ"}
_ASSET = {"asset", "ticker", "symbol", "coin", "token", "cusip", "isin", "หุ้น", "หลักทรัพย์", "ชื่อย่อ", "สินทรัพย์",
          "เหรียญ", "pair", "code"}
_DATE = {"date", "วันที่", "datetime", "timestamp", "time", "day", "วัน"}
_PRICE = {"close", "adj close", "adjclose", "adjusted close", "price", "last", "closing price", "close price",
          "ราคาปิด", "ราคา", "ปิด", "ล่าสุด"}
_WEIGHT = {"weight", "value", "pct", "percent", "สัดส่วน", "น้ำหนัก", "มูลค่า"}
_SECTOR = {"sector", "industry", "group", "กลุ่ม", "หมวด", "อุตสาหกรรม", "sector name"}


def _text_head(data: bytes, n: int = 200_000) -> str:
    head = data[:n]
    if head[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return head.decode("utf-16", errors="replace")
    try:
        return head.decode("utf-8")
    except UnicodeDecodeError:
        return head.decode("cp874", errors="replace")


def _thai_ratio(text: str) -> float:
    th = len(re.findall(r"[ก-๛]", text))
    lat = len(re.findall(r"[A-Za-z]", text))
    return th / (th + lat) if th + lat else 0.0


def _pdf_head(data: bytes, pages: int = 4) -> str:
    import pdfplumber

    try:
        with pdfplumber.open(io.BytesIO(data)) as pdf:
            return "\n".join((p.extract_text() or "") for p in pdf.pages[:pages])
    except Exception:  # noqa: BLE001 — PDF เสียก็ปล่อยให้ตัวถอดรายงานข้อผิดพลาดเอง
        return ""


def _csv_kind(text: str) -> str:
    line = next((ln for ln in text.splitlines() if ln.strip()), "")
    sep = max(",;\t|", key=line.count)
    cols = {re.sub(r"[\s_]+", " ", c.strip().strip('"').lower()) for c in line.split(sep)}
    if cols & _SECTOR and cols & _ASSET:
        return "sectors_csv"
    if cols & _HOLDER and cols & _ASSET:
        return "baskets_csv"
    if cols & _DATE and (cols & _PRICE or not cols & _ASSET):
        return "prices_csv"
    if cols & _ASSET and cols & _WEIGHT:
        return "benchmark_csv"
    return "unknown"


def detect(name: str, data: bytes) -> str:
    ext = name.lower().rsplit(".", 1)[-1] if "." in name else ""
    if ext == "zip" or data[:4] == b"PK\x03\x04":
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                names = {n.upper().rsplit("/", 1)[-1] for n in z.namelist()}
        except zipfile.BadZipFile:
            return "unknown"
        return "13f_zip" if {"SUBMISSION.TSV", "INFOTABLE.TSV"} <= names else "zip_bundle"
    if ext == "pdf" or data[:5] == b"%PDF-":
        return "561" if _thai_ratio(_pdf_head(data)) > 0.2 else "10k"
    text = _text_head(data)
    low = text[:50_000].lower()
    if ext in ("csv", "tsv") or (ext == "txt" and "<" not in low[:2000] and _csv_kind(text) != "unknown"):
        return _csv_kind(text)
    if "informationtable" in low or re.search(r"<type>\s*13f-(hr|nt)", low):
        return "13f_single"
    if re.search(r"<type>\s*10-k|form\s*10-k|annual report pursuant to section 13", low):
        return "10k"
    if _thai_ratio(text[:50_000]) > 0.2:
        return "561"
    if ext in ("htm", "html", "xhtml"):
        return "10k"
    return "unknown"
