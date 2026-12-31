"""`cc prices`: daily prices kept once for every episode, and cut for each at the day it uses.

A market is downloaded when it is not kept yet, when a new episode would start from prices over a month old, or when an episode asks for
later days than are kept. The store is `.prices/` beside the episode folders and keeps itself out of git: the prices are Yahoo's.
What goes into git is each episode's `data/prices.json` (which markets, and each one's last day), so a later run gives the same numbers:
a market ends at the day it ended the first time, even when the feed has since gained a bar the episode never saw.
"""
from __future__ import annotations

import argparse
import urllib.parse
from pathlib import Path

import numpy as np

from ..files import read_json, write_json, write_text
from ..paths import KEPT_PRICES, MARKETS
from .prices import fetch, load_prices, Market, save_prices

CHANNEL = MARKETS
FRESH_DAYS = 30
FEED_ERRORS = (ConnectionError, ValueError, KeyError, TypeError, IndexError)


def folder(ep_dir: Path | str) -> Path:
    return Path(ep_dir).resolve().parent / KEPT_PRICES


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
            write_text(f.parent / ".gitignore", "*\n")
            save_prices(f, {symbol: cut(m, kept_to)}, complete_to=kept_to)
    return load_prices(f)[symbol], kept_to, note


def _day_over(asked: str | None) -> str | None:
    """The day given with --until, when it is one and every market has closed on it."""
    try:
        day = asked and str(np.datetime64(asked, "D"))
    except ValueError:
        raise ValueError(f"--until needs a day such as {last_finished_day()}, not {asked!r}") from None
    if day and day > last_finished_day():
        raise ValueError(f"{day} is not over in every market yet; the latest day to use is {last_finished_day()}")
    return day


def _asked_for(named: list[str], until: str | None, record: dict) -> tuple[dict[str, str], str | None, bool]:
    """The markets to get (name on screen -> Yahoo symbol), their last day, and whether this run moves that day: the ones the episode
    already uses with those named now added, or the channel's own list when there are neither."""
    symbols = {n: m["symbol"] for n, m in record.get("markets", {}).items()} | dict(m.split("=", 1) for m in named) or read_json(CHANNEL)
    return symbols, until or record.get("until"), bool(until) and until != record.get("until")


def _get_all(ep_dir: Path | str, symbols: dict[str, str], until: str | None) -> dict[str, tuple[Market, str, str]]:
    """What get() gives for each market. One that cannot be had stops the run, so an episode never holds only some of its markets."""
    got = {}
    for name, symbol in symbols.items():
        try:
            got[name] = get(ep_dir, symbol, until)
        except FEED_ERRORS as e:
            raise ConnectionError(f"could not get {name} ({symbol}): {e}; nothing was written") from None
    return got


def _describe(name: str, m, note: str, before: dict | None) -> None:
    """One line about a market's prices, and a warning when this episode used other ones before."""
    ranges, volume = m.usable_from("high"), m.usable_from("volume")
    print(f"{name}: {len(m.close)} days, {m.day(0)} to {m.day(-1)}; {f'high and low from {ranges}' if ranges else 'no usable high and low'}; "
          f"{f'volume from {volume}' if volume else 'no usable volume'} ({note})")
    if stuck := m.stuck():
        print(f"  the feed repeats one price for two weeks or more, {len(stuck)} time{'s' * (len(stuck) > 1)}, the last {' to '.join(stuck[-1])}: "
              "not a real market then (references/test-a-belief.md, \"Mistakes\")")
    if before:
        print(f"  this episode used {before['days']} days, {before['from']} to {before['to']}: its numbers may change. "
              "Run its data script again and compare")


def prices_main(argv: list[str]) -> int:
    """cc prices <episode_dir> ["S&P 500=^GSPC" "ทองคำ=GC=F" ...] [--until 2026-12-30]"""
    ap = argparse.ArgumentParser(prog="cc prices", description="Write data/prices.npz for an episode: daily close, high, low and volume from Yahoo "
                                 "Finance, taken from the prices already kept where possible. Run again, it gives each market up to the same day as before.")
    ap.add_argument("episode_dir")
    ap.add_argument("market", nargs="*", help='name on screen = Yahoo symbol, e.g. "S&P 500=^GSPC", added to the ones this episode already uses. '
                                              "With none: those alone, or for a new episode the channel's own list (references/markets.json)")
    ap.add_argument("--until", help="last day to use, e.g. 2026-12-30: moves an episode to newer prices, and its numbers with them")
    a = ap.parse_args(argv)
    if bad := [m for m in a.market if "=" not in m]:
        print(f"write each market as name=symbol; not: {', '.join(bad)}")
        return 2
    try:
        until = _day_over(a.until)
    except ValueError as e:
        print(e)
        return 2
    if not Path(a.episode_dir).is_dir():
        print(f"there is no episode folder {a.episode_dir}. Create it with `cc init <episode_dir>`.")
        return 2
    data = Path(a.episode_dir) / "data"
    record = read_json(data / "prices.json") if (data / "prices.json").is_file() else {}
    had = record.get("markets", {})
    symbols, until, moved = _asked_for(a.market, until, record)
    try:
        got = _get_all(a.episode_dir, symbols, until)
    except ConnectionError as e:
        print(e)
        return 1
    until = until or min(kept_to for _, kept_to, _ in got.values())
    markets = {name: cut(m, until if moved or name not in had else had[name]["to"]) for name, (m, _, _) in got.items()}
    if empty := [name for name, m in markets.items() if not len(m.close)]:
        print(f"no prices up to {until} for {', '.join(empty)}; nothing was written")
        return 1
    new = {name: {"symbol": symbols[name], "from": m.day(0), "to": m.day(-1), "days": len(m.close)} for name, m in markets.items()}
    for name, m in markets.items():
        _describe(name, m, got[name][2], None if moved or had.get(name) == new[name] else had.get(name))
    named = {m.split("=", 1)[0] for m in a.market}
    if named and (others := [n for n in had if n not in named]):
        print(f"still here, as this episode already uses them: {', '.join(others)}. To drop one, delete it from {data / 'prices.json'} and run this again")
    data.mkdir(parents=True, exist_ok=True)
    save_prices(data / "prices.npz", markets)
    write_json(data / "prices.json", {"until": until, "markets": new}, indent=1)
    print(f"wrote {data / 'prices.npz'}, prices up to {until}. Keep it out of a public repository: the prices are Yahoo's, only the results are "
          "yours. Keep prices.json beside it in the repository: it is how a later run gets the same prices.")
    return 0
