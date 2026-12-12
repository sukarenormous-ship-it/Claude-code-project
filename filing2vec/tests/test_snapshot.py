from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

from core import analyze, train
from core.corpus import holder_counts
from core.demo import make_demo, make_demo_prices
from core.store import Store


def test_basket_snapshot_preserves_full_training_portfolios(tmp_path):
    df = make_demo(n_funds=50, seed=11)
    period = "2025-12-31"
    r = train.train_basket(df, "demo", {"epochs": 1, "min_holders": 10, "max_size": 40},
                           periods=[period], workers=1)
    s = Store(tmp_path)
    s.save_model("m", r.kv, r.meta, r.extras)
    expected = train.prepare_baskets(df[df.period == period], r.meta["options"])
    saved = s.load_extra("m", "baskets")
    pd.testing.assert_frame_equal(saved, expected.reset_index(drop=True))
    assert (holder_counts(saved) < 10).any()


def test_model_specific_counts_and_prices(tmp_path, monkeypatch):
    monkeypatch.setenv("F2V_DATA_DIR", str(tmp_path))
    s = Store()
    prices = make_demo_prices(n_sectors=2, per=4, days=180)
    opts = {"top_frac": 0.25, "min_assets": 6, "epochs": 2, "horizon": 2, "beta_adjust": False}
    first, original = train.train_comovement(prices, "demo", opts, workers=1)
    s.save_model("first", first.kv, first.meta, first.extras)
    second, changed = train.train_comovement(prices, "demo", dict(opts, top_frac=0.5, horizon=1), workers=1)
    s.save_model("second", second.kv, second.meta, second.extras)
    assert not holder_counts(original).equals(holder_counts(changed))
    assert not s.markets() and not s.price_markets()
    pd.testing.assert_frame_equal(s.load_extra("first", "baskets"), original.reset_index(drop=True))
    pd.testing.assert_frame_equal(s.load_extra("first", "prices"), prices)
    pd.testing.assert_frame_equal(s.load_extra("second", "baskets"), changed.reset_index(drop=True))

    # Explore must still work without either shared market.
    view = Path(__file__).resolve().parents[1] / "views" / "explore.py"
    app = AppTest.from_file(str(view), default_timeout=30)
    app.session_state["model_name"] = "first"
    app.run()
    assert not app.exception and not app.warning
    nb = app.dataframe[0].value
    assert nb.holders.tolist() == nb.asset.map(holder_counts(original)).tolist()
    ret = train.model_returns(prices, opts)
    assert len(ret) == 89
    _, rho = analyze.corr_vs_similarity(ret, first.kv)
    assert app.metric[0].value == f"{rho:.2f}"

    # Legacy models use shared tables, with an explicit warning.
    legacy = dict(first.meta)
    legacy.pop("training_snapshot")
    s.save_model("legacy", first.kv, legacy)
    s.add_holdings(changed)
    s.add_prices("demo", prices)
    app = AppTest.from_file(str(view), default_timeout=30)
    app.session_state["model_name"] = "legacy"
    app.run()
    assert not app.exception and any("ร่วมกัน" in w.value for w in app.warning)
    nb = app.dataframe[0].value
    assert nb.holders.tolist() == nb.asset.map(holder_counts(changed)).tolist()
