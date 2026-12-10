"""CSV ตะกร้าถือครองทั่วไป สำหรับตลาดที่ไม่มีไฟล์มาตรฐาน (กองทุนไทย, ผู้ถือหุ้นรายใหญ่, พอร์ต crypto)

คอลัมน์ที่ต้องมี: ผู้ถือ, สินทรัพย์, มูลค่าหรือน้ำหนัก   ไม่บังคับ: งวด, ชื่อแสดงผล
ชื่อคอลัมน์ยืดหยุ่นตามตาราง ALIASES (ไม่สนตัวพิมพ์เล็กใหญ่)
"""
from __future__ import annotations

import io

import pandas as pd

from ..corpus import normalize_holdings

ALIASES = {
    "holder": ["holder", "fund", "manager", "wallet", "owner", "shareholder", "portfolio", "กองทุน", "ผู้ถือ"],
    "asset": ["asset", "ticker", "symbol", "coin", "token", "cusip", "isin", "หุ้น", "หลักทรัพย์"],
    "value": ["value", "weight", "amount", "pct", "percent", "market_value", "shares", "มูลค่า", "สัดส่วน"],
    "period": ["period", "date", "quarter", "asof", "as_of", "งวด", "วันที่"],
    "label": ["label", "name", "issuer", "ชื่อ"],
}


def parse_baskets_csv(data: bytes | str, market: str) -> pd.DataFrame:
    buf = io.BytesIO(data) if isinstance(data, bytes) else io.StringIO(data)
    raw = pd.read_csv(buf, dtype=str, encoding="utf-8-sig" if isinstance(data, bytes) else None)
    lower = {c.strip().lower(): c for c in raw.columns}
    cols = {}
    for target, names in ALIASES.items():
        hit = next((lower[n] for n in names if n in lower), None)
        if hit is not None:
            cols[target] = hit
    missing = [c for c in ("holder", "asset") if c not in cols]
    if missing:
        raise ValueError(f"ไม่พบคอลัมน์ {missing} — คอลัมน์ที่มี: {list(raw.columns)}")
    df = pd.DataFrame({k: raw[v] for k, v in cols.items()})
    if "value" not in df:
        df["value"] = 1.0  # ไม่มีน้ำหนัก = ถือเท่ากัน
    else:
        df["value"] = df["value"].str.replace(",", "").str.replace("%", "")
    return normalize_holdings(df, market)
