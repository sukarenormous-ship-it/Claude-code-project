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


class Market(NamedTuple):
    time: np.ndarray            # seconds since 1970, one per trading day
    close: np.ndarray

    def day(self, i: int) -> str:
        return str(np.datetime64(int(self.time[i]), "s").astype("datetime64[D]"))


def save_prices(path: Path | str, markets: dict) -> None:
    arrays = {k: v for i, (t, c) in enumerate(markets.values()) for k, v in ((f"t{i}", t), (f"p{i}", c))}
    np.savez(path, names=np.array(list(markets)), **arrays)


def load_prices(path: Path | str) -> dict[str, Market]:
    with np.load(path) as z:
        return {str(name): Market(z[f"t{i}"], z[f"p{i}"]) for i, name in enumerate(z["names"])}


def _get(url: str) -> bytes:
    r = subprocess.run(["curl", "-sS", "--fail", "-m", "40", "-A", "Mozilla/5.0", url], capture_output=True)
    if r.returncode:
        raise ConnectionError(r.stderr.decode(errors="replace").strip()[-200:])
    return r.stdout


def fetch(symbol: str) -> tuple[np.ndarray, np.ndarray]:
    """Every daily close Yahoo Finance has for a symbol, up to now: (time, close)."""
    raw = _get(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}"
               f"?period1=0&period2={int(time.time())}&interval=1d")
    found = json.loads(raw)["chart"]["result"][0]
    t = np.array(found["timestamp"])
    close = np.array([np.nan if c is None else c for c in found["indicators"]["quote"][0]["close"]], float)
    good = np.isfinite(close) & (close > 0)
    return t[good], close[good]


def prices_main(argv: list[str]) -> int:
    """cc prices <episode_dir> "S&P 500=^GSPC" "ทองคำ=GC=F" ..."""
    ap = argparse.ArgumentParser(prog="cc prices", description="Download daily closes from Yahoo Finance into data/prices.npz.")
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
        m = Market(*markets[name])
        print(f"{name}: {len(m.close)} days, {m.day(0)} to {m.day(-1)}")
    out.parent.mkdir(parents=True, exist_ok=True)
    save_prices(out, markets)
    print(f"wrote {out}. Keep it out of a public repository: the prices are Yahoo's, only the results are yours.")
    return 0
