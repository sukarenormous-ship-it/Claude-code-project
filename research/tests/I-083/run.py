"""I-083 ทดสอบตามแผนใน result.md รัน: BDATA=... FRED_DIR=... python3 run.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import numpy as np
import pandas as pd
import load, rho

rng = np.random.default_rng(20261210)
H = rho.all_hourly()
daily = pd.DataFrame({s: x["rho"].abs().resample("D").mean() for s, x in H.items()})


def D_of(cols):
    d = daily[cols]
    return d.mean(axis=1)[d.notna().sum(axis=1) >= min(3, len(cols))]


def month_stats(D):
    rows = []
    for (y, m), g in D.groupby([D.index.year, D.index.month]):
        last = g.index.max().day
        E = g[g.index.day > last - 3]
        M = g[(g.index.day >= 14) & (g.index.day <= 16)]
        nxt = D[(D.index > g.index.max()) & (D.index <= g.index.max() + pd.Timedelta(days=5))]
        if len(E) < 3 or len(M) < 3:
            continue
        rows.append({"ym": f"{y}-{m:02d}", "month": m, "end": g.index.max(),
                     "X": np.log(E.mean() / M.mean()),
                     "R": np.log(nxt.mean() / E.mean()) if len(nxt) == 5 else np.nan})
    return pd.DataFrame(rows)


def perm_p(vals, lab, stat, n=10000, tail="greater"):
    obs = stat(vals, lab)
    sims = np.array([stat(vals, rng.permutation(lab)) for _ in range(n)])
    return obs, (np.mean(sims >= obs) if tail == "greater" else np.mean(sims <= obs))


diff = lambda v, l: v[l].mean() - v[~l].mean()
D = D_of(list(H))
ms = month_stats(D)
q = ms.month.isin([3, 6, 9, 12]).values
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))

P(f"เดือนที่ใช้ {len(ms)} เดือน ({ms.ym.iloc[0]} ถึง {ms.ym.iloc[-1]}) ท้ายไตรมาส {q.sum()} ครั้ง")
X = ms.X.values
d1, p1 = perm_p(X, q, diff)
mq = X[q].mean(); se_q = X[q].std(ddof=1) / np.sqrt(q.sum())
P(f"ข้อ 1: Δ1 = {d1:+.4f} (permutation p ทางเดียว = {p1:.4f}) · ค่าเฉลี่ย X ท้ายไตรมาส = {mq:+.4f} (t = {mq/se_q:+.2f}) · ค่าเฉลี่ย X เดือนอื่น = {X[~q].mean():+.4f}")
se1 = np.sqrt(X[q].var(ddof=1) / q.sum() + X[~q].var(ddof=1) / (~q).sum())
P(f"   SE ของ Δ1 = {se1:.4f} · ขนาดผลเล็กสุดที่ตรวจเห็นได้ราว 80% (2.49 × SE) = {2.49*se1:+.3f} ใน ln หรือ {100*(np.exp(2.49*se1)-1):+.0f}%")
P(f"   ln ratio แปลงเป็น %: ท้ายไตรมาส {100*(np.exp(mq)-1):+.1f}% เทียบกลางเดือน · เดือนอื่น {100*(np.exp(X[~q].mean())-1):+.1f}%")
okR = ~np.isnan(ms.R.values)
R = ms.R.values[okR]; qR = q[okR]
d2, p2 = perm_p(R, qR, diff, tail="less")
P(f"ข้อ 2: Δ2 = {d2:+.4f} (permutation p ทางเดียว = {p2:.4f}) · ค่าเฉลี่ย R ท้ายไตรมาส = {R[qR].mean():+.4f} · เดือนอื่น = {R[~qR].mean():+.4f}")

# 3ก repo
sofr = load.fred("SOFR"); iorb = pd.concat([load.fred("IOER")[:"2021-07-28"], load.fred("IORB")])
spread = (sofr - iorb.reindex(sofr.index).ffill()).dropna()
qs = ms[q].copy()
qs["spr"] = [spread[:e + pd.Timedelta(hours=23)].iloc[-1] for e in qs.end]
tight = (qs.spr > qs.spr.median()).values
d3, p3 = perm_p(qs.X.values, tight, diff)
P(f"ข้อ 3ก: X ไตรมาสที่ repo ตึง ({tight.sum()}) = {qs.X.values[tight].mean():+.4f} · ไม่ตึง ({(~tight).sum()}) = {qs.X.values[~tight].mean():+.4f} · ต่าง {d3:+.4f} p = {p3:.4f}")
P("   SOFR−IORB ท้ายไตรมาส (bp): " + ", ".join(f"{r.ym}:{100*r.spr:+.0f}" for r in qs.itertuples()))

# 3ข กลุ่มเหรียญ
for name, cols in [("BTC, ETH", ["BTCUSDT", "ETHUSDT"]), ("BNB, DOGE, ADA", ["BNBUSDT", "DOGEUSDT", "ADAUSDT"])]:
    m2 = month_stats(D_of(cols)); q2 = m2.month.isin([3, 6, 9, 12]).values
    P(f"ข้อ 3ข: {name}: Δ1 = {diff(m2.X.values, q2):+.4f}")

# placebo
pl = ms.month.isin([2, 5, 8, 11]).values
dpl, ppl = perm_p(X, pl, diff)
P(f"placebo (ก.พ. พ.ค. ส.ค. พ.ย.): Δ1 = {dpl:+.4f} p = {ppl:.4f}")

# ช่วงย่อย
for lab, a, b in [("2020-01 ถึง 2024-03", "2020-01", "2024-03"), ("2024-04 ถึง 2026-11", "2024-04", "2026-11")]:
    sel = ((ms.ym >= a) & (ms.ym <= b)).values
    P(f"ช่วงย่อย {lab}: Δ1 = {diff(X[sel], q[sel]):+.4f} (ท้ายไตรมาส {q[sel].sum()} ครั้ง) · ค่าเฉลี่ย X ท้ายไตรมาส {X[sel & q].mean():+.4f}")

# event study
P("event study: ค่าเฉลี่ย ln(D_t / D กลางเดือน) ตามวันสัมพัทธ์ (0 = วันสุดท้ายของเดือน)")
rows = {}
for r in ms.itertuples():
    g = D[(D.index.year == r.end.year) & (D.index.month == r.end.month)]
    mid = g[(g.index.day >= 14) & (g.index.day <= 16)].mean()
    for k in range(-10, 11):
        t = r.end + pd.Timedelta(days=k)
        if t in D.index:
            rows.setdefault(("Q" if r.month in (3, 6, 9, 12) else "M", k), []).append(np.log(D[t] / mid))
P("   วัน  " + " ".join(f"{k:>6d}" for k in range(-10, 11)))
for g in ("Q", "M"):
    P(f"   {'ไตรมาส' if g == 'Q' else 'เดือน '} " + " ".join(f"{np.mean(rows[(g, k)]):+6.3f}" for k in range(-10, 11)))

print("\n".join(out))
