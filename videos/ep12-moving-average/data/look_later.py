"""Looked at after the results of gen_ma.py were known, and told as such. Reads prices.npz, writes look_later.json.

  why it ends poorer   what the days below the line gave, and how often the money goes back in at a higher price than it came out
  which falls          every fall of the S&P 500 of 20% or more from a high: what the rule lost over the same days
  the number 200       the deepest-fall question again with a 50-day line, and with 100, 150 and 250
  EMA                  the deepest-fall question with the 200-day EMA, the line many Thai pages name
  every period         the deepest-fall question in each half of the S&P 500's history
  same day             what a day above the line gave ON that day. A CFA Institute blog of 2022 reports about these figures as if they could be
                       earned; the line is only known at the close, so they cannot
"""
import json

import numpy as np
from codecraft import signals as S
import gen_ma as G

prices = S.load_prices("prices.npz")
out = {}

for name, m in prices.items():
    c = m.close
    line = S.sma(c, 200)
    hold = (c > line)[199:-2]
    price = c[200:]
    r = price[1:] / price[:-1] - 1
    start = np.flatnonzero(hold & ~np.r_[False, hold[:-1]])
    stop = np.flatnonzero(~hold & np.r_[False, hold[:-1]])
    pairs = [(a, start[start > a].min()) for a in stop if (start > a).any()]
    dearer = [price[b] > price[a] for a, b in pairs]
    gap = np.array([price[b] / price[a] - 1 for a, b in pairs]) * 100
    k, chance = len(hold), []                                   # the ordinary case: the same pattern of days slid along, every 7th place
    for s in range(7, k, 7):
        other = np.roll(hold, s)
        b = np.flatnonzero(other & ~np.r_[False, other[:-1]])
        a = np.flatnonzero(~other & np.r_[False, other[:-1]])
        after = np.searchsorted(b, a)
        ok = after < len(b)
        chance.append(float((price[b[after[ok]]] > price[a[ok]]).mean() * 100))
    out[name] = {"day_below_pct": round(float(r[~hold].mean() * 100), 3), "day_above_pct": round(float(r[hold].mean() * 100), 3),
                 "swing_below_pct": round(float(r[~hold].std() * 100), 2), "swing_above_pct": round(float(r[hold].std() * 100), 2),
                 "times_out": len(pairs), "came_back_dearer": int(sum(dearer)), "came_back_dearer_pct": round(float(np.mean(dearer) * 100), 1),
                 "others_came_back_dearer_pct": round(float(np.mean(chance)), 1), "dearer_by_pct_middle": round(float(np.median(gap[gap > 0])), 1),
                 "best_five_escapes_pct": [round(float(x), 1) for x in np.sort(gap)[:5]],
                 "money_missed_while_out_times": round(float(np.prod(1 + r[~hold])), 2)}

m = prices["S&P 500"]
c = m.close
hold = np.r_[np.zeros(199, bool), (c > S.sma(c, 200))[199:]]
gain = np.zeros(len(c))
gain[1:] = c[1:] / c[:-1] - 1
owned = np.r_[False, False, hold[:-2]]                       # the day's change is yours when the close two days before was above the line
money = np.cumprod(1 + gain * owned)
falls, i = [], 200
while i < len(c):
    top = i
    j = i
    low = i
    while j < len(c) and c[j] <= c[top] or j == top:          # from a high until the price is back above it
        if c[j] < c[low]: low = j
        j += 1
        if j == len(c): break
    if c[low] / c[top] - 1 <= -0.2:
        falls.append({"high": m.day(top), "low": m.day(low), "days": int(low - top), "holding_pct": round(float((c[low] / c[top] - 1) * 100), 1),
                      "rule_pct": round(float((money[low] / money[top] - 1) * 100), 1),
                      "rule_worst_on_the_way_pct": round(float((money[top:low + 1] / np.maximum.accumulate(money[top:low + 1])).min() * 100 - 100), 1)})
    i = max(j, i + 1)
out["falls_of_20_pct"] = falls
worst = money / np.maximum.accumulate(money)
k = int(worst.argmin())
out["rule_deepest"] = {"low": m.day(k), "high": m.day(int(money[:k + 1].argmax())), "pct": round(float(worst[k] * 100 - 100), 1)}

out["other_lengths_fall"] = {name: {str(n): {k: v for k, v in G.follow(mm, n=n).items() if k in ("rule_100_becomes", "hold_100_becomes", "rule_deepest_fall_pct",
                             "hold_deepest_fall_pct", "others_fall_as_little_of_100", "rounds", "rounds_lost_pct")} for n in (50, 100, 150, 250)} for name, mm in prices.items()}
flat = {(name, n): v for name, each in out["other_lengths_fall"].items() for n, v in each.items()}
out["other_lengths_totals"] = {"tests": len(flat), "passed": sum(v["others_fall_as_little_of_100"] < 5 for v in flat.values()),
                               "passed_by_length": {n: [name for (name, k), v in flat.items() if k == n and v["others_fall_as_little_of_100"] < 5] for n in ("50", "100", "150", "250")},
                               "expected_by_chance": round(0.05 * len(flat), 1)}


class Part:                                                    # one stretch of a market, with what follow() reads
    def __init__(self, m, a, b): self.close, self.time, self._m, self._a = m.close[a:b], m.time[a:b], m, a
    def day(self, i): return self._m.day(self._a + i if i >= 0 else self._a + len(self.close) + i)


ema = {name: G.follow(mm, line=S.ema) for name, mm in prices.items()}
out["ema200_fall"] = {name: {k: v[k] for k in ("rule_100_becomes", "hold_100_becomes", "rule_deepest_fall_pct", "hold_deepest_fall_pct", "others_fall_as_little_of_100", "rounds")}
                      for name, v in ema.items()}
out["ema200_totals"] = {"tests": len(ema), "passed": sum(v["others_fall_as_little_of_100"] < 5 for v in ema.values()), "names": [k for k, v in ema.items() if v["others_fall_as_little_of_100"] < 5]}
out["same_day"] = {str(n): {"above_pct": round(float(gain[n:][(c > S.sma(c, n))[n:]].mean() * 100), 3), "below_pct": round(float(gain[n:][~(c > S.sma(c, n))[n:]].mean() * 100), 3)} for n in (50, 200)}
a, b = (int(np.flatnonzero(m.time >= np.datetime64(d).astype("datetime64[s]").astype(int))[0]) for d in ("2007-07-02", "2009-12-31"))
out["window_2008"] = {"from": m.day(a), "to": m.day(b), "sold": [m.day(i + 1) for i in range(a, b) if hold[i - 1] and not hold[i]], "bought": [m.day(i + 1) for i in range(a, b) if hold[i] and not hold[i - 1]]}
half = len(c) // 2
out["halves"] = {k: G.follow(Part(m, a, b)) for k, a, b in (("first", 0, half + 100), ("second", half - 100, len(c)))}
json.dump(out, open("look_later.json", "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for name in prices: print(name, out[name], {n: (v["rule_deepest_fall_pct"], v["hold_deepest_fall_pct"], v["others_fall_as_little_of_100"], v["rule_100_becomes"]) for n, v in out["other_lengths_fall"][name].items()})
    for f in falls: print(f)
    print(out["rule_deepest"], out["other_lengths_totals"], out["ema200_totals"], out["same_day"], out["window_2008"], sep="\n")
    for name, v in out["ema200_fall"].items(): print("ema", name, v)
    for k, v in out["halves"].items(): print(k, v)
