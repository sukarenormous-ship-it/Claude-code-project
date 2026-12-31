"""How far does one thing move with another? The straight line that lies closest to all the points (ordinary least squares).

`follows` asks whether the line is luck the way chance.py does for a signal: every x is put beside the y of another day (all of x slid along
the history by at least `skip` days), a line is drawn for each such wrong pairing, and `p` is the share of them at least as steep. There are no
random numbers. It then draws the line on the first half and judges it on the second, against always guessing the first half's average.
Give it changes in %, not prices: two prices that both grow lie close to a line though neither has to do with the other.
"""
from __future__ import annotations

from typing import NamedTuple

import numpy as np

from .chance import LEAST_OTHERS, PASS_BELOW, TIE
from .prices import Market


class Line(NamedTuple):
    slope: float                # x one higher: y this much higher, on average
    start: float                # y where x is 0
    r2_pct: float               # the share of the ups and downs of y that the line accounts for (R squared)
    left: np.ndarray            # each y less what the line says


def line(x: np.ndarray, y: np.ndarray) -> Line:
    dx, dy = x - x.mean(), y - y.mean()
    slope = np.sum(dx * dy) / np.sum(dx ** 2)
    left = dy - slope * dx
    return Line(float(slope), float(y.mean() - slope * x.mean()), float(100 * (1 - np.sum(left ** 2) / np.sum(dy ** 2))), left)


def mean(values: np.ndarray, digits: int) -> float | None:
    return round(float(values.mean()), digits) if len(values) else None


def follows(x: np.ndarray, y: np.ndarray, skip: int = 20) -> dict:
    """The line of y on x with what it is compared with. x and y: changes in %, one pair a day, in the order of the days."""
    if len(x) != len(y):
        raise ValueError(f"x and y must have as many days as each other, not {len(x)} and {len(y)}")
    if len(x) < 2 * skip + LEAST_OTHERS:
        raise ValueError(f"{len(x)} days are too few: shifted by {skip} or more, {LEAST_OTHERS} wrong pairings are the least to compare with")
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        raise ValueError("one of the two never moves, so there is no line to draw")
    slope, start, r2, _ = line(x, y)
    dx, dy = x - x.mean(), y - y.mean()
    every = np.fft.irfft(np.conj(np.fft.rfft(dx)) * np.fft.rfft(dy), len(x)) / np.sum(dx ** 2)          # slope with x moved 0, 1, 2 ... days on
    others = np.abs(every[skip:len(x) - skip])
    p, half, when = float(np.mean(others >= abs(slope) - TIE)), len(x) // 2, {"up": x > 0, "down": x < 0}
    first, second = line(x[:half], y[:half]), line(x[half:], y[half:])
    miss, plain = y[half:] - first.start - first.slope * x[half:], y[half:] - y[:half].mean()
    return {"days": len(x), "slope": round(slope, 3), "start_pct": round(start, 3), "r2_pct": round(r2, 2),
            "others": len(others), "p": round(p, 4), "others_as_steep_of_100": round(100 * p), "steepest_other": round(float(others.max()), 3),
            "passed": round(p, 4) < PASS_BELOW,
            "first_half_slope": round(first.slope, 3), "second_half_slope": round(second.slope, 3),
            "first_half_line_on_second_r2_pct": round(float(100 * (1 - np.sum(miss ** 2) / np.sum(plain ** 2))), 2),
            **{f"after_{k}_pct": mean(y[days], 3) for k, days in when.items()},
            **{f"rose_after_{k}_pct": mean(100.0 * (y[days] > 0), 1) for k, days in when.items()},
            "any_day_pct": mean(y, 3), "rose_any_day_pct": mean(100.0 * (y > 0), 1)}


def last_night(day: Market, night: Market) -> tuple[np.ndarray, np.ndarray, dict]:
    """What a market that trades while the other sleeps did in the one session between two of the other's days (New York before Bangkok).

    Returns the places in `day` that have such a night, the change of `night` in it (%), and how many days were left out: no session, or several."""
    d, n = (m.time.astype("datetime64[s]").astype("datetime64[D]") for m in (day, night))
    last = np.searchsorted(n, d) - 1                    # the last session before each day
    between = np.diff(last)
    at = np.flatnonzero((between == 1) & (last[:-1] >= 0)) + 1
    change = 100 * (night.close[last[at]] / night.close[last[at] - 1] - 1)
    return at, change, {"none": int(np.sum(between == 0)), "several": int(np.sum(between > 1))}
