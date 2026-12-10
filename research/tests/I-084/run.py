"""I-084 ทดสอบตามแผนใน result.md รัน: BDATA=... LLAMA_DIR=... python3 run.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import load, stablecoin
from stats import ols

rng = np.random.default_rng(20261210)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))

k = load.klines("BTCUSDT", "spot", "1h")
k = k[(k.index >= "2019-01-01") & (k.index < "2026-12-01")]
k = k.reindex(pd.date_range(k.index[0], k.index[-1], freq="h"))
c = k.close
P(f"ชั่วโมง {c.notna().sum()} ชั่วโมง ราคา ${c.min():,.0f} ถึง ${c.max():,.0f}")
N = (c / 1000).round() * 1000
below = (c >= 0.99 * N) & (c < N)
above = (c >= N) & (c < 1.01 * N)
bm = stablecoin.big_mint(stablecoin.mint(1).m)
bm_days = bm[bm == 1].index


def post_flag(days):
    s = pd.Series(0.0, index=c.index)
    day = c.index.normalize()
    for d in days:
        s[(day >= d + pd.Timedelta(days=1)) & (day <= d + pd.Timedelta(days=3))] = 1.0
    return s


post = post_flag(bm_days)
lc = np.log(c)
tb = (k.taker_buy_quote_volume / k.quote_volume - 0.5).shift(-1)
band = below | above


def fit(y, postv, sel=None):
    d = pd.DataFrame({"y": y, "b": below.astype(float), "p": postv, "band": band})
    if sel is not None:
        d = d[sel]
    d = d[d.band].dropna()
    X = np.column_stack([np.ones(len(d)), d.b, d.p, d.b * d.p])
    b, se = ols(d.y.values, X, cluster=d.index.normalize().astype("int64"))
    XtXi = np.linalg.pinv(X.T @ X)
    return b, se, d, X


def comb_t(d, X, b, y):
    # t ของ β1 + β3 ด้วย SE แบบ cluster
    e = y - X @ b; cl = d.index.normalize().astype("int64")
    _, idx = np.unique(cl, return_inverse=True); S = np.zeros((idx.max() + 1, X.shape[1]))
    np.add.at(S, idx, X * e[:, None]); XtXi = np.linalg.pinv(X.T @ X)
    V = XtXi @ (S.T @ S) @ XtXi
    return (b[1] + b[3]) / np.sqrt(V[1, 1] + V[3, 3] + 2 * V[1, 3])


P(f"ชั่วโมงในแถบ: ใต้ {int(below.sum())} เหนือ {int(above.sum())} · ช่วงหลัง mint (Post) {int((post[band] == 1).sum())} ชั่วโมงในแถบ จากวัน BigMint {len(bm_days[(bm_days >= '2019-01-01') & (bm_days < '2026-12-01')])} วัน")
for h in (1, 3, 6):
    y = lc.shift(-h) - lc
    b, se, d, X = fit(y, post)
    tsum = comb_t(d, X, b, d.y.values)
    extra = ""
    if h == 3:
        sims = []
        days_all = pd.DatetimeIndex(bm.dropna().index)
        flag = bm.dropna().values
        for _ in range(1000):
            sh = days_all[np.roll(flag, rng.integers(30, len(flag) - 30)) == 1]
            ps = post_flag(sh)
            dd = pd.DataFrame({"y": y, "b": below.astype(float), "p": ps, "band": band})
            dd = dd[dd.band].dropna()
            Xs = np.column_stack([np.ones(len(dd)), dd.b, dd.p, dd.b * dd.p])
            sims.append(np.linalg.lstsq(Xs, dd.y.values, rcond=None)[0][3])
        extra = f" · baseline สุ่ม p = {np.mean(np.array(sims) >= b[3]):.3f}"
    P(f"h={h}: β1 (ใต้−เหนือ นอกช่วง) = {1e4*b[1]:+.2f} bp (t {b[1]/se[1]:+.2f}) · β1+β3 (ในช่วงหลัง mint) = {1e4*(b[1]+b[3]):+.2f} bp (t {tsum:+.2f}) · β3 = {1e4*b[3]:+.2f} bp (t {b[3]/se[3]:+.2f}){extra}")
b, se, d, X = fit(tb, post)
P(f"ข้อ 3 taker buy share ชั่วโมงถัดไป: β1 = {b[1]:+.4f} (t {b[1]/se[1]:+.2f}) · β3 = {b[3]:+.4f} (t {b[3]/se[3]:+.2f})")
y = lc.shift(-3) - lc
for a, z in (("2019-01-01", "2022-12-31"), ("2023-01-01", "2026-11-30")):
    sel = (c.index >= a) & (c.index <= z + " 23:00")
    b, se, d, X = fit(y, post, pd.Series(sel, index=c.index))
    P(f"ช่วง {a[:4]}–{z[:4]} h=3: β1 = {1e4*b[1]:+.2f} bp (t {b[1]/se[1]:+.2f}) · β3 = {1e4*b[3]:+.2f} bp (t {b[3]/se[3]:+.2f}) · β1+β3 = {1e4*(b[1]+b[3]):+.2f} bp (t {comb_t(d, X, b, d.y.values):+.2f})")
print("\n".join(out))
