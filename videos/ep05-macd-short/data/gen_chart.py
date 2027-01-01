"""The one example chart of the MACD episode (scenes 2, 3, 4 and 11). Reads prices.npz and macd_summary.json, writes macd_window.csv and macd_window.json.

Fixed before looking at any chart (2026-12-31):
  market    S&P 500, the first market of the test (gen_macd.py), same settings 12, 26, 9
  which     the most recent round of the main rule that made money and was followed by a round that lost money: one of each, side by side.
            A picked example: the screen says so. It proves nothing; the count over all 578 rounds is in macd_summary.json.
  window    20 trading days before the first cross up, to 8 trading days after the second sale. (30 before was drawn first: it put a
            third, 4-day round at the left edge. 20 keeps the picture to the two rounds the screen names; no number of the test changes.)
  rounds    as in gen_macd.py: the cross is known at a day's close, so the trade is made at the next close
  money     what 100 dollars become over the whole history, for the scenes that say so: the same rounds as macd_summary.json and
            hist_summary.json (they hold growth as 2.31, the screen says 231)
  bars      histogram = MACD - signal; "early" is the rule of gen_hist.py (buy when a bar below zero is higher than the day before,
            sell when a bar above zero is lower than the day before). The two days of it that are named on screen are the first sale and
            the first buy of that rule after the picked cross up.
Price only: no dividends, no fee.
"""
import csv
import json

import numpy as np
from codecraft import signals as S

BEFORE, AFTER = 20, 8
FEE = 0.001                         # each way, as in gen_macd.py

m = S.load_prices("prices.npz")["S&P 500"]
c = m.close
n = len(c)
ema12, ema26 = S.ema(c, 12), S.ema(c, 26)
line, signal = S.macd(c, 12, 26, 9)
hist = line - signal
up, down = S.crosses_above(line, signal), S.crosses_below(line, signal)
hold = S.between(up, down)
buy = np.flatnonzero(hold & ~np.r_[False, hold[:-1]]) + 1          # the close after the cross up
sell = np.flatnonzero(~hold & np.r_[False, hold[:-1]]) + 1         # the close after the cross down
buy, sell = buy[buy < n], sell[sell < n]
k = min(len(buy), len(sell))
ret = c[sell[:k]] / c[buy[:k]] - 1
first = max(i for i in range(k - 1) if ret[i] > 0 and ret[i + 1] <= 0)
lo, hi = buy[first] - 1 - BEFORE, min(n - 1, sell[first + 1] + AFTER)
rows = range(lo, hi + 1)

with open("macd_window.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date", "close", "ema12", "ema26", "macd", "signal", "hist"])
    for i in rows:
        w.writerow([m.day(i), f"{c[i]:.2f}", f"{ema12[i]:.2f}", f"{ema26[i]:.2f}", f"{line[i]:.3f}", f"{signal[i]:.3f}", f"{hist[i]:.3f}"])


def told(i):
    return {"cross_up": m.day(buy[i] - 1), "buy": m.day(buy[i]), "buy_price": round(float(c[buy[i]]), 2),
            "cross_down": m.day(sell[i] - 1), "sell": m.day(sell[i]), "sell_price": round(float(c[sell[i]]), 2),
            "pct": round(float(ret[i] * 100), 1), "trading_days": int(sell[i] - buy[i])}


before = np.r_[np.nan, hist[:-1]]
early = S.between((hist < 0) & (hist > before), (hist > 0) & (hist < before))
start = np.flatnonzero(early & ~np.r_[False, early[:-1]])           # the days the early rule says buy
stop = np.flatnonzero(~early & np.r_[False, early[:-1]])            # the days it says sell
e_in, e_out = start[start + 1 < n] + 1, stop[stop + 1 < n] + 1
e_ret = c[e_out] / c[e_in[:len(e_out)]] - 1
cross = buy[first] - 1
e_sell = int(stop[stop > cross].min())                              # its first sale after the picked cross up
e_buy = int(start[start > e_sell].min())                            # and its first buy after that
flip_down = int(np.flatnonzero(down & (np.arange(n) > e_sell)).min())
flip_up = int(np.flatnonzero(up & (np.arange(n) > e_buy)).min())
widest = int(max(range(buy[first] - 1, sell[first]), key=lambda i: hist[i]))        # the day of the first round the two lines are furthest apart
out = {"market": "S&P 500", "from": m.day(lo), "to": m.day(hi), "trading_days": len(rows), "rounds_of_the_rule": int(k),
       "round_number_of_the_first": int(first + 1), "rounds": {"won": told(first), "lost": told(first + 1)},
       "bars_turn_up": [m.day(i) for i in rows if hist[i] > 0 and hist[i - 1] <= 0], "lines_cross_up": [m.day(i) for i in rows if up[i]],
       "bars_turn_down": [m.day(i) for i in rows if hist[i] < 0 and hist[i - 1] >= 0], "lines_cross_down": [m.day(i) for i in rows if down[i]],
       "lines_furthest_apart": m.day(widest),
       "early": {"sell": m.day(e_sell), "trading_days_before_the_bars_turn_down": flip_down - e_sell,
                 "buy": m.day(e_buy), "trading_days_before_the_bars_turn_up": flip_up - e_buy,
                 "all_buys_in_window": [m.day(i) for i in start if lo <= i <= hi], "all_sells_in_window": [m.day(i) for i in stop if lo <= i <= hi]}}
out["hundred_dollars"] = {"macd": round(float(100 * np.prod(1 + ret))), "macd_after_fee": round(float(100 * np.prod((1 + ret) * (1 - FEE) ** 2))),
                          "hold": round(float(100 * c[sell[k - 1]] / c[buy[0]])), "early_bars": round(float(100 * np.prod(1 + e_ret))), "early_rounds": len(e_ret)}
own = json.load(open("macd_summary.json"))["own_settings"]           # scene 13: the count of markets that passed (macd_summary.json has one yes or no a market)
out["own_settings"] = {"sets_tried": max(v["tried"] for v in own.values()), "markets": len(own), "passed_second_half": sum(v["second_half"]["passed"] for v in own.values())}
json.dump(out, open("macd_window.json", "w"), indent=1)
if __name__ == "__main__":
    print(json.dumps(out, indent=1))
