"""I-091 ทดสอบตามแผนใน result.md รัน: BDATA=... python3 run.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import load
from stats import ols

COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "DOGEUSDT"]
A, Z = pd.Timestamp("2021-01-01", tz="UTC"), pd.Timestamp("2026-11-30 22:00", tz="UTC")
MIN = pd.Timedelta(minutes=1)
rng = np.random.default_rng(20261210)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))
PATH_K = [-60, -30, -10, -1, 0, 10, 30, 59]


def coin_rows(sym):
    S = load.klines(sym, "spot", "1m")
    F = load.klines(sym, "um", "1m")
    grid = pd.date_range(max(S.index[0], F.index[0]), min(S.index[-1], F.index[-1]), freq="min")
    S, F = S.reindex(grid), F.reindex(grid)
    p = np.log(F.close / S.close)
    ls = np.log(S.close)
    tbq30 = F.taker_buy_quote_volume.rolling(30, min_periods=25).sum()
    qv30 = F.quote_volume.rolling(30, min_periods=25).sum()
    ti30 = (2 * tbq30 - qv30) / qv30
    fd = load.funding(sym)
    fd = fd[(fd.index >= A) & (fd.index <= Z)]
    T = fd.index
    hours = pd.date_range(A, Z, freq="h")
    pos = np.searchsorted(T.values, hours.values)
    prev_gap = np.where(pos > 0, (hours.values - T.values[np.clip(pos - 1, 0, None)]) / np.timedelta64(1, "m"), 1e9)
    nxt = np.clip(pos, 0, len(T) - 1)
    next_gap = np.where(pos < len(T), (T.values[nxt] - hours.values) / np.timedelta64(1, "m"), 1e9)
    # เวลาเก็บที่ตรงกับต้นชั่วโมงพอดีมี gap = 0 จึงถูกตัดออกจากกลุ่มเทียบด้วยเงื่อนไขนี้
    ctrl_ok = (prev_gap >= 90) & (next_gap >= 90) & (pos < len(T))
    ctrl = pd.DataFrame({"t": hours[ctrl_ok], "f": fd.rate.values[nxt[ctrl_ok]], "event": 0})
    ev = pd.DataFrame({"t": T, "f": fd.rate.values, "event": 1})
    d = pd.concat([ev, ctrl], ignore_index=True)
    t = pd.DatetimeIndex(d.t)
    g = lambda s, k: s.reindex(t + k * MIN).values
    d["TI_pre"] = g(ti30, -1)
    d["dp_pre"] = g(p, -1) - g(p, -31)
    d["dp_post"] = g(p, 59) - g(p, -1)
    d["ds_pre"] = g(ls, -1) - g(ls, -31)
    d["ds_post"] = g(ls, 59) - g(ls, -1)
    for k in PATH_K:
        d[f"path{k}"] = g(p, k) - g(p, -61)
    d["f"] = d.f * 1e4
    d["coin"] = sym
    return d.dropna()


D = pd.concat([coin_rows(s) for s in COINS], ignore_index=True)
D["day"] = pd.DatetimeIndex(D.t).normalize().astype("int64")
P(f"เหตุการณ์ {int(D.event.sum())} ครั้ง กลุ่มเทียบ {int((1 - D.event).sum())} ต้นชั่วโมง · " +
  ", ".join(f"{c}: {int(((D.coin == c) & (D.event == 1)).sum())}" for c in COINS))


def design(d, f=None):
    f = d.f.values if f is None else f
    cols = [np.ones(len(d)), f, d.event.values, d.event.values * f]
    cols += [(d.coin.values == c).astype(float) for c in COINS[1:]]
    return np.column_stack(cols)


def fit(d, y):
    b, se = ols(d[y].values, design(d), cluster=d.day.values)
    return b, se


res = {}
for y in ["TI_pre", "dp_pre", "dp_post", "ds_pre", "ds_post"]:
    b, se = fit(D, y)
    res[y] = (b[3], b[3] / se[3], b[1], b[1] / se[1])
    P(f"{y:8s}: d (Event×f) = {b[3]:+.3e} (t {b[3]/se[3]:+.2f}) · b (f ที่ต้นชั่วโมงอื่น) = {b[1]:+.3e} (t {b[1]/se[1]:+.2f})")

# baseline สุ่มของข้อ 1: สลับ f ระหว่างเหตุการณ์ในเหรียญเดียวกัน
X0 = design(D); y = D.TI_pre.values
ev_idx = {c: np.where((D.coin.values == c) & (D.event.values == 1))[0] for c in COINS}
sims = []
for _ in range(1000):
    f = D.f.values.copy()
    for c, ix in ev_idx.items():
        f[ix] = rng.permutation(f[ix])
    X = X0.copy(); X[:, 1] = f; X[:, 3] = D.event.values * f
    sims.append(np.linalg.lstsq(X, y, rcond=None)[0][3])
P(f"baseline สุ่มของข้อ 1: p = {np.mean(np.array(sims) <= res['TI_pre'][0]):.3f}")
P(f"ข้อ 3: |d ของ ds_pre| / |d ของ dp_pre| = {abs(res['ds_pre'][0]) / abs(res['dp_pre'][0]):.2f}")

# ตาราง quintile
D["q"] = 0
for c in COINS:
    m = D.coin == c
    cuts = np.quantile(D.loc[m & (D.event == 1), "f"], [0.2, 0.4, 0.6, 0.8])
    D.loc[m, "q"] = np.searchsorted(cuts, D.loc[m, "f"].values, side="right") + 1
P("quintile ของ f (1 = ต่ำสุด) ค่าเฉลี่ย: f (bp) | TI_pre | Δp_pre (bp) | Δp_post (bp) | Δs_pre (bp) — เหตุการณ์ / กลุ่มเทียบ")
for qq in range(1, 6):
    e = D[(D.q == qq) & (D.event == 1)]; c = D[(D.q == qq) & (D.event == 0)]
    P(f"  Q{qq}: {e.f.mean():+6.2f} | {e.TI_pre.mean():+.4f} / {c.TI_pre.mean():+.4f} | {1e4*e.dp_pre.mean():+6.2f} / {1e4*c.dp_pre.mean():+6.2f} | {1e4*e.dp_post.mean():+6.2f} / {1e4*c.dp_post.mean():+6.2f} | {1e4*e.ds_pre.mean():+6.2f} / {1e4*c.ds_pre.mean():+6.2f}")
P("เส้น premium เทียบนาที −61 (bp) ตามนาทีสัมพัทธ์ " + " ".join(str(k) for k in PATH_K))
for qq in (1, 5):
    for evf, lab in ((1, "เหตุการณ์"), (0, "กลุ่มเทียบ")):
        s = D[(D.q == qq) & (D.event == evf)]
        P(f"  Q{qq} {lab}: " + " ".join(f"{1e4*s[f'path{k}'].mean():+6.2f}" for k in PATH_K))

# ความทนทาน
P("ความทนทาน (รายงาน ไม่ใช้ตัดสิน): d ของ TI_pre, Δp_pre, Δp_post")
years = pd.DatetimeIndex(D.t).year
for lab, m in [(str(yv), years == yv) for yv in range(2021, 2027)] + [(c, D.coin.values == c) for c in COINS]:
    dd = D[m]
    vals = []
    for y in ("TI_pre", "dp_pre", "dp_post"):
        X = design(dd); b, se = ols(dd[y].values, X, cluster=dd.day.values)
        vals.append(f"{b[3]:+.2e} (t {b[3]/se[3]:+.1f})")
    P(f"  {lab}: " + " · ".join(vals))
tt = pd.DatetimeIndex(D.t)
m = ~((tt.dayofweek == 4) & (tt.hour == 8) & (tt.minute == 0) & (D.event == 1))
vals = []
for y in ("TI_pre", "dp_pre", "dp_post"):
    b, se = ols(D[m][y].values, design(D[m]), cluster=D[m].day.values)
    vals.append(f"{b[3]:+.2e} (t {b[3]/se[3]:+.1f})")
P("  ตัดเหตุการณ์ 08:00 UTC วันศุกร์: " + " · ".join(vals))
for qq in (1, 5):
    e = D[(D.q == qq) & (D.event == 1)]
    P(f"  ขนาด Δp_post เฉลี่ยใน Q{qq} ของเหตุการณ์ = {1e4*e.dp_post.mean():+.2f} bp · ค่ามัธยฐาน |Δp_post| = {1e4*e.dp_post.abs().median():.2f} bp")
print("\n".join(out))
