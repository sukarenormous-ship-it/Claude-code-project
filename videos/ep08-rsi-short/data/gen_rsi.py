"""Every number the episode states. Reads prices.npz (`cc prices`), writes rsi_summary.json.

Fixed before looking at any result (2026-12-31, PLAN.md):
  belief      RSI(14) closes above 70: sell. Closes below 30: buy.
  test        the 20 trading days after each signal, against an ordinary 20 days of the same market
  pass mark   of 100 people who trade as often on other dates, fewer than 5 do as well
Changed after the first results, at the owner's word (2026-12-31): the markets are the channel's eight. They were six; PTT and AOT are new.
Tried afterwards, and told as such: 80 and 20, other holding times, each market's own best level.
Price only: no dividends, fee or slippage.

Run from this folder:  PYTHONPATH=<skill>/scripts python3 gen_rsi.py
"""
import json

from codecraft import signals as S

DAYS = 20


def sell(level=70): return S.Rule(lambda m: S.crosses_above(S.rsi(m.close, 14), level), "down")
def buy(level=30): return S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), level), "up")


prices = S.load_prices("prices.npz")
out = {"main": S.test_all(prices, {"sell70": sell(), "buy30": buy()}, days=DAYS),
       "wider": S.test_all(prices, {"sell80": sell(80), "buy20": buy(20)}, days=DAYS),      # another fixed level is a test of its own
       "other_days": {"sell70": S.other_days(prices, sell()), "buy30": S.other_days(prices, buy())},
       "own_level": {"sell": S.tune(prices, sell, range(60, 86, 5)), "buy": S.tune(prices, buy, range(15, 41, 5))}}
held = [t for side in out["other_days"].values() for market in side.values() for t in market.values() if t["signals"]]
own = [m["second_half"] for side in out["own_level"].values() for m in side.values() if m.get("second_half", {}).get("signals")]
wider = [t for a in out["wider"]["assets"].values() for t in a["tests"].values() if t["signals"]]
out["tried_after"] = {"other_days": S.totals(held), "own_level": S.totals(own), "wider": out["wider"]["totals"], "all": S.totals(held + own + wider)}
first = prices["S&P 500"]
out["settings"] = {"rsi_days": 14, "hold_days": DAYS, "markets": len(prices), "planned_tests": 2 * len(prices),
                   "main_market_years": round((first.time[-1] - first.time[0]) / (365.25 * 86400))}
json.dump(out, open("rsi_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
