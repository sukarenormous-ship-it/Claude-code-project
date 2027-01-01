"""Indicators: one value per day, worked out from that day and the days before it."""
from __future__ import annotations

import numpy as np


# ---- indicators: one value per day, NaN until there is enough history ----

def _windows(x: np.ndarray, n: int) -> np.ndarray:
    """One row per day: that day and the n - 1 before it. Early days hold NaN, so whatever is worked out from them is NaN."""
    return np.lib.stride_tricks.sliding_window_view(np.r_[np.full(n - 1, np.nan), x], n)


def sma(price: np.ndarray, n: int) -> np.ndarray:
    return _windows(price, n).mean(axis=1)


def ema(price: np.ndarray, n: int) -> np.ndarray:
    """Exponential average, started from the plain average of the first n values, as charting sites draw it."""
    out, start = np.full(len(price), np.nan), int(np.isnan(price).sum())            # another indicator's empty start is skipped
    if start + n <= len(price):
        out[start + n - 1] = price[start:start + n].mean()
    for i in range(start + n, len(price)):
        out[i] = out[i - 1] + (price[i] - out[i - 1]) * 2 / (n + 1)
    return out


def macd(price: np.ndarray, fast: int = 12, slow: int = 26, signal: int = 9) -> tuple[np.ndarray, np.ndarray]:
    """(line, signal line)"""
    line = ema(price, fast) - ema(price, slow)
    return line, ema(line, signal)


def bollinger(price: np.ndarray, n: int = 20, width: float = 2) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(middle, upper, lower)"""
    middle, dev = sma(price, n), _windows(price, n).std(axis=1)
    return middle, middle + width * dev, middle - width * dev


def stochastic(high: np.ndarray, low: np.ndarray, close: np.ndarray, n: int = 14, smooth: int = 3) -> tuple[np.ndarray, np.ndarray]:
    """(K, D): where the close sits between the lowest low and the highest high of n days, 0-100, then averaged once more."""
    top, bottom = _windows(high, n).max(axis=1), _windows(low, n).min(axis=1)
    span = top - bottom
    raw = np.where(span == 0, 50.0, 100 * (close - bottom) / np.where(span == 0, 1, span))
    k = sma(raw, smooth)
    return k, sma(k, smooth)


def rsi(price: np.ndarray, n: int = 14) -> np.ndarray:
    """RSI with Wilder's smoothing, as charting sites draw it."""
    change = np.diff(price)
    up, down = np.maximum(change, 0), np.maximum(-change, 0)
    gain, loss, out = up[:n].mean(), down[:n].mean(), np.full(len(price), np.nan)
    for i in range(n, len(change) + 1):
        if i > n:
            gain, loss = (gain * (n - 1) + up[i - 1]) / n, (loss * (n - 1) + down[i - 1]) / n
        out[i] = 100 * gain / (gain + loss) if gain + loss else 50
    return out


# ---- signals: True on the day the thing happens ----

def _first(day: np.ndarray) -> np.ndarray:
    return day & ~np.r_[False, day[:-1]]


def _before(x: np.ndarray, n: int) -> np.ndarray:
    """One row per day: the n days before it, today left out."""
    return _windows(np.r_[np.nan, x[:-1]], n)


def new_high(price: np.ndarray, n: int) -> np.ndarray:
    """The close breaks above every close of the n days before it. A run of new highs counts once, on its first day."""
    return _first(price > _before(price, n).max(axis=1))


def new_low(price: np.ndarray, n: int) -> np.ndarray:
    return _first(price < _before(price, n).min(axis=1))


def unusual_volume(volume: np.ndarray, n: int = 20, times: float = 2) -> np.ndarray:
    """Volume more than `times` the average of the n days before it."""
    usual = _before(volume, n).mean(axis=1)
    return (usual > 0) & (volume > times * usual)


def between(buy: np.ndarray, sell: np.ndarray) -> np.ndarray:
    """The days a rule with an exit is in the market: from the buy signal until the day before the sell signal."""
    out, inside = np.zeros(len(buy), bool), False
    for i in range(len(buy)):
        inside = (inside or bool(buy[i])) and not sell[i]
        out[i] = inside
    return out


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
