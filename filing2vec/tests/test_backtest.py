import numpy as np
import pandas as pd
import pytest

from core import backtest as bt
from core.demo import make_demo

OPT = {"dim": 16, "epochs": 5, "min_size": 5, "min_holders": 3}
PS = ("2025-03-31", "2025-06-30", "2025-09-30")


@pytest.fixture(scope="module")
def demo():
    return make_demo(n_funds=80, per_sector=12, periods=PS)


def test_predictions_do_not_see_the_future(demo, monkeypatch):
    seen = []
    real = bt.train_basket

    def spy(hist, *a, **k):
        seen.append(set(hist["period"]))
        return real(hist, *a, **k)
    monkeypatch.setattr(bt, "train_basket", spy)
    t = bt.run(demo, n_funds=20, options=OPT, workers=1)
    assert seen == [{PS[0]}, {PS[0], PS[1]}] and set(t["period"]) == {PS[1], PS[2]}
    with pytest.raises(ValueError, match="อนาคต"):
        bt.predict(demo, PS[1], [demo["holder"].iloc[0]], options=OPT)


def test_late_amendment_is_treated_as_future(demo, monkeypatch):
    df = demo.assign(filed="2025-05-10")
    late = df["holder"].unique()[:5]
    df.loc[df["holder"].isin(late) & (df["period"] == PS[0]), "filed"] = "2025-12-01"
    seen = []
    real = bt.train_basket

    def spy(hist, *a, **k):
        seen.append(set(hist["holder"]))
        return real(hist, *a, **k)
    monkeypatch.setattr(bt, "train_basket", spy)
    bt.run(df[df["period"] != PS[2]], n_funds=20, options=OPT, workers=1)
    assert not seen[0] & set(late)


def test_never_recommends_what_the_fund_holds_and_scores_are_shares(demo):
    hist = demo[demo["period"] == PS[0]]
    funds = hist["holder"].unique()[:15].tolist()
    ranked, cand = bt.predict(hist, PS[0], funds, top=10, options=OPT, workers=1)
    assert cand
    for f in cand:
        held = set(hist.loc[hist["holder"] == f, "asset"])
        for m in ranked:
            assert len(set(ranked[m][f])) == 10 and not held & set(ranked[m][f])


def _scores(**methods):
    n = 200
    rng = np.random.default_rng(0)
    base = {"random": 0.01, "overlap": 0.1, "popular": 0.1, "w2v_funds": 0.1, "w2v_direct": 0.1} | methods
    t = pd.DataFrame({m: v + rng.normal(0, 0.05, n) for m, v in base.items()})
    return t.assign(holder=[f"F{i % 100}" for i in range(n)], period=["a"] * 100 + ["b"] * 100, bought=3)


def test_verdict_needs_a_clear_win_over_both():
    assert not bt.verdict(_scores())[0]
    assert not bt.verdict(_scores(w2v_funds=0.2, popular=0.2))[0]
    assert bt.verdict(_scores(w2v_funds=0.2))[0]
    one = _scores(w2v_funds=0.2)
    assert not bt.verdict(one[one["period"] == "a"])[0]                    # ไตรมาสไม่พอ
    assert "ผลตัดสิน" in bt.render(_scores())
