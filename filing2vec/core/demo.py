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
    return normalize_holdings(pd.DataFrame(rows), market)
