"""Daily prices: one market from the feed, and the file that holds several. What is kept between episodes: store.py."""
from __future__ import annotations

import json
import subprocess
import time
import urllib.parse
from pathlib import Path
from typing import NamedTuple

import numpy as np

from ..files import part_path, publish

STRETCH, REAL_SHARE = 250, 0.9          # about a year of trading days, and how much of it must be real


def sound(what: str, values: np.ndarray, above: float = 0.0, day=None) -> None:
    """Stops at a value that is not a number above `above` and names it. It is not left out: without that day every later trade would be held
    longer than the rule says, and one NaN makes an average NaN and every comparison with it false."""
    values = np.asarray(values, float)
    bad = np.flatnonzero(~(np.isfinite(values) & (values > above)))
    if len(bad):
        raise ValueError(f"{what}: {len(bad)} of {len(values)} {'is' if len(bad) == 1 else 'are'} not a number{' above 0' if above == 0 else ''}, the first "
                         f"{values[bad[0]]} {f'on {day(bad[0])}' if day else f'at place {bad[0]}'}; put the data right before working out the rule")


class Market(NamedTuple):
    time: np.ndarray            # seconds since 1970, one per trading day
    close: np.ndarray
    high: np.ndarray | None = None
    low: np.ndarray | None = None
    volume: np.ndarray | None = None

    def day(self, i: int) -> str:
        return str(np.datetime64(int(self.time[i]), "s").astype("datetime64[D]"))

    def usable_from(self, field: str) -> str | None:
        """The first day after which every year-long stretch has real highs and lows, or volume; None when there is none.
        Old records often copy the close into the high and the low, and leave volume at 0."""
        if field not in ("high", "low", "volume"):
            raise ValueError(f"asks about high, low or volume, not {field!r}")
        if not len(self.close) or (self.volume is None if field == "volume" else self.high is None or self.low is None):
            return None
        real = np.r_[0, np.cumsum(self.volume > 0 if field == "volume" else self.high > self.low)]
        n = min(STRETCH, len(self.close))
        bad = np.flatnonzero(real[n:] - real[:-n] < REAL_SHARE * n)
        start = bad[-1] + 1 if len(bad) else 0
        return self.day(start) if start <= len(self.close) - n else None

    def stuck(self, days: int = 10) -> list[tuple[str, str]]:
        """Stretches where the close is the same `days` days running or more, first and last day of each. Real shares have stood still
        for 8 days; a feed with nothing to give has repeated one price for two years."""
        turn = np.flatnonzero(np.r_[True, np.diff(self.close) != 0, True])
        return [(self.day(a), self.day(b - 1)) for a, b in zip(turn, turn[1:]) if b - a >= days]


KEYS = "tphlv"                          # how the file names each field of a Market, in order


def save_prices(path: Path | str, markets: dict, **also) -> None:
    arrays = {f"{key}{i}": v for i, m in enumerate(markets.values()) for key, v in zip(KEYS, Market(*m)) if v is not None}
    path = Path(path)
    with open(part_path(path), "wb") as f:
        np.savez(f, names=np.array(list(markets)), **arrays, **also)
    publish(part_path(path), path)


def load_prices(path: Path | str) -> dict[str, Market]:
    with np.load(path) as z:
        return {str(name): Market(*(z[f"{key}{i}"] if f"{key}{i}" in z else None for key in KEYS)) for i, name in enumerate(z["names"])}


def _get(url: str) -> bytes:
    r = subprocess.run(["curl", "-sS", "--fail", "-m", "40", "-A", "Mozilla/5.0", url], capture_output=True)
    if r.returncode:
        raise ConnectionError(r.stderr.decode(errors="replace").strip()[-200:])
    return r.stdout


def fetch(symbol: str) -> Market:
    """Every trading day Yahoo Finance has for a symbol, up to now. A day without a close is left out; a day without a
    high or low gets the close for both, and one without volume gets 0, so `usable_from` can see them."""
    raw = _get(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}"
               f"?period1=0&period2={int(time.time())}&interval=1d")
    found = json.loads(raw)["chart"]["result"][0]
    quote = found["indicators"]["quote"][0]
    close, high, low, volume = (np.array([np.nan if v is None else v for v in quote[k]], float) if k in quote else None
                                for k in ("close", "high", "low", "volume"))
    good = np.isfinite(close) & (close > 0)
    high, low = (None if x is None else np.where(np.isfinite(x), x, close)[good] for x in (high, low))
    return Market(np.array(found["timestamp"])[good], close[good], high, low, None if volume is None else np.nan_to_num(volume)[good])
