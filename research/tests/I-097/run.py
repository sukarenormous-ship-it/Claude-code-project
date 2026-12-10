"""I-097 ทดสอบตามแผนใน result.md
รัน: BDATA=... FRED_DIR=... python3 run.py <daily_gamma.csv จาก build_daily.py>
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import rho
from stats import ols

rng = np.random.default_rng(20261210)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))
A, Z = "2022-01-01", "2026-11-30"

g = pd.read_csv(sys.argv[1], parse_dates=["date"]).set_index("date").sort_index()
g.index = g.index.tz_localize("UTC")
H = rho.hourly_rho("BTCUSDT")
r_abs = H["rho"].abs().resample("D").mean()
d = pd.DataFrame({"gamma": g.gamma * 1e4, "rv": g.rv5m * 100, "rho": r_abs}).loc[A:Z]
P(f"วัน {len(d)} วัน · γ ใช้ได้ {d.gamma.notna().sum()} วัน · ค่ามัธยฐาน γ {d.gamma.median():.2f} bp (quantile 10–90%: {d.gamma.quantile(.1):.2f}–{d.gamma.quantile(.9):.2f}) · วินาทีต่อวันค่ามัธยฐาน {int(g.n_sec.median())}")
P(f"correlation: γ กับ RV {d[['gamma','rv']].corr().iloc[0,1]:+.2f} · γ กับ |ρ| {d[['gamma','rho']].corr().iloc[0,1]:+.2f} · RV กับ |ρ| {d[['rv','rho']].corr().iloc[0,1]:+.2f}")


def fitA(dd):
    X = np.column_stack([np.ones(len(dd)), dd.gamma, dd.rv])
    return ols(dd.rho.values, X, nw_lags=5), X


da = d.dropna()
(bA, seA), XA = fitA(da)
bR, _ = ols(da.rho.values, np.column_stack([np.ones(len(da)), da.rv]))
r2 = lambda y, X, b: 1 - np.var(y - X @ b) / np.var(y)
r2A = r2(da.rho.values, XA, bA); r2R = r2(da.rho.values, np.column_stack([np.ones(len(da)), da.rv]), bR)
sims = []
gv = da.gamma.values
for _ in range(1000):
    Xs = XA.copy(); Xs[:, 1] = np.roll(gv, rng.integers(30, len(gv) - 30))
    sims.append(np.linalg.lstsq(Xs, da.rho.values, rcond=None)[0][1])
pA = np.mean(np.array(sims) >= bA[1])
P(f"ข้อ 1/3ก โมเดล A: b (γ, ต่อ 1 bp) = {bA[1]:+.4f} (t {bA[1]/seA[1]:+.2f}) baseline สุ่ม p = {pA:.3f} · c (RV, ต่อ 1%) = {bA[2]:+.4f} (t {bA[2]/seA[2]:+.2f}) · R² {r2A:.3f} เทียบ RV อย่างเดียว {r2R:.3f}")
db = pd.DataFrame({"rho": d.rho, "g1": d.gamma.shift(1), "r1": d.rho.shift(1), "v1": d.rv.shift(1)}).dropna()
bB, seB = ols(db.rho.values, np.column_stack([np.ones(len(db)), db.g1, db.r1, db.v1]), nw_lags=5)
P(f"ข้อ 1 โมเดล B: b1 (γ วันก่อน) = {bB[1]:+.4f} (t {bB[1]/seB[1]:+.2f}) · φ = {bB[2]:+.3f} (t {bB[2]/seB[2]:+.2f})")

# ข้อ 2 รายชั่วโมง
med90 = d.gamma.rolling(90, min_periods=60).median().shift(1)
wide = (d.gamma > med90).astype(float).where(med90.notna() & d.gamma.notna())
h = pd.DataFrame({"rho": H["rho"]}).loc[A:Z + " 23:00"]
h["d_next"] = h.rho.shift(-1) - h.rho
h["wide"] = wide.reindex(h.index.normalize()).values
h = h.dropna()
day = h.index.normalize().astype("int64")
X = np.column_stack([np.ones(len(h)), h.rho, h.rho * h.wide, h.wide])
b2, se2 = ols(h.d_next.values, X, cluster=day)
P(f"ข้อ 2: κ = {b2[1]:+.4f} (t {b2[1]/se2[1]:+.2f}) · κ2 (ρ×Wide) = {b2[2]:+.4f} (t {b2[2]/se2[2]:+.2f}) · ชั่วโมง {len(h)} · half-life (ชั่วโมง) วันแคบ {np.log(0.5)/np.log(1+b2[1]):.1f} วันกว้าง {np.log(0.5)/np.log(1+b2[1]+b2[2]):.1f}")

# ข้อ 3ข portfolio margin
ev = pd.Timestamp("2022-04-20", tz="UTC")
w = d.loc[ev - pd.Timedelta(days=60): ev + pd.Timedelta(days=60)].dropna()
post = (w.index >= ev).astype(float)
b3, se3 = ols(w.gamma.values, np.column_stack([np.ones(len(w)), post, w.rv]), nw_lags=5)
P(f"ข้อ 3ข: δ (หลัง 2022-04-20) = {b3[1]:+.3f} bp (t {b3[1]/se3[1]:+.2f}) · {int((post==0).sum())} วันก่อน {int(post.sum())} วันหลัง · γ เฉลี่ยก่อน {w.gamma[post==0].mean():.2f} หลัง {w.gamma[post==1].mean():.2f}")

# ตรวจความสอดคล้องกับงานต้นทาง
gq = d.gamma.rank(pct=True)
for t in ("2025-10-10", "2025-10-11", "2022-05-12", "2022-11-09", "2024-08-05"):
    ts = pd.Timestamp(t, tz="UTC")
    if ts in d.index:
        P(f"   {t}: γ {d.gamma[ts]:.2f} bp (percentile {100*gq[ts]:.0f}) · RV {d.rv[ts]:.2f}%")
for a, z in (("2022-01-01", "2023-12-31"), ("2024-01-01", "2026-11-30")):
    s = da.loc[a:z]
    (bs, ses), _ = fitA(s)
    P(f"ช่วง {a[:4]}–{z[:4]}: b = {bs[1]:+.4f} (t {bs[1]/ses[1]:+.2f}) วัน {len(s)}")
print("\n".join(out))
