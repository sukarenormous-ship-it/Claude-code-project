"""Every number the MACD episode states. Reads prices.npz (daily prices, Yahoo Finance, fetched 2026-12-30), writes macd_summary.json.

Fixed before looking at any result (2026-12-30):
  belief       MACD crosses above its signal line: buy. Crosses below: sell. Settings 12, 26, 9.
  main test    the way people use it: own the market from the buy until the sell. Is a day inside better than an ordinary day?
               (days=1, a trade starts at the next close; the whole pattern of in-and-out days is slid along the history)
  pass mark    of 100 people who go in and out just as often and stay as long, without looking at MACD, fewer than 5 do as well
  first market S&P 500; then the other seven
  second look  each cross alone, 20 trading days later, buy and sell side (as in the RSI episode)
  objection    "use better settings": the best of 6 settings on the first half of the history, judged on the second half
Price only: no dividends. Fee, where it is counted, 0.1% each way.
"""
import json
import numpy as np
from codecraft import signals as S

FEE = 0.001
SETTINGS = [(12, 26, 9), (5, 35, 5), (8, 17, 9), (19, 39, 9), (6, 13, 5), (24, 52, 18)]

def lines(m, s=(12, 26, 9)): return S.macd(m.close, *s)
def buy(m, s=(12, 26, 9)): return S.crosses_above(*lines(m, s))
def sell(m, s=(12, 26, 9)): return S.crosses_below(*lines(m, s))
def inside(s=(12, 26, 9)): return S.Rule(lambda m: S.between(buy(m, s), sell(m, s)), "up")

prices = S.load_prices("prices.npz")
out = {"inside": S.test_all(prices, {"inside": inside()}, days=1),
       "cross20": S.test_all(prices, {"up_buy": S.Rule(buy, "up"), "down_sell": S.Rule(sell, "down")}, days=20),
       "own_settings": S.tune(prices, lambda s: inside(s), SETTINGS, days=1), "trades": {}}
for name, m in prices.items():
    hold = S.between(buy(m), sell(m)); c = m.close; n = len(c)
    b = np.flatnonzero(hold & ~np.r_[False, hold[:-1]]) + 1; e = np.flatnonzero(~hold & np.r_[False, hold[:-1]]) + 1
    b = b[b < n]; e = e[e < n]; k = min(len(b), len(e)); r = c[e[:k]] / c[b[:k]] - 1; first = b[0]
    out["trades"][name] = {"from": m.day(0), "to": m.day(-1), "trades": k, "won_pct": round(float((r > 0).mean() * 100), 1), "avg_trade_pct": round(float(r.mean() * 100), 3),
        "avg_win_pct": round(float(r[r > 0].mean() * 100), 2), "avg_loss_pct": round(float(r[r <= 0].mean() * 100), 2),
        "days_held_avg": round(float((e[:k] - b[:k]).mean()), 1), "time_in_market_pct": round(float(hold[first:].mean() * 100), 1),
        "growth_rule": round(float(np.prod(1 + r)), 2), "growth_rule_after_fee": round(float(np.prod((1 + r) * (1 - FEE) ** 2)), 2), "growth_hold": round(float(c[e[k - 1]] / c[first]), 2)}
json.dump(out, open("macd_summary.json", "w"), indent=1)
if __name__ == "__main__":
    for name in prices:
        t = out["inside"]["assets"][name]["tests"]["inside"]; x = out["trades"][name]; c = out["cross20"]["assets"][name]["tests"]
        print(f"{name:11} in-day {t['after_pct']:.4f} vs {t['normal_pct']:.4f} others {t['p']*100:.1f} pass {t['passed']} | trades {x['trades']} won {x['won_pct']}% days {x['days_held_avg']} in {x['time_in_market_pct']}% x{x['growth_rule']} fee x{x['growth_rule_after_fee']} hold x{x['growth_hold']}")
        for q in ("up_buy", "down_sell"): print("      ", q, c[q]["signals"], c[q]["after_pct"], "vs", c[q]["normal_pct"], "others", round(c[q]["p"] * 100, 1), c[q]["passed"])
        o = out["own_settings"][name]; print("       best", o["choice"], "2nd half", o["second_half"]["after_pct"], "vs", o["second_half"]["normal_pct"], "p", o["second_half"]["p"])
    print(out["inside"]["totals"], out["cross20"]["totals"])
