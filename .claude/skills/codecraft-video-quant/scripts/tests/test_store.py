"""Prices kept once for every episode, and an episode's numbers that stay put when it is run again."""
import json

import numpy as np
import pytest

from codecraft import signals as S
from codecraft.signals import store

DAY = 86400
TODAY = np.datetime64("2026-12-31")


@pytest.fixture
def yahoo(monkeypatch):
    """A feed with one bar a day up to and including today's unfinished one, and a list of what was asked for."""
    asked = []

    def fetch(symbol):
        asked.append(symbol)
        if symbol == "GONE":
            raise ConnectionError("404")
        end = int(store.today().astype("datetime64[D]").astype(int)) + 1
        time = np.arange(end - 1500, end) * DAY + 14 * 3600
        close = np.linspace(100, 200, len(time))
        return S.Market(time, close, close + 1, close - 1, np.full(len(time), 5.0))
    monkeypatch.setattr(store, "fetch", fetch)
    monkeypatch.setattr(store, "today", lambda: TODAY)
    return asked


@pytest.fixture
def videos(tmp_path):
    (tmp_path / "videos").mkdir()
    return tmp_path / "videos"


def get(ep, *args):
    ep.mkdir(exist_ok=True)
    code = store.prices_main([str(ep), *args])
    f = ep / "data" / "prices.npz"
    return code, S.load_prices(f) if f.is_file() else None


def later(monkeypatch, days):
    monkeypatch.setattr(store, "today", lambda: TODAY + np.timedelta64(days, "D"))


def test_a_second_episode_downloads_nothing_again(videos, yahoo):
    assert get(videos / "ep01", "ดัชนี=X")[0] == 0 and get(videos / "ep02", "ชื่ออื่น=X", "B=Y")[0] == 0
    assert yahoo == ["X", "Y"]


def test_the_unfinished_day_is_left_out(videos, yahoo):
    assert get(videos / "ep01", "A=X")[1]["A"].day(-1) == "2026-12-30"


def test_run_again_later_the_episode_gets_the_same_prices(videos, yahoo, monkeypatch):
    before = get(videos / "ep01", "A=X", "B=Y")[1]
    later(monkeypatch, 90)
    (videos / "ep01" / "data" / "prices.npz").unlink()                  # a fresh copy of the repository does not have it
    code, after = get(videos / "ep01")                                  # no markets named: the episode's own record says which
    assert code == 0 and list(after) == ["A", "B"] and yahoo == ["X", "Y"]
    assert all(np.array_equal(a, b) for name in before for a, b in zip(before[name], after[name]))


def test_with_the_store_gone_too_it_is_downloaded_and_cut_at_the_same_day(videos, yahoo, monkeypatch):
    get(videos / "ep01", "A=X")
    later(monkeypatch, 90)
    for f in store.folder(videos / "ep01").glob("*.npz"):
        f.unlink()
    assert get(videos / "ep01")[1]["A"].day(-1) == "2026-12-30" and yahoo == ["X", "X"]


def test_a_new_episode_refreshes_only_what_is_over_a_month_old(videos, yahoo, monkeypatch):
    get(videos / "ep01", "A=X")
    later(monkeypatch, 20)
    get(videos / "ep02", "A=X", "B=Y")
    assert yahoo == ["X", "Y"]
    later(monkeypatch, 45)
    assert get(videos / "ep03", "A=X", "B=Y")[0] == 0 and yahoo == ["X", "Y", "X"]


def test_markets_kept_on_different_days_are_all_cut_at_the_earliest(videos, yahoo, monkeypatch):
    get(videos / "ep01", "A=X")
    later(monkeypatch, 20)
    p = get(videos / "ep02", "A=X", "B=Y")[1]
    assert p["A"].day(-1) == p["B"].day(-1) == "2026-12-30"


def test_until_moves_the_episode_and_a_day_that_is_not_over_is_refused(videos, yahoo, monkeypatch, capsys):
    get(videos / "ep01", "A=X")
    later(monkeypatch, 5)
    capsys.readouterr()
    assert get(videos / "ep01", "--until", "2027-01-04")[1]["A"].day(-1) == "2027-01-04" and yahoo == ["X", "X"]
    assert "may change" not in capsys.readouterr().out                  # the move was asked for
    assert get(videos / "ep01", "--until", "2027-01-05")[0] == 2 and "2027-01-04" in capsys.readouterr().out
    assert get(videos / "ep01", "--until", "soon")[0] == 2


def test_naming_other_markets_keeps_the_day(videos, yahoo, monkeypatch):
    get(videos / "ep01", "A=X")
    later(monkeypatch, 60)
    p = get(videos / "ep01", "A=X", "B=Y")[1]
    assert list(p) == ["A", "B"] and p["B"].day(-1) == "2026-12-30"


def test_it_says_so_when_the_feed_no_longer_agrees_with_the_record(videos, yahoo, capsys):
    get(videos / "ep01", "A=X")
    f = videos / "ep01" / "data" / "prices.json"
    record = json.loads(f.read_text(encoding="utf-8"))
    record["markets"]["A"]["days"] += 3
    f.write_text(json.dumps(record), encoding="utf-8")
    capsys.readouterr()
    assert get(videos / "ep01")[0] == 0 and "may change" in capsys.readouterr().out


def test_without_a_list_or_a_record_it_takes_the_channels_markets(videos, yahoo, monkeypatch, tmp_path):
    f = tmp_path / "markets.json"
    f.write_text(json.dumps({"หุ้นไทย": "T", "ทองคำ": "G"}), encoding="utf-8")
    monkeypatch.setattr(store, "CHANNEL", f)
    assert list(get(videos / "ep01")[1]) == ["หุ้นไทย", "ทองคำ"] and yahoo == ["T", "G"]


def test_the_channels_list_that_ships_can_be_read():
    markets = json.loads(store.CHANNEL.read_text(encoding="utf-8"))
    assert len(markets) == 8 and all(isinstance(v, str) and v for v in markets.values())


def test_a_market_that_cannot_be_had_writes_nothing(videos, yahoo, capsys):
    assert get(videos / "ep01", "A=X", "B=GONE") == (1, None) and "B (GONE)" in capsys.readouterr().out
    assert not (videos / "ep01" / "data" / "prices.json").exists()


def test_when_a_refresh_fails_the_kept_prices_still_serve_a_new_episode(videos, yahoo, monkeypatch, capsys):
    get(videos / "ep01", "A=X")
    later(monkeypatch, 60)
    monkeypatch.setattr(store, "fetch", lambda symbol: (_ for _ in ()).throw(ConnectionError("no network")))
    code, p = get(videos / "ep02", "A=X")
    assert code == 0 and p["A"].day(-1) == "2026-12-30" and "no network" in capsys.readouterr().out


def test_the_store_keeps_itself_out_of_the_repository(videos, yahoo):
    get(videos / "ep01", "A=^X", "B=GC=F")
    here = store.folder(videos / "ep01")
    assert here == (videos / ".prices").resolve() and (here / ".gitignore").read_text(encoding="utf-8").split() == ["*"]
    assert len(list(here.glob("*.npz"))) == 2


def test_the_record_holds_no_prices(videos, yahoo):
    get(videos / "ep01", "A=X")
    record = json.loads((videos / "ep01" / "data" / "prices.json").read_text(encoding="utf-8"))
    assert record["until"] == "2026-12-30" and set(record["markets"]["A"]) == {"symbol", "from", "to", "days"}


def test_a_day_that_starts_at_midnight_belongs_to_itself(videos, yahoo, monkeypatch):
    """Bitcoin's bars are stamped 00:00 UTC: the bar of the day after the last one used must stay out."""
    days = np.arange(20800, 20820)
    monkeypatch.setattr(store, "fetch", lambda symbol: S.Market(days * DAY, np.arange(20.0) + 1, None, None, None))
    assert get(videos / "ep01", "A=X", "--until", str(np.datetime64(20810, "D")))[1]["A"].day(-1) == str(np.datetime64(20810, "D"))


def test_a_market_with_no_prices_that_early_writes_nothing(videos, yahoo, capsys):
    assert get(videos / "ep01", "A=X", "--until", "2001-01-01") == (1, None) and "no prices up to 2001-01-01 for A" in capsys.readouterr().out


def test_a_market_without_its_symbol_is_refused(videos, yahoo, capsys):
    assert get(videos / "ep01", "S&P 500") == (2, None) and "name=symbol" in capsys.readouterr().out and yahoo == []


@pytest.fixture
def old_episode(videos, yahoo):
    """Made before prices were kept: A's last bar was a day earlier than B's, and by now the feed has that day for A too."""
    data = videos / "ep01" / "data"
    data.mkdir(parents=True)
    first = str(TODAY - np.timedelta64(1499, "D"))
    record = {"until": "2026-12-23", "markets": {"A": {"symbol": "X", "from": first, "to": "2026-12-22", "days": 1491},
                                                 "B": {"symbol": "Y", "from": first, "to": "2026-12-23", "days": 1492}}}
    (data / "prices.json").write_text(json.dumps(record), encoding="utf-8")
    return videos / "ep01", record


def test_each_market_of_an_episode_keeps_its_own_last_day(old_episode, capsys):
    ep, record = old_episode
    code, got = get(ep)
    assert code == 0 and (got["A"].day(-1), got["B"].day(-1)) == ("2026-12-22", "2026-12-23")
    assert json.loads((ep / "data" / "prices.json").read_text(encoding="utf-8")) == record and "may change" not in capsys.readouterr().out


def test_a_market_added_to_an_episode_ends_at_the_episodes_day(old_episode):
    got = get(old_episode[0], "A=X", "B=Y", "C=Z")[1]
    assert (got["A"].day(-1), got["C"].day(-1)) == ("2026-12-22", "2026-12-23")


def test_naming_one_market_adds_it_and_loses_none(old_episode, capsys):
    ep, record = old_episode
    got = get(ep, "C=Z")[1]
    kept = json.loads((ep / "data" / "prices.json").read_text(encoding="utf-8"))["markets"]
    assert list(got) == ["A", "B", "C"] and {k: kept[k] for k in "AB"} == record["markets"]
    assert "A, B" in capsys.readouterr().out                                                    # and says they are still there


def test_a_market_named_again_takes_the_new_symbol(old_episode):
    assert get(old_episode[0], "A=W")[0] == 0
    assert json.loads((old_episode[0] / "data" / "prices.json").read_text(encoding="utf-8"))["markets"]["A"]["symbol"] == "W"


def test_moving_an_episode_moves_every_market(old_episode):
    got = get(old_episode[0], "--until", "2026-12-28")[1]
    assert (got["A"].day(-1), got["B"].day(-1)) == ("2026-12-28", "2026-12-28")
