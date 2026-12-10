"""I-090 ทดสอบตามแผนใน result.md รัน: BDATA=... FRED_DIR=... python3 run.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import load, rho
from stats import ols

rng = np.random.default_rng(20261210)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))

H = rho.all_hourly()
rho_d = pd.DataFrame({s: x["rho"].resample("D").mean() for s, x in H.items()})
C = rho_d.mean(axis=1)[rho_d.notna().sum(axis=1) >= 3]
# ราคาปิดสิ้นวัน = ราคาปิดของแท่ง 23:00 UTC
px = pd.DataFrame({s: x["S"].resample("D").last() for s, x in H.items()})
lp = np.log(px)


def top_flag(C, window):
    v = C.values; flags = np.full(len(v), np.nan)
    for i in range(len(v)):
        lo = C.index[i] - pd.Timedelta(days=window)
        prior = C[(C.index >= lo) & (C.index < C.index[i])]
        if len(prior) >= 180:
            flags[i] = float(v[i] >= np.quantile(prior.values, 0.9))
    return pd.Series(flags, index=C.index)


def fwd(h):
    return (lp.shift(-h) - lp)


def basket(r):
    return r.mean(axis=1)[r.notna().sum(axis=1) >= 3]


def frame(top, h):
    df = pd.DataFrame({"top": top, "fwd": basket(fwd(h)), "past": basket(lp - lp.shift(30)),
                       "btc": fwd(h)["BTCUSDT"]})
    df = df[(df.index >= "2021-01-01") & (df.index <= "2026-11-30")]
    return df.dropna()


def reg(df, y, lags):
    X = np.column_stack([np.ones(len(df)), df.top, df.past])
    b, se = ols(df[y].values, X, nw_lags=lags)
    return b[1], b[1] / se[1]


def circ_p(df, y, obs, n=1000):
    t = df.top.values; sims = []
    for _ in range(n):
        k = rng.integers(30, len(t) - 30)
        d2 = df.copy(); d2["top"] = np.roll(t, k)
        sims.append(reg(d2, y, 7)[0])
    return np.mean(np.array(sims) <= obs)


for window, tag in [(365, "แผนหลัก (ย้อนหลัง 365 วัน)"), (180, "รูปแบบที่ 2 (ย้อนหลัง 180 วัน)")]:
    top = top_flag(C, window)
    P(f"== {tag}")
    for h in (1, 7, 14):
        df = frame(top, h)
        b, t = reg(df, "fwd", h)
        bb, tb = reg(df, "btc", h)
        extra = ""
        if h == 7:
            p = circ_p(df, "fwd", b)
            extra = f" · baseline สุ่ม (เลื่อนวงกลม 1,000 ครั้ง) p = {p:.3f}"
            mom = ols(df.fwd.values, np.column_stack([np.ones(len(df)), df.past]), nw_lags=7)
            P(f"   วันสัญญาณ {len(df)} วัน วัน Top {int(df.top.sum())} วัน · ผลตอบแทนตะกร้า 7 วันเฉลี่ย: วัน Top {df.fwd[df.top == 1].mean():+.4f} วันอื่น {df.fwd[df.top == 0].mean():+.4f} · momentum อย่างเดียว c = {mom[0][1]:+.4f} (t {mom[0][1]/mom[1][1]:+.2f})")
        P(f"   ข้อ 1 h={h:>2}: b ตะกร้า = {b:+.4f} (t {t:+.2f}) · b BTC = {bb:+.4f} (t {tb:+.2f}){extra}")
    df14 = frame(top, 14)
    sk = lambda x: ((x - x.mean()) ** 3).mean() / x.std() ** 3
    P(f"   skewness ของผลตอบแทนตะกร้า 14 วัน: วัน Top {sk(df14.fwd[df14.top == 1]):+.2f} · วันอื่น {sk(df14.fwd[df14.top == 0]):+.2f}")
    if window == 365:
        df7 = frame(top, 7)
        worst = df7[df7.top == 1].fwd.nsmallest(5).index
        b2, t2 = reg(df7.drop(worst), "fwd", 7)
        P(f"   ความทนทาน: ตัดวันสัญญาณที่แย่สุด 5 วัน b = {b2:+.4f} (t {t2:+.2f})")
        for a, z in [("2021-01-01", "2023-12-31"), ("2024-01-01", "2026-11-30")]:
            s = df7[(df7.index >= a) & (df7.index <= z)]
            bs, ts = reg(s, "fwd", 7)
            P(f"   ช่วง {a[:4]}–{z[:4]}: b = {bs:+.4f} (t {ts:+.2f}) วัน Top {int(s.top.sum())}")
        TOP365 = top

# ข้อ 2: ชั่วโมงบังคับปิด
events = {}
for s in H:
    try:
        oi = load.metrics(s)
    except ValueError:
        continue
    oi_h = oi[oi.index.minute == 0].dropna()
    oi_h = oi_h[~oi_h.index.duplicated()]
    ch = oi_h / oi_h.shift(1) - 1
    ch = ch[(oi_h.index.to_series().diff() == pd.Timedelta(hours=1)).values]
    F = H[s]["F"]
    pr = F.shift(1)  # ราคาปิดของแท่งก่อนหน้า = ราคา ณ ต้นชั่วโมงนี้
    ret = (pr / pr.shift(1) - 1).reindex(ch.index)
    ev = ((ch < -0.05) & (ret < 0)).astype(float)
    events[s] = ev.resample("D").sum()
    P(f"ข้อ 2: {s} open interest เริ่ม {oi.index[0].date()} ชั่วโมงที่ OI ลด >5% พร้อมราคาลง {int(ev.sum())} ครั้ง")
E = pd.DataFrame(events).fillna(0)
cov = pd.DataFrame(events).notna().sum(axis=1)
L = E.sum(axis=1)
L14 = sum(L.shift(-k) for k in range(1, 15))
df = pd.DataFrame({"top": TOP365, "L": L14, "past": basket(lp - lp.shift(30)), "ncoin": cov}).dropna()
df = df[(df.index >= "2021-01-01") & (df.index <= "2026-11-16")]
X = np.column_stack([np.ones(len(df)), df.top, df.past])
b, se = ols(df.L.values, X, nw_lags=14)
P(f"ข้อ 2: ทั้งหมด {int(L.sum())} ครั้ง · b = {b[1]:+.3f} ครั้งต่อ 14 วัน (t {b[1]/se[1]:+.2f}) · ค่าเฉลี่ย L14 วัน Top {df.L[df.top == 1].mean():.2f} วันอื่น {df.L[df.top == 0].mean():.2f}")
bt = E["BTCUSDT"]; bt14 = sum(bt.shift(-k) for k in range(1, 15))
d2 = pd.DataFrame({"top": TOP365, "L": bt14, "past": basket(lp - lp.shift(30))}).dropna()
d2 = d2[(d2.index >= "2021-01-01") & (d2.index <= "2026-11-16")]
b2, se2 = ols(d2.L.values, np.column_stack([np.ones(len(d2)), d2.top, d2.past]), nw_lags=14)
P(f"   ตรวจหลังเห็นผล (รูปแบบที่ 3, BTC อย่างเดียว ครอบคลุมคงที่): b = {b2[1]:+.3f} (t {b2[1]/se2[1]:+.2f}) BTC มี {int(bt.sum())} ครั้ง")

# ข้อ 3ข panel
rows = []
f7 = fwd(7); past = lp - lp.shift(30)
for s in H:
    d = pd.DataFrame({"y": f7[s], "top": TOP365, "above": (rho_d[s] > C.reindex(rho_d.index)).astype(float).where(rho_d[s].notna()),
                      "past": past[s]}).dropna()
    d = d[(d.index >= "2021-01-01") & (d.index <= "2026-11-23")]
    d["day"] = d.index.astype("int64"); rows.append(d)
pn = pd.concat(rows)
X = np.column_stack([np.ones(len(pn)), pn.top, pn.top * pn.above, pn.past])
b, se = ols(pn.y.values, X, cluster=pn.day.values)
P(f"ข้อ 3ข: panel {len(pn)} แถว · b1 (Top) = {b[1]:+.4f} (t {b[1]/se[1]:+.2f}) · b2 (Top×Above) = {b[2]:+.4f} (t {b[2]/se[2]:+.2f})")
print("\n".join(out))
