"""Does a chart signal beat an ordinary day? Checked against a slow, obvious version of every calculation."""
import json

import numpy as np
import pytest

from codecraft import signals as S
from codecraft.facts import evidence
from codecraft.signals import prices


@pytest.fixture(scope="module")
def price():
    return 100 * np.exp(np.cumsum(np.random.default_rng(3).normal(0.0002, 0.012, 1500)))


def test_sma_is_the_plain_average_and_missing_before_it_exists(price):
    m = S.sma(price, 50)
    assert np.isnan(m[:49]).all() and m[49] == pytest.approx(price[:50].mean()) and m[-1] == pytest.approx(price[-50:].mean())


def test_rsi_by_hand():
    up, flat = np.arange(1.0, 40.0), np.full(40, 5.0)
    assert S.rsi(up, 14)[-1] == 100 and S.rsi(up[::-1], 14)[-1] == 0 and S.rsi(flat, 14)[-1] == 50
    p = np.array([10, 11, 10.5, 11.5, 11.0])                        # Wilder, period 2: seed on 2 changes, then smooth
    gain, loss = (1 + 0) / 2, (0 + 0.5) / 2
    gain, loss = (gain + 1) / 2, loss / 2
    gain, loss = gain / 2, (loss + 0.5) / 2
    assert S.rsi(p, 2)[-1] == pytest.approx(100 * gain / (gain + loss))


def test_the_first_rsi_is_not_counted_as_a_crossing():
    price = np.r_[100 - np.arange(20.0), 80 + np.arange(20.0)]              # falling from the first day: RSI is 0 as soon as it exists
    r = S.rsi(price, 14)
    assert np.isnan(r[:14]).all() and r[14] == 0
    assert not S.crosses_below(r, 30).any()                                # nobody saw it above 30, so nobody saw it fall below


def test_crosses_fire_once_on_the_day_it_happens():
    x = np.array([np.nan, 1, 3, 4, 2, 1, 3])
    assert list(np.flatnonzero(S.crosses_above(x, 2))) == [2, 6]
    assert list(np.flatnonzero(S.crosses_below(x, 2))) == [5]
    assert list(np.flatnonzero(S.crosses_above(x, np.full(7, 2.0)))) == [2, 6]


def test_nothing_crosses_out_of_missing_values():
    assert not S.crosses_above(np.array([np.nan, np.nan, 5.0, 6.0]), 2).any()


def test_after_matches_a_slow_count_of_every_shift(price):
    signal = S.crosses_below(S.rsi(price, 14), 35)
    got = S.after(signal, price, days=20, expect="up")
    n = len(price) - 21
    later = np.array([(price[i + 21] / price[i + 1] - 1) * 100 for i in range(n)])      # bought the day after the signal
    days = np.flatnonzero(signal[:n])
    real = later[days].mean()
    shifts = [later[(days + k) % n].mean() for k in range(1, n)]
    assert got["signals"] == len(days) and got["after_pct"] == pytest.approx(real, abs=6e-4)
    assert got["normal_pct"] == pytest.approx(later.mean(), abs=6e-4)
    assert got["p"] == pytest.approx(np.mean([s >= real for s in shifts]), abs=1e-3)
    assert got["others_as_good_of_100"] == round(got["p"] * 100) and got["others"] == len(shifts) and got["passed"] == (got["p"] < 0.05)


def test_expect_down_counts_the_other_side(price):
    signal = S.crosses_above(S.rsi(price, 14), 65)
    up, down = (S.after(signal, price, 20, e)["p"] for e in ("up", "down"))
    assert up + down == pytest.approx(1, abs=0.01)
    with pytest.raises(ValueError, match="up.*down"):
        S.after(signal, price, 20, "sideways")


def test_only_some_days_count(price):
    where = price > np.nan_to_num(S.sma(price, 200), nan=np.inf)
    signal = S.crosses_below(S.rsi(price, 14), 45)
    n = len(price) - 21
    got = S.after(signal, price, 20, "up", among=where)
    assert got["signals"] == (signal & where)[:n].sum()
    assert got["normal_pct"] == pytest.approx(((price[21:] / price[1:-20] - 1) * 100)[where[:n]].mean(), abs=6e-4)


def test_too_few_signals_is_an_error_not_a_number(price):
    with pytest.raises(ValueError, match="never"):
        S.after(np.zeros(len(price), bool), price, 20, "up")


def test_a_signal_no_other_placing_can_differ_from_is_not_a_find():
    """On every day, or on every 5th day exactly: the other placings tie, and the last digit of the arithmetic counted 59 ties of 59 as losses (p 0, passed)."""
    rising = 100.0 + np.arange(62)
    got = S.after(np.ones(62, bool), rising, 1, "up")
    assert got["p"] == 1 and not got["passed"] and S.after(np.ones(62, bool), rising, 1, "down")["p"] == 1
    for seed in range(30):
        p = 100 * np.exp(np.cumsum(np.random.default_rng(seed).normal(0, 0.01, 306)))
        every5, later = np.arange(306) % 5 == 0, (p[6:] / p[1:-5] - 1) * 100
        for expect, sign in (("up", 1), ("down", -1)):
            real = later[every5[:300]].mean()
            slow = np.mean([sign * later[np.roll(every5[:300], k)].mean() >= sign * real - 1e-9 for k in range(1, 300)])
            assert S.after(every5, p, 5, expect)["p"] == pytest.approx(slow, abs=6e-5) and slow > 0.19


def test_too_few_days_to_compare_is_said_in_words(price):
    """With 5 other placings the best of 6 "passes" by being first of 6. One day left gave a NaN error, and fewer days than the holding time an index error."""
    few = np.zeros(1500, bool)
    few[100:115] = True
    for p, among in ((price, few), (price[:15], None), (price[:21], None)):
        with pytest.raises(ValueError, match="too few days"):
            S.after(np.ones(len(p), bool), p, 20, "up", among=among)


def test_a_random_signal_passes_about_one_time_in_twenty(price):
    rng, passed = np.random.default_rng(5), 0
    for _ in range(400):
        passed += S.after(rng.random(len(price)) < 0.03, price, 20, "up")["passed"]
    assert 8 <= passed <= 34


def test_totals_say_what_luck_alone_gives():
    r = lambda p: {"p": p, "passed": p < 0.05}
    assert S.totals([r(0.5)] * 15 + [r(0.01)]) == {"tests": 16, "passed": 1, "expected_by_chance": 0.8}


def test_peaks_are_dated_when_they_are_known():
    p = np.array([1, 2, 3, 9, 3, 2, 3, 4, 10, 4, 3, 2.0])
    osc = np.array([50, 50, 60, 80, 60, 50, 50, 60, 65, 50, 50, 50.0])
    assert list(np.flatnonzero(S.divergence(p, osc, "bearish", width=2, within=10))) == [10]       # peak on day 8, known on day 10
    assert list(np.flatnonzero(S.divergence(-p + 20, 100 - osc, "bullish", width=2, within=10))) == [10]


def test_prices_round_trip_and_name_their_dates(tmp_path):
    t = np.arange(5) * 86400
    S.save_prices(tmp_path / "prices.npz", {"S&P 500": (t, np.arange(1.0, 6.0))})
    back = S.load_prices(tmp_path / "prices.npz")
    assert list(back) == ["S&P 500"] and back["S&P 500"].close[-1] == 5 and back["S&P 500"].day(1) == "1970-01-02"


def test_a_data_script_can_import_the_test_when_the_check_reruns_it(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "gen.py").write_text("import json\nfrom codecraft import signals\n"
                                              "json.dump({'n': signals.PASS_BELOW}, open('out.json', 'w'))\n")
    (tmp_path / "data" / "out.json").write_text('{"n": 0.05}')
    assert evidence.rerun(tmp_path, "data/gen.py", must_write=("data/out.json",)) == []


def test_fetch_reads_the_feed_and_skips_missing_days(monkeypatch):
    feed = {"chart": {"result": [{"timestamp": [0, 86400, 172800], "indicators": {"quote": [{"close": [1.0, None, 3.0]}]}}]}}
    monkeypatch.setattr(prices, "_get", lambda url: json.dumps(feed).encode())
    m = S.fetch("^GSPC")
    assert list(m.time) == [0, 172800] and list(m.close) == [1.0, 3.0] and m.high is None


def test_how_often_it_went_up_is_judged_too(price):
    signal = np.zeros(len(price), bool)
    signal[[100, 130, 400, 777]] = True
    got, later = S.after(signal, price, 10, "up"), price[11:] / price[1:-10] - 1
    where = np.flatnonzero(signal[:len(later)])
    real = (later[where] > 0).mean()
    shifts = [(later[(where + k) % len(later)] > 0).mean() for k in range(1, len(later))]
    assert got["up_p"] == pytest.approx(np.mean([s >= real - 1e-9 for s in shifts]), abs=1e-3)
    assert got["others_up_as_often_of_100"] == round(got["up_p"] * 100)


def test_a_rule_with_an_exit_marks_the_days_it_is_in_the_market():
    buy, sell = np.zeros(8, bool), np.zeros(8, bool)
    buy[[1, 2, 6]], sell[[0, 4]] = True, True
    assert list(np.flatnonzero(S.between(buy, sell))) == [1, 2, 3, 6, 7]     # bought on 1, out on 4, bought again on 6


def test_the_data_script_in_the_guide_runs_and_gives_the_keys_the_guide_names(tmp_path):
    """references/test-a-belief.md is how a writer learns the test without opening this code, so its example has to work."""
    import json
    import re
    import subprocess
    import sys
    from pathlib import Path
    scripts = Path(__file__).resolve().parents[1]
    page = (scripts.parent / "references" / "test-a-belief.md").read_text(encoding="utf-8")
    (tmp_path / "gen_rsi.py").write_text(re.search(r"```python\n(.*?)```", page, re.S)[1], encoding="utf-8")
    rng, days = np.random.default_rng(3), np.arange(3000) * 86400
    S.save_prices(tmp_path / "prices.npz", {name: S.Market(days, 100 * np.exp(np.cumsum(rng.normal(0, 0.02, 3000)))) for name in ("ก", "ข")})
    subprocess.run([sys.executable, "gen_rsi.py"], cwd=tmp_path, env={"PYTHONPATH": str(scripts), "PATH": ""}, check=True)
    out = json.loads((tmp_path / "rsi_summary.json").read_text(encoding="utf-8"))
    one = out["main"]["assets"]["ก"]["tests"]["sell70"]
    named = set(re.findall(r"^\| `(\w+)`", page, re.M))                    # the keys the page's tables explain
    assert set(one) <= named and set(out["main"]["totals"]) <= named and set(out["own_level"]["ก"]) <= named
    assert set(out["other_days"]["sell70"]["ก"]) == {"d5", "d10", "d40", "d60"} and set(out["wider"]["assets"]["ข"]["tests"]) == {"sell80", "buy20"}


BAD = [np.nan, np.inf, -np.inf, 0.0, -5.0]


@pytest.mark.parametrize("value", BAD)
@pytest.mark.parametrize("place", [0, 1, 30, 61])
def test_a_price_that_cannot_be_one_stops_the_test_and_is_named(value, place):
    """One missing close among 62 made the ordinary day NaN, every comparison false, and the signal a find (p = 0)."""
    broken = 100 + np.cumsum(np.sin(np.arange(62) * 1.7))
    broken[place] = value
    with pytest.raises(ValueError, match=rf"price: 1 of 62 .*place {place}\b"):
        S.after(np.arange(62) % 2 == 1, broken, 1, "up")


@pytest.mark.parametrize("signal, among, which", [(61, None, "signal"), (63, None, "signal"), (62, 61, "among"), (62, 63, "among")])
def test_a_signal_for_other_days_than_the_prices_is_refused(signal, among, which):
    """One day too many was cut off without a word, so every signal could stand beside the wrong day."""
    with pytest.raises(ValueError, match=f"{which} has .* days and the prices 62"):
        S.after(np.ones(signal, bool), 100.0 + np.arange(62) % 7, 1, "up", among=None if among is None else np.ones(among, bool))


def test_the_pass_mark_is_put_to_the_whole_p_not_to_the_rounded_one():
    """50 of 1001 placings is below 0.05, and was turned down because 0.04995 rounds to 0.05."""
    price = 100.0 + np.arange(1004)                                                   # each later day gains less, so 50 days do better than day 50
    got = S.after(np.arange(1004) == 50, price, 1, "up")
    assert got["others"] == 1001 and got["passed"] and 0.0499 < got["p"] < 0.05
    one_later = S.after(np.arange(1004) == 51, price, 1, "up")
    assert one_later["p"] == round(51 / 1001, 4) and not one_later["passed"]
    exactly = S.after(np.arange(1003) == 50, 100.0 + np.arange(1003), 1, "up")        # 50 of 1000 is the mark itself, not below it
    assert (exactly["others"], exactly["p"], exactly["passed"]) == (1000, 0.05, False)


def test_an_empty_history_has_no_first_usable_day():
    none = np.array([])
    assert S.Market(none, none, none, none, none).usable_from("volume") is None is S.Market(none, none, none, none, none).usable_from("high")
