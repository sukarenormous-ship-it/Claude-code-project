"""RSI 70 / 30: the rule only. The test itself is codecraft.signals (see PLAN.md, fixed before any result).

Run from this folder:  PYTHONPATH=<skill>/scripts python3 gen_rsi.py   -> rsi_summary.json
"""
import json
from pathlib import Path

from codecraft import signals as S

HERE = Path(__file__).parent
DAYS, N, HIGH, LOW = 20, 14, 70, 30

prices = S.load_prices(HERE / "prices.npz")
sell = S.Rule(lambda m: S.crosses_above(S.rsi(m.close, N), HIGH), "down")     # people sell here: worse days should follow
buy = S.Rule(lambda m: S.crosses_below(S.rsi(m.close, N), LOW), "up")         # people buy here: better days should follow

summary = S.test_all(prices, {"cross70_sell": sell, "cross30_buy": buy}, days=DAYS)
summary["settings"] = {"rsi_days": N, "high": HIGH, "low": LOW, "hold_days": DAYS, "markets": len(prices),
                       "planned_tests": len(prices) * 2}
# tried AFTER the main result: say so wherever these are used
summary["tried_after"] = {
    "other_days_sell": S.other_days(prices, sell), "other_days_buy": S.other_days(prices, buy),
    "own_level_sell": S.tune(prices, lambda level: S.Rule(lambda m: S.crosses_above(S.rsi(m.close, N), level), "down"), range(60, 86, 5)),
    "own_level_buy": S.tune(prices, lambda level: S.Rule(lambda m: S.crosses_below(S.rsi(m.close, N), level), "up"), range(15, 41, 5))}
extra = [t for side in ("other_days_sell", "other_days_buy") for a in summary["tried_after"][side].values() for t in a.values() if t["signals"]]
tuned = [a["second_half"] for side in ("own_level_sell", "own_level_buy") for a in summary["tried_after"][side].values()
         if a.get("second_half", {}).get("signals")]
summary["tried_after"]["totals_other_days"] = S.totals(extra)
summary["tried_after"]["totals_own_level"] = S.totals(tuned)
summary["tried_after"]["totals_all"] = S.totals(extra + tuned)
first = prices["S&P 500"]
summary["settings"]["main_market_years"] = round((first.time[-1] - first.time[0]) / (365.25 * 86400))
summary["settings"]["other_markets"] = len(prices) - 1
summary["settings"]["one_pass_by_luck_every_n_tests"] = round(1 / S.PASS_BELOW)
(HERE / "rsi_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

for name, a in summary["assets"].items():
    for key, t in a["tests"].items():
        print(f"{name:11s} {a['from']}..{a['to']} {key:13s} n={t['signals']:4d} after={t['after_pct']:7.3f} normal={t['normal_pct']:6.3f} "
              f"median={t['after_median_pct']:6.3f}/{t['normal_median_pct']:6.3f} up={t['up_share_pct']}/{t['normal_up_share_pct']} "
              f"p={t['p']:.4f} ({t['others_as_good_of_100']}/100) up_p={t['up_p']:.4f} passed={t['passed']}")
print("totals", summary["totals"], "| after:", summary["tried_after"]["totals_other_days"], summary["tried_after"]["totals_own_level"])
