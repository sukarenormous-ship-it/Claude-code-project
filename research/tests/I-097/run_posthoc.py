import os, sys, numpy as np, pandas as pd
# ตรวจหลังเห็นผล (ไม่อยู่ในแผน ไม่ใช้ตัดสิน): สเกล กำลัง NW ที่ยาวขึ้น ตัดวันข้อมูลน้อย และ first differences
# รัน: BDATA=bdata FRED_DIR=fred python3 run_posthoc.py i097_daily.csv (จาก scratchpad)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
import rho, stats
g = pd.read_csv(sys.argv[1], parse_dates=["date"]).set_index("date").sort_index()
H = rho.hourly_rho("BTCUSDT")
r_abs = H["rho"].abs().resample("D").mean()
g.index = g.index.tz_localize(r_abs.index.tz) if r_abs.index.tz is not None else g.index
d = pd.DataFrame({"gamma": g.gamma*1e4, "rv": g.rv5m*100, "rho": r_abs, "n": g.n_sec}).loc["2022-01-01":"2026-11-30"].dropna()
print("|rho| mean %.3f sd %.3f · gamma sd %.3f bp" % (d.rho.mean(), d.rho.std(), d.gamma.std()))
print("autocorr lag1: gamma %.2f |rho| %.2f" % (d.gamma.autocorr(1), d.rho.autocorr(1)))
X = np.column_stack([np.ones(len(d)), d.gamma, d.rv]); b, se = stats.ols(d.rho.values, X, nw_lags=5)
print("A NW5: b %.4f se %.4f MDE %.4f ; 1sd gamma -> %.4f (%.2f sd of |rho|)" % (b[1], se[1], 2.49*se[1], b[1]*d.gamma.std(), b[1]*d.gamma.std()/d.rho.std()))
for L in (20, 60):
    b, se = stats.ols(d.rho.values, X, nw_lags=L); print("A NW%d: b %.4f t %.2f" % (L, b[1], b[1]/se[1]))
e = d[d.n >= 50000]; X2 = np.column_stack([np.ones(len(e)), e.gamma, e.rv]); b, se = stats.ols(e.rho.values, X2, nw_lags=5)
print("A excl n<50000 (%d days): b %.4f t %.2f" % (len(e), b[1], b[1]/se[1]))
dd = d.diff().dropna(); X3 = np.column_stack([np.ones(len(dd)), dd.gamma, dd.rv]); b, se = stats.ols(dd.rho.values, X3, nw_lags=5)
print("A in first differences: b %.4f t %.2f" % (b[1], b[1]/se[1]))
