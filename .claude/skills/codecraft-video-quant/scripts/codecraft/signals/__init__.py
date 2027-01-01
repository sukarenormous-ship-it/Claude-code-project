"""Does a chart signal beat an ordinary day? The one test every technical-analysis episode uses.

An episode's data script writes only its own rule; the rest is here:

    from codecraft import signals as S
    prices = S.load_prices("prices.npz")                        # made by: cc prices <episode_dir> "S&P 500=^GSPC" ...
    buy = S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), 30), "up")
    summary = S.test_all(prices, {"cross30_buy": buy}, days=20)
    summary["other_days"] = S.other_days(prices, buy)            # "what if I hold it longer?"
    summary["own_level"] = S.tune(prices, lambda level: S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), level), "up"), range(15, 41, 5))

For a rule that says when to sell as well, what the money does (rounds.py):

    money = S.rounds(prices, S.Rule(lambda m: m.close > S.sma(m.close, 200), "up"), first=199)

For "one thing moves with another" (a market with last night's news, a share with its index) it is a line, not a signal:

    at, night, left_out = S.last_night(prices["TDEX"], prices["S&P 500"])
    summary = S.follows(night, change_of_those_days)

How the test works, and what it leaves out: chance.py; for a line: lines.py.
"""
from .batch import other_days, Rule, test_all, tune
from .chance import PASS_BELOW, after, totals
from .indicators import (between, bollinger, crosses_above, crosses_below, divergence, ema, macd, new_high, new_low, rsi, sma, stochastic,
                         unusual_volume)
from .lines import follows, last_night, line
from .prices import fetch, load_prices, Market, save_prices
from .rounds import deepest_fall, rounds

__all__ = ["PASS_BELOW", "Market", "Rule", "after", "between", "bollinger", "crosses_above", "crosses_below", "deepest_fall", "divergence", "ema", "fetch",
           "follows", "last_night", "line", "load_prices", "macd", "new_high", "new_low", "other_days", "rounds", "rsi", "save_prices", "sma", "stochastic", "test_all", "totals",
           "tune", "unusual_volume"]
