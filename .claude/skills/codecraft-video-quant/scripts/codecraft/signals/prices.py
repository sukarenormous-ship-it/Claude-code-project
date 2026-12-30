"""Daily prices: download them, keep them in one file, and read them back."""
from __future__ import annotations

import argparse
import json
import subprocess
import time
import urllib.parse
from pathlib import Path
from typing import NamedTuple

import numpy as np


STRETCH, REAL_SHARE = 250, 0.9          # about a year of trading days, and how much of it must be real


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
        if self.volume is None if field == "volume" else self.high is None or self.low is None:
            return None
        real = np.r_[0, np.cumsum(self.volume > 0 if field == "volume" else self.high > self.low)]
        n = min(STRETCH, len(self.close))
        bad = np.flatnonzero(real[n:] - real[:-n] < REAL_SHARE * n)
        start = bad[-1] + 1 if len(bad) else 0
        return self.day(start) if start <= len(self.close) - n else None


KEYS = "tphlv"                          # how the file names each field of a Market, in order


def save_prices(path: Path | str, markets: dict) -> None:
    arrays = {f"{key}{i}": v for i, m in enumerate(markets.values()) for key, v in zip(KEYS, Market(*m)) if v is not None}
    np.savez(path, names=np.array(list(markets)), **arrays)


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


def prices_main(argv: list[str]) -> int:
    """cc prices <episode_dir> "S&P 500=^GSPC" "ทองคำ=GC=F" ..."""
    ap = argparse.ArgumentParser(prog="cc prices", description="Download daily prices from Yahoo Finance into data/prices.npz: close, high, "
                                 "low and volume.")
    ap.add_argument("episode_dir")
    ap.add_argument("market", nargs="+", help='name on screen = Yahoo symbol, e.g. "S&P 500=^GSPC"')
    a = ap.parse_args(argv)
    if bad := [m for m in a.market if "=" not in m]:
        print(f"write each market as name=symbol; not: {', '.join(bad)}")
        return 2
    out, markets = Path(a.episode_dir) / "data" / "prices.npz", {}
    for item in a.market:
        name, symbol = item.split("=", 1)
        try:
            markets[name] = fetch(symbol)
        except (ConnectionError, ValueError, KeyError, TypeError, IndexError) as e:
            print(f"could not get {name} ({symbol}): {e}; nothing was written")
            return 1
        m = markets[name]
        ranges, volume = m.usable_from("high"), m.usable_from("volume")
        print(f"{name}: {len(m.close)} days, {m.day(0)} to {m.day(-1)}; {f'high and low from {ranges}' if ranges else 'no usable high and low'}; "
              f"{f'volume from {volume}' if volume else 'no usable volume'}")
    out.parent.mkdir(parents=True, exist_ok=True)
    save_prices(out, markets)
    print(f"wrote {out}. Keep it out of a public repository: the prices are Yahoo's, only the results are yours.")
    return 0
