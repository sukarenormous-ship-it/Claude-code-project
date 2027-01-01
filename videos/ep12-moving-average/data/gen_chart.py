"""The pieces of the S&P 500 that the clip draws: the close, the 200-day line (Simple and Exponential), and every trade of the rule.

Reads prices.npz, writes windows.csv (one row a day, each piece as an index: 100 on its first day) and windows.json (first and last day, trades, counts).
The rule is gen_ma.py's: above the line at the close = own it, below = cash, traded at the NEXT close.

  hook     the last two years, as a viewer would see it on a phone today
  rule     1990-91: the only spell since 1970 below the line for more than 100 days with at least 60 days owned before it and after it, so the
           three steps (own, sell, buy back) can be seen once each. Chosen for being easy to read; its result (bought back 0.5% dearer) is not told
  escape   2007-09: the largest escape of all (look_later.json, best_five_escapes_pct)
  swing    1999-2000: a market that went up and down without going anywhere: 9 sales in nine months and a half, 8 of them bought back dearer
"""
import csv
import json

import numpy as np
from codecraft import signals as S

PIECES = {"hook": ("2025-01-02", "2026-12-30", 2), "rule": ("1990-05-10", "1991-06-28", 1), "escape": ("2007-10-09", "2009-06-22", 2), "swing": ("1999-08-16", "2000-05-31", 1)}
m = S.load_prices("prices.npz")["S&P 500"]
day, close = m.time.astype("datetime64[s]").astype("datetime64[D]"), m.close
simple, exponential = S.sma(close, 200), S.ema(close, 200)
above = close > simple
trades = [(i + 1, "buy" if above[i] else "sell") for i in range(200, len(close) - 1) if above[i] != above[i - 1]]

rows, out = [], {}
for name, (first, last, step) in PIECES.items():
    inside = np.flatnonzero((day >= np.datetime64(first)) & (day <= np.datetime64(last)))
    a, b, base = inside[0], inside[-1], close[inside[0]]
    here = [(i, kind) for i, kind in trades if a <= i <= b]
    keep = sorted({*range(a, b + 1, step), b, *(i for i, _ in here)})
    index = lambda v: round(float(v / base * 100), 2)
    rows += [[name, i - a, day[i], index(close[i]), index(simple[i]), index(exponential[i])] for i in keep]
    back = [(close[q] / close[p] - 1) * 100 for (p, kind), (q, _) in zip(here, here[1:]) if kind == "sell"]
    out[name] = {"from": str(day[a]), "to": str(day[b]), "days": int(b - a), "trades": [{"n": int(i - a), "day": str(day[i]), "do": kind, "at": index(close[i])} for i, kind in here],
                 "sold": len(back), "bought_back_dearer": int(sum(x > 0 for x in back)), "bought_back_pct": [round(float(x), 1) for x in back]}
with open("windows.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["piece", "n", "day", "close", "simple200", "exponential200"])
    w.writerows(rows)
# how much each of 5 days counts: Simple the same for all, Exponential 2 / (days + 1) for the last, and the rest in the same way
k = 2 / 6
out["weights_of_5_days_pct"] = {"simple": [20.0] * 5, "exponential": [round(100 * k * (1 - k) ** (4 - i), 1) for i in range(5)]}
with open("windows.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
    f.write("\n")
print({k: (v["sold"], v["bought_back_dearer"], v["bought_back_pct"]) for k, v in out.items() if "sold" in v}, len(rows))
