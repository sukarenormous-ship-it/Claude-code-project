"""Does a signal beat an ordinary day?

The signal is known at a day's close, so the trade starts at the NEXT close and is held `days` trading
days. The average change after a signal is compared with the average over every day of the same market. Then the whole pattern of
signals is slid to every other position in the history (which keeps signals that come in clusters together), and
`p` is the share of positions that do at least as well. There are no random numbers, so a rerun gives the same answer.
`up_p` asks the same about how often the price went up. The average decides `passed`; when the two disagree, tell the viewer both.
A placing that does exactly as well counts as "at least as well", so a signal that every placing repeats (one on every day) is no find.
Changes are price only: no dividends, fee or slippage. Decide the rule, the holding time and the markets before looking at any
result, and report every one that was tried.
"""
from __future__ import annotations

import numpy as np

from .prices import sound

PASS_BELOW = 0.05
LEAST_OTHERS = round(1 / PASS_BELOW)        # with fewer other placings, being the best of them is not rare yet
TIE = 1e-9                                  # two sums of the same days differ in their last digits; no two real results are this close


def counted(signal: np.ndarray, prices: int, days: int, among: np.ndarray | None = None) -> np.ndarray:
    """For each day that counts (a trade from it can still end, and `among` allows it): did the signal happen?"""
    for name, marks in (("the signal", signal), ("among", among)):
        if marks is not None and len(marks) != prices:
            raise ValueError(f"{name} has {len(marks)} days and the prices {prices}: a mark must stand beside its own day")
    n = max(0, prices - days - 1)
    hit = np.asarray(signal[:n], bool)
    return hit if among is None else hit[np.asarray(among[:n], bool)]


def shown(p: float) -> float:
    """p to 4 digits, or as many more as it takes to stay on its own side of the pass mark: 0.04995 is below 0.05, and 0.05 is not."""
    return next(r for digits in range(4, 18) if ((r := round(p, digits)) < PASS_BELOW) == (p < PASS_BELOW))


def after(signal: np.ndarray, price: np.ndarray, days: int, expect: str, among: np.ndarray | None = None) -> dict:
    """What happened in the `days` trading days after each signal, against ordinary days and against chance.

    expect: "up" when the signal should be followed by better changes than usual, "down" when by worse ones.
    among: only these days count, for the signals and for the ordinary days (e.g. days in an uptrend, or a later half).
    """
    if expect not in ("up", "down"):
        raise ValueError(f'expect must be "up" or "down", not {expect!r}')
    sound("price", price)
    hit = counted(signal, len(price), days, among)
    count = int(hit.sum())
    if len(hit) <= LEAST_OTHERS:
        raise ValueError(f"too few days: {len(hit)} count, and a comparison needs more than {LEAST_OTHERS}")
    if not count:
        raise ValueError("the signal never happens in these days, so there is nothing to compare")
    later = (price[1 + days:] / price[1:-days] - 1) * 100
    if among is not None:
        later = later[np.asarray(among[:len(later)], bool)]
    real, sign = later[hit].mean(), 1 if expect == "up" else -1
    moved = np.fft.irfft(np.fft.rfft(later) * np.conj(np.fft.rfft(hit.astype(float))), len(later))[1:] / count
    p = float((sign * moved >= sign * real - TIE).mean())
    up = (later > 0).astype(float)                      # the same question about how often it went up
    ups = np.fft.irfft(np.fft.rfft(up) * np.conj(np.fft.rfft(hit.astype(float))), len(later))[1:].round()
    up_p = float((sign * ups >= sign * up[hit].sum()).mean())
    return {"signals": count, "after_pct": round(float(real), 3), "normal_pct": round(float(later.mean()), 3),
            "after_median_pct": round(float(np.median(later[hit])), 3), "normal_median_pct": round(float(np.median(later)), 3),
            "up_share_pct": round(float((later[hit] > 0).mean() * 100), 1),
            "normal_up_share_pct": round(float((later > 0).mean() * 100), 1),
            "days": days, "p": shown(p), "others": len(moved), "others_as_good_of_100": round(p * 100),
            "up_p": round(up_p, 4), "others_up_as_often_of_100": round(up_p * 100), "passed": p < PASS_BELOW}


def totals(results) -> dict:
    """How many tests passed, and how many would pass by luck alone if no signal did anything."""
    results = list(results)
    return {"tests": len(results), "passed": sum(r["passed"] for r in results), "expected_by_chance": round(len(results) * PASS_BELOW, 2)}
