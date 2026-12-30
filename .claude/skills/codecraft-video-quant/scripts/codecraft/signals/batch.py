"""Many rules on many markets, counted honestly, and the two questions viewers ask next."""
from __future__ import annotations

from typing import Callable, Iterable, NamedTuple

import numpy as np

from .chance import PASS_BELOW, after, totals
from .prices import Market

ENOUGH = 10             # signals a setting needs in the first half before it may be chosen


class Rule(NamedTuple):
    signal: Callable[[Market], np.ndarray]                  # True on the days it happens
    expect: str                                             # "up" or "down": what people say follows
    among: Callable[[Market], np.ndarray] | None = None     # judge it among these days only, e.g. days in an uptrend


def _try(m: Market, rule: Rule, days: int) -> dict:
    """The result of `after`, or {"signals": 0} when the rule never happened there."""
    signal, among = np.asarray(rule.signal(m), bool), rule.among(m) if rule.among else None
    counted = signal[:len(signal) - days - 1] if among is None else (signal & among)[:len(signal) - days - 1]
    return after(signal, m.close, days, rule.expect, among=among) if counted.any() else {"signals": 0}


def test_all(prices: dict[str, Market], rules: dict[str, Rule], days: int = 20) -> dict:
    """Every rule on every market, with how many were tried and how many luck alone would pass."""
    assets = {name: {"from": m.day(0), "to": m.day(-1), "tests": {key: _try(m, rule, days) for key, rule in rules.items()}}
              for name, m in prices.items()}
    return {"assets": assets, "totals": totals(t for a in assets.values() for t in a["tests"].values() if t["signals"]),
            "days": days, "pass_below_pct": round(PASS_BELOW * 100)}


def other_days(prices: dict[str, Market], rule: Rule, days: Iterable[int] = (5, 10, 40, 60)) -> dict:
    """"What if I hold it longer?" The same rule for other holding times. Tried after the main result, so say so in the episode."""
    return {name: {f"d{d}": _try(m, rule, d) for d in days} for name, m in prices.items()}


def tune(prices: dict[str, Market], make_rule: Callable[..., Rule], choices: Iterable, days: int = 20) -> dict:
    """"What if I use the best number for this market?" The best choice on the first half of the history, judged on the second."""
    choices, out = list(choices), {}
    for name, m in prices.items():
        n = len(m.close) - days - 1
        half, later = n // 2, (m.close[1 + days:] / m.close[1:-days] - 1) * 100
        first, best = later[:half - days], None                 # a trade still open at the half may not help to choose
        for choice in choices:
            rule = make_rule(choice)
            hit = np.asarray(rule.signal(m), bool)[:half - days]
            edge = first[hit].mean() - first.mean() if hit.sum() >= ENOUGH else None
            better = -1 if rule.expect == "down" else 1
            if edge is not None and (best is None or better * edge > better * best[1]):
                best = choice, edge, rule
        out[name] = {"choice": None, "tried": len(choices)}
        if best:
            second = _try(m, best[2]._replace(among=lambda m: np.arange(len(m.close)) >= half), days)
            out[name] = {"choice": best[0], "tried": len(choices), "first_half_edge_pct": round(float(best[1]), 3), "second_half": second}
            if second["signals"]:
                out[name]["second_half_edge_pct"] = round(second["after_pct"] - second["normal_pct"], 3)
    return out
