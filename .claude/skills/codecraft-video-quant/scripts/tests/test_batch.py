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


def test_the_best_setting_is_chosen_and_judged_among_the_same_days_as_the_rule(prices):
    """The days of `among` were forgotten while choosing and written over while judging: a rule with no day left still found 25 signals."""
    m = prices["A"]
    calm = lambda m: np.arange(len(m.close)) % 3 != 0
    make = lambda level: S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), level), "up", among=calm)
    got = S.tune({"A": m}, make, [35, 40, 45, 50], days=5)["A"]
    later = (m.close[6:] / m.close[1:-5] - 1) * 100
    half = len(later) // 2
    ok = calm(m)[:half - 5]
    edge = {v: later[:half - 5][make(v).signal(m)[:half - 5] & ok].mean() - later[:half - 5][ok].mean() for v in (35, 40, 45, 50)
            if (make(v).signal(m)[:half - 5] & ok).sum() >= 10}
    assert got["choice"] == max(edge, key=edge.get) and got["first_half_edge_pct"] == pytest.approx(max(edge.values()), abs=6e-4)
    assert got["second_half"] == S.after(make(got["choice"]).signal(m), m.close, 5, "up", among=calm(m) & (np.arange(len(m.close)) >= half))
    no_day, early = (S.tune({"A": m}, lambda v, w=w: S.Rule(lambda m: np.arange(len(m.close)) % 2 == 0, "up", among=w), [1], days=1)["A"]
                     for w in (lambda m: np.zeros(len(m.close), bool), lambda m: np.arange(len(m.close)) < 700))
    assert no_day == {"choice": None, "tried": 1}
    assert early["choice"] == 1 and early["second_half"] == {"signals": 0, "too_few_days": 0}


def test_a_market_with_too_few_days_says_so_and_the_others_go_on(prices):
    """One short history stopped the whole run. `signals` 0 (it never happened) is not the same as too few days to compare it with."""
    import json
    every_other = S.Rule(lambda m: np.arange(len(m.close)) % 2 == 0, "up")
    short = {"S": S.Market(np.arange(60) * 86400, 100.0 + np.arange(60)), "XS": S.Market(np.arange(9) * 86400, 100.0 + np.arange(9)), **prices}
    one_day = S.test_all(short, {"one": every_other._replace(among=lambda m: np.arange(len(m.close)) == 4)}, days=1)
    assert one_day["assets"]["S"]["tests"]["one"] == {"signals": 1, "too_few_days": 1} and one_day["totals"]["tests"] == 0
    got = S.test_all(short, {"buy": every_other}, days=20)
    assert got["assets"]["XS"]["tests"]["buy"] == {"signals": 0, "too_few_days": 0} and got["totals"]["tests"] == 3
    best = S.tune(short, lambda _: every_other, [1], days=20)
    assert best["S"] == {"choice": None, "tried": 1, "too_few_days": 0} == best["XS"] and best["A"]["choice"] == 1
    assert S.tune({"S": S.Market(np.arange(70) * 86400, 100.0 + np.arange(70))}, lambda _: every_other, [1], days=20)["S"]["too_few_days"] == 4
    assert "NaN" not in json.dumps([one_day, got, best])


def test_an_empty_market_does_not_stop_the_others(prices):
    """`from` was read from the first day of a market that has none. Its rule is not asked either: a 20-day average of nothing is an error."""
    none, rule = S.Market(np.array([]), np.array([])), S.Rule(lambda m: m.close > S.sma(m.close, 20), "up")
    alone, got = S.test_all(prices, {"r": rule}), S.test_all({"none": none, **prices}, {"r": rule})
    assert got["assets"]["none"] == {"from": None, "to": None, "tests": {"r": {"signals": 0, "too_few_days": 0}}}
    assert {k: v for k, v in got["assets"].items() if k != "none"} == alone["assets"] and got["totals"] == alone["totals"]
    assert S.other_days({"none": none}, rule, days=(5,)) == {"none": {"d5": {"signals": 0, "too_few_days": 0}}}
    assert S.tune({"none": none}, lambda _: rule, [1])["none"]["choice"] is None and S.rounds({"none": none}, rule)["none"]["rounds"] == 0


@pytest.mark.parametrize("ask", [lambda p, r: S.test_all(p, {"r": r}), lambda p, r: S.other_days(p, r), lambda p, r: S.tune(p, lambda _: r, [1]), lambda p, r: S.rounds(p, r)])
@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf, 0.0])
def test_a_broken_price_is_named_with_its_market_and_its_day(prices, ask, value):
    close = prices["B"].close.copy()
    close[700] = value
    with pytest.raises(ValueError, match="B: 1 of 1500 .*1971-12-02"):
        ask({"A": prices["A"], "B": prices["B"]._replace(close=close)}, BUY)


def test_tuning_refuses_a_signal_for_other_days_than_the_prices(prices):
    with pytest.raises(ValueError, match="signal has 1501 days"):
        S.tune(prices, lambda _: S.Rule(lambda m: np.zeros(len(m.close) + 1, bool), "up"), [1])
