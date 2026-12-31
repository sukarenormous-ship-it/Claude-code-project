"""The coin numbers of the probability episode, exact (binomial), checked by simulation. Writes coins.json.

  near half    100 people toss a fair coin n times: how many get heads between 45% and 55% of the time?
  the game     heads +120 baht, tails -100 baht. Expected value 0.5 * 120 - 0.5 * 100 = +10 a toss. How many of 100 have lost money after n tosses?
  all in       stake everything on every toss (tails takes the whole stake): the chance of having any money left after 10 tosses.
"""
import json
from fractions import Fraction
from math import comb
import numpy as np

def share(n, ok): return float(Fraction(sum(comb(n, h) for h in range(n + 1) if ok(h)), 2 ** n)) * 100
near = lambda n: share(n, lambda h: 45 * n <= 100 * h <= 55 * n)
lost = lambda n: share(n, lambda h: 120 * h - 100 * (n - h) < 0)
N = (10, 100, 1000)
out = {"near_half_of_100": {n: round(near(n), 2) for n in N}, "seven_or_more_heads_of_10": round(share(10, lambda h: h >= 7), 1), "three_or_fewer_heads_of_10": round(share(10, lambda h: h <= 3), 1),
       "expected_value_baht": 0.5 * 120 - 0.5 * 100, "lost_money_of_100": {n: round(lost(n), 2) for n in N}, "all_in_still_alive_after_10": "1 in %d" % 2 ** 10}
json.dump(out, open("coins.json", "w"), indent=1); print(json.dumps(out, indent=1))
r = np.random.default_rng(0)
for n in N:
    h = r.binomial(n, .5, 200_000); m = 120 * h - 100 * (n - h)
    print(n, "simulated: near half", round(((h >= .45 * n) & (h <= .55 * n)).mean() * 100, 2), "lost", round((m < 0).mean() * 100, 2), "average a toss", round(m.mean() / n, 2))
