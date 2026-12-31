"""The coin numbers of the probability episode, exact (binomial), checked by simulation. Writes coins.json and the arrays the scenes draw.

  near half    100 people toss a fair coin n times: how many get heads between 45% and 55% of the time?
  the game     heads +120 baht, tails -100 baht. Expected value 0.5 * 120 - 0.5 * 100 = +10 a toss. How many of 100 have lost money after n tosses?
  all in       stake everything on every toss (tails takes the whole stake): the chance of having any money left after 10 tosses.
  often/seldom two made-up ways to trade, ten trades each: the sums of scenes 9 and 10.

  tosses.csv   one simulated run of 1,000 fair tosses (1 = heads). ONE_RUN was picked, among runs that end near 50% heads as most do, for a
               chart that is easy to read: an example of what usually happens, not evidence. The scenes that draw it say it is one example.
  running.csv  the same run from toss START on (a single toss is always 0% or 100%, and would flatten the rest of the chart): the share of
               heads so far and the average baht a toss so far.
  often.csv, seldom.csv   the ten trades, one a row; their order is made up.
"""
import csv
import json
from fractions import Fraction
from math import comb
import numpy as np

ONE_RUN, START = 127, 3

def share(n, ok): return float(Fraction(sum(comb(n, h) for h in range(n + 1) if ok(h)), 2 ** n)) * 100
near = lambda n: share(n, lambda h: 45 * n <= 100 * h <= 55 * n)
lost = lambda n: share(n, lambda h: 120 * h - 100 * (n - h) < 0)
N = (10, 100, 1000)

def table(name, head, rows):
    with open(name, "w", newline="") as f:
        csv.writer(f).writerows([head, *rows])

def ten_trades(name, results):
    """The sums of ten made-up trades, and the file the scene draws them from."""
    table(name, ["trade", "baht"], list(enumerate(results, 1)))
    won, lost_ = [r for r in results if r > 0], [r for r in results if r < 0]
    return {"trades": len(results), "wins": len(won), "losses": len(lost_), "win_baht": won[0], "loss_baht": lost_[0], "won_baht": sum(won), "lost_baht": sum(lost_),
            "total_baht": sum(results), "expected_value_baht": sum(results) / len(results)}

out = {"near_half_of_100": {n: round(near(n), 2) for n in N}, "seven_or_more_heads_of_10": round(share(10, lambda h: h >= 7), 1), "three_or_fewer_heads_of_10": round(share(10, lambda h: h <= 3), 1),
       "expected_value_baht": 0.5 * 120 - 0.5 * 100, "lost_money_of_100": {n: round(lost(n), 2) for n in N}, "all_in_still_alive_after_10": "1 in %d" % 2 ** 10}
out |= {"eight_or_more_heads_of_10": round(share(10, lambda h: h >= 8), 1), "all_in_one_in": 2 ** 10,
        "game_1000": {"tosses": 1000, "heads": 500, "won_baht": 500 * 120, "lost_baht": -500 * 100, "left_baht": 500 * 120 - 500 * 100, "average_baht": (500 * 120 - 500 * 100) / 1000},
        "often": ten_trades("often.csv", [2, 2, 2, 2, 2, 2, -20, 2, 2, 2]), "seldom": ten_trades("seldom.csv", [-10, 30, -10, -10, 30, -10, -10, 30, -10, 30])}

run = np.random.default_rng(ONE_RUN).integers(0, 2, 1000)
soon = np.cumsum(run) / np.arange(1, len(run) + 1)
table("tosses.csv", ["toss", "heads"], list(enumerate(run.tolist(), 1)))
table("running.csv", ["toss", "share_pct", "half_pct", "average_baht", "expected_baht"],
      [[f"{n:,} ครั้ง", round(soon[n - 1] * 100, 3), 50, round(120 * soon[n - 1] - 100 * (1 - soon[n - 1]), 3), 10] for n in range(START, len(run) + 1)])
out["one_run"] = {"heads_of_first_100": int(run[:100].sum()), "heads_share_pct_after_1000": round(float(soon[-1]) * 100, 1), "average_baht_after_1000": round(float(120 * soon[-1] - 100 * (1 - soon[-1])), 1)}
json.dump(out, open("coins.json", "w"), indent=1); print(json.dumps(out, indent=1))
r = np.random.default_rng(0)
for n in N:
    h = r.binomial(n, .5, 200_000); m = 120 * h - 100 * (n - h)
    print(n, "simulated: near half", round(((h >= .45 * n) & (h <= .55 * n)).mean() * 100, 2), "lost", round((m < 0).mean() * 100, 2), "average a toss", round(m.mean() / n, 2))
