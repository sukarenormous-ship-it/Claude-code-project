"""`cc prices`: daily prices kept once for every episode, and cut for each at the day it uses.

A market is downloaded when it is not kept yet, when a new episode would start from prices over a month old, or when an episode asks for
later days than are kept. The store is `.prices/` beside the episode folders and keeps itself out of git: the prices are Yahoo's.
What goes into git is each episode's `data/prices.json` (which markets, and each one's last day), so a later run gives the same numbers:
a market ends at the day it ended the first time, even when the feed has since gained a bar the episode never saw.
"""
from __future__ import annotations

import argparse
import json
import urllib.parse
from pathlib import Path

import numpy as np

from ..paths import SKILL_DIR
from .prices import fetch, load_prices, Market, save_prices

CHANNEL = SKILL_DIR / "references" / "markets.json"         # name on screen -> Yahoo symbol: what `cc prices` takes when no market is named
FRESH_DAYS = 30
FEED_ERRORS = (ConnectionError, ValueError, KeyError, TypeError, IndexError)


def folder(ep_dir: Path | str) -> Path:
    return Path(ep_dir).resolve().parent / ".prices"


def today() -> np.datetime64:
    return np.datetime64("today", "D")          # in UTC


def last_finished_day() -> str:
    """Yesterday in UTC: by then every market has closed. Today's bar still moves, so numbers made with it could not be made again."""
    return str(today() - np.timedelta64(1, "D"))


def cut(m: Market, until: str) -> Market:
    keep = m.time < (np.datetime64(until, "D") + np.timedelta64(1, "D")).astype("datetime64[s]").astype(int)
    return Market(*(None if x is None else x[keep] for x in m))


def get(ep_dir: Path | str, symbol: str, until: str | None) -> tuple[Market, str, str]:
    """(prices, the day they are complete to, a note on where they came from)."""
    f = folder(ep_dir) / f"{urllib.parse.quote(symbol, safe='')}.npz"
    kept_to = None
    if f.is_file():
        with np.load(f) as z:
            kept_to = str(z["complete_to"])
    old = kept_to is None or (kept_to < until if until else np.datetime64(last_finished_day()) - np.datetime64(kept_to) > np.timedelta64(FRESH_DAYS, "D"))
    note = f"kept since {kept_to}"
    if old:
        try:
            m, kept_to, note = fetch(symbol), last_finished_day(), "downloaded"
        except FEED_ERRORS as e:
            if kept_to is None or until:
                raise
            note = f"kept since {kept_to}; not refreshed: {e}"
        else:
            f.parent.mkdir(parents=True, exist_ok=True)
            (f.parent / ".gitignore").write_text("*\n", encoding="utf-8")
            half = f.with_name("half-" + f.name)            # whole file or nothing
            save_prices(half, {symbol: cut(m, kept_to)}, complete_to=kept_to)
            half.replace(f)
    return load_prices(f)[symbol], kept_to, note


def prices_main(argv: list[str]) -> int:
    """cc prices <episode_dir> ["S&P 500=^GSPC" "ทองคำ=GC=F" ...] [--until 2026-12-30]"""
    ap = argparse.ArgumentParser(prog="cc prices", description="Write data/prices.npz for an episode: daily close, high, low and volume from Yahoo "
                                 "Finance, taken from the prices already kept where possible. Run again, it gives each market up to the same day as before.")
    ap.add_argument("episode_dir")
    ap.add_argument("market", nargs="*", help='name on screen = Yahoo symbol, e.g. "S&P 500=^GSPC". With none: the ones this episode already uses, '
                                              "or the channel's own list (references/markets.json)")
    ap.add_argument("--until", help="last day to use, e.g. 2026-12-30: moves an episode to newer prices, and its numbers with them")
    a = ap.parse_args(argv)
    if bad := [m for m in a.market if "=" not in m]:
        print(f"write each market as name=symbol; not: {', '.join(bad)}")
        return 2
    try:
        until = a.until and str(np.datetime64(a.until, "D"))
    except ValueError:
        print(f"--until needs a day such as {last_finished_day()}, not {a.until!r}")
        return 2
    if until and until > last_finished_day():
        print(f"{until} is not over in every market yet; the latest day to use is {last_finished_day()}")
        return 2
    data = Path(a.episode_dir) / "data"
    record = json.loads((data / "prices.json").read_text(encoding="utf-8")) if (data / "prices.json").is_file() else {}
    had = record.get("markets", {})
    symbols = dict(m.split("=", 1) for m in a.market) or {n: m["symbol"] for n, m in had.items()} or json.loads(CHANNEL.read_text(encoding="utf-8"))
    until, moved = until or record.get("until"), bool(until) and until != record.get("until")
    got = {}
    for name, symbol in symbols.items():
        try:
            got[name] = get(a.episode_dir, symbol, until)
        except FEED_ERRORS as e:
            print(f"could not get {name} ({symbol}): {e}; nothing was written")
            return 1
    until = until or min(kept_to for _, kept_to, _ in got.values())
    markets = {name: cut(m, until if moved or name not in had else had[name]["to"]) for name, (m, _, _) in got.items()}
    if empty := [name for name, m in markets.items() if not len(m.close)]:
        print(f"no prices up to {until} for {', '.join(empty)}; nothing was written")
        return 1
    new = {name: {"symbol": symbols[name], "from": m.day(0), "to": m.day(-1), "days": len(m.close)} for name, m in markets.items()}
    for name, m in markets.items():
        ranges, volume = m.usable_from("high"), m.usable_from("volume")
        print(f"{name}: {len(m.close)} days, {m.day(0)} to {m.day(-1)}; {f'high and low from {ranges}' if ranges else 'no usable high and low'}; "
              f"{f'volume from {volume}' if volume else 'no usable volume'} ({got[name][2]})")
        if not moved and name in had and had[name] != new[name]:
            print(f"  this episode used {had[name]['days']} days, {had[name]['from']} to {had[name]['to']}: its numbers may change. "
                  "Run its data script again and compare")
    data.mkdir(parents=True, exist_ok=True)
    save_prices(data / "prices.npz", markets)
    (data / "prices.json").write_text(json.dumps({"until": until, "markets": new}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {data / 'prices.npz'}, prices up to {until}. Keep it out of a public repository: the prices are Yahoo's, only the results are "
          "yours. Keep prices.json beside it in the repository: it is how a later run gets the same prices.")
    return 0
