"""How far does one thing move with another? Checked against numpy's own line and a slow, obvious count."""
import re
from pathlib import Path

import numpy as np
import pytest

from codecraft import signals as S

HEAT, CUPS = np.array([31.0, 32, 33, 34, 35]), np.array([42.0, 42, 50, 56, 60])


@pytest.fixture(scope="module")
def pair():
    rng = np.random.default_rng(5)
    x = rng.normal(0, 1, 400)
    return x, 0.3 * x + rng.normal(0.1, 1, 400)


def test_the_line_of_a_drinks_stall_worked_out_by_hand():
    line = S.line(HEAT, CUPS)
    assert (line.slope, line.start) == pytest.approx((5, -115))                       # 40 45 50 55 60 cups on the line
    assert line.left == pytest.approx([2, -3, 0, 1, 0])
    assert line.r2_pct == pytest.approx(100 * (1 - 14 / 264))                         # 4 + 9 + 0 + 1 left of 64 + 64 + 0 + 36 + 100


def test_the_line_is_numpys_line(pair):
    x, y = pair
    line = S.line(x, y)
    assert (line.slope, line.start) == pytest.approx(tuple(np.polyfit(x, y, 1))) and line.r2_pct == pytest.approx(100 * np.corrcoef(x, y)[0, 1] ** 2)


def test_wrong_pairings_are_every_shift_but_the_near_ones(pair):
    x, y = pair
    slow = np.array([np.polyfit(np.roll(x, k), y, 1)[0] for k in range(20, len(x) - 20)])
    real = np.polyfit(x, y, 1)[0]
    got = S.follows(x, y)
    assert got["others"] == len(slow) == 360 and got["steepest_other"] == round(np.abs(slow).max(), 3)
    assert got["p"] == round(np.mean(np.abs(slow) >= abs(real)), 4) == 0 and got["passed"]
    apart = S.follows(np.roll(x, 100), y)                                             # the right pairing is now one of the others
    k = np.array([np.polyfit(np.roll(x, 100 + s), y, 1)[0] for s in range(20, len(x) - 20)])
    assert apart["p"] == round(np.mean(np.abs(k) >= abs(np.polyfit(np.roll(x, 100), y, 1)[0])), 4) and not apart["passed"]
    assert apart["others_as_steep_of_100"] == round(100 * apart["p"]) and apart["steepest_other"] == round(abs(real), 3)


def test_the_line_of_the_first_half_is_judged_on_the_second(pair):
    x, y = pair
    got, (b, a) = S.follows(x, y), np.polyfit(x[:200], y[:200], 1)
    miss, plain = np.sum((y[200:] - a - b * x[200:]) ** 2), np.sum((y[200:] - y[:200].mean()) ** 2)
    assert got["first_half_slope"] == round(b, 3) and got["second_half_slope"] == round(np.polyfit(x[200:], y[200:], 1)[0], 3)
    assert got["first_half_line_on_second_r2_pct"] == round(100 * (1 - miss / plain), 2)


def test_what_followed_the_days_x_rose_and_fell_is_counted_beside_any_day():
    x, y = np.tile([1.0, -1], 40), np.tile([2.0, -1], 40)
    got = S.follows(x, y)
    assert (got["after_up_pct"], got["any_day_pct"], got["rose_after_up_pct"], got["rose_any_day_pct"]) == (2, 0.5, 100, 50)
    assert (got["after_down_pct"], got["rose_after_down_pct"]) == (-1, 0)
    never_down = S.follows(np.r_[x[:40] + 2, x[40:] + 2], y)
    assert never_down["after_down_pct"] is None and never_down["rose_after_down_pct"] is None


@pytest.mark.parametrize("x, y, why", [(np.zeros(100), np.arange(100.0), "never moves"), (np.arange(30.0), np.arange(30.0), "too few"),
                                       (np.arange(100.0), np.arange(99.0), "as many")])
def test_pairs_that_cannot_make_a_line_say_why(x, y, why):
    with pytest.raises(ValueError, match=why):
        S.follows(x, y)


def market(days, close):
    t = np.array(days, dtype="datetime64[D]").astype("datetime64[s]").astype(np.int64)
    c = np.array(close, float)
    return S.Market(t, c, c, c, np.zeros(len(c)))


def test_a_line_needs_enough_wrong_pairings_to_be_compared_with():
    """With one other pairing, being steeper than it is no find. A line on points that repeat exactly ties with every pairing (the last digit called some of them losses)."""
    rng = np.random.default_rng(0)
    x, y = rng.normal(size=(2, 59))
    with pytest.raises(ValueError, match="too few"):
        S.follows(x, y)
    assert S.follows(*rng.normal(size=(2, 60)))["p"] >= 0
    wave = np.tile([1.0, 2.5, -0.7, 0.3], 60)
    assert S.follows(wave, 3 * wave)["p"] == pytest.approx(np.mean([k % 4 == 0 for k in range(20, 221)]), abs=0.01)


def test_last_night_is_the_one_session_between_two_days():
    day = market(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-12"], [1, 1, 1, 1, 1])
    night = market(["2026-01-02", "2026-01-05", "2026-01-06", "2026-01-08", "2026-01-09"], [100, 110, 99, 99, 198])
    at, change, left_out = S.last_night(day, night)
    # 6 Jan follows the session of the 5th, 7 Jan that of the 6th; 8 Jan had none (closed on the 7th); 12 Jan had two (8th and 9th)
    assert list(at) == [1, 2] and change == pytest.approx([10, -10]) and left_out == {"none": 1, "several": 1}


def test_the_lines_in_the_guide_run_and_every_key_is_explained_there():
    page = (Path(__file__).resolve().parents[2] / "references" / "test-a-belief.md").read_text(encoding="utf-8")
    part = page.split("## When one thing is said to move with another")[1].split("\n## ")[0]
    rng = np.random.default_rng(2)
    days = [str(d) for d in np.arange("2020-01-01", "2020-12-31", dtype="datetime64[D]")]
    names = {"S": S, "prices": {k: market(days, 100 * np.exp(np.cumsum(rng.normal(0, 0.01, len(days))))) for k in ("TDEX", "S&P 500")}}
    exec(re.search(r"```python\n(.*?)```", part, re.S)[1], names)
    assert names["out"]["days"] == len(days) - 2                                     # the first night has no session before it, the first day no close
    assert set(names["out"]) <= set(re.findall(r"`(\w+)`", part)), set(names["out"]) - set(re.findall(r"`(\w+)`", part))


@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf])
@pytest.mark.parametrize("which", ["x", "y"])
def test_a_change_that_is_not_a_number_stops_the_line_and_is_named(pair, which, value):
    """One missing change among 80 made the slope NaN and the line a find (p = 0)."""
    broken = {"x": pair[0][:80].copy(), "y": pair[1][:80].copy()}
    broken[which][2] = value
    for ask in (S.follows, S.line):
        with pytest.raises(ValueError, match=f"{which}: 1 of 80 .*place 2"):
            ask(broken["x"], broken["y"])


def test_last_night_names_a_broken_close():
    night = market(["2020-01-01", "2020-01-02", "2020-01-03"], [100, 0, 102])
    with pytest.raises(ValueError, match="night: 1 of 3 .*2020-01-02"):
        S.last_night(market(["2020-01-02", "2020-01-03", "2020-01-04"], [1, 1, 1]), night)


def test_a_line_without_a_direction_is_refused_and_one_without_a_fit_says_so():
    with pytest.raises(ValueError, match="x never moves"):
        S.line(np.full(9, 0.1), np.arange(9.0))
    level = S.line(np.arange(9.0), np.full(9, 0.1))
    assert level.slope == pytest.approx(0) and level.r2_pct is None                   # no ups and downs to account for


def test_a_half_that_cannot_have_a_line_says_so_and_the_whole_stands(pair):
    """x that lay still in the first half gave NaN for that half, which no JSON reader takes."""
    import json
    x, y = pair[0][:120].copy(), pair[1][:120].copy()
    still = np.full(60, 0.1)                                                          # 0.1 has no exact form: its average is a little off it
    whole = ("slope", "r2_pct", "p", "passed", "any_day_pct")
    first, second = S.follows(np.r_[still, x[60:]], y), S.follows(np.r_[x[:60], still], y)
    assert (first["first_half_slope"], first["first_half_line_on_second_r2_pct"], first["x_never_moves_in"]) == (None, None, ["first_half"])
    assert first["second_half_slope"] == round(np.polyfit(x[60:], y[60:], 1)[0], 3)
    assert (second["second_half_slope"], second["x_never_moves_in"]) == (None, ["second_half"]) and second["first_half_line_on_second_r2_pct"] is not None
    assert first["slope"] == round(np.polyfit(np.r_[still, x[60:]], y, 1)[0], 3) and all(first[k] is not None for k in whole)
    plain = S.follows(x, np.r_[np.tile([1.0, -1], 30), np.zeros(60)])                 # the second half is the first half's average on every day
    assert plain["first_half_line_on_second_r2_pct"] is None and "x_never_moves_in" not in plain
    json.dumps([first, second, plain], allow_nan=False)


def test_the_pass_mark_is_put_to_the_whole_p_of_a_line_too(monkeypatch):
    from codecraft.signals import chance
    assert [chance.shown(p) for p in (50 / 1001, 0.05, 0.0499, 0.2 / 3, 250 / 5001, 0.0)] == [0.04995, 0.05, 0.0499, 0.0667, 0.04999, 0.0]
    x, y = np.random.default_rng(3).normal(size=(2, 1041))                            # 1001 other pairings
    for k in range(1041):
        got = S.follows(np.roll(x, k), y)
        if round(got["p"] * 1001) == 50:
            break
    assert round(got["p"] * 1001) == 50 and got["passed"] and got["p"] < 0.05
