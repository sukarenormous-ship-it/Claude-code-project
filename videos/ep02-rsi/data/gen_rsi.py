"""Every number the RSI episode states. Reads prices.npz (daily closes, Yahoo Finance chart API, fetched 2026-12-30),
writes rsi_summary.json. No random numbers: p values use every possible shift in time.

Rules fixed before looking at results: RSI 14 (Wilder smoothing), next 20 trading days, pass = p < 0.05.
Entry is the close one day after the signal is known. Price only: no dividends, fee or slippage.
p value: slide the whole pattern of signals to every other position in the history (which keeps signals that come in
clusters together) and count how often chance does as well as the real one.
"""
import json
import numpy as np

H = 20

def rsi(p, n):
    d = np.diff(p); u = np.maximum(d, 0); l = np.maximum(-d, 0); g, b = u[:n].mean(), l[:n].mean(); o = np.full(len(p), 50.0)
    for i in range(n, len(d) + 1):
        if i > n: g = (g * (n - 1) + u[i - 1]) / n; b = (b * (n - 1) + l[i - 1]) / n
        o[i] = 100 * g / (g + b) if g + b else 50
    return o

def cross(r, level, up):
    s = np.zeros(len(r), bool)
    s[1:] = (r[1:] > level) & (r[:-1] <= level) if up else (r[1:] < level) & (r[:-1] >= level)
    return s

def bearish_divergence(p, r, w=5):
    """Peak = highest close within 5 days each side. Two peaks within 60 days, price higher, RSI lower, first RSI >= 60.
    The signal is dated 5 days after the second peak, when that peak is first known."""
    s = np.zeros(len(p), bool); last = None
    for i in range(w, len(p) - w):
        if p[i] == p[i - w:i + w + 1].max():
            if last is not None and i - last <= 60 and p[i] > p[last] and r[i] < r[last] and r[last] >= 60: s[i + w] = True
            last = i
    return s

def bullish_divergence(p, r, w=5):
    """The mirror image, fixed before looking: two lows within 60 days, price lower, RSI higher, first RSI <= 40."""
    s = np.zeros(len(p), bool); last = None
    for i in range(w, len(p) - w):
        if p[i] == p[i - w:i + w + 1].min():
            if last is not None and i - last <= 60 and p[i] < p[last] and r[i] > r[last] and r[last] <= 40: s[i + w] = True
            last = i
    return s

def test(sig, f, sign):
    """sign -1: the signal should be followed by worse returns; +1: better."""
    e = sig.astype(float); n = len(f); k = int(e.sum()); m = f[sig].mean()
    null = np.fft.irfft(np.fft.rfft(f) * np.conj(np.fft.rfft(e)), n)[1:] / k
    return {"signals": k, "after_pct": round(float(m), 3), "normal_pct": round(float(f.mean()), 3),
            "p": round(float((sign * null >= sign * m).mean()), 4)}

z = np.load("prices.npz"); day = lambda t: str(np.datetime64(int(t), "s").astype("datetime64[D]"))
out = {"assets": {}, "horizon_days": H, "period": 14, "pass_below_pct": 5}
for i, name in enumerate(z["names"]):
    t, p = z[f"t{i}"], z[f"p{i}"]; r = rsi(p, 14); n = len(p) - H - 1; f = (p[1 + H:] / p[1:-H] - 1) * 100
    c = np.cumsum(np.r_[0, p]); ma = np.full(len(p), np.inf); ma[199:] = (c[200:] - c[:-200]) / 200; up = (p > ma)[:n]
    a = {"from": day(t[0]), "to": day(t[-1]), "from_year": int(day(t[0])[:4]), "days": len(p),
         "above70_pct": round(float((r[100:] > 70).mean() * 100), 2), "above70_rsi7_pct": round(float((rsi(p, 7)[100:] > 70).mean() * 100), 2),
         "tests": {"cross70_sell": test(cross(r, 70, True)[:n], f, -1), "cross30_buy": test(cross(r, 30, False)[:n], f, 1),
                   "divergence_sell": test(bearish_divergence(p, r)[:n], f, -1),
                   "divergence_buy": test(bullish_divergence(p, r)[:n], f, 1),
                   # compared with ordinary UPTREND days, so the trend itself gets no credit
                   "pullback_buy": test(cross(r, 45, False)[:n][up], f[:n][up], 1)}}
    h = n // 2
    for key, rise, levels, sg in (("best_sell", True, range(60, 86, 5), -1), ("best_buy", False, range(15, 41, 5), 1)):
        # choose the level on the first half only (at least 10 signals), then test that level on the second half
        best = max((sg * (f[:h - H][s].mean() - f[:h - H].mean()), lv) for lv in levels if (s := cross(r, lv, rise)[:h - H]).sum() >= 10)
        a[key] = {"level": best[1], "first_half_edge_pct": round(float(sg * best[0]), 3)}
        x = test(cross(r, best[1], rise)[h:n], f[h:], sg); a[key].update(second_half=x, second_half_edge_pct=round(x["after_pct"] - x["normal_pct"], 3))
    out["assets"][str(name)] = a
T = [x for a in out["assets"].values() for x in a["tests"].values()]
S2 = [a[k]["second_half"] for a in out["assets"].values() for k in ("best_sell", "best_buy")]
out["totals"] = {"assets": len(out["assets"]), "tests": len(T), "passed": sum(x["p"] < .05 for x in T), "expected_by_chance": round(len(T) * .05, 2),
                 "other_assets": len(out["assets"]) - 1, "own_level_tests": len(S2), "own_level_passed": sum(x["p"] < .05 for x in S2),
                 "earliest_year": min(a["from_year"] for a in out["assets"].values())}
# tried after the main result was known: the same oversold rule on the S&P 500 at other holding periods
i = list(z["names"]).index("S&P 500"); p = z[f"p{i}"]; s = cross(rsi(p, 14), 30, False); out["sp_cross30_other_horizons"] = {}
for k in (5, 10, 40, 60):
    n = len(p) - k - 1; x = test(s[:n], (p[1 + k:] / p[1:-k] - 1) * 100, 1); out["sp_cross30_other_horizons"][f"d{k}"] = {"days": k, **x, "passed": x["p"] < .05}
L = [a["tests"][k] for a in out["assets"].values() for k in ("cross70_sell", "cross30_buy")]
out["levels_only"] = {"tests": len(L), "passed": sum(x["p"] < .05 for x in L), "expected_by_chance": round(len(L) * .05, 2)}
sp = out["assets"]["S&P 500"]; out["totals"]["sp_rsi7_over_rsi14"] = round(sp["above70_rsi7_pct"] / sp["above70_pct"], 2)
t, p = z["t0"], z["p0"]; r = rsi(p, 14); ix = {day(x): i for i, x in enumerate(t)}; a, b, u = ix["2020-01-17"], ix["2020-02-19"], ix["2023-11-28"]
out["examples"] = {"divergence_2020": {"peaks": ["2020-01-17", "2020-02-19"], "rsi": [round(float(r[a])), round(float(r[b]))], "price": [round(float(p[a]), 1), round(float(p[b]), 1)],
                   "low_after": day(t[b + int(p[b:b + 60].argmin())]), "fall_to_low_pct": round(float((p[b:b + 60].min() / p[b] - 1) * 100), 1)},
                   "above70_2023": {"signal": "2023-11-28", "rsi": round(float(r[u]), 1), "days_after": 60, "rise_pct": round(float((p[u + 60] / p[u] - 1) * 100), 1)}}
json.dump(out, open("rsi_summary.json", "w"), indent=1)
