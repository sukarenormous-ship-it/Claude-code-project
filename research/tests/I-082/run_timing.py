"""I-082 ตรวจเวลาหลังรู้ว่าแถว D ของ DefiLlama คือยอดราว 01:00–01:10 UTC ของวัน D (ตรวจ 2026-12-11)
M_d = circ(d+1) − circ(d) จึงรู้ราว 01:10 UTC ของวัน d+1 ตรวจนี้เริ่มผลตอบแทนที่ 02:00 UTC ของวัน d+1 แทน 00:00
ไม่อยู่ในแผน ไม่ใช้ตัดสิน รัน: BDATA=... LLAMA_DIR=... python3 run_timing.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import load, stablecoin
from stats import ols

A, Z = pd.Timestamp("2020-01-01", tz="UTC"), pd.Timestamp("2026-11-30", tz="UTC")
c = load.klines("BTCUSDT", "spot", "1h")["close"]
lp0 = np.log(c.resample("D").last())                       # 00:00 UTC ของ d+1 (ตามแผนเดิม)
c2 = c[c.index.hour == 1]                                  # ราคาปิดแท่ง 01:00 = 02:00 UTC
lp2 = np.log(c2.set_axis(c2.index.normalize() - pd.Timedelta(days=1)))  # ประทับที่ d: ราคา 02:00 UTC ของ d+1
r = lp0.diff()
bm = stablecoin.big_mint(stablecoin.mint(1).m)
for tag, lp in (("เริ่ม 00:00 UTC ของ d+1 (แผนเดิม)", lp0), ("เริ่ม 02:00 UTC ของ d+1", lp2)):
    for h in (1, 3):
        y = lp.shift(-h) - lp
        d2 = pd.DataFrame({"y": y, "bm": bm, "r0": r}).loc[A:Z].dropna()
        X = np.column_stack([np.ones(len(d2)), d2.bm, d2.r0])
        b, se = ols(d2.y.values, X, nw_lags=h)
        print(f"USDT {tag} h={h}: b = {1e4*b[1]:+.1f} bp (t {b[1]/se[1]:+.2f}) · วัน {len(d2)}")
