"""How far does one thing move with another? The straight line that lies closest to all the points (ordinary least squares).

`follows` asks whether the line is luck the way chance.py does for a signal: every x is put beside the y of another day (all of x slid along
the history by at least `skip` days), a line is drawn for each such wrong pairing, and `p` is the share of them at least as steep. There are no
random numbers. It then draws the line on the first half and judges it on the second, against always guessing the first half's average.
Give it changes in %, not prices: two prices that both grow lie close to a line though neither has to do with the other.
"""
from __future__ import annotations

from typing import NamedTuple

import numpy as np

from .chance import LEAST_OTHERS, PASS_BELOW, TIE, shown
from .prices import Market, sound


class Line(NamedTuple):
    slope: float                # x one higher: y this much higher, on average
    start: float                # y where x is 0
    r2_pct: float | None        # the share of the ups and downs of y that the line accounts for (R squared); None when y has none
    left: np.ndarray            # each y less what the line says


def line(x: np.ndarray, y: np.ndarray) -> Line:
    for name, values in (("x", x), ("y", y)):
        sound(name, values, above=-np.inf)
    if np.ptp(x) == 0:
        raise ValueError("x never moves, so there is no line to draw")
    dx, dy = x - x.mean(), y - y.mean()
    slope = np.sum(dx * dy) / np.sum(dx ** 2)
    left = dy - slope * dx
    r2 = float(100 * (1 - np.sum(left ** 2) / np.sum(dy ** 2))) if np.ptp(y) else None
    return Line(float(slope), float(y.mean() - slope * x.mean()), r2, left)


def mean(values: np.ndarray, digits: int) -> float | None:
    return round(float(values.mean()), digits) if len(values) else None


def follows(x: np.ndarray, y: np.ndarray, skip: int = 20) -> dict:
    """The line of y on x with what it is compared with. x and y: changes in %, one pair a day, in the order of the days.
    A half that cannot have a line gives None, and `x_never_moves_in` names it; what is said of the whole stands."""
    if len(x) != len(y):
        raise ValueError(f"x and y must have as many days as each other, not {len(x)} and {len(y)}")
    if len(x) < 2 * skip + LEAST_OTHERS:
        raise ValueError(f"{len(x)} days are too few: shifted by {skip} or more, {LEAST_OTHERS} wrong pairings are the least to compare with")
    slope, start, r2, _ = line(x, y)
    if r2 is None:
        raise ValueError("y never moves, so there is nothing to account for")
    dx, dy = x - x.mean(), y - y.mean()
    every = np.fft.irfft(np.conj(np.fft.rfft(dx)) * np.fft.rfft(dy), len(x)) / np.sum(dx ** 2)          # slope with x moved 0, 1, 2 ... days on
    others = np.abs(every[skip:len(x) - skip])
    p, half, when = float(np.mean(others >= abs(slope) - TIE)), len(x) // 2, {"up": x > 0, "down": x < 0}
    first, second = (line(x[part], y[part]) if np.ptp(x[part]) else None for part in (slice(half), slice(half, None)))
    still = [name for name, own in (("first_half", first), ("second_half", second)) if own is None]
    plain, judged = y[half:] - y[:half].mean(), None
    if first and np.abs(plain).max() > TIE:                             # always guessing the first half's average is not right every time
        judged = round(float(100 * (1 - np.sum((y[half:] - first.start - first.slope * x[half:]) ** 2) / np.sum(plain ** 2))), 2)
    return {"days": len(x), "slope": round(slope, 3), "start_pct": round(start, 3), "r2_pct": round(r2, 2),
            "others": len(others), "p": shown(p), "others_as_steep_of_100": round(100 * p), "steepest_other": round(float(others.max()), 3),
            "passed": p < PASS_BELOW,
            "first_half_slope": round(first.slope, 3) if first else None, "second_half_slope": round(second.slope, 3) if second else None,
            "first_half_line_on_second_r2_pct": judged, **({"x_never_moves_in": still} if still else {}),
            **{f"after_{k}_pct": mean(y[days], 3) for k, days in when.items()},
            **{f"rose_after_{k}_pct": mean(100.0 * (y[days] > 0), 1) for k, days in when.items()},
            "any_day_pct": mean(y, 3), "rose_any_day_pct": mean(100.0 * (y > 0), 1)}


def last_night(day: Market, night: Market) -> tuple[np.ndarray, np.ndarray, dict]:
    """What a market that trades while the other sleeps did in the one session between two of the other's days (New York before Bangkok).

    Returns the places in `day` that have such a night, the change of `night` in it (%), and how many days were left out: no session, or several."""
    sound("the closes of the night", night.close, day=night.day)
    d, n = (m.time.astype("datetime64[s]").astype("datetime64[D]") for m in (day, night))
    last = np.searchsorted(n, d) - 1                    # the last session before each day
    between = np.diff(last)
    at = np.flatnonzero((between == 1) & (last[:-1] >= 0)) + 1
    change = 100 * (night.close[last[at]] / night.close[last[at] - 1] - 1)
    return at, change, {"none": int(np.sum(between == 0)), "several": int(np.sum(between > 1))}
