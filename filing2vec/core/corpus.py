"""ชนิดข้อมูลกลาง: ตารางถือครอง (holdings) ที่ทุกตลาดแปลงมาเป็นรูปเดียวกัน

หนึ่งแถว = ผู้ถือ 1 ราย ถือสินทรัพย์ 1 ตัว ณ 1 งวด
"ประโยค" ของ word2vec = ตะกร้าของ (holder, period) หนึ่งคู่
"""
from __future__ import annotations

from collections.abc import Collection

import pandas as pd

HOLDING_COLS = ["market", "holder", "period", "asset", "label", "value"]
# คอลัมน์ที่มีเฉพาะบางแหล่ง (13F):  asset_class ประเภทหลักทรัพย์ (COM, CL A, ...)  cik รหัสผู้ยื่นของ SEC
# filed วันที่ยื่น  shares จำนวนหุ้น (ว่าง = ไม่รู้ หรือเป็นเงินต้นหุ้นกู้) — ต้องใช้แยกการซื้อขายออกจากราคาที่เปลี่ยน
TEXT_COLS = ["asset_class", "cik", "filed"]
OPTIONAL_COLS = TEXT_COLS + ["shares"]
TOL = 1e-9  # น้ำหนักที่น้อยกว่านี้ถือเป็นศูนย์ (กันเศษทศนิยมจากการลบ)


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
    extra = [c for c in OPTIONAL_COLS if c in df]
    for c in extra:
        if c in TEXT_COLS:
            df[c] = df[c].fillna("").astype(str).str.strip().str.upper()
    agg = {"label": ("label", "first"), "value": ("value", "sum"), **{c: (c, "first") for c in extra if c in TEXT_COLS}}
    if "shares" in extra:
        # แถวที่ไม่รู้จำนวนหุ้นแม้แถวเดียวทำให้ผลรวมของสินทรัพย์นั้นไม่ครบ จึงถือว่าไม่รู้ทั้งตัว
        df["shares"] = pd.to_numeric(df["shares"], errors="coerce").astype(float)
        df["_unknown"] = df["shares"].isna()
        agg |= {"shares": ("shares", "sum"), "_unknown": ("_unknown", "max")}
    out = df.groupby(["market", "holder", "period", "asset"], as_index=False, sort=False).agg(**agg)
    if "shares" in extra:
        out.loc[out["_unknown"], "shares"] = float("nan")
    return out[HOLDING_COLS + extra]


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
BENCHMARKS = ("all", "exclude_large", "equal")
# ชนิดหลักทรัพย์ (TITLEOFCLASS ของ 13F) ที่นับเป็นหุ้นสามัญ/หุ้นทุน  ผู้ยื่นพิมพ์เองจึงมีหลายรูป
# เช่น Alphabet = "CAP STK CL A", ASML = "N Y REGISTRY SHS", Alibaba = "SPONSORED ADS"
# ยังไม่ได้เทียบกับค่าที่พบบ่อยในไฟล์จริงทั้งไตรมาส — ถ้าหุ้นใหญ่หายจากโมเดล ให้ดูที่นี่ก่อน
EQUITY_PATTERN = (r"^(?:COM|COMMON|CL [A-Z]|CLASS [A-Z]|SHS|SHARES|ORD|ORDINARY|SH BEN INT|UNIT|ADR|ADS"
                  r"|SPON(?:S|SORED)? AD[RS]|AMERICAN DEP|CAP STK|CAPITAL STOCK|STOCK|REG SHS|REGISTERED SHS"
                  r"|N ?Y REG(?:ISTRY)? SHS?|NAMEN AKT|SUB(?:ORD)? VTG|LTD VTG|MULT VTG|RESTRICTED VTG|VTG SHS)\b")


def filter_baskets(df: pd.DataFrame, min_size: int = 1, max_size: int | None = None,
                   min_value: float | None = None, equity_only: bool = False) -> pd.DataFrame:
    """คัดตะกร้าก่อนฝึก

    min_size / max_size  จำนวนสินทรัพย์ในตะกร้า  max_size ใช้ตัดกองทุนดัชนี (ถือหลายพันตัว แต่ไม่บอกความคล้าย)
    min_value            มูลค่ารวมของตะกร้าขั้นต่ำ (หน่วยเดียวกับไฟล์)
    equity_only          เก็บเฉพาะหุ้นสามัญตามคอลัมน์ asset_class (ถ้าไม่มีคอลัมน์นี้ไม่กรอง)
    """
    if equity_only and "asset_class" in df:
        cls = df["asset_class"].fillna("")
        df = df[(cls == "") | cls.str.contains(EQUITY_PATTERN, regex=True)]
    g = df.groupby(["holder", "period"])
    size = g["asset"].transform("size")
    keep = size >= min_size
    if max_size:
        keep &= size <= max_size
    if min_value:
        keep &= g["value"].transform("sum") >= min_value
    return df[keep]


def market_weights(df: pd.DataFrame, benchmark: str = "all", large: int | None = 1000) -> pd.Series:
    """asset -> น้ำหนักตลาด ใช้เป็นฐานของ active tilt

    คำนวณทีละงวดแล้วเฉลี่ยทุกงวด ทำให้ใช้ฐานเดียวกันได้ทุกงวด (เทียบข้ามงวดได้)
      all            มูลค่ารวมของทุกผู้ถือ
      exclude_large  เหมือน all แต่ไม่นับตะกร้าที่ใหญ่กว่า large ตัว (กองทุนดัชนี)
      equal          ทุกสินทรัพย์ที่ปรากฏเท่ากัน
    """
    if benchmark not in BENCHMARKS:
        raise ValueError(f"benchmark ต้องเป็นหนึ่งใน {BENCHMARKS}")
    if benchmark == "equal":
        assets = df["asset"].unique()
        return pd.Series(1.0 / len(assets), index=assets) if len(assets) else pd.Series(dtype=float)
    if benchmark == "exclude_large" and large:
        size = df.groupby(["holder", "period"])["asset"].transform("size")
        if (size <= large).any():
            df = df[size <= large]
    per = df.groupby(["period", "asset"])["value"].sum()
    per = per / per.groupby(level="period").transform("sum")
    w = per.unstack("period", fill_value=0.0).mean(axis=1)
    return w / w.sum()


def add_sampling_weights(df: pd.DataFrame, weighting: str = "active",
                         bench: pd.Series | None = None, *,
                         eligible_assets: Collection[str] | None = None) -> pd.DataFrame:
    """เพิ่มคอลัมน์ weight และ sw (น้ำหนักที่ใช้สุ่ม/เฉลี่ย) ตามวิธีที่เลือก

    active  ส่วนที่ถือ "เกินตลาด" = max(weight - น้ำหนักตลาดของสินทรัพย์นั้น, 0)
            น้ำหนักตลาดมาจาก bench (เช่น ฐานที่บันทึกไว้กับโมเดล หรือดัชนีที่อัปโหลด)
            ถ้าไม่ส่ง bench จะคำนวณจาก df ด้วย market_weights (เฉลี่ยทุกงวด จึงเทียบข้ามงวดได้)
            ตัดผลของหุ้นใหญ่ที่ทุกคนถือ และทำให้กองทุนดัชนีแทบไม่มีเสียง
    weight  น้ำหนักในพอร์ตตรง ๆ
    equal   ทุกตัวเท่ากัน
    ถ้าระบุ eligible_assets จะคืนเฉพาะสินทรัพย์ที่ผ่านเกณฑ์ โดยยังคิด weight และฐานตลาดจากพอร์ตเต็ม
    ถ้าสินทรัพย์ที่เหลือไม่มีส่วนเกินตลาดเลย ให้ใช้ weight ของสินทรัพย์เหล่านั้นแทน
    """
    if weighting not in WEIGHTINGS:
        raise ValueError(f"weighting ต้องเป็นหนึ่งใน {WEIGHTINGS}")
    df = add_weights(df)
    if weighting == "active" and bench is None:
        bench = market_weights(df)
    if eligible_assets is not None:
        df = df[df["asset"].isin(eligible_assets)].copy()
    if weighting == "weight":
        df["sw"] = df["weight"]
    elif weighting == "equal":
        df["sw"] = 1.0
    else:
        sw = df["weight"] - df["asset"].map(bench).fillna(0.0)
        df["sw"] = sw.where(sw > TOL, 0.0)
        none = df.groupby(["holder", "period"])["sw"].transform("sum") <= TOL
        df.loc[none, "sw"] = df.loc[none, "weight"]
    return df
