"""รูปแบบที่ลองหลังเห็นผล (ดู result.md): คุมผลตอบแทน 7 และ 30 วันย้อนหลังในข้อ 1ข ของ USDT"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np, pandas as pd, load, stablecoin
from stats import ols
A, Z = pd.Timestamp("2020-01-01", tz="UTC"), pd.Timestamp("2026-11-30", tz="UTC")
lp = np.log(load.klines("BTCUSDT", "spot", "1h")["close"].resample("D").last()); r = lp.diff()
bm = stablecoin.big_mint(stablecoin.mint(1).m)
for h in (1, 3):
    d = pd.DataFrame({"y": lp.shift(-h) - lp, "bm": bm, "r0": r, "r7": lp - lp.shift(7), "r30": lp - lp.shift(30)}).loc[A:Z].dropna()
    b, se = ols(d.y.values, np.column_stack([np.ones(len(d)), d.bm, d.r0, d.r7, d.r30]), nw_lags=h)
    P = d.bm == 1
    print(f"h={h}: คุม r7 r30: b = {1e4*b[1]:+.1f} bp (t {b[1]/se[1]:+.2f}) · r7 t {b[3]/se[3]:+.2f} r30 t {b[4]/se[4]:+.2f}")
yrs = pd.DatetimeIndex(bm.loc[A:Z][bm.loc[A:Z] == 1].index).year
print("วัน BigMint ของ USDT ต่อปี:", pd.Series(yrs).value_counts().sort_index().to_dict())
