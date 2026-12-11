"""ราคาปิด -> ตะกร้า "เคลื่อนไหวร่วม" (co-movement) สำหรับตลาดที่ไม่มีข้อมูลถือครอง (crypto, หุ้นไทย)

parse_prices_csv     CSV ราคา (แบบยาวหรือแบบกว้าง) -> ตาราง (date, asset, close)
excess_returns       ราคา -> ตาราง (วัน x สินทรัพย์) ของผลตอบแทนส่วนเกินตลาด
comovement_baskets   ราคา -> ตารางถือครองรูป HOLDING_COLS ที่ embed.train_asset2vec ใช้ได้ทันที

ตะกร้า: ทุกวันสร้าง 2 ตะกร้า  holder = "UP <วัน>" และ "DOWN <วัน>"  สมาชิก = สินทรัพย์ที่ผลตอบแทนส่วนเกินตลาด
ของวันนั้นอยู่ใน top_frac บนสุด / ล่างสุด  value = |ผลตอบแทนส่วนเกิน|  สินทรัพย์ที่ขึ้นแรงหรือลงแรงพร้อมกันบ่อย
จึงอยู่ "ประโยค" เดียวกันบ่อย และได้เวกเตอร์ใกล้กัน

period = ปีของวันนั้น (ค่าเริ่มต้น) เพราะหน้าจอใช้งวดเป็นหน่วยของ "พอร์ตที่คล้ายที่สุด (งวดเดียวกัน)"
ความแออัด และตัวเลือกงวดตอนฝึก: ต่อปีได้ราว 500 ตะกร้า (crypto 730) พอให้ "วันที่คล้ายกัน" มีความหมาย
และตัวเลือกงวดไม่ยาวเกิน  ส่ง period="month" ได้เมื่ออยากเลือกช่วงฝึกละเอียดขึ้น
หน้า "พอร์ตเดียวข้ามงวด" ใช้กับตะกร้าแบบนี้ไม่ได้ เพราะ holder แต่ละรายมีงวดเดียว

การถ่วงน้ำหนักตอนฝึก (corpus.add_sampling_weights) — แนะนำให้หน้าจอตั้งค่าเริ่มต้นเป็น "weight"
  weight  สุ่มตาม |ผลตอบแทนส่วนเกิน|  ตัวที่ขยับแรงในวันนั้นมีเสียงมากกว่าตัวที่เพิ่งผ่านเกณฑ์
  equal   ทุกตัวในตะกร้าเท่ากัน  เมื่อตะกร้าไม่เกิน max_len (N x top_frac <= 40) ผลการฝึกเท่ากับ weight ทุกประการ
          เพราะทุกตัวถูกใช้ทุกรอบ ต่างกันเฉพาะเวกเตอร์ของตะกร้า (embed.holder_vectors)
  active  ลบ "ส่วนแบ่งของสินทรัพย์ใน |ผลตอบแทนส่วนเกิน| รวมของทั้งงวด" ออกจากน้ำหนักในตะกร้า
          ความหมายเดิม (ถือเกินตลาด) ไม่มีในตะกร้าแบบนี้: น้ำหนักในตะกร้าเฉลี่ย 1/(N x top_frac)
          ส่วนแบ่งทั้งงวดเฉลี่ย 1/N จึงแทบไม่เปลี่ยนอะไรเมื่อ top_frac เล็ก แต่เมื่อ top_frac ใหญ่
          หรือปิด vol_scale จะตัดสมาชิกที่ผันผวนเป็นประจำออกจากตะกร้าเงียบ ๆ จึงไม่ควรเป็นค่าเริ่มต้น
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

from ..corpus import normalize_holdings
from .csvio import parse_dates as _parse_dates
from .csvio import read_table as _read
from .csvio import to_number as _num

PRICE_COLS = ["date", "asset", "close"]

# เรียงตามลำดับที่เลือกก่อน: ราคาปิดปรับสิทธิ์มาก่อนราคาปิดธรรมดา
ALIASES = {
    "date": ["date", "วันที่", "datetime", "timestamp", "time", "day", "วัน", "period"],
    "asset": ["symbol", "ticker", "asset", "coin", "token", "pair", "code",
              "หุ้น", "หลักทรัพย์", "ชื่อย่อ", "สินทรัพย์", "เหรียญ"],
    "close": ["adj close", "adjclose", "adjusted close", "close", "closing price", "close price", "price", "last",
              "ราคาปิด", "ราคา", "ปิด", "ล่าสุด"],
}

def parse_prices_csv(data: bytes | str, asset: str | None = None, dayfirst: bool | None = None) -> pd.DataFrame:
    """CSV ราคา -> (date, asset, close) เรียงตามวัน  date เป็น datetime ไม่มีเวลา, asset เป็นตัวพิมพ์ใหญ่

    แบบยาว   คอลัมน์วัน + สินทรัพย์ (symbol/ticker/หุ้น) + ราคา (adj close/close/price/ราคาปิด)
    แบบกว้าง  คอลัมน์วัน + หนึ่งคอลัมน์ต่อสินทรัพย์ (ไม่มีคอลัมน์สินทรัพย์และราคา)
    ตัวเดียว   คอลัมน์วัน + ราคา ไม่มีคอลัมน์สินทรัพย์ (ไฟล์ OHLC ต่อหุ้น) ต้องส่งชื่อมาทาง asset
    แถวที่อ่านวันไม่ได้หรือราคาไม่เป็นบวกถูกทิ้ง  (วัน, สินทรัพย์) ซ้ำใช้แถวหลังสุดในไฟล์
    จำนวนที่ทิ้งอยู่ใน .attrs: format, bad_dates, bad_prices, duplicates
    """
    raw = _read(data)
    norm = {}
    for c in raw.columns:
        norm.setdefault(re.sub(r"[\s_]+", " ", str(c).strip().lower()), c)
    col = {t: next((norm[n] for n in names if n in norm), None) for t, names in ALIASES.items()}
    date_col = col["date"] or raw.columns[0]
    # แบบกว้างที่มีสินทรัพย์ชื่อชนกับ alias (เช่น COIN, TOKEN): คอลัมน์นั้นเป็นตัวเลข ไม่ใช่ชื่อสินทรัพย์
    if col["asset"] and not col["close"] and _num(raw[col["asset"]]).notna().mean() > 0.5:
        col["asset"] = None
    if col["asset"] and col["close"]:
        fmt = "long"
        df = pd.DataFrame({"date": raw[date_col], "asset": raw[col["asset"]], "close": raw[col["close"]]})
    elif col["close"]:
        if not asset:
            raise ValueError("ไฟล์มีคอลัมน์ราคาแต่ไม่มีคอลัมน์ชื่อสินทรัพย์ (symbol/ticker/หุ้น) — "
                             "ถ้าเป็นไฟล์ของสินทรัพย์ตัวเดียว ต้องระบุชื่อสินทรัพย์")
        fmt = "single"
        df = pd.DataFrame({"date": raw[date_col], "asset": asset, "close": raw[col["close"]]})
    elif col["asset"]:
        raise ValueError(f"ไม่พบคอลัมน์ราคา (close/price/ราคาปิด) — คอลัมน์ที่มี: {list(raw.columns)}")
    else:
        fmt = "wide"
        if raw.shape[1] < 2:
            raise ValueError(f"ไม่พบคอลัมน์ราคา — คอลัมน์ที่มี: {list(raw.columns)}")
        keep = [c for c in raw.columns if c == date_col or not str(c).startswith("Unnamed:")]  # คอลัมน์หัวว่าง
        df = raw[keep].melt(id_vars=[date_col], var_name="asset", value_name="close").rename(columns={date_col: "date"})
    sample = next((v for v in df["date"].dropna().astype(str) if v.strip()), "")
    df["date"] = _parse_dates(df["date"], dayfirst)
    df["asset"] = df["asset"].astype("object").fillna("").astype(str).str.strip().str.upper()
    df["close"] = _num(df["close"])
    bad_date = df["date"].isna()
    bad_price = ~bad_date & ~(df["close"] > 0)
    ok = df[~bad_date & ~bad_price & (df["asset"] != "")]
    out = ok.drop_duplicates(["date", "asset"], keep="last").sort_values(["date", "asset"], kind="stable")
    out = out[PRICE_COLS].reset_index(drop=True)
    if out.empty:
        why = f"อ่านวันที่ไม่ได้ (ตัวอย่าง: {sample!r} — ต้องเป็นปี 4 หลัก)" if bad_date.all() else "ไม่มีราคาที่เป็นบวก"
        raise ValueError(f"ถอดไฟล์ราคาแล้วไม่ได้แถวที่ใช้ได้: {why}")
    out.attrs = {"format": fmt, "bad_dates": int(bad_date.sum()), "bad_prices": int(bad_price.sum()),
                 "duplicates": int(len(ok) - len(out))}
    return out


def excess_returns(prices: pd.DataFrame, horizon: int = 1, demean: bool = True, beta_adjust: bool = True,
                   vol_scale: bool = True, winsor: float | None = 5.0, min_obs: int = 60,
                   min_coverage: float = 0.5) -> pd.DataFrame:
    """ราคา (date, asset, close) -> ตาราง (วัน x สินทรัพย์) ของผลตอบแทนส่วนเกินตลาด  ค่าว่าง = ไม่มีข้อมูลวันนั้น

    ปฏิทิน      ใช้วันที่มีในไฟล์เอง ไม่เติมวันและไม่ลากราคาเดิมไปข้างหน้า: crypto ได้ 7 วันต่อสัปดาห์ หุ้นได้เฉพาะวันทำการ
               วันที่มีสินทรัพย์รายงานราคาน้อยกว่า min_coverage ของระดับปกติรอบ ๆ ถูกตัดออก
               (เช่น เสาร์อาทิตย์ของไฟล์ที่หุ้นปนกับ crypto ไม่กี่ตัว)
    ผลตอบแทน   log ของราคา ต่างกัน horizon แถวของปฏิทิน ช่วงไม่ซ้อนกัน นับถอยจากวันสุดท้าย
               ต้องมีราคาทั้งต้นและปลายช่วง: วันที่ขาดจึงไม่กลายเป็นผลตอบแทนหลายวันที่ไปเทียบกับตัวอื่นไม่ได้
    ราคาค้าง    ผลตอบแทนเท่ากับ 0 พอดีถือว่าไม่มีข้อมูล ไม่งั้นวันที่ตลาดขยับแรง ตัวที่ไม่มีการซื้อขาย
               จะได้ส่วนเกินตลาดเท่ากันหมดและเข้าตะกร้าเดียวกันทั้งกลุ่ม
    ประวัติสั้น  สินทรัพย์ที่มีผลตอบแทนใช้ได้น้อยกว่า min_obs ถูกตัดออก
    ค่าสุดโต่ง   winsor: ตัดผลตอบแทนของแต่ละวันไว้ที่ มัธยฐาน ± winsor x (1.4826 x MAD) ของวันนั้น
               ลำดับไม่เปลี่ยน แต่ค่าเฉลี่ยตลาด ความผันผวน และ value ไม่ถูกลากด้วยราคาผิดหรือเหรียญที่พุ่งหลายเท่า
    demean     ลบผลตอบแทนตลาด = ค่าเฉลี่ยถ่วงเท่ากันของทุกสินทรัพย์ในวันนั้น
    beta_adjust  ลบตลาดคูณ beta ของสินทรัพย์เอง (ถดถอยกับผลตอบแทนตลาดตลอดช่วงข้อมูล) แทนการลบตรง ๆ
               ลบตรง ๆ ทิ้งส่วน (beta - 1) x ตลาดไว้ ตัว beta สูงจึงเข้าตะกร้าเดียวกันทุกวันที่ตลาดขยับแรง
               ในข้อมูลจำลองที่ beta ต่างกัน การลบตรง ๆ ไม่ดีกว่าไม่ลบเลย (ดู tests/test_prices.py)
    vol_scale  หารด้วยส่วนเบี่ยงเบนมาตรฐานของสินทรัพย์เองตลอดช่วงข้อมูล ไม่งั้นตะกร้าจะมีแต่ตัวที่ผันผวนสูง
               และตัวใหญ่ที่นิ่งกว่า (BTC, หุ้นใหญ่) จะไม่เคยเข้าตะกร้าเลย  ใช้ข้อมูลทั้งช่วง จึงเป็นการบรรยาย
               ความสัมพันธ์ย้อนหลัง ไม่ใช่สัญญาณที่รู้ได้ ณ วันนั้น
    """
    if horizon < 1:
        raise ValueError("horizon ต้องเป็นจำนวนเต็มตั้งแต่ 1")
    df = prices[PRICE_COLS].copy()
    df["date"] = pd.to_datetime(df["date"]).dt.normalize()
    df["close"] = pd.to_numeric(df["close"], errors="coerce")
    df = df[df["close"] > 0].drop_duplicates(["date", "asset"], keep="last")
    p = df.pivot(index="date", columns="asset", values="close").sort_index()
    n = p.notna().sum(axis=1)
    p = p[n >= min_coverage * n.rolling(21, center=True, min_periods=1).median()]
    p = p.iloc[(len(p) - 1) % horizon::horizon]
    r = np.log(p).diff().iloc[1:]
    r = r.mask(r == 0)
    r = r.loc[:, r.notna().sum() >= min_obs]
    if winsor:
        med = r.median(axis=1)
        mad = r.sub(med, axis=0).abs().median(axis=1).replace(0, np.nan) * 1.4826
        r = r.clip(med - winsor * mad, med + winsor * mad, axis=0)
    if demean:
        m = r.notna().mul(r.mean(axis=1), axis=0).where(r.notna())  # ผลตอบแทนตลาดเฉพาะวันที่สินทรัพย์มีข้อมูล
        if beta_adjust:
            mc = m - m.mean()
            m = m * (((r - r.mean()) * mc).sum() / (mc ** 2).sum())
        r = r - m
    if vol_scale:
        sd = r.std()
        r = r.loc[:, sd > 0] / sd[sd > 0]
    return r


def comovement_baskets(prices: pd.DataFrame, market: str, top_frac: float = 0.1, min_assets: int = 20,
                       horizon: int = 1, demean: bool = True, beta_adjust: bool = True, vol_scale: bool = True,
                       winsor: float | None = 5.0, min_obs: int = 60, min_coverage: float = 0.5,
                       period: str = "year") -> pd.DataFrame:
    """ราคา (date, asset, close) -> ตารางถือครอง (HOLDING_COLS) ของตะกร้า "UP <วัน>" / "DOWN <วัน>"

    top_frac    สัดส่วนของสินทรัพย์ที่มีข้อมูลวันนั้นที่เข้าแต่ละตะกร้า (อย่างน้อย 2 ตัว)
                จักรวาลเล็ก (ไม่ถึง 50 ตัว) ควรใช้ 0.2-0.3 ไม่งั้นตะกร้ามี 2-4 ตัวและโมเดลได้ข้อมูลน้อย
    min_assets  วันที่มีสินทรัพย์น้อยกว่านี้ไม่สร้างตะกร้า เพราะค่าเฉลี่ยตลาดและลำดับเชื่อไม่ได้
    period      "year" หรือ "month" — งวดของตะกร้า (ดูหัวไฟล์)
    value       |ผลตอบแทนส่วนเกิน| หน่วยเป็นจำนวนเท่าของความผันผวนของสินทรัพย์เองเมื่อ vol_scale=True
    ตัวเลือกที่เหลือดู excess_returns

    หมายเหตุ: สมาชิกเลือกตามลำดับ (top_frac) ไม่ใช่ตามเกณฑ์ขนาด การลบค่าคงที่เดียวกันจากทุกตัวจึงไม่เปลี่ยนลำดับ
    demean เปลี่ยนสมาชิกตะกร้าก็ต่อเมื่อเปิด beta_adjust หรือ vol_scale ด้วย (แต่เปลี่ยน value เสมอ)
    """
    if not 0 < top_frac <= 0.5:
        raise ValueError("top_frac ต้องอยู่ในช่วง (0, 0.5]")
    if period not in ("year", "month"):
        raise ValueError("period ต้องเป็น 'year' หรือ 'month'")
    x = excess_returns(prices, horizon=horizon, demean=demean, beta_adjust=beta_adjust, vol_scale=vol_scale,
                       winsor=winsor, min_obs=min_obs, min_coverage=min_coverage)
    n = x.notna().sum(axis=1)
    x = x[n >= max(min_assets, 4)]
    if x.empty:
        raise ValueError(f"ไม่มีวันใดที่มีสินทรัพย์ครบ {max(min_assets, 4)} ตัว "
                         "(ลองลด min_assets / min_obs หรือเพิ่มสินทรัพย์และจำนวนวัน)")
    n = n[x.index]
    k = np.minimum((top_frac * n).round().clip(lower=2), n // 2)
    x = x.rename_axis(index="date", columns="asset")
    parts = []
    for side, sign in (("UP", 1.0), ("DOWN", -1.0)):
        s = sign * x
        pick = s.where(s.rank(axis=1, ascending=False, method="first").le(k, axis=0) & (s > 0))
        t = pick.reset_index().melt(id_vars="date", value_name="value").dropna(subset="value")
        t["holder"] = side + " " + t["date"].dt.strftime("%Y-%m-%d")
        parts.append(t)
    out = pd.concat(parts, ignore_index=True).sort_values(["date", "holder", "asset"], kind="stable")
    out["period"] = out["date"].dt.strftime("%Y" if period == "year" else "%Y-%m")
    return normalize_holdings(out[["holder", "period", "asset", "value"]], market)
