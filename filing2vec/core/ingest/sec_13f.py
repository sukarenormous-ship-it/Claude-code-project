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


def _blocks(text: str) -> list[str]:
    found = _XML_BLOCK.findall(text)
    return found or [text]


def parse_13f(data: bytes | str, include_options: bool = False) -> tuple[dict, pd.DataFrame]:
    text = data.decode("utf-8", errors="replace") if isinstance(data, bytes) else data
    meta: dict = {"holder": "", "period": ""}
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
            elif name == "infoTable":
                f = {_local(c): (c.text or "").strip() for c in el.iter() if c is not el}
                if f.get("putCall") and not include_options:
                    continue
                rows.append({
                    "asset": f.get("cusip", "").upper(),
                    "label": f.get("nameOfIssuer", ""),
                    "value": f.get("value", "").replace(",", ""),
                })
    df = pd.DataFrame(rows, columns=["asset", "label", "value"])
    return meta, df


def to_holdings(meta: dict, df: pd.DataFrame, market: str = "us_13f") -> pd.DataFrame:
    df = df.copy()
    df["holder"] = meta["holder"]
    df["period"] = meta["period"]
    return normalize_holdings(df, market)
