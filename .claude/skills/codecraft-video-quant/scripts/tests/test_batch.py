"""Many rules on many markets, and the two questions viewers ask next: other holding times, and the best setting."""
import numpy as np
import pytest

from codecraft import signals as S


@pytest.fixture(scope="module")
def prices():
    rng = np.random.default_rng(8)
    return {n: S.Market(np.arange(1500) * 86400, 100 * np.exp(np.cumsum(rng.normal(0.0002, 0.012, 1500)))) for n in ("A", "B")}


BUY = S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), 35), "up")
SELL = S.Rule(lambda m: S.crosses_above(S.rsi(m.close, 14), 65), "down")
NEVER = S.Rule(lambda m: np.zeros(len(m.close), bool), "up")


def test_every_rule_on_every_market_with_the_count_of_tries(prices):
    got = S.test_all(prices, {"buy": BUY, "sell": SELL}, days=20)
    assert got["assets"]["B"]["tests"]["sell"] == S.after(SELL.signal(prices["B"]), prices["B"].close, 20, "down")
    assert got["assets"]["A"]["from"] == "1970-01-01" and got["assets"]["A"]["to"] == prices["A"].day(-1)
    assert got["totals"] == S.totals(t for a in got["assets"].values() for t in a["tests"].values()) and got["totals"]["tests"] == 4
    assert got["days"] == 20 and got["pass_below_pct"] == 5


def test_a_rule_that_never_happened_is_shown_and_not_counted(prices):
    got = S.test_all(prices, {"buy": BUY, "never": NEVER})
    assert got["assets"]["A"]["tests"]["never"] == {"signals": 0} and got["totals"]["tests"] == 2


def test_a_rule_can_be_judged_among_some_days_only(prices):
    up = lambda m: m.close > S.sma(m.close, 200)
    got = S.test_all(prices, {"dip": BUY._replace(among=up)})["assets"]["A"]["tests"]["dip"]
    m = prices["A"]
    assert got == S.after(BUY.signal(m), m.close, 20, "up", among=up(m))


def test_the_same_rule_held_for_other_times(prices):
    got = S.other_days(prices, BUY, days=(5, 40))
    assert set(got["A"]) == {"d5", "d40"}
    assert got["B"]["d40"] == S.after(BUY.signal(prices["B"]), prices["B"].close, 40, "up")


def test_the_best_setting_is_chosen_on_the_first_half_and_judged_on_the_second(prices):
    make = lambda level: S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), level), "up")
    got = S.tune(prices, make, [30, 35, 40, 45], days=20)["A"]
    p = prices["A"].close
    later = np.array([(p[i + 21] / p[i + 1] - 1) * 100 for i in range(len(p) - 21)])
    half = len(later) // 2
    first = later[:half - 20]                                             # a trade still open at the half may not help to choose
    edge = {v: first[make(v).signal(prices["A"])[:half - 20]].mean() - first.mean() for v in (30, 35, 40, 45)
            if make(v).signal(prices["A"])[:half - 20].sum() >= 10}
    assert got["choice"] == max(edge, key=edge.get) and got["first_half_edge_pct"] == pytest.approx(max(edge.values()), abs=6e-4)
    s = make(got["choice"]).signal(prices["A"])
    assert got["second_half"] == S.after(s, p, 20, "up", among=np.arange(len(p)) >= half) and got["tried"] == 4
    assert got["second_half_edge_pct"] == pytest.approx(got["second_half"]["after_pct"] - got["second_half"]["normal_pct"], abs=1e-9)


def test_no_setting_with_enough_signals_says_so(prices):
    got = S.tune(prices, lambda v: NEVER, [1, 2])["A"]
    assert got == {"choice": None, "tried": 2}
