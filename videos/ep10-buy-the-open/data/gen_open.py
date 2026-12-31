"""Every number the episode states. Reads prices.npz and open.npz (get_open.py), writes open_summary.json.

Fixed before looking at any result (2026-12-31):
  belief      American shares rose last night, so buy Thai shares when the market opens: they will rise after them
  x           last night: the change of the S&P 500 in the one New York session between two Thai trading days (other nights left out and counted)
  y           the day of TDEX cut in two at the opening price: last close to open (`jump`), which nobody who buys at the open gets, and open to close
              (`rest`), which they do; and the two together (`whole`, the number of ep09)
  pass mark   the same nights put beside other days, every shift of at least 20 days: fewer than 5 of 100 give a slope as steep
  first day   the first day from which the market has a real opening price (open differs from close on 90% of the days of a year)
Tried afterwards, and told as such: PTT and AOT; and the trade itself, bought at the open and sold at the close on every day after a night that rose
(`buy_open.rose`), and only after a night that rose 1% or more (`buy_open.rose_1`), against the same trade on any day.
Price only: no dividends, fee or slippage.
"""
import json

import numpy as np

from codecraft import signals as S


def first_real_open(o, c, n=250, share=0.9):
    """The first day after which a year of days has an opening price of its own."""
    real = np.r_[0, np.cumsum(np.isfinite(o) & (o != c))]
    for i in range(len(c) - n):
        if real[i + n] - real[i] >= share * n:
            return i
    raise ValueError("no year with real opening prices")


def trade(night, rest, jump, least, skip=20):
    """Buy at the open and sell at the close on the days after a night that rose by `least` % or more."""
    hit = night > 0 if least == 0 else night >= least
    others = np.array([rest[np.roll(hit, k)].mean() for k in range(skip, len(hit) - skip)])
    half = len(hit) // 2
    return {"trades": int(hit.sum()), "average_pct": round(float(rest[hit].mean()), 3), "any_day_pct": round(float(rest.mean()), 3),
            "rose_pct": round(100 * float(np.mean(rest[hit] > 0)), 1), "jump_before_pct": round(float(jump[hit].mean()), 3),
            "others_as_good_of_100": round(100 * float(np.mean(others >= rest[hit].mean())), 1),
            "first_half_pct": round(float(rest[:half][hit[:half]].mean()), 3), "second_half_pct": round(float(rest[half:][hit[half:]].mean()), 3)}


us, opens, out = S.load_prices("prices.npz")["S&P 500"], np.load("open.npz"), {}
for name in ("TDEX", "PTT", "AOT"):
    t, o, c = (opens[f"{k}_{name}"] for k in "toc")
    k = first_real_open(o, c)
    market, o = S.Market(t[k:], c[k:]), o[k:]
    at, night, left_out = S.last_night(market, us)
    before, start, end = market.close[at - 1], o[at], market.close[at]
    jump, rest = 100 * (start / before - 1), 100 * (end / start - 1)
    out[name] = {"from": market.day(at[0]), "to": market.day(at[-1]), "nights_left_out": left_out, "whole": S.follows(night, 100 * (end / before - 1)),
                 "jump": S.follows(night, jump), "rest": S.follows(night, rest),
                 "buy_open": {"rose": trade(night, rest, jump, 0), "rose_1": trade(night, rest, jump, 1)}}
json.dump(out, open("open_summary.json", "w"), ensure_ascii=False, indent=1)
