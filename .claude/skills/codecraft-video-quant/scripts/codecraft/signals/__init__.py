"""Does a chart signal beat an ordinary day? The one test every technical-analysis episode uses.

An episode's data script writes only its own rule; the rest is here:

    from codecraft import signals as S
    prices = S.load_prices("prices.npz")                        # made by: cc prices <episode_dir> "S&P 500=^GSPC" ...
    results = {}
    for name, m in prices.items():
        signal = S.crosses_below(S.rsi(m.close, 14), 30)
        results[name] = {"from": m.day(0), "to": m.day(-1), **S.after(signal, m.close, days=20, expect="up")}
    summary = {"assets": results, "totals": S.totals(results.values())}

How the test works, and what it leaves out: chance.py.
"""
from .chance import PASS_BELOW, after, totals
from .indicators import crosses_above, crosses_below, divergence, rsi, sma
from .prices import fetch, load_prices, Market, save_prices

__all__ = ["PASS_BELOW", "Market", "after", "crosses_above", "crosses_below", "divergence", "fetch", "load_prices", "rsi", "save_prices",
           "sma", "totals"]
