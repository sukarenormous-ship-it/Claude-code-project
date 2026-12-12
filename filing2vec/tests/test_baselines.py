from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from gensim.models import KeyedVectors
from streamlit.testing.v1 import AppTest

from core import train
from core.baselines import compare_baselines
from core.demo import make_demo_prices
from core.store import Store


def _example():
    # Three portfolios. A is underweight in the first one but still counts for co-occurrence.
    df = pd.DataFrame({"holder": list("11122233"), "period": "p", "asset": list("ABCABDAC"),
                       "value": [10, 50, 40, 50, 30, 20, 50, 50]})
    kv = KeyedVectors(2)
    kv.add_vectors(list("DBCA"), np.array([[-1, .1], [-1, 0], [1, .1], [1, 0]], dtype=np.float32))
    bench = pd.Series({"A": .2, "B": .1, "C": .1, "D": .1, "X": .5})
    return df, kv, bench


def test_scores_match_hand_calculations_and_ignore_self():
    df, kv, bench = _example()
    summary, neighbors = compare_baselines(df, kv, bench=bench, k=3)
    assert summary.method.tolist() == ["Word2Vec", "Active Cosine", "Co-occurrence", "SVD"]
    assert summary.sector_precision.isna().all()
    assert len(neighbors) == 4 * 4 * 3
    assert not (neighbors.asset == neighbors.neighbor).any()
    ab = neighbors[(neighbors.asset == "A") & (neighbors.neighbor == "B")].set_index("method").cosine
    assert ab["Co-occurrence"] == pytest.approx(2 / np.sqrt(3 * 2))
    # sqrt(active) for A = sqrt(0,.3,.3), B = sqrt(.4,.2,0)
    assert ab["Active Cosine"] == pytest.approx(np.sqrt(.3 * .2) / .6)
    assert ab["Word2Vec"] == pytest.approx(-1)
    assert neighbors.cosine.abs().max() <= 1.000001


def test_sector_and_price_evaluation_use_common_pairs():
    df, kv, bench = _example()
    rng = np.random.default_rng(42)
    x, y = rng.normal(size=(2, 80))
    returns = pd.DataFrame({"A": x, "B": -x, "C": x + .1 * y, "D": -x + .1 * y})
    returns.loc[29:, "D"] = np.nan
    sectors = pd.Series({"A": "blue", "C": "blue", "B": "red", "D": "red"})
    summary, _ = compare_baselines(df, kv, bench=bench, sectors=sectors, returns=returns, k=1)
    assert (summary.price_pairs == 3).all() and (summary.price_assets == 3).all()
    assert summary.spearman.between(-1, 1).all()
    assert summary.iloc[0].sector_precision == 1
    assert summary.iloc[0].word2vec_overlap == 1
    assert summary.iloc[0].price_overlap == 1
    summary, _ = compare_baselines(df, kv, bench=bench, sectors=sectors[:1], returns=returns[:10])
    assert summary.sector_precision.isna().all()
    assert summary.spearman.isna().all() and summary.price_overlap.isna().all()


def test_sample_uses_same_keys_and_seed_for_every_method():
    df, kv, bench = _example()
    _, a = compare_baselines(df, kv, bench=bench, seed=3, max_assets=3)
    _, b = compare_baselines(df, kv, bench=bench, seed=3, max_assets=3)
    pd.testing.assert_frame_equal(a, b)
    assert a.groupby("method").asset.apply(frozenset).nunique() == 1
    assert a.asset.nunique() == 3 and a["rank"].max() == 2
    with pytest.raises(ValueError, match="3 สินทรัพย์"):
        compare_baselines(df, kv, min_holders=10)


def test_page_uses_saved_prices_and_requires_snapshot(tmp_path, monkeypatch):
    monkeypatch.setenv("F2V_DATA_DIR", str(tmp_path))
    s = Store()
    r, _ = train.train_comovement(make_demo_prices(n_sectors=3, per=4, days=120), "demo",
                                   {"min_assets": 10, "epochs": 2, "dim": 4}, workers=1)
    s.save_model("current", r.kv, r.meta, r.extras)
    view = Path(__file__).resolve().parents[1] / "views" / "baselines.py"
    app = AppTest.from_file(str(view), default_timeout=30).run()
    app.button[0].click().run()
    assert not app.exception
    assert app.dataframe[0].value.spearman.notna().sum() == 4
    assert app.dataframe[1].value.shape == (5, 4)
    legacy = dict(r.meta)
    legacy.pop("training_snapshot")
    s.save_model("old", r.kv, legacy)
    app.run()
    app.sidebar.selectbox[0].select("old").run()
    assert not app.exception and not app.dataframe and app.info
