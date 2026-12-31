"""Every number the episode states. Reads prices.npz, writes night_summary.json.

Fixed before looking at any result (2026-12-31):
  belief      American shares rose last night, so Thai shares rise today (news lines such as "หุ้นไทยเช้านี้บวก 20 จุด ตามดาวโจนส์พุ่งแรง")
  x           last night: the change of the S&P 500 in the one New York session between two Thai trading days
              (a night with no session, or with more than one because Thailand was closed, is left out and counted)
  y           that day: the change of TDEX, the fund that follows the SET50, from its last close to today's close
  line        ordinary least squares, y = start + slope * x
  pass mark   the same nights put beside other days, every shift of at least 20 days: fewer than 5 of 100 give a slope as steep
  new data    a line drawn on the first half of the days, judged on the second half against guessing the average of the first half
  first day   9 Dec 2008, the first day from which Yahoo has real opening prices of TDEX, so that this episode and the next (ep11, which cuts the
              day in two at the opening price) cover the same years; ep11 has 3 days fewer, days whose opening price is missing
Price only: no dividends, fee or slippage.
"""
import json

import numpy as np

from codecraft import signals as S

FIRST = np.datetime64("2008-12-08")             # the day before: its close is the first one a change starts from


def stall():
    """The drinks stall that explains the line: made-up numbers, small enough to work out by hand."""
    heat, cups = np.array([31., 32, 33, 34, 35]), np.array([42., 42, 50, 56, 60])
    line = S.line(heat, cups)
    return {"heat": heat.tolist(), "cups": cups.tolist(), "on_the_line": (cups - line.left).round(1).tolist(), "left": line.left.round(1).tolist(),
            "squares": float(round(np.sum(line.left ** 2), 1)),
            "same_guess_every_day": {"cups": float(cups.mean()), "squares": float(np.sum((cups - cups.mean()) ** 2))}, "slope": round(line.slope, 2), "start": round(line.start, 2), "r2_pct": round(line.r2_pct, 1)}


prices = S.load_prices("prices.npz")
keep = prices["TDEX"].time.astype("datetime64[s]") >= FIRST
tdex = S.Market(*(v[keep] for v in prices["TDEX"]))
at, night, left_out = S.last_night(tdex, prices["S&P 500"])
day = 100 * (tdex.close[at] / tdex.close[at - 1] - 1)
out = {"from": tdex.day(at[0]), "to": tdex.day(at[-1]), "nights_left_out": left_out, "whole": S.follows(night, day), "stall": stall()}
json.dump(out, open("night_summary.json", "w"), ensure_ascii=False, indent=1)
