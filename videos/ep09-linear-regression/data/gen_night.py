"""Every number the episode states about real prices. Reads prices.npz and open.npz (get_open.py), writes night_summary.json.

Fixed before looking at any result (2026-12-31):
  belief      American shares rose last night, so Thai shares rise this morning (news lines such as "หุ้นไทยเช้านี้บวก 20 จุด ตามดาวโจนส์พุ่งแรง")
  x           last night: the change of the S&P 500 in the one New York session between two Thai trading days
              (a night with no session, or with more than one because Thailand was closed, is left out and counted)
  y           that day: the change of TDEX, the fund that follows the SET50, from its last close to today's close (`whole`),
              cut in two at the opening price: last close to open (`jump`) and open to close (`rest`)
  line        ordinary least squares, y = start + slope * x
  pass mark   the same nights put beside other days, every shift of at least 20 days: fewer than 5 of 100 give a slope as steep
  new data    a line drawn on the first half of the days, judged on the second half against guessing the average of the first half
  first day   the first day from which TDEX has a real opening price (open differs from close on 90% of the days of a year)
Told as tried afterwards: PTT and AOT in place of TDEX; prices instead of changes.
Price only: no dividends, fee or slippage.
"""
import json

import numpy as np

from codecraft import signals as S

SKIP = 20                       # a shift smaller than this still pairs neighbouring weeks


def days(t):
    return t.astype("datetime64[s]").astype("datetime64[D]")


def line(x, y):
    """Least squares: slope, start, and the share of the ups and downs of y that the line accounts for (R squared, %)."""
    slope = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2)
    start = y.mean() - slope * x.mean()
    left = y - start - slope * x
    return slope, start, 100 * (1 - np.sum(left ** 2) / np.sum((y - y.mean()) ** 2)), left


def fit(x, y):
    slope, start, r2, left = line(x, y)
    shifts = range(SKIP, len(x) - SKIP)
    others = np.array([line(np.roll(x, k), y)[0] for k in shifts])
    p = float(np.mean(np.abs(others) >= abs(slope)))
    up, down = x > 0, x < 0
    return {"days": len(x), "slope": round(slope, 3), "start_pct": round(start, 3), "r2_pct": round(r2, 2), "left_sd_pct": round(float(left.std()), 2),
            "others": len(others), "others_as_steep_of_100": round(100 * p), "p": round(p, 4), "steepest_other": round(float(np.abs(others).max()), 3),
            "after_up_pct": round(float(y[up].mean()), 3), "after_down_pct": round(float(y[down].mean()), 3), "any_day_pct": round(float(y.mean()), 3),
            "rose_after_up_pct": round(100 * float(np.mean(y[up] > 0)), 1), "rose_after_down_pct": round(100 * float(np.mean(y[down] > 0)), 1),
            "rose_any_day_pct": round(100 * float(np.mean(y > 0)), 1), "nights_up": int(up.sum()), "nights_down": int(down.sum())}


def new_data(x, y):
    """The line of the first half, used on the second: how much closer it is than always guessing the first half's average (%)."""
    h = len(x) // 2
    slope, start, r2, _ = line(x[:h], y[:h])
    miss, plain = y[h:] - start - slope * x[h:], y[h:] - y[:h].mean()
    return {"first_half_slope": round(slope, 3), "first_half_r2_pct": round(r2, 2), "second_half_slope": round(line(x[h:], y[h:])[0], 3),
            "second_half_r2_of_that_line_pct": round(100 * (1 - np.sum(miss ** 2) / np.sum(plain ** 2)), 2)}


def pairs(us, th_t, th_open, th_close):
    """One row a Thai day: the night before it (%), then the whole day, the jump at the open and the rest (%)."""
    ud, uc, td = days(us.time), us.close, days(th_t)
    rows, none, many = [], 0, 0
    for i in range(1, len(td)):
        a, b = np.searchsorted(ud, td[i - 1]) - 1, np.searchsorted(ud, td[i]) - 1        # last American day before each Thai day
        if b - a != 1:
            none, many = none + (b == a), many + (b - a > 1)
            continue
        rows.append((i, 100 * (uc[b] / uc[a] - 1), 100 * (th_close[i] / th_close[i - 1] - 1), 100 * (th_open[i] / th_close[i - 1] - 1),
                     100 * (th_close[i] / th_open[i] - 1)))
    r = np.array(rows)
    return r[:, 0].astype(int), r[:, 1], {"whole": r[:, 2], "jump": r[:, 3], "rest": r[:, 4]}, int(none), int(many)


def first_real_open(o, c, n=250, share=0.9):
    """The first day after which a year of days has an opening price of its own."""
    real = np.r_[0, np.cumsum(np.isfinite(o) & (o != c))]
    for i in range(len(c) - n):
        if real[i + n] - real[i] >= share * n:
            return i
    raise ValueError("no year with real opening prices")


def one_market(us, name, opens):
    t, o, c = (opens[f"{k}_{name}"] for k in "toc")
    k = first_real_open(o, c)
    t, o, c = t[k:], o[k:], c[k:]
    at, x, ys, none, many = pairs(us, t, o, c)
    out = {"from": str(days(t)[at[0]]), "to": str(days(t)[at[-1]]), "nights_without_a_session": none, "nights_with_several": many}
    return out | {k: fit(x, y) | new_data(x, y) for k, y in ys.items()}


def stall():
    """The drinks stall that explains the line: made-up numbers, small enough to work out by hand."""
    heat, cups = np.array([31., 32, 33, 34, 35]), np.array([42., 42, 50, 56, 60])
    slope, start, r2, _ = line(heat, cups)
    return {"heat": heat.tolist(), "cups": cups.tolist(), "slope": round(slope, 2), "start": round(start, 2), "r2_pct": round(r2, 1)}


def main():
    prices = S.load_prices("prices.npz")
    us, opens = prices["S&P 500"], np.load("open.npz")
    result = {name: one_market(us, name, opens) for name in ("TDEX", "PTT", "AOT")}
    result["stall"] = stall()
    json.dump(result, open("night_summary.json", "w"), ensure_ascii=False, indent=1)


main()
