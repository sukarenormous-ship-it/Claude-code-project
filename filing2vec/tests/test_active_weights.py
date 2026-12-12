import numpy as np
import pandas as pd
import pytest
from gensim.models import KeyedVectors

from core import embed
from core.corpus import add_sampling_weights


def _holdings():
    # X, Y have one holder each. Dropping them first would make A 30/70 instead of 30/100.
    return pd.DataFrame({"holder": ["h1"] * 4 + ["h2"] * 4, "period": "p",
                         "asset": list("ABCXABCY"), "value": [30, 25, 15, 30] * 2})


def _vectors():
    kv = KeyedVectors(2)
    kv.add_vectors(list("ABCD"), np.array([[-1, 0], [1, 0], [0, 1], [0, -1]], dtype=np.float32))
    return kv


def test_rare_assets_do_not_turn_an_underweight_holding_into_an_overweight_one():
    df = _holdings()
    bench = pd.Series({"A": .4, "B": .05, "C": .05, "X": .25, "Y": .25})
    kv = embed.train_asset2vec(df, min_holders=2, bench=bench, workers=1, epochs=1, dim=4)
    assert set(kv.key_to_index) == {"B", "C"}

    # A is available in this vocabulary but should still contribute zero to both portfolios.
    idx, mat = embed.holder_vectors(df, _vectors(), bench=bench)
    assert idx["n_assets"].tolist() == [4, 4]
    np.testing.assert_allclose(idx["coverage"], .7)
    np.testing.assert_allclose(mat, [[2 / 3, 1 / 3]] * 2)


def test_only_rare_assets_overweight_falls_back_to_portfolio_weights_in_both_paths():
    df = _holdings()
    bench = pd.Series({"A": .4, "B": .35, "C": .25})
    sentences = embed.BasketSentences(df, alpha=1, bench=bench, eligible_assets=list("ABC"))
    assert len(sentences) == 2
    for assets, weights in sentences.baskets:
        assert list(assets) == list("ABC")
        np.testing.assert_allclose(weights, [.30, .25, .15])
    _, mat = embed.holder_vectors(df, _vectors(), bench=bench)
    np.testing.assert_allclose(mat, [[-.05 / .7, .15 / .7]] * 2)


def test_implicit_benchmark_uses_rare_holdings_and_preserves_single_overweight():
    df = pd.DataFrame({"holder": ["a", "a", "a", "b", "b"], "period": "p",
                       "asset": list("ABXAB"), "value": [30, 20, 50, 10, 90]})
    weights = add_sampling_weights(df, eligible_assets={"A", "B"})
    # Across both portfolios the market has A=20%, B=55%, X=25%.
    np.testing.assert_allclose(weights["sw"], [.1, 0, 0, .35])
    idx, mat = embed.holder_vectors(df, _vectors())
    np.testing.assert_allclose(idx["coverage"], [.5, 1])
    np.testing.assert_allclose(mat, [[-1, 0], [1, 0]])


@pytest.mark.parametrize("weighting", ["active", "weight", "equal"])
def test_no_known_assets_has_no_portfolio_vector(weighting):
    df = _holdings().query("asset in ['X', 'Y']")
    idx, mat = embed.holder_vectors(df, _vectors(), weighting=weighting)
    assert idx.empty and mat.shape == (0, 2)


def test_view_applies_same_equity_filter_as_training(tmp_path, monkeypatch):
    from core.store import Store
    from views.common import holder_table

    monkeypatch.setenv("F2V_DATA_DIR", str(tmp_path))
    s = Store()
    df = _holdings().assign(market="test", label="test", asset_class=["COM", "COM", "COM", "NOTE"] * 2)
    s.add_holdings(df)
    bench = pd.Series({"A": .4, "B": .05, "C": .05, "D": .5})
    s.save_model("equities", _vectors(), {"market": "test", "options": {"weighting": "active", "equity_only": True}},
                 {"bench": bench})
    idx, actual = holder_table(s.list_models()[0])
    _, expected = embed.holder_vectors(df[df.asset_class == "COM"], _vectors(), bench=bench)
    np.testing.assert_allclose(actual, expected)
    assert idx.n_assets.tolist() == [3, 3]
    np.testing.assert_allclose(idx.coverage, 1)
