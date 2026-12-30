"""Does a chart signal beat an ordinary day? The one test every technical-analysis episode uses.

An episode's data script writes only its own rule; the rest is here:

    from codecraft import signals as S
    prices = S.load_prices("prices.npz")                        # made by: cc prices <episode_dir> "S&P 500=^GSPC" ...
    results = {}
    for name, m in prices.items():
        signal = S.crosses_below(S.rsi(m.close, 14), 30)
        results[name] = {"from": m.day(0), "to": m.day(-1), **S.after(signal, m.close, days=20, expect="up")}
    summary = {"assets": results, "totals": S.totals(results.values())}

How the test works. The signal is known at a day's close, so the trade starts at the NEXT close and is held `days` trading
days. The average change after a signal is compared with the average over every day of the same market. Then the whole pattern of
signals is slid to every other position in the history (which keeps signals that come in clusters together), and
`p` is the share of positions that do at least as well. There are no random numbers, so a rerun gives the same answer.
Changes are price only: no dividends, fee or slippage. Decide the rule, the holding time and the markets before looking at any
result, and report every one that was tried.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import time
import urllib.parse
from pathlib import Path
from typing import NamedTuple

import numpy as np

PASS_BELOW = 0.05


class Market(NamedTuple):
    time: np.ndarray            # seconds since 1970, one per trading day
    close: np.ndarray

    def day(self, i: int) -> str:
        return str(np.datetime64(int(self.time[i]), "s").astype("datetime64[D]"))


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


# ---- the test ----

def after(signal: np.ndarray, price: np.ndarray, days: int, expect: str, among: np.ndarray | None = None) -> dict:
    """What happened in the `days` trading days after each signal, against ordinary days and against chance.

    expect: "up" when the signal should be followed by better changes than usual, "down" when by worse ones.
    among: only these days count, for the signals and for the ordinary days (e.g. days in an uptrend, or a later half).
    """
    if expect not in ("up", "down"):
        raise ValueError(f'expect must be "up" or "down", not {expect!r}')
    n = len(price) - days - 1
    later, hit = (price[1 + days:] / price[1:-days] - 1) * 100, np.asarray(signal[:n], bool)
    if among is not None:
        later, hit = later[among[:n]], hit[among[:n]]
    count = int(hit.sum())
    if not count:
        raise ValueError("the signal never happens in these days, so there is nothing to compare")
    real, sign = later[hit].mean(), 1 if expect == "up" else -1
    moved = np.fft.irfft(np.fft.rfft(later) * np.conj(np.fft.rfft(hit.astype(float))), len(later))[1:] / count
    p = float((sign * moved >= sign * real).mean())
    return {"signals": count, "after_pct": round(float(real), 3), "normal_pct": round(float(later.mean()), 3),
            "after_median_pct": round(float(np.median(later[hit])), 3), "normal_median_pct": round(float(np.median(later)), 3),
            "up_share_pct": round(float((later[hit] > 0).mean() * 100), 1),
            "normal_up_share_pct": round(float((later > 0).mean() * 100), 1),
            "days": days, "p": round(p, 4), "random_as_good_of_100": round(p * 100), "passed": round(p, 4) < PASS_BELOW}


def totals(results) -> dict:
    """How many tests passed, and how many would pass by luck alone if no signal did anything."""
    results = list(results)
    return {"tests": len(results), "passed": sum(r["passed"] for r in results), "expected_by_chance": round(len(results) * PASS_BELOW, 2)}


# ---- prices ----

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
