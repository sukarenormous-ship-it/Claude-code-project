"""ข้อมูลสังเคราะห์สำหรับลองใช้แอปและทดสอบ — ไม่ใช่ข้อมูลจริง

สร้างสินทรัพย์เป็นกลุ่ม (sector) และกองทุนที่แต่ละรายเอียงไปหา 1-2 กลุ่ม
โมเดลที่ถูกต้องควรจับสินทรัพย์กลุ่มเดียวกันมาอยู่ใกล้กัน
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .corpus import normalize_holdings

SECTORS = ["BANK", "TECH", "ENERGY", "HEALTH", "RETAIL", "PROP"]


def make_demo(n_funds: int = 400, per_sector: int = 25, periods=("2025-09-30", "2025-12-31"),
              seed: int = 0, market: str = "demo") -> pd.DataFrame:
    """สินทรัพย์มีขนาดต่างกันมาก (ตัวใหญ่ถูกถือทั่วไปด้วยน้ำหนักสูง) เลียนแบบตลาดจริง
    น้ำหนักในพอร์ต = ขนาด x ความเอียงเข้ากลุ่มของกองทุน x สัญญาณรบกวน"""
    rng = np.random.default_rng(seed)
    assets = [f"{s}{i:02d}" for s in SECTORS for i in range(per_sector)]
    sector_of = np.repeat(np.arange(len(SECTORS)), per_sector)
    size = rng.lognormal(0, 1.5, len(assets))
    rows = []
    for f in range(n_funds):
        tilt = 0.4 + 6 * rng.dirichlet(np.full(len(SECTORS), 0.25))
        for p in periods:
            tilt_p = tilt * rng.lognormal(0, 0.15, len(SECTORS))
            w = size * tilt_p[sector_of] * rng.lognormal(0, 0.4, len(assets))
            k = min(int(rng.integers(15, 60)), len(assets))
            pick = rng.choice(len(assets), size=k, replace=False, p=w / w.sum())
            for a in pick:
                rows.append({"holder": f"DEMO FUND {f:03d}", "period": p, "asset": assets[a],
                             "label": f"{assets[a]} (สังเคราะห์)", "value": float(w[a])})
    df = pd.DataFrame(rows)
    # จำนวนหุ้น = มูลค่า / ราคาสมมติของงวดนั้น (สุ่มแยก ไม่กระทบตะกร้าเดิม)
    r2 = np.random.default_rng(seed + 1)
    price = pd.DataFrame(r2.uniform(0.01, 0.1, (len(assets), 1)) * r2.lognormal(0, 0.1, (len(assets), len(periods))),
                         index=assets, columns=list(periods)).stack()
    df["shares"] = np.ceil(df["value"].to_numpy() / price.reindex(pd.MultiIndex.from_frame(df[["asset", "period"]])).to_numpy())
    return normalize_holdings(df, market)


def demo_sectors(df: pd.DataFrame) -> pd.DataFrame:
    """ตาราง asset -> sector ของข้อมูลสังเคราะห์ (sector = ตัวอักษรนำหน้ารหัส)"""
    a = pd.Series(df["asset"].unique())
    return pd.DataFrame({"asset": a, "sector": a.str.extract(r"^([A-Z]+)", expand=False)})


def make_demo_prices(n_sectors: int = 6, per: int = 10, days: int = 500, seed: int = 0) -> pd.DataFrame:
    """ราคาปิดสังเคราะห์: market factor (beta ต่างกัน) + sector factor + สัญญาณรบกวน  ตาราง date, asset, close"""
    rng = np.random.default_rng(seed)
    names = ["BANK", "TECH", "ENERGY", "HEALTH", "RETAIL", "PROP", "TRANS", "MEDIA"][:n_sectors]
    dates = pd.bdate_range("2024-01-01", periods=days)
    mkt = rng.normal(0, 0.01, days)
    fac = rng.normal(0, 0.01, (days, len(names)))
    cols, assets = [], []
    for s, nm in enumerate(names):
        for i in range(per):
            assets.append(f"{nm}{i:02d}")
            cols.append(rng.uniform(0.5, 1.8) * mkt + fac[:, s] + rng.normal(0, 0.008, days))
    px = 100 * np.exp(np.cumsum(np.column_stack(cols), axis=0))
    t = pd.DataFrame(px, index=dates, columns=assets).rename_axis("date").reset_index()
    return t.melt(id_vars="date", var_name="asset", value_name="close")
