"""ชนิดข้อมูลกลาง: ตารางถือครอง (holdings) ที่ทุกตลาดแปลงมาเป็นรูปเดียวกัน

หนึ่งแถว = ผู้ถือ 1 ราย ถือสินทรัพย์ 1 ตัว ณ 1 งวด
"ประโยค" ของ word2vec = ตะกร้าของ (holder, period) หนึ่งคู่
"""
from __future__ import annotations

import pandas as pd

HOLDING_COLS = ["market", "holder", "period", "asset", "label", "value"]


def normalize_holdings(df: pd.DataFrame, market: str | None = None) -> pd.DataFrame:
    """รวมแถวซ้ำ ตัดค่าที่ไม่เป็นบวก และจัดคอลัมน์ให้ครบตาม HOLDING_COLS"""
    df = df.copy()
    if market is not None:
        df["market"] = market
    if "label" not in df:
        df["label"] = df["asset"]
    if "period" not in df:
        df["period"] = ""
    for c in ("market", "holder", "period", "asset", "label"):
        df[c] = df[c].fillna("").astype(str).str.strip()
    df["label"] = df["label"].where(df["label"] != "", df["asset"])
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df = df[(df["value"] > 0) & (df["asset"] != "") & (df["holder"] != "")]
    out = (
        df.groupby(["market", "holder", "period", "asset"], as_index=False, sort=False)
        .agg(label=("label", "first"), value=("value", "sum"))
    )
    return out[HOLDING_COLS]


def add_weights(df: pd.DataFrame) -> pd.DataFrame:
    """เพิ่มคอลัมน์ weight = สัดส่วนมูลค่าในตะกร้าของ (holder, period)"""
    df = df.copy()
    total = df.groupby(["holder", "period"])["value"].transform("sum")
    df["weight"] = df["value"] / total
    return df


def labels(df: pd.DataFrame) -> pd.Series:
    """asset -> ชื่อที่ใช้แสดง (ชื่อที่พบบ่อยที่สุด)"""
    return df.groupby("asset")["label"].agg(lambda s: s.value_counts().index[0])


def holder_counts(df: pd.DataFrame) -> pd.Series:
    """asset -> จำนวนผู้ถือที่ไม่ซ้ำ"""
    return df.groupby("asset")["holder"].nunique()


WEIGHTINGS = ("active", "weight", "equal")


def add_sampling_weights(df: pd.DataFrame, weighting: str = "active") -> pd.DataFrame:
    """เพิ่มคอลัมน์ weight และ sw (น้ำหนักที่ใช้สุ่ม/เฉลี่ย) ตามวิธีที่เลือก

    active  ส่วนที่ถือ "เกินตลาด" = max(weight - น้ำหนักของสินทรัพย์นั้นในพอร์ตรวมของทุกผู้ถือในงวดเดียวกัน, 0)
            ตัดผลของหุ้นใหญ่ที่ทุกคนถือ และทำให้กองทุนดัชนีแทบไม่มีเสียง
    weight  น้ำหนักในพอร์ตตรง ๆ
    equal   ทุกตัวเท่ากัน
    ตะกร้าที่ active เป็นศูนย์ทั้งหมดจะถอยไปใช้ weight
    """
    if weighting not in WEIGHTINGS:
        raise ValueError(f"weighting ต้องเป็นหนึ่งใน {WEIGHTINGS}")
    df = add_weights(df)
    if weighting == "weight":
        df["sw"] = df["weight"]
    elif weighting == "equal":
        df["sw"] = 1.0
    else:
        asset_val = df.groupby(["period", "asset"])["value"].transform("sum")
        period_val = df.groupby("period")["value"].transform("sum")
        df["sw"] = (df["weight"] - asset_val / period_val).clip(lower=0)
        none = df.groupby(["holder", "period"])["sw"].transform("sum") <= 0
        df.loc[none, "sw"] = df.loc[none, "weight"]
    return df
