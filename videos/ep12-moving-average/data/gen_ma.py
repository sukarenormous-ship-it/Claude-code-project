"""Every number the moving average episode states. Reads prices.npz, writes ma_summary.json.

Fixed before looking at any result (2026-12-31):
  belief       the price closes above its moving average line: buy. Falls below the line: sell. So: own the market while it is above.
  line         simple average of the last 200 closes, the most popular length of the pages read (StockCharts)
  question 1   does it pay? Is a day above the line better than an ordinary day? (days=1, a trade starts at the next close; the whole
               pattern of in-and-out days is slid along the history.) "Below the line: sell" is the same test: the days below are the rest.
  question 2   does it keep you out of the big falls? The deepest fall of the money from its highest point, with the rule and with holding.
  pass mark    for each question: of 100 people who are in and out just as often and stay as long, without looking at the line, fewer than 5 do as well
  markets      the channel's eight; the S&P 500 is told first
  other common settings, counted as tests of question 1 too: the 50-day line, the 200-day EMA, the 50-day line above the 200-day line
               (golden cross to death cross)
  objection    the best of 6 lengths on the first half of each history, judged on the second half
  how sure     the main test again with the trade at the very close that gives the signal; money after a fee of 0.1% each way
Out of the market the money earns nothing. Price only: no dividends, no interest, no slippage.
"""
import json

import numpy as np
from codecraft import signals as S

FEE = 0.001
LENGTHS = [20, 50, 100, 150, 200, 250]


def ready(m, n=200): return ~np.isnan(S.sma(m.close, n)) & (np.arange(len(m.close)) >= n - 1)
def above(n=200): return S.Rule(lambda m: m.close > S.sma(m.close, n), "up", among=lambda m: ready(m, n))
def above_ema(n=200): return S.Rule(lambda m: (m.close > S.ema(m.close, n)) & ready(m, n), "up", among=lambda m: ready(m, n))
def golden(): return S.Rule(lambda m: S.sma(m.close, 50) > S.sma(m.close, 200), "up", among=lambda m: ready(m, 200))


def deepest(log_money):
    """The deepest fall from the highest point so far, in %, of each row of log money (a row starts at 0)."""
    top = np.maximum(np.maximum.accumulate(log_money, axis=1), 0)
    return np.expm1((log_money - top).min(axis=1)) * 100


def years(m, a, b): return (m.time[b] - m.time[a]) / 86400 / 365.25


def follow(m, wait=1, n=200, line=S.sma):
    """Own the market on the days after a close above the line, from the first day there is a line. `wait`: closes between the signal and the trade."""
    c = m.close
    first = n - 1
    hold = (c > line(c, n))[first:len(c) - 1 - wait]
    r = c[first + wait + 1:] / c[first + wait:-1] - 1                    # what the day after the trade gave
    g = np.log1p(r)
    mine, kept = np.cumsum(g * hold)[None], np.cumsum(g)[None]
    my_fall, my_end, kept_end = deepest(mine)[0], float(np.exp(mine[0, -1])), float(np.exp(kept[0, -1]))
    falls, ends = [], []
    k = len(hold)
    twice = np.r_[hold, hold].astype(float)
    for lo in range(1, k, 200):                                          # everyone else: the same pattern of days, slid along
        rows = np.stack([twice[k - s:2 * k - s] for s in range(lo, min(k, lo + 200))])
        money = np.cumsum(rows * g, axis=1)
        falls.append(deepest(money)); ends.append(np.exp(money[:, -1]))
    falls, ends = np.concatenate(falls), np.concatenate(ends)
    start = np.flatnonzero(hold & ~np.r_[False, hold[:-1]])
    stop = np.flatnonzero(~hold & np.r_[False, hold[:-1]])
    done = min(len(start), len(stop))
    price = c[first + wait:]
    rounds = price[stop[:done]] / price[start[:done]] - 1
    stay = stop[:done] - start[:done]
    trades = len(start) + len(stop)
    span = float(years(m, first + wait, len(c) - 1))
    return {"from": m.day(first + wait), "to": m.day(-1), "years": round(span, 1), "in_market_pct": round(float(hold.mean() * 100), 1),
            "rule_100_becomes": round(float(100 * my_end)), "rule_after_fee_100_becomes": round(float(100 * my_end * (1 - FEE) ** trades)),
            "hold_100_becomes": round(100 * kept_end), "others_middle_100_becomes": round(float(100 * np.median(ends))),
            "rule_a_year_pct": round(float((my_end ** (1 / span) - 1) * 100), 2), "hold_a_year_pct": round((kept_end ** (1 / span) - 1) * 100, 2),
            "others_end_as_rich_of_100": round(float((ends >= my_end * (1 - 1e-9)).mean() * 100), 1),
            "rule_deepest_fall_pct": round(float(my_fall), 1), "hold_deepest_fall_pct": round(float(deepest(kept)[0]), 1),
            "others_middle_deepest_fall_pct": round(float(np.median(falls)), 1),
            "others_lost_half_or_more_of_100": round(float((falls <= -50).mean() * 100), 1),
            "others_fall_as_little_of_100": round(float((falls >= my_fall - 1e-9).mean() * 100), 1), "others": len(falls),
            "rounds": int(done), "rounds_lost": int((rounds <= 0).sum()), "rounds_lost_pct": round(float((rounds <= 0).mean() * 100), 1),
            "rounds_of_5_days_or_less": int((stay <= 5).sum()), "average_win_pct": round(float(rounds[rounds > 0].mean() * 100), 1),
            "average_loss_pct": round(float(rounds[rounds <= 0].mean() * 100), 1), "days_a_round": round(float(stay.mean()), 1)}


if __name__ == "__main__":
    prices = S.load_prices("prices.npz")
    out = {"settings": {"line_days": 200, "fee_each_way_pct": FEE * 100, "markets": len(prices), "pass_below_of_100": 5},
           "pays": S.test_all(prices, {"above200": above()}, days=1),
           "other_settings": S.test_all(prices, {"above50": above(50), "above_ema200": above_ema(), "golden": golden()}, days=1),
           "own_length": S.tune(prices, above, LENGTHS, days=1),
           "money": {name: follow(m) for name, m in prices.items()},
           "same_close": {name: follow(m, wait=0) for name, m in prices.items()}}
    falls = {name: v["others_fall_as_little_of_100"] < 5 for name, v in out["money"].items()}
    out["falls_totals"] = {"tests": len(falls), "passed": sum(falls.values()), "names": [k for k, v in falls.items() if v],
                           "shallower_than_holding": sum(v["rule_deepest_fall_pct"] > v["hold_deepest_fall_pct"] for v in out["money"].values()),
                           "richer_than_holding": sum(v["rule_100_becomes"] > v["hold_100_becomes"] for v in out["money"].values()),
                           "expected_by_chance": round(0.05 * len(falls), 1)}
    days = [30, 40, 35, 45, 50, 60]                                      # minutes on the way to work, made up: the average of the last 5, then a new day
    out["worked"] = {"minutes": days, "first_sum": sum(days[:5]), "first_average": sum(days[:5]) / 5, "next_sum": sum(days[1:]), "next_average": sum(days[1:]) / 5}
    json.dump(out, open("ma_summary.json", "w"), ensure_ascii=False, indent=1)
    for name in prices:
        t, v = out["pays"]["assets"][name]["tests"]["above200"], out["money"][name]
        print(f"{name:11} in-day {t['after_pct']} vs {t['normal_pct']} p {t['p']} pass {t['passed']}")
        print("     ", v)
        s = out["same_close"][name]
        print("      same close:", s["rule_100_becomes"], s["others_end_as_rich_of_100"], s["rule_deepest_fall_pct"], s["others_fall_as_little_of_100"])
        print("      other:", {k: (x["after_pct"], x["normal_pct"], x["p"], x["passed"]) for k, x in out["other_settings"]["assets"][name]["tests"].items()})
        o = out["own_length"][name]; print("      own:", o["choice"], o["second_half"]["after_pct"], o["second_half"]["normal_pct"], o["second_half"]["p"])
    print(out["pays"]["totals"], out["other_settings"]["totals"], out["falls_totals"])
