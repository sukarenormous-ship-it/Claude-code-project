"""I-082 ทดสอบตามแผนใน result.md รัน: BDATA=... LLAMA_DIR=... python3 run.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import load, stablecoin
from stats import ols

rng = np.random.default_rng(20261210)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))
A, Z = pd.Timestamp("2020-01-01", tz="UTC"), pd.Timestamp("2026-11-30", tz="UTC")

px = load.klines("BTCUSDT", "spot", "1h")["close"].resample("D").last()
lp = np.log(px)
r = lp.diff()                                     # r_d = ผลตอบแทนของวัน d
f = load.funding("BTCUSDT")["rate"].resample("D").mean() * 1e4


def fwd(h, skip=0):
    return lp.shift(-(h + skip)) - lp.shift(-skip)  # จากสิ้นวัน d(+skip) ถึง +h วัน


for sid, name in ((1, "USDT"), (2, "USDC")):
    mt = stablecoin.mint(sid)
    m = mt.m
    bm = stablecoin.big_mint(m)
    P(f"== {name}: m รายวัน ค่ามัธยฐาน {1e4*m[(m.index>=A)&(m.index<=Z)].median():+.2f} bp ของ supply · BigMint ในช่วงทดสอบ {int(bm[(bm.index>=A)&(bm.index<=Z)].sum())} วัน")
    # 1ก
    d = pd.DataFrame({"m": m, "rp": r.shift(1).clip(lower=0), "rn": r.shift(1).clip(upper=0), "f1": f.shift(1)})
    for k in range(1, 6):
        d[f"m{k}"] = m.shift(k)
    d = d[(d.index >= A) & (d.index <= Z)].dropna()
    X = np.column_stack([np.ones(len(d)), d.rp, d.rn, d.f1] + [d[f"m{k}"] for k in range(1, 6)])
    b, se = ols(d.m.values * 1e4, X, nw_lags=5)
    V = None
    # t ของ b⁻ + b⁺ ด้วย SE จากโมเดลเดียวกัน (คำนวณ covariance ซ้ำ)
    import stats
    yy = d.m.values * 1e4
    XtXi = np.linalg.pinv(X.T @ X); e = yy - X @ b; u = X * e[:, None]; meat = u.T @ u
    for L in range(1, 6):
        w = 1 - L / 6; g = u[L:].T @ u[:-L]; meat += w * (g + g.T)
    V = XtXi @ meat @ XtXi
    s_sum = b[1] + b[2]; se_sum = np.sqrt(V[1, 1] + V[2, 2] + 2 * V[1, 2])
    P(f"ข้อ 1ก: b⁺ = {b[1]:+.2f} (t {b[1]/se[1]:+.2f}) · b⁻ = {b[2]:+.2f} (t {b[2]/se[2]:+.2f}) · b⁻ + b⁺ = {s_sum:+.2f} (t {s_sum/se_sum:+.2f}) · c (funding) = {b[3]:+.3f} (t {b[3]/se[3]:+.2f})  [หน่วย bp ของ supply ต่อผลตอบแทน 1.0 และต่อ funding 1 bp]")
    Xb = np.column_stack([np.ones(len(d))] + [d[f"m{k}"] for k in range(1, 6)])
    bb, _ = ols(yy, Xb)
    R2 = lambda XX, bv: 1 - np.var(yy - XX @ bv) / np.var(yy)
    P(f"   R² โมเดลเต็ม {R2(X, b):.3f} · baseline lag ของ m อย่างเดียว {R2(Xb, bb):.3f}")
    # 1ข และ 2
    for skip, tag in ((0, ""), (1, " [ตรวจเวลา: เริ่มช้าหนึ่งวัน]")):
        for h in (1, 3):
            d2 = pd.DataFrame({"y": fwd(h, skip), "bm": bm, "r0": r, "f0": f}).loc[A:Z].dropna()
            X = np.column_stack([np.ones(len(d2)), d2.bm, d2.r0])
            b1, se1 = ols(d2.y.values, X, nw_lags=h)
            X2 = np.column_stack([X, d2.f0])
            b2, se2 = ols(d2.y.values, X2, nw_lags=h)
            extra = ""
            if h == 1 and skip == 0:
                t0 = d2.bm.values; sims = []
                for _ in range(1000):
                    Xs = X.copy(); Xs[:, 1] = np.roll(t0, rng.integers(30, len(t0) - 30))
                    sims.append(np.linalg.lstsq(Xs, d2.y.values, rcond=None)[0][1])
                extra = f" · baseline สุ่ม p = {np.mean(np.array(sims) >= b1[1]):.3f}"
            P(f"ข้อ 1ข{tag} h={h}: b = {1e4*b1[1]:+.1f} bp (t {b1[1]/se1[1]:+.2f}){extra} · คุม funding: b = {1e4*b2[1]:+.1f} bp (t {b2[1]/se2[1]:+.2f}) funding t {b2[3]/se2[3]:+.2f}")
    for a, z in (("2020-01-01", "2022-12-31"), ("2023-01-01", "2026-11-30")):
        dd = d[(d.index >= a) & (d.index <= z)]
        X = np.column_stack([np.ones(len(dd)), dd.rp, dd.rn, dd.f1] + [dd[f"m{k}"] for k in range(1, 6)])
        bs, ses = ols(dd.m.values * 1e4, X, nw_lags=5)
        d2 = pd.DataFrame({"y": fwd(1), "bm": bm, "r0": r}).loc[a:z].dropna()
        b3, se3 = ols(d2.y.values, np.column_stack([np.ones(len(d2)), d2.bm, d2.r0]), nw_lags=1)
        P(f"   ช่วง {a[:4]}–{z[:4]}: b⁻ = {bs[2]:+.2f} (t {bs[2]/ses[2]:+.2f}) · b⁺ = {bs[1]:+.2f} (t {bs[1]/ses[1]:+.2f}) · c = {bs[3]:+.3f} (t {bs[3]/ses[3]:+.2f}) · 1ข h=1 b = {1e4*b3[1]:+.1f} bp (t {b3[1]/se3[1]:+.2f})")
print("\n".join(out))
