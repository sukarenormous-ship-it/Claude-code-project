import numpy as np
import pandas as pd
import pytest

from core import analyze, train
from core.demo import make_demo
from core.options import DEFAULTS, PRESETS, preset, resolve
from core.store import Store
from test_prices import _simulate


def test_resolve_and_presets(tmp_path):
    assert resolve("basket")["weighting"] == "active"
    assert resolve("comovement")["weighting"] == "weight"  # ตะกร้า UP/DOWN ไม่มี "ตลาด" ให้เทียบ
    assert resolve("basket", {"dim": 8, "bogus": 1})["dim"] == 8 and "bogus" not in resolve("basket", {"bogus": 1})
    for name in PRESETS:
        kind, o = preset(name)
        assert set(o) == set(DEFAULTS[kind])
    s = Store(tmp_path)
    s.save_preset("ของฉัน", {"kind": "basket", "options": {"dim": 16}})
    assert preset("ของฉัน", s.load_presets()) == ("basket", resolve("basket", {"dim": 16}))
    s.delete_preset("ของฉัน")
    assert s.load_presets() == {}
    with pytest.raises(ValueError):
        resolve("nope")


def test_train_basket_with_stability_and_bench(tmp_path):
    df = make_demo(n_funds=150, seed=5)
    r = train.train_basket(df, "demo", {"dim": 16, "epochs": 8, "runs": 3, "min_size": 5}, workers=1)
    assert r.meta["options"]["runs"] == 3 and r.meta["kind"] == "basket"
    assert {"bench", "stability"} <= set(r.extras)
    st = r.extras["stability"]
    assert st["hits"].between(1, 3).all() and (st["hits"] == 3).any()
    s = Store(tmp_path)
    s.save_model("m", r.kv, r.meta, r.extras)
    assert s.load_extra("m", "stability").shape == st.shape
    assert abs(s.load_bench("m").sum() - 1) < 1e-9


def test_train_basket_custom_benchmark_and_filters():
    df = make_demo(n_funds=100, seed=6)
    bench = pd.Series(1.0, index=df["asset"].unique())
    bench /= bench.sum()
    r = train.train_basket(df, "demo", {"dim": 8, "epochs": 2, "max_size": 20}, custom_bench=bench, workers=1)
    assert r.meta["benchmark_name"] == "custom"
    pv = train.preview("basket", df, {"max_size": 20})
    assert pv["baskets"] == r.meta["n_baskets"] < df[["holder", "period"]].drop_duplicates().shape[0]


def test_train_comovement():
    prices, sector = _simulate(seed=3)
    r, baskets = train.train_comovement(prices, "cc", {"top_frac": 0.2, "min_assets": 10, "dim": 16, "epochs": 8},
                                        workers=1)
    assert r.meta["kind"] == "comovement" and r.meta["options"]["weighting"] == "weight"
    assert baskets["holder"].str.startswith(("UP", "DOWN")).all()


def test_train_text_selects_sections_and_reports_size():
    rows = []
    rng = np.random.default_rng(0)
    vocab = {t: [f"{t}{i}" for i in range(30)] for t in ("oil", "bank", "chip")}
    for e in range(20):
        topic = list(vocab)[e % 3]
        body = ". ".join(" ".join(rng.choice(vocab[topic], 12)) for _ in range(40))
        rows += [{"market": "us_10k", "entity": f"E{e}", "period": "2024-12-31", "section": "item1a", "text": body},
                 {"market": "us_10k", "entity": f"E{e}", "period": "2024-12-31", "section": "full", "text": body}]
    rows.append({"market": "us_10k", "entity": "ONLYFULL", "period": "2024-12-31", "section": "full", "text": body})
    docs = pd.DataFrame(rows)
    sel = train.select_docs(docs, {"sections": ["item1a"]})
    # ฉบับที่มี item1a ไม่ใช้ full ซ้ำ ส่วนฉบับที่หาหัวข้อไม่เจอใช้ full แทน (ไม่ทิ้งทั้งฉบับ)
    assert len(sel) == 21 and set(sel.loc[sel.entity == "E0", "section"]) == {"item1a"}
    assert set(sel.loc[sel.entity == "ONLYFULL", "section"]) == {"full"}
    assert len(train.select_docs(docs, {"sections": ["full"]})) == 21
    r = train.train_text(docs, "us_10k", {"sections": ["item1a"], "dim": 16, "epochs": 5, "min_count": 2}, workers=1)
    assert r.meta["warning"] and r.meta["corpus"]["filings"] == 21


def test_neighbor_overlap_and_cluster_methods():
    df = make_demo(n_funds=120, seed=7)
    a = train.train_basket(df, "d", {"dim": 16, "epochs": 8, "seed": 0}, workers=1).kv
    b = train.train_basket(df, "d", {"dim": 16, "epochs": 8, "seed": 1}, workers=1).kv
    ov = analyze.neighbor_overlap(a, b, 5)
    assert len(ov) == len(a) and ov["overlap"].between(0, 1).all() and ov["overlap"].mean() > 0.3
    assert len(set(analyze.cluster(a.vectors, 6, method="hierarchical"))) == 6
    assert analyze.project_2d(a.vectors, method="pca").shape == (len(a), 2)


def test_corr_vs_similarity_tracks_comovement():
    from core.ingest.prices_csv import excess_returns

    prices, _ = _simulate(seed=4)
    r, _ = train.train_comovement(prices, "cc", {"top_frac": 0.2, "min_assets": 10, "dim": 16, "epochs": 10},
                                  workers=1)
    ret = excess_returns(prices)
    t, rho = analyze.corr_vs_similarity(ret, r.kv)
    n = len(r.kv)
    assert len(t) == n * (n - 1) // 2 and rho > 0.3
    hi, lo = t[t["corr"] > t["corr"].quantile(0.9)], t[t["corr"] < t["corr"].quantile(0.5)]
    assert hi["similarity"].mean() > lo["similarity"].mean() + 0.3
    t2, _ = analyze.corr_vs_similarity(ret, r.kv, max_pairs=50)
    assert len(t2) == 50


def test_stability_k_scales_with_universe():
    assert analyze.stability_k(15) == 5 and analyze.stability_k(150) == 20 and analyze.stability_k(4) == 3
    df = make_demo(n_funds=80, per_sector=3, seed=8)  # 18 สินทรัพย์
    r = train.train_basket(df, "d", {"dim": 8, "epochs": 5, "runs": 2, "min_size": 3, "min_holders": 1}, workers=1)
    per_run = r.extras["stability"].groupby("asset")["hits"].sum()
    assert (per_run == 2 * analyze.stability_k(len(r.kv))).all()
