"""The histogram part of the MACD episode. Reads prices.npz, writes hist_summary.json.

Fixed before looking at any result (2026-12-30, after the line-crossing test, before any histogram result):
  what it is   histogram = MACD - signal. So bars turning from below zero to above zero should be the same day as the lines crossing up.
               Counted here, not assumed.
  belief       people also read the bars earlier than the cross: red bars start to shrink = buy before the cross, green bars start to shrink = sell.
  rule         buy on the first day the bar is below zero and higher than the day before; sell on the first day it is above zero and lower
               than the day before. Own the market in between. Same settings 12, 26, 9.
  test, mark   exactly as the main test: days=1, next close, of 100 people in and out as often and as long, fewer than 5 do as well
"""
import json
import numpy as np
from codecraft import signals as S

FEE = 0.001
def hist(m):
    line, signal = S.macd(m.close, 12, 26, 9); return line - signal
def before(x): return np.r_[np.nan, x[:-1]]
def buy(m): h = hist(m); return (h < 0) & (h > before(h))
def sell(m): h = hist(m); return (h > 0) & (h < before(h))
rule = S.Rule(lambda m: S.between(buy(m), sell(m)), "up")
prices = S.load_prices("prices.npz")
out = {"same_day": {}, "early": S.test_all(prices, {"early": rule}, days=1), "trades": {}}
for name, m in prices.items():
    line, signal = S.macd(m.close, 12, 26, 9); h = hist(m)
    a, b = S.crosses_above(line, signal), S.crosses_above(h, 0); c, d = S.crosses_below(line, signal), S.crosses_below(h, 0)
    out["same_day"][name] = {"up": int(a.sum()), "up_same": int((a & b).sum()), "up_only_bars": int((b & ~a).sum()), "down": int(c.sum()), "down_same": int((c & d).sum())}
    hold = S.between(buy(m), sell(m)); p = m.close; n = len(p)
    i = np.flatnonzero(hold & ~np.r_[False, hold[:-1]]) + 1; e = np.flatnonzero(~hold & np.r_[False, hold[:-1]]) + 1
    i, e = i[i < n], e[e < n]; k = min(len(i), len(e)); r = p[e[:k]] / p[i[:k]] - 1
    out["trades"][name] = {"trades": k, "won_pct": round(float((r > 0).mean() * 100), 1), "days_held_avg": round(float((e[:k] - i[:k]).mean()), 1),
        "growth_rule": round(float(np.prod(1 + r)), 2), "growth_rule_after_fee": round(float(np.prod((1 + r) * (1 - FEE) ** 2)), 2),
        "time_in_market_pct": round(float(hold[i[0]:].mean() * 100), 1)}
cross = json.load(open("macd_summary.json"))["trades"]           # what the crossing rule made, for "ดีขึ้นกว่าเดิม": true on how many of them?
less = [name for name in prices if out["trades"][name]["growth_rule"] < cross[name]["growth_rule"]]
out["early_against_cross"] = {"less": len(less), "of": len(prices), "names": less}
luck = 1 - 0.95 ** len(prices)                                     # one or more pass by luck alone, if they had nothing to do with each other
out["one_or_more_by_luck"] = {"pct": round(luck * 100, 1), "one_in": round(1 / luck)}
json.dump(out, open("hist_summary.json", "w"), indent=1)
for name in prices:
    t = out["early"]["assets"][name]["tests"]["early"]; print(f"{name:11}", out["same_day"][name], f"| in {t['after_pct']:.4f} vs {t['normal_pct']:.4f} others {t['p']*100:.1f} {t['passed']} |", out["trades"][name])
print(out["early"]["totals"])
