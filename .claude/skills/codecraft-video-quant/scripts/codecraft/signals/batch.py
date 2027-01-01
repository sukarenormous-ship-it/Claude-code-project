"""Many rules on many markets, counted honestly, and the two questions viewers ask next."""
from __future__ import annotations

from typing import Callable, Iterable, NamedTuple

import numpy as np

from .chance import LEAST_OTHERS, PASS_BELOW, after, counted, totals
from .prices import Market, sound

ENOUGH = 10             # signals a setting needs in the first half before it may be chosen


class Rule(NamedTuple):
    signal: Callable[[Market], np.ndarray]                  # True on the days it happens
    expect: str                                             # "up" or "down": what people say follows
    among: Callable[[Market], np.ndarray] | None = None     # judge it among these days only, e.g. days in an uptrend


def all_sound(prices: dict[str, Market]) -> None:
    """Before any rule is asked: a close that cannot be one is named with its market and its day."""
    for name, m in prices.items():
        sound(f"the closes of {name}", m.close, day=m.day)


def _try(m: Market, rule: Rule, days: int) -> dict:
    """The result of `after`. {"signals": 0}: the rule never happened there. With `too_few_days`: only that many days to compare it with."""
    if len(m.close) <= days + 1:                                # no trade can end, so the rule is not even asked: some cannot answer for so few days
        return {"signals": 0, "too_few_days": 0}
    signal, among = rule.signal(m), rule.among(m) if rule.among else None
    hit = counted(signal, len(m.close), days, among)
    if len(hit) <= LEAST_OTHERS:
        return {"signals": int(hit.sum()), "too_few_days": len(hit)}
    return after(signal, m.close, days, rule.expect, among=among) if hit.any() else {"signals": 0}


def _allowed(rule: Rule, m: Market) -> np.ndarray:
    """The days on which the rule may be judged: all of them, unless it names some."""
    return np.asarray(rule.among(m), bool) if rule.among else np.ones(len(m.close), bool)


def test_all(prices: dict[str, Market], rules: dict[str, Rule], days: int = 20) -> dict:
    """Every rule on every market, with how many were tried and how many luck alone would pass."""
    all_sound(prices)
    ends = lambda m: (m.day(0), m.day(-1)) if len(m.close) else (None, None)
    assets = {name: {**dict(zip(("from", "to"), ends(m))), "tests": {key: _try(m, rule, days) for key, rule in rules.items()}}
              for name, m in prices.items()}
    return {"assets": assets, "totals": totals(t for a in assets.values() for t in a["tests"].values() if "p" in t),
            "days": days, "pass_below_pct": round(PASS_BELOW * 100)}


def other_days(prices: dict[str, Market], rule: Rule, days: Iterable[int] = (5, 10, 40, 60)) -> dict:
    """"What if I hold it longer?" The same rule for other holding times. Tried after the main result, so say so in the episode."""
    all_sound(prices)
    return {name: {f"d{d}": _try(m, rule, d) for d in days} for name, m in prices.items()}


def tune(prices: dict[str, Market], make_rule: Callable[..., Rule], choices: Iterable, days: int = 20) -> dict:
    """"What if I use the best number for this market?" The best choice on the first half of the history, judged on the second.
    A rule with `among` is chosen, and judged, among those days only. `too_few_days`: the first half had only that many to choose on."""
    all_sound(prices)
    choices, out = list(choices), {}
    for name, m in prices.items():
        half = max(0, len(m.close) - days - 1) // 2
        many, best = half - days, None                          # a trade still open at the half may not help to choose
        if many < ENOUGH:
            out[name] = {"choice": None, "tried": len(choices), "too_few_days": max(0, many)}
            continue
        first = (m.close[1 + days:] / m.close[1:-days] - 1)[:many] * 100
        for choice in choices:
            rule = make_rule(choice)
            hit, ok = (counted(marks, len(m.close), days)[:many] for marks in (rule.signal(m), _allowed(rule, m)))
            hit = hit & ok
            edge = first[hit].mean() - first[ok].mean() if hit.sum() >= ENOUGH else None
            better = -1 if rule.expect == "down" else 1
            if edge is not None and (best is None or better * edge > better * best[1]):
                best = choice, edge, rule
        out[name] = {"choice": None, "tried": len(choices)}
        if best:
            ok = _allowed(best[2], m) & (np.arange(len(m.close)) >= half)
            second = _try(m, best[2]._replace(among=lambda _: ok), days)
            out[name] = {"choice": best[0], "tried": len(choices), "first_half_edge_pct": round(float(best[1]), 3), "second_half": second}
            if "p" in second:
                out[name]["second_half_edge_pct"] = round(second["after_pct"] - second["normal_pct"], 3)
    return out
