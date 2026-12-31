"""A second piece of code, written without codecraft.signals: rebuilds RSI and its parts from prices with plain loops, works the
small example by hand, and counts the S&P 500 test again the slow way.  python3 check_rsi.py  -> rsi_parts.json
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
N, DAYS = 14, 20


def wilder_rsi(close, n=N, start=0):
    """RSI as Wilder wrote it: first a plain average of n gains and n losses, then (old * (n-1) + new) / n."""
    out = [float("nan")] * len(close)
    gains, losses = [], []
    for i in range(start + 1, len(close)):
        ch = close[i] - close[i - 1]
        gains.append(max(ch, 0.0)); losses.append(max(-ch, 0.0))
        k = len(gains)
        if k == n:
            ag, al = sum(gains) / n, sum(losses) / n
        elif k > n:
            ag, al = (ag * (n - 1) + gains[-1]) / n, (al * (n - 1) + losses[-1]) / n
        if k >= n:
            out[i] = 100 * ag / (ag + al) if ag + al else 50.0
    return np.array(out)


def plain_rsi(close, n=N):
    """Cutler's version: plain averages of the last n gains and losses (no carry-over from older days)."""
    ch = np.diff(close)
    out = np.full(len(close), np.nan)
    for i in range(n, len(close)):
        w = ch[i - n:i]
        up, down = w[w > 0].sum(), -w[w < 0].sum()
        out[i] = 100 * up / (up + down) if up + down else 50.0
    return out


def longest_run(flag):
    best = run = 0
    for f in flag:
        run = run + 1 if f else 0
        best = max(best, run)
    return best


z = np.load(HERE / "prices.npz")
names = [str(x) for x in z["names"]]
i = names.index("S&P 500")
close, t = z[f"p{i}"], z[f"t{i}"]
day = lambda j: str(np.datetime64(int(t[j]), "s").astype("datetime64[D]"))

# 1. the small example, by hand: in 14 days the up days add up to 8 baht and the down days to 2 baht -> 100 * 8 / (8 + 2) = 80
toy = [100.0]
for ch in [2, -1, 2, 0, 2, -1, 2, 0, 0, 0, 0, 0, 0, 0]:          # ups 2+2+2+2 = 8, downs 1+1 = 2, 14 changes
    toy.append(toy[-1] + ch)
toy_rsi = wilder_rsi(toy)[-1]
assert abs(toy_rsi - 80) < 1e-9, toy_rsi
only_up = wilder_rsi([100.0 + k for k in range(15)])[-1]            # 14 up days in a row -> 100
only_down = wilder_rsi([100.0 - k for k in range(15)])[-1]          # 14 down days in a row -> 0

# 2. the line itself, on real prices
r = wilder_rsi(close)
ok = ~np.isnan(r)
above, below = r > 70, r < 30
late = wilder_rsi(close, start=len(close) - 600)                      # the same line started 600 days before the end
gap250 = float(np.nanmax(np.abs(late[-350:] - r[-350:])))             # how far apart 250+ days after that start
gap30 = float(np.nanmax(np.abs(late[-570:-540] - r[-570:-540])))      # and 30 to 60 days after it
cut = plain_rsi(close)
both = ok & ~np.isnan(cut)
rma14 = np.convolve(r[ok], np.ones(14) / 14, mode="valid")           # the yellow line TradingView adds: 14-day average of RSI

# 3. the test again, the slow way (no FFT): the trade starts at the next close and is held 20 trading days
n = len(close) - DAYS - 1
later = np.array([(close[j + 1 + DAYS] / close[j + 1] - 1) * 100 for j in range(n)])
res = {}
for key, level, sign in (("cross70_sell", 70, -1), ("cross30_buy", 30, 1)):
    hit = [j for j in range(1, n) if not np.isnan(r[j - 1]) and ((r[j] > level and r[j - 1] <= level) if key == "cross70_sell"
                                                               else (r[j] < level and r[j - 1] >= level))]
    hit = np.array(hit)
    real = later[hit].mean()
    moved = np.array([later[(hit + k) % n].mean() for k in range(1, n)])      # the same pattern of days, slid to every other place
    p = float((sign * moved >= sign * real).mean())
    res[key] = {"signals": int(len(hit)), "after_pct": round(float(real), 3), "normal_pct": round(float(later.mean()), 3),
                "up_share_pct": round(float((later[hit] > 0).mean() * 100), 1), "others": int(len(moved)), "p": round(p, 4),
                "others_as_good_of_100": round(p * 100), "first_signal": day(int(hit[0])), "last_signal": day(int(hit[-1]))}

# 4. the two passes found afterwards (buy side held 40 and 60 days), counted the slow way too
for d in (40, 60):
    m = len(close) - d - 1
    lat = np.array([(close[j + 1 + d] / close[j + 1] - 1) * 100 for j in range(m)])
    hit = np.array([j for j in range(1, m) if not np.isnan(r[j - 1]) and r[j] < 30 and r[j - 1] >= 30])
    moved = np.array([lat[(hit + k) % m].mean() for k in range(1, m)])
    p = float((moved >= lat[hit].mean()).mean())
    res[f"cross30_buy_d{d}"] = {"signals": int(len(hit)), "after_pct": round(float(lat[hit].mean()), 3),
                                "normal_pct": round(float(lat.mean()), 3), "p": round(p, 4), "others_as_good_of_100": round(p * 100)}

runs70 = longest_run(above)
out = {"market": "S&P 500", "from": day(0), "to": day(-1), "days": int(len(close)),
       "toy_example": {"up_total": 8, "down_total": 2, "days": 14, "rsi": round(float(toy_rsi), 6),
                       "all_up_rsi": float(only_up), "all_down_rsi": float(only_down)},
       "line": {"share_above_70_pct": round(float(above[ok].mean() * 100), 1), "share_below_30_pct": round(float(below[ok].mean() * 100), 1),
                "share_between_pct": round(float((~above & ~below)[ok].mean() * 100), 1),
                "longest_run_above_70_days": int(runs70), "longest_run_below_30_days": int(longest_run(below)),
                "min": round(float(np.nanmin(r)), 1), "max": round(float(np.nanmax(r)), 1), "median": round(float(np.nanmedian(r)), 1),
                "start_dependence_max_gap_after_250_days": round(gap250, 4), "start_dependence_max_gap_30_to_60_days": round(gap30, 2),
                "plain_average_version_mean_gap": round(float(np.abs(cut[both] - r[both]).mean()), 2),
                "plain_average_version_max_gap": round(float(np.abs(cut[both] - r[both]).max()), 1),
                "rsi_ma14_min": round(float(rma14.min()), 1), "rsi_ma14_max": round(float(rma14.max()), 1)},
       "test_again": res}
(HERE / "rsi_parts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
