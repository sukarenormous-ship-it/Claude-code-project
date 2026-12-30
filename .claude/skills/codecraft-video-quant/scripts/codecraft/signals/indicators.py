"""Indicators: one value per day, worked out from that day and the days before it."""
from __future__ import annotations

import numpy as np


# ---- indicators: one value per day, NaN (or 50 for RSI) until there is enough history ----

def sma(price: np.ndarray, n: int) -> np.ndarray:
    total, out = np.cumsum(np.r_[0.0, price]), np.full(len(price), np.nan)
    out[n - 1:] = (total[n:] - total[:-n]) / n
    return out


def rsi(price: np.ndarray, n: int = 14) -> np.ndarray:
    """RSI with Wilder's smoothing, as charting sites draw it."""
    change = np.diff(price)
    up, down = np.maximum(change, 0), np.maximum(-change, 0)
    gain, loss, out = up[:n].mean(), down[:n].mean(), np.full(len(price), 50.0)
    for i in range(n, len(change) + 1):
        if i > n:
            gain, loss = (gain * (n - 1) + up[i - 1]) / n, (loss * (n - 1) + down[i - 1]) / n
        out[i] = 100 * gain / (gain + loss) if gain + loss else 50
    return out


# ---- signals: True on the day the thing happens ----

def crosses_above(x: np.ndarray, level) -> np.ndarray:
    """x moves from at or below `level` (a number or another line) to above it."""
    level, out = np.broadcast_to(np.asarray(level, float), len(x)), np.zeros(len(x), bool)
    out[1:] = (x[1:] > level[1:]) & (x[:-1] <= level[:-1])
    return out


def crosses_below(x: np.ndarray, level) -> np.ndarray:
    level, out = np.broadcast_to(np.asarray(level, float), len(x)), np.zeros(len(x), bool)
    out[1:] = (x[1:] < level[1:]) & (x[:-1] >= level[:-1])
    return out


def divergence(price: np.ndarray, osc: np.ndarray, kind: str, width: int = 5, within: int = 60, start: float = 60) -> np.ndarray:
    """bearish: two price peaks within `within` days, the second higher but with a lower oscillator, the first with the oscillator
    at `start` or more. bullish: the mirror image at lows (first oscillator at 100 - start or less). A peak is the highest
    close within `width` days on each side, so the signal is dated `width` days later, when the peak is first known."""
    if kind not in ("bearish", "bullish"):
        raise ValueError(f"kind must be bearish or bullish, not {kind!r}")
    p, r = (price, osc) if kind == "bearish" else (-price, 100 - osc)
    out, last = np.zeros(len(p), bool), None
    for i in range(width, len(p) - width):
        if p[i] == p[i - width:i + width + 1].max():
            if last is not None and i - last <= within and p[i] > p[last] and r[i] < r[last] and r[last] >= start:
                out[i + width] = True
            last = i
    return out
