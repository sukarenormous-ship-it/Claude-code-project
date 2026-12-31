"""Simulated data for the overfitting episode. Every price path is a zero-drift
random walk, so no rule has a true edge. 200 moving-average rules are tried on
the first half (in-sample); the best one is then followed on the second half.

Assumptions: daily volatility 1%, always long or short, no fees, no slippage.
Run: python3 gen_overfit.py   -> overfit_equity.csv, overfit_summary.json
"""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
WARM, HALF, SIGMA, MARKETS = 200, 500, 0.01, 1000
FAST = range(2, 22, 2)                 # 10 values
SLOW = range(30, 190, 8)               # 20 values -> 200 rules


def run(seed):
    r = np.random.default_rng(seed).normal(0, SIGMA, WARM + 2 * HALF)
    c = np.concatenate([[0], np.cumsum(np.cumsum(r))])          # cumulative sum of log price
    end = np.arange(WARM - 1, WARM + 2 * HALF - 1)              # signal known the day before
    ma = lambda w: (c[end + 1] - c[end + 1 - w]) / w
    slow = {s: ma(s) for s in SLOW}
    pnl = np.array([np.where(ma(f) > slow[s], 1, -1) for f in FAST for s in SLOW]) * r[WARM:]
    best = pnl[:, :HALF].sum(axis=1).argmax()
    return pnl[best]


wins = np.array([[p[:HALF].sum(), p[HALF:].sum()] for p in map(run, range(MARKETS))])
summary = {
    "rules": len(FAST) * len(SLOW), "markets": MARKETS, "days_each_half": HALF,
    "best_in_sample_mean_pct": round(float(np.expm1(wins[:, 0]).mean()) * 100, 1),
    "best_in_sample_median_pct": round(float(np.median(np.expm1(wins[:, 0]))) * 100, 1),
    "same_rule_new_data_mean_pct": round(float(np.expm1(wins[:, 1]).mean()) * 100, 1),
    "same_rule_new_data_median_pct": round(float(np.median(np.expm1(wins[:, 1]))) * 100, 1),
    "best_in_sample_profitable_pct": round(float((wins[:, 0] > 0).mean()) * 100, 1),
    "same_rule_loses_on_new_data_pct": round(float((wins[:, 1] < 0).mean()) * 100, 1),
}
# The market drawn in the chart: the one closest to the average in both halves, not a hand-picked one.
pct = np.expm1(wins) * 100
SHOW_SEED = int(np.abs(pct - pct.mean(axis=0)).sum(axis=1).argmin())
p = run(SHOW_SEED)
eq = 100 * np.exp(np.concatenate([[0], np.cumsum(p)]))
summary["shown"] = {"seed": SHOW_SEED, "in_sample_pct": round(eq[HALF] - 100, 1),
                    "new_data_pct": round((eq[-1] / eq[HALF] - 1) * 100, 1)}
with (HERE / "overfit_equity.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["day", "equity"])
    w.writerows([i, round(float(v), 3)] for i, v in enumerate(eq))
(HERE / "overfit_summary.json").write_text(json.dumps(summary, indent=2))
if __name__ == "__main__":
    print(json.dumps(summary, indent=2))
