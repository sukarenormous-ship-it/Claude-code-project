"""What a rule with an exit does to the money: how often a round gains, how much each time, and what is left at the end.

The rule is known at a day's close and followed at the NEXT close, as in chance.py. One round is bought once and sold once. Between rounds
the money lies still. Price only: no dividends, interest, fee or slippage. Whether a result is luck is another question: `test_all` with
`days=1` asks it of the same rule.
"""
from __future__ import annotations

import numpy as np

from .batch import Rule, all_sound
from .lines import mean
from .prices import Market, sound

YEAR = 86400 * 365.25


def deepest_fall(money: np.ndarray) -> dict:
    """The deepest fall from the highest the money (or a price) has been, in %, and the places of that top and that low (`m.day(top)`)."""
    sound("money", money, above=-np.inf)
    fall = money / np.maximum.accumulate(money) - 1
    low = int(fall.argmin())
    return {"fall_pct": round(float(fall[low] * 100), 1), "top": int(money[:low + 1].argmax()), "low": low}


def _rounds(m: Market, rule: Rule, first: int) -> dict:
    c = m.close[first + 1:]                                                 # the first close that can be traded, and on
    if len(c) < 2:
        return {"rounds": 0, "too_few_days": len(c)}
    says = np.asarray(rule.signal(m), bool)[first:-1]                       # says[i] was known the day before c[i]
    step, held = c[1:] / c[:-1], says[:-1]
    turn = np.diff(np.r_[False, says].astype(int))
    buy, sell = np.flatnonzero(turn == 1), np.flatnonzero(turn == -1)
    buy, still_open = buy[:len(sell)], len(buy) > len(sell)
    got = (c[sell] / c[buy] - 1) * 100
    mine = np.where(held, step, 1.0)
    worst = int(got.argmin()) if len(got) else None
    day = lambda i: m.day(first + 1 + int(i))
    return {"from": day(0), "to": m.day(-1), "years": round(float((m.time[-1] - m.time[first + 1]) / YEAR), 1),
            "rounds": len(got), "still_open": bool(still_open), "won": int((got > 0).sum()), "won_pct": mean(100.0 * (got > 0), 1),
            "average_pct": mean(got, 2), "average_win_pct": mean(got[got > 0], 2), "average_loss_pct": mean(got[got <= 0], 2),
            "worst_pct": None if worst is None else round(float(got[worst]), 1),
            "worst_from": None if worst is None else day(buy[worst]), "worst_to": None if worst is None else day(sell[worst]),
            "days_a_round": mean(sell - buy, 1), "in_market_pct": mean(100.0 * held, 1),
            "rule_100_becomes": round(float(100 * mine.prod())), "hold_100_becomes": round(float(100 * step.prod())),
            "rule_deepest_fall_pct": deepest_fall(np.cumprod(np.r_[1.0, mine]))["fall_pct"],
            "hold_deepest_fall_pct": deepest_fall(c)["fall_pct"]}


def rounds(prices: dict[str, Market], rule: Rule, first: int = 0) -> dict:
    """One rule with an exit on every market. `rule.signal`: True on the days it says to own it, e.g. `between(buy, sell)`.
    `first`: the first day there is a line (n - 1 for one of n days), so that holding is counted over the same days.
    A market with fewer than 2 closes to trade at gives {"rounds": 0, "too_few_days": how many}."""
    if rule.among:
        raise ValueError("rounds() follows money through every day, and `among` does not say when to sell: put those days into the "
                         "signal (`signal & those_days` sells when they end), or start later with `first`")
    all_sound(prices)
    return {name: _rounds(m, rule, first) for name, m in prices.items()}
