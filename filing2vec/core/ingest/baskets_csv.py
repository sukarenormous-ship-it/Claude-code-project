"""CSV ตะกร้าถือครองทั่วไป สำหรับตลาดที่ไม่มีไฟล์มาตรฐาน (กองทุนไทย, ผู้ถือหุ้นรายใหญ่, พอร์ต crypto)

คอลัมน์ที่ต้องมี: ผู้ถือ, สินทรัพย์, มูลค่าหรือน้ำหนัก   ไม่บังคับ: งวด, ชื่อแสดงผล
ชื่อคอลัมน์ยืดหยุ่นตามตาราง ALIASES (ไม่สนตัวพิมพ์เล็กใหญ่)
"""
from __future__ import annotations

import re

import pandas as pd

from ..corpus import normalize_holdings
from .csvio import iso_period, read_table, to_number

ALIASES = {
    "holder": ["holder", "fund", "manager", "wallet", "owner", "shareholder", "portfolio", "กองทุน", "ผู้ถือ"],
    "asset": ["asset", "ticker", "symbol", "coin", "token", "cusip", "isin", "หุ้น", "หลักทรัพย์"],
    "value": ["value", "weight", "amount", "pct", "percent", "market_value", "shares", "มูลค่า", "สัดส่วน"],
    "period": ["period", "date", "quarter", "asof", "as_of", "งวด", "วันที่"],
    "label": ["label", "name", "issuer", "ชื่อ"],
}


def parse_baskets_csv(data: bytes | str, market: str) -> pd.DataFrame:
    """คืนตารางถือครอง  .attrs["dropped"] = จำนวนแถวที่ทิ้งเพราะไม่มีผู้ถือ/สินทรัพย์ หรือมูลค่าอ่านไม่ได้

    รับ UTF-8, UTF-16 และ cp874 (CSV จาก Excel ไทย)  ตัวคั่น , ; แท็บ |
    สินทรัพย์เป็นตัวพิมพ์ใหญ่ (ptt = PTT)  งวดที่เป็นวันที่แปลงเป็น YYYY-MM-DD (รับ dd/mm/yyyy และ พ.ศ.)
    """
    raw = read_table(data)
    lower = {re.sub(r"[\s_]+", "_", str(c).strip().lower()): c for c in raw.columns}
    cols = {}
    for target, names in ALIASES.items():
        hit = next((lower[n] for n in names if n in lower), None)
        if hit is not None:
            cols[target] = hit
    missing = [c for c in ("holder", "asset") if c not in cols]
    if missing:
        raise ValueError(f"ไม่พบคอลัมน์ {missing} — คอลัมน์ที่มี: {list(raw.columns)}")
    df = pd.DataFrame({k: raw[v] for k, v in cols.items()})
    df["asset"] = df["asset"].fillna("").astype(str).str.strip().str.upper()
    if "value" not in df:
        df["value"] = 1.0  # ไม่มีน้ำหนัก = ถือเท่ากัน
    else:
        df["value"] = to_number(df["value"].fillna("").astype(str).str.replace("%", "", regex=False))
    if "period" in df:
        df["period"] = iso_period(df["period"])
    out = normalize_holdings(df, market)
    out.attrs["dropped"] = int(len(df) - (df["holder"].fillna("").str.strip().ne("")
                                          & df["asset"].ne("") & (pd.to_numeric(df["value"]) > 0)).sum())
    return out
