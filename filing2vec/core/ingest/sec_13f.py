"""ถอดไฟล์ 13F ฉบับเดียว: information table (.xml) หรือไฟล์ submission เต็ม (.txt)

คืน (meta, holdings) โดย meta มี holder และ period ถ้าหาได้จากไฟล์
"คำ" ของแต่ละหลักทรัพย์คือ CUSIP ส่วนชื่อผู้ออกใช้เป็นป้ายแสดงผล
"""
from __future__ import annotations

import re
from datetime import datetime

import pandas as pd
from lxml import etree

from ..corpus import normalize_holdings

_XML_BLOCK = re.compile(r"<XML>\s*(.*?)\s*</XML>", re.S | re.I)
_FILED = re.compile(r"FILED AS OF DATE:\s*(\d{8})")
_CIK = re.compile(r"CENTRAL INDEX KEY:\s*(\d+)")
_ACCEPTED = re.compile(r"<ACCEPTANCE-DATETIME>\s*(\d{14})", re.I)
# SEC เปลี่ยนแบบฟอร์ม: ฉบับที่ยื่นตั้งแต่ 3 ม.ค. 2023 รายงานมูลค่าเป็นดอลลาร์ ก่อนนั้นเป็นพันดอลลาร์
DOLLARS_FROM = "2023-01-03"
LAST_PERIOD_IN_THOUSANDS = "2022-09-30"


def value_scale(filed: str, period: str = "") -> int:
    """ตัวคูณที่ทำให้มูลค่าเป็นดอลลาร์  filed/period เป็น yyyy-mm-dd หรือค่าว่าง
    ไม่รู้วันยื่น: เดาจากงวด (งวดถึงไตรมาส 3 ปี 2022 ยื่นตามกำหนดก่อนวันเปลี่ยน)  ไม่รู้ทั้งคู่: ไม่แปลง"""
    if filed:
        return 1000 if filed < DOLLARS_FROM else 1
    return 1000 if period and period <= LAST_PERIOD_IN_THOUSANDS else 1


def _local(el) -> str:
    return etree.QName(el).localname if isinstance(el.tag, str) else ""


def _period(s: str) -> str:
    s = (s or "").strip()
    for fmt in ("%m-%d-%Y", "%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y", "%Y%m%d"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return s


def canon_cusip(s: pd.Series) -> pd.Series:
    """CUSIP รูปแบบเดียว: ตัวพิมพ์ใหญ่ ไม่มีช่องว่าง/ขีด เติม 0 นำหน้าเมื่อยาว 6-8 (Excel มักตัดทิ้ง)
    ค่าที่ยาวผิดหรือเป็นศูนย์ล้วนกลายเป็นค่าว่าง (แถวนั้นถูกตัดตอน normalize)"""
    s = s.fillna("").astype(str).str.upper().str.replace(r"[^0-9A-Z]", "", regex=True)
    s = s.where(~s.str.len().between(6, 8), s.str.zfill(9))
    return s.where((s.str.len() == 9) & ~s.str.fullmatch(r"0+"), "")


def canon_cik(s: str) -> str:
    """CIK ไม่มีศูนย์นำหน้า (ส่วนหัวของ SEC เติมศูนย์ให้ครบ 10 หลัก แต่ชุดข้อมูลรายไตรมาสบางไฟล์ไม่เติม)"""
    s = str(s or "").strip()
    return s.lstrip("0") if s.isdecimal() else ""


def share_count(amount: pd.Series, kind: pd.Series) -> pd.Series:
    """จำนวนหุ้น เฉพาะแถวชนิด SH  ชนิด PRN คือเงินต้นของหุ้นกู้ ไม่ใช่จำนวนหุ้น"""
    n = pd.to_numeric(amount.astype(str).str.replace(",", ""), errors="coerce")
    return n.where(kind.fillna("").astype(str).str.strip().str.upper() == "SH")


def _blocks(text: str) -> list[str]:
    found = _XML_BLOCK.findall(text)
    return found or [text]


def parse_13f(data: bytes | str, include_options: bool = False) -> tuple[dict, pd.DataFrame]:
    text = data.decode("utf-8", errors="replace") if isinstance(data, bytes) else data
    meta: dict = {"holder": "", "period": "", "form": "", "amendment": "", "filed": "", "cik": ""}
    if c := _CIK.search(text[:20000]):
        meta["cik"] = canon_cik(c.group(1))
    m = _FILED.search(text[:20000])
    if m:
        meta["filed"] = _period(m.group(1))
    accepted = _ACCEPTED.search(text[:20000])
    if accepted:
        meta["accepted"] = accepted.group(1)
        if not meta["filed"]:
            meta["filed"] = _period(meta["accepted"][:8])
    rows = []
    parser = etree.XMLParser(recover=True, huge_tree=True)
    for block in _blocks(text):
        block = block[block.find("<"):]
        try:
            root = etree.fromstring(block.encode("utf-8"), parser)
        except etree.XMLSyntaxError:
            continue
        if root is None:
            continue
        for el in root.iter():
            name = _local(el)
            if name == "filingManager" and not meta["holder"]:
                for c in el.iter():
                    if _local(c) == "name" and (c.text or "").strip():
                        meta["holder"] = c.text.strip()
                        break
            elif name in ("periodOfReport", "reportCalendarOrQuarter") and not meta["period"]:
                meta["period"] = _period(el.text or "")
            elif name == "credentials" and not meta["cik"]:
                meta["cik"] = next((canon_cik(c.text) for c in el.iter() if _local(c) == "cik"), "")
            elif name == "submissionType" and not meta["form"]:
                meta["form"] = (el.text or "").strip().upper()
            elif name == "signatureDate" and not meta["filed"]:   # ไม่มีส่วนหัวของ SEC: ใช้วันลงนามแทนวันยื่น
                d = _period(el.text or "")
                meta["filed"] = d if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) else ""
            elif name == "amendmentType" and not meta["amendment"]:
                meta["amendment"] = (el.text or "").strip().upper()  # RESTATEMENT / NEW HOLDINGS
            elif name == "amendmentNo":
                number = (el.text or "").strip()
                if number.isdecimal():
                    meta["amendment_no"] = int(number)
            elif name == "infoTable":
                f = {_local(c): (c.text or "").strip() for c in el.iter() if c is not el}
                if f.get("putCall") and not include_options:
                    continue
                rows.append({
                    "asset": f.get("cusip", ""),
                    "label": f.get("nameOfIssuer", ""),
                    "value": f.get("value", "").replace(",", ""),
                    "asset_class": f.get("titleOfClass", ""),
                    "shares": f.get("sshPrnamt", ""),
                    "kind": f.get("sshPrnamtType", ""),
                })
    df = pd.DataFrame(rows, columns=["asset", "label", "value", "asset_class", "shares", "kind"])
    df["shares"] = share_count(df["shares"], df.pop("kind"))
    df["asset"] = canon_cusip(df["asset"])
    meta["value_scale"] = value_scale(meta["filed"], meta["period"])
    df["value"] = pd.to_numeric(df["value"], errors="coerce") * meta["value_scale"]
    return meta, df


def is_addition(meta: dict) -> bool:
    """ฉบับแก้ไขที่ "เพิ่มรายการ" ต้องเติมเข้าพอร์ตเดิม ไม่ใช่แทนที่"""
    return meta.get("amendment", "") == "NEW HOLDINGS"


def to_holdings(meta: dict, df: pd.DataFrame, market: str = "us_13f") -> pd.DataFrame:
    df = df.copy()
    df["holder"] = meta["holder"]
    df["period"] = meta["period"]
    df["cik"], df["filed"] = meta.get("cik", ""), meta.get("filed", "")
    # งวดอาจเพิ่งรู้ตอนนี้ (ผู้ใช้กรอกเองเมื่ออัปโหลด information table อย่างเดียว) จึงคิดหน่วยมูลค่าใหม่
    want, have = value_scale(meta.get("filed", ""), meta["period"]), meta.get("value_scale", 1)
    if want != have:
        df["value"] = pd.to_numeric(df["value"], errors="coerce") * want / have
    return normalize_holdings(df, market)
