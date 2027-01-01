"""A rule that says when to buy AND when to sell: how often it gains, how much each time, and what the money becomes."""
import re
from pathlib import Path

import numpy as np
import pytest

from codecraft import signals as S


def market(close):
    c = np.asarray(close, float)
    return S.Market(np.arange(len(c)) * 86400, c, c, c, np.zeros(len(c)))


def held(days):
    return S.Rule(lambda m: np.asarray(days, bool), "up")


def test_two_rounds_by_hand():
    got = S.rounds({"A": market([10, 11, 12, 10, 8, 9, 12])}, held([1, 1, 0, 0, 1, 0, 0]))["A"]      # known at a close, traded at the next one
    assert (got["rounds"], got["won"], got["won_pct"]) == (2, 1, 50.0)                               # 11 to 10, then 9 to 12
    assert (got["average_win_pct"], got["average_loss_pct"], got["average_pct"]) == (33.33, -9.09, 12.12)
    assert (got["worst_pct"], got["worst_from"], got["worst_to"]) == (-9.1, "1970-01-02", "1970-01-04")
    assert got["rule_100_becomes"] == round(100 * 10 / 11 * 12 / 9) and got["hold_100_becomes"] == round(100 * 12 / 11)
    assert got["in_market_pct"] == 60.0 and got["days_a_round"] == 1.5
    assert (got["from"], got["to"]) == ("1970-01-02", "1970-01-07")


def test_a_round_still_open_on_the_last_day_is_in_the_money_but_is_not_a_round():
    got = S.rounds({"A": market([10, 10, 12, 12, 6])}, held([1, 0, 0, 1, 1]))["A"]
    assert got["rounds"] == 1 and got["won"] == 1 and got["average_loss_pct"] is None
    got = S.rounds({"A": market([10, 10, 12, 12, 6])}, held([0, 0, 1, 1, 1]))["A"]
    assert got["rounds"] == 0 and got["rule_100_becomes"] == 50 and got["won_pct"] is None


def test_the_deepest_fall_is_from_the_highest_the_money_has_been():
    got = S.rounds({"A": market([10, 10, 20, 5, 10])}, held([1, 1, 1, 1, 1]))["A"]
    assert got["rule_deepest_fall_pct"] == got["hold_deepest_fall_pct"] == -75.0
    got = S.rounds({"A": market([10, 10, 20, 5, 10])}, held([1, 0, 1, 1, 1]))["A"]
    assert got["rule_deepest_fall_pct"] == 0.0


def test_days_before_there_is_a_line_do_not_count_for_either_side():
    c = np.r_[np.linspace(50, 100, 10), 100, 110, 121]
    got = S.rounds({"A": market(c)}, held(np.r_[np.zeros(9), 1, 1, 1, 1]), first=9)["A"]
    assert got["hold_100_becomes"] == got["rule_100_becomes"] == 121 and got["in_market_pct"] == 100.0


def test_the_years_run_from_the_first_close_that_can_be_traded():
    got = S.rounds({"A": market(np.full(732, 10.0))}, held(np.zeros(732)))["A"]
    assert got["years"] == 2.0 and got["from"] == "1970-01-02" and got["to"] == "1972-01-02"


def test_a_round_that_gives_back_the_price_paid_is_not_a_gain():
    got = S.rounds({"A": market([10, 10, 12, 10, 10])}, held([1, 1, 0, 0, 0]))["A"]
    assert (got["rounds"], got["won"], got["average_win_pct"], got["average_loss_pct"]) == (1, 0, None, 0.0)


def test_it_agrees_with_a_slow_count_day_by_day():
    c = 100 * np.exp(np.cumsum(np.random.default_rng(8).normal(0.0003, 0.015, 900)))
    rule = S.Rule(lambda m: np.nan_to_num(S.sma(m.close, 20), nan=np.inf) < m.close, "up")
    m, first = market(c), 19
    got, says = S.rounds({"A": m}, rule, first=first)["A"], rule.signal(m)
    money, bought, results = 1.0, None, []
    for day in range(first + 1, len(c)):                                    # each close: act on what yesterday's close said
        if bought is not None:
            money *= c[day] / c[day - 1]
        if says[day - 1] and bought is None:
            bought = c[day]
        elif not says[day - 1] and bought is not None:
            results.append(c[day] / bought - 1); bought = None
    assert got["rounds"] == len(results) and got["won"] == sum(r > 0 for r in results)
    assert got["rule_100_becomes"] == round(100 * money)
    assert got["average_loss_pct"] == pytest.approx(100 * np.mean([r for r in results if r <= 0]), abs=0.006)


def test_the_guide_names_every_key():
    page = (Path(__file__).resolve().parents[2] / "references" / "test-a-belief.md").read_text(encoding="utf-8")
    got = S.rounds({"A": market([10, 11, 12, 10, 8, 9, 12])}, held([1, 1, 0, 0, 1, 0, 0]))["A"]
    assert "S.rounds(" in page and not [k for k in got if not re.search(rf"`{k}`", page)]


def test_the_deepest_fall_says_from_which_day_to_which():
    assert S.deepest_fall(np.array([10, 12, 9, 15, 14, 6, 20.0])) == {"fall_pct": -60.0, "top": 3, "low": 5}
    assert S.deepest_fall(np.array([1, 2, 3.0]))["fall_pct"] == 0.0


def test_a_rule_judged_among_some_days_only_is_not_followed_as_if_it_were_for_every_day():
    """`among` says which days count, not when to sell, so money cannot follow it: the days belong in the signal, or in `first`."""
    with pytest.raises(ValueError, match="among.*signal"):
        S.rounds({"A": market([10, 11, 12, 10])}, held([1, 1, 0, 0])._replace(among=lambda m: np.ones(4, bool)))


def test_a_market_too_short_to_trade_in_does_not_stop_the_others():
    long = market([10, 11, 12, 10, 9, 12])
    got = S.rounds({"new": market([10]), "A": long}, S.Rule(lambda m: np.ones(len(m.close), bool), "up"), first=1)
    assert got["new"] == {"rounds": 0, "too_few_days": 0} and got["A"] == S.rounds({"A": long}, S.Rule(lambda m: np.ones(6, bool), "up"), first=1)["A"]


def test_the_deepest_fall_of_a_broken_record_is_refused():
    """The place of the NaN came back as the low."""
    with pytest.raises(ValueError, match="money: 1 of 3 .*place 1"):
        S.deepest_fall(np.array([100, np.nan, 50]))
    assert S.deepest_fall(np.array([100, 0.0]))["fall_pct"] == -100                   # all of it lost is a fall, not a fault
