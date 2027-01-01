"""Daily prices: what is kept, and from when each part of it can be trusted."""
import json

import numpy as np
import pytest

from codecraft import signals as S
from codecraft.signals import prices, store


def market(days=1000, **change):
    close = np.linspace(100, 200, days)
    return S.Market(np.arange(days) * 86400, close, close + 1, close - 1, np.full(days, 5.0))._replace(**change)


def test_a_field_is_usable_from_the_day_its_gaps_end():
    volume = np.r_[np.zeros(400), np.full(600, 5.0)]
    start = market(volume=volume).usable_from("volume")
    assert "1971-01-01" <= start <= "1971-02-05"                        # day 400 is 1971-02-05; a tenth of a stretch may be missing
    assert market().usable_from("volume") == "1970-01-01" == market().usable_from("high")


def test_a_day_whose_high_is_its_low_is_not_a_real_range():
    m = market()
    copied = np.r_[m.close[:300], (m.close + 1)[300:]]
    assert market(high=copied, low=np.r_[m.close[:300], m.low[300:]]).usable_from("low") > "1970-09-01"


def test_a_field_that_is_missing_or_never_good_enough():
    assert S.Market(np.arange(5), np.ones(5)).usable_from("volume") is None
    assert market(volume=np.zeros(1000)).usable_from("volume") is None
    assert market(volume=np.r_[np.full(900, 5.0), np.zeros(100)]).usable_from("volume") is None
    with pytest.raises(ValueError, match="close"):
        market().usable_from("close")


def test_everything_survives_the_file_and_an_older_file_still_opens(tmp_path):
    f, m = tmp_path / "prices.npz", market(10)
    S.save_prices(f, {"ทองคำ": m, "เก่า": S.Market(m.time, m.close)})
    got = S.load_prices(f)
    assert all(np.array_equal(a, b) for a, b in zip(got["ทองคำ"], m)) and got["เก่า"].high is None
    np.savez(f, names=np.array(["A"]), t0=m.time, p0=m.close)           # as written before highs, lows and volume were kept
    assert S.load_prices(f)["A"].volume is None and len(S.load_prices(f)["A"].close) == 10


def feed(**change):
    quote = {"close": [10, None, 12], "high": [11, None, 13], "low": [9, None, 11], "volume": [100, None, None], **change}
    return json.dumps({"chart": {"result": [{"timestamp": [0, 86400, 172800], "indicators": {"quote": [quote]}}]}}).encode()


def test_fetch_keeps_highs_lows_and_volume(monkeypatch):
    monkeypatch.setattr(prices, "_get", lambda url: feed())
    m = S.fetch("X")
    assert list(m.close) == [10, 12] and list(m.high) == [11, 13] and list(m.low) == [9, 11] and list(m.volume) == [100, 0]


def test_prices_says_from_when_each_part_can_be_used(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(store, "fetch", lambda symbol: market(volume=np.zeros(1000)))
    assert store.prices_main([str(tmp_path), "ดัชนี=X"]) == 0
    out = capsys.readouterr().out
    assert "high and low from 1970-01-01" in out and "no usable volume" in out
    assert S.load_prices(tmp_path / "data" / "prices.npz")["ดัชนี"].high is not None


def test_a_close_that_does_not_move_for_two_weeks_is_a_broken_record_not_a_calm_market():
    m = market()
    c = m.close.copy()
    c[100:112], c[500:508] = c[100], c[500]                                 # a real share has stood still 8 days; a feed, for two years
    assert m._replace(close=c).stuck() == [("1970-04-11", "1970-04-22")] and market().stuck() == []


def test_prices_names_a_stretch_of_one_repeated_price(monkeypatch, tmp_path, capsys):
    c = market().close.copy()
    c[100:112], c[300:350] = c[100], c[300]
    monkeypatch.setattr(store, "fetch", lambda symbol: market(close=c))
    assert store.prices_main([str(tmp_path), "หุ้น=STILL"]) == 0
    assert "2 times, the last 1970-10-28 to 1970-12-16" in capsys.readouterr().out
