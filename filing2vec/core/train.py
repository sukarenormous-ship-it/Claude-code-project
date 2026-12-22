"""ฝึกโมเดลจากคลังด้วยชุดตัวเลือก (core/options.py) แล้วบันทึกพร้อมตารางประกอบ

train_basket / train_comovement / train_text คืน TrainResult (kv, meta, extras) ที่ส่งให้ Store.save_model ได้ตรง ๆ
extras:  bench      น้ำหนักตลาดที่ใช้กับ active tilt (ใช้ซ้ำตอนคำนวณเวกเตอร์พอร์ต)
         stability  เพื่อนบ้าน top-20 ที่นับข้ามรอบฝึก (เมื่อ runs > 1)
         baskets    ตะกร้าตอนฝึก ก่อนกรองจำนวนผู้ถือ สำหรับเทียบวิธีและสำรวจโมเดลราคา
         prices     ราคาตอนฝึก สำหรับเทียบ correlation ของโมเดลราคา
"""
from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd
from gensim.models import KeyedVectors

from . import analyze, embed
from .corpus import filter_baskets, holder_counts, market_weights
from .options import resolve


@dataclass
class TrainResult:
    kv: KeyedVectors
    meta: dict
    extras: dict = field(default_factory=dict)


def _runs(train_once, runs: int, seed: int):
    """ฝึก runs รอบด้วย seed ต่างกัน คืน (โมเดลรอบแรก, ตารางความเสถียรหรือ None)"""
    models = [train_once(seed + i) for i in range(max(1, runs))]
    stab = analyze.stability(models) if len(models) > 1 else None  # k ตามขนาดจักรวาล
    return models[0], stab


def prepare_baskets(df: pd.DataFrame, o: dict) -> pd.DataFrame:
    return filter_baskets(df, min_size=int(o.get("min_size") or 1), max_size=int(o.get("max_size") or 0) or None,
                          min_value=float(o.get("min_value") or 0) or None, equity_only=bool(o.get("equity_only")))


def _bench(df: pd.DataFrame, o: dict, custom: pd.Series | None) -> pd.Series | None:
    if o.get("weighting") != "active":
        return None
    if custom is not None:
        return custom
    if str(o.get("benchmark", "")).startswith("index:"):
        raise ValueError(f"ไม่พบดัชนีอ้างอิง {o['benchmark'][6:]} — อัปโหลดไฟล์ดัชนีก่อน หรือเลือกฐานอื่น")
    return market_weights(df, o.get("benchmark", "all"), large=int(o.get("max_size") or 0) or 1000)


def _fit(df: pd.DataFrame, o: dict, bench: pd.Series | None, seed: int, workers: int) -> KeyedVectors:
    return embed.train_asset2vec(
        df, dim=int(o["dim"]), epochs=int(o["epochs"]), min_holders=int(o["min_holders"]), max_len=int(o["max_len"]),
        alpha=float(o["alpha"]), weighting=o["weighting"], negative=int(o["negative"]), sample=float(o["sample"]),
        window=int(o.get("window") or 0) or None, bench=bench, seed=seed, workers=workers)


def train_basket(df: pd.DataFrame, market: str, options: dict | None = None, custom_bench: pd.Series | None = None,
                 periods: list | None = None, workers: int = 4) -> TrainResult:
    """df = ตารางถือครองของคลัง  custom_bench = ดัชนีที่อัปโหลด (ใช้แทนฐานที่คำนวณเอง)"""
    o = resolve("basket", options)
    if periods:
        df = df[df["period"].isin(periods)]
    df = prepare_baskets(df, o)
    bench = _bench(df, o, custom_bench)
    kv, stab = _runs(lambda s: _fit(df, o, bench, s, workers), int(o["runs"]), int(o["seed"]))
    meta = {"kind": "basket", "market": market, "holdings_market": market, "periods": sorted(df["period"].unique().tolist()),
            "n_baskets": int(df[["holder", "period"]].drop_duplicates().shape[0]), "n_assets": len(kv),
            "training_snapshot": True, "options": o,
            "benchmark_name": o["benchmark"] if custom_bench is None or str(o["benchmark"]).startswith("index:")
            else "custom"}
    extras = {k: v for k, v in (("bench", bench), ("stability", stab)) if v is not None}
    extras["baskets"] = df.drop(columns=["cik", "filed", "shares"], errors="ignore")   # การเทียบวิธีไม่ใช้
    return TrainResult(kv, meta, extras)


def _return_options(o: dict) -> dict:
    return dict(horizon=int(o["horizon"]), demean=bool(o["demean"]), beta_adjust=bool(o["beta_adjust"]),
                vol_scale=bool(o["vol_scale"]), winsor=float(o["winsor"]) or None, min_obs=int(o["min_obs"]))


def model_returns(prices: pd.DataFrame, options: dict | None = None) -> pd.DataFrame:
    """ผลตอบแทนสำหรับเทียบ correlation โดยใช้ตัวเลือกเดียวกับที่สร้างตะกร้า"""
    from .ingest.prices_csv import excess_returns

    return excess_returns(prices, **_return_options(resolve("comovement", options)))


def build_comovement(prices: pd.DataFrame, market: str, options: dict | None = None) -> pd.DataFrame:
    from .ingest.prices_csv import comovement_baskets

    o = resolve("comovement", options)
    return comovement_baskets(prices, market, top_frac=float(o["top_frac"]), min_assets=int(o["min_assets"]),
                              period=o["period"], **_return_options(o))


def train_comovement(prices: pd.DataFrame, market: str, options: dict | None = None,
                     workers: int = 4) -> tuple[TrainResult, pd.DataFrame]:
    """คืน (ผลการฝึก, ตะกร้าที่สร้าง) โดยเก็บทั้งตะกร้าและราคาแยกตามโมเดลใน extras"""
    o = resolve("comovement", options)
    baskets = build_comovement(prices, market, o).assign(market=f"{market}_co")
    kv, stab = _runs(lambda s: _fit(baskets, o, None, s, workers), int(o["runs"]), int(o["seed"]))
    meta = {"kind": "comovement", "market": market, "price_market": market, "holdings_market": f"{market}_co",
            "training_snapshot": True, "periods": sorted(baskets["period"].unique().tolist()),
            "n_baskets": int(baskets["holder"].nunique()), "n_assets": len(kv), "options": o}
    extras = {"baskets": baskets, "prices": prices[["date", "asset", "close"]]}
    if stab is not None:
        extras["stability"] = stab
    return TrainResult(kv, meta, extras), baskets


def select_docs(docs: pd.DataFrame, options: dict | None = None, periods: list | None = None) -> pd.DataFrame:
    o = resolve("text", options)
    if periods:
        docs = docs[docs["period"].isin(periods)]
    secs = set(o["sections"] or [])
    # ฉบับที่ไม่มีหัวข้อย่อยที่เลือกเลย ใช้ "full" แทน (ไม่ทิ้งทั้งฉบับ)
    has = docs[docs["section"].isin(secs - {"full"})][["entity", "period"]].drop_duplicates()
    keyed = docs.merge(has.assign(_has=True), on=["entity", "period"], how="left")
    keep = keyed["section"].isin(secs - {"full"}) | ((keyed["section"] == "full") & keyed["_has"].isna())
    return docs[keep.to_numpy()]


def train_text(docs: pd.DataFrame, market: str, options: dict | None = None, periods: list | None = None,
               workers: int = 4) -> TrainResult:
    from . import text

    o = resolve("text", options)
    docs = select_docs(docs, o, periods)
    stats = text.corpus_stats(docs, min_count=int(o["min_count"]), stopwords=bool(o["stopwords"]))
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)  # คำเตือนขนาดคลังแสดงจาก stats แทน
        kv = text.train_text2vec(docs, dim=int(o["dim"]), epochs=int(o["epochs"]), min_count=int(o["min_count"]),
                                 window=int(o["window"]), phrases=bool(o["phrases"]),
                                 phrase_threshold=float(o["phrase_threshold"]), negative=int(o["negative"]),
                                 sample=float(o["sample"]), stopwords=bool(o["stopwords"]), seed=int(o["seed"]),
                                 workers=workers)
    meta = {"kind": "text", "market": market, "periods": sorted(docs["period"].unique().tolist()),
            "n_baskets": int(stats["filings"]), "n_assets": len(kv), "options": o,
            "corpus": {k: stats[k] for k in ("docs", "filings", "entities", "tokens", "vocab")},
            "warning": stats["warning"]}
    return TrainResult(kv, meta, {})


def preview(kind: str, source: pd.DataFrame, options: dict | None = None, periods: list | None = None) -> dict:
    """ขนาดข้อมูลที่จะใช้ฝึก (แสดงก่อนกดฝึก)"""
    o = resolve(kind, options)
    if kind == "basket":
        df = source[source["period"].isin(periods)] if periods else source
        df = prepare_baskets(df, o)
        n_assets = int((holder_counts(df) >= int(o["min_holders"])).sum()) if len(df) else 0
        return {"baskets": int(df[["holder", "period"]].drop_duplicates().shape[0]), "assets": n_assets}
    if kind == "comovement":
        return {"days": int(source["date"].nunique()), "assets": int(source["asset"].nunique())}
    docs = select_docs(source, o, periods)
    return {"filings": int(docs[["entity", "period"]].drop_duplicates().shape[0]), "docs": len(docs),
            "chars": int(docs["text"].str.len().sum())}
