import numpy as np
import pandas as pd
import pytest

from core import embed
from core.corpus import HOLDING_COLS
from core.ingest.prices_csv import comovement_baskets, excess_returns, parse_prices_csv


def test_long_format_english():
    df = parse_prices_csv("Date,Symbol,Close\n2025-01-02,btc,100\n2025-01-03,BTC,\"1,010.5\"\n2025-01-02,ETH,5\n")
    assert df.attrs["format"] == "long"
    assert list(df["asset"].unique()) == ["BTC", "ETH"]
    assert df.loc[df["asset"] == "BTC", "close"].tolist() == [100, 1010.5]


def test_long_format_thai_headers_buddhist_year_cp874():
    body = "วันที่,หุ้น,ราคาปิด\n02/01/2568,PTT,33.25\n03/01/2568,PTT,33.50\n03/01/2568,KBANK,150\n"
    df = parse_prices_csv(body.encode("cp874"))
    assert df["date"].min() == pd.Timestamp("2025-01-02")
    assert set(df["asset"]) == {"PTT", "KBANK"}


def test_wide_format_and_ddmm_detection():
    df = parse_prices_csv("Date;AAA;BBB\n13/01/2025;1;2\n14/01/2025;1.1;2.2\n")
    assert df.attrs["format"] == "wide"
    assert df["date"].dt.month.unique().tolist() == [1]
    assert len(df) == 4


def test_mmdd_detected_when_second_part_exceeds_12():
    df = parse_prices_csv("date,AAA\n01/13/2025,1\n01/14/2025,2\n")
    assert df["date"].dt.day.tolist() == [13, 14]


def test_bad_rows_counted_and_duplicates_keep_last():
    df = parse_prices_csv("date,symbol,close\n2025-01-02,A,1\n2025-01-02,A,2\nnot a date,A,3\n2025-01-03,A,-1\n")
    assert df["close"].tolist() == [2]
    assert (df.attrs["bad_dates"], df.attrs["bad_prices"], df.attrs["duplicates"]) == (1, 1, 1)


def test_single_asset_file_needs_name():
    with pytest.raises(ValueError):
        parse_prices_csv("date,close\n2025-01-02,1\n")
    assert set(parse_prices_csv("date,close\n2025-01-02,1\n", asset="btc")["asset"]) == {"BTC"}


def _simulate(n_sectors=5, per=8, days=360, market_sd=0.01, seed=0):
    """ผลตอบแทนจาก market factor (beta ต่างกัน) + sector factor + สัญญาณรบกวน คืน (ราคาแบบยาว, sector ของแต่ละตัว)"""
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range("2023-01-02", periods=days)
    mkt = rng.normal(0, market_sd, days)
    fac = rng.normal(0, 0.01, (days, n_sectors))
    assets, sector, cols = [], {}, []
    for s in range(n_sectors):
        for i in range(per):
            a = f"S{s}X{i}"
            assets.append(a)
            sector[a] = s
            beta = rng.uniform(0.5, 1.8)
            cols.append(beta * mkt + fac[:, s] + rng.normal(0, 0.008, days))
    px = 100 * np.exp(np.cumsum(np.column_stack(cols), axis=0))
    long = pd.DataFrame(px, index=dates, columns=assets).rename_axis("date").reset_index()
    long = long.melt(id_vars="date", var_name="asset", value_name="close")
    return long, sector


def _same_sector_rate(kv, sector, topn=5):
    hits = total = 0
    for a in kv.index_to_key:
        for b, _ in kv.most_similar(a, topn=topn):
            hits += sector[a] == sector[b]
            total += 1
    return hits / total


def test_baskets_shape_and_periods():
    prices, _ = _simulate(days=120)
    b = comovement_baskets(prices, "crypto", top_frac=0.2, min_assets=10, min_obs=60)
    assert list(b.columns) == HOLDING_COLS and (b["value"] > 0).all()
    assert set(b["holder"].str.split().str[0]) == {"UP", "DOWN"}
    sizes = b.groupby("holder").size()
    assert sizes.max() == 8  # 20% ของ 40 ตัว
    assert set(b["period"]) == {"2023"}
    assert set(comovement_baskets(prices, "c", top_frac=0.2, min_assets=10, period="month")["period"]) > {"2023-01"}


def test_planted_sectors_recovered():
    prices, sector = _simulate(seed=1)
    b = comovement_baskets(prices, "crypto", top_frac=0.2, min_assets=10)
    kv = embed.train_asset2vec(b, dim=16, epochs=10, min_holders=3, weighting="weight", workers=1, seed=0)
    rate = _same_sector_rate(kv, sector)
    assert rate > 0.8, rate  # สุ่มเดาได้ราว 7/39 = 0.18


def test_strong_market_factor_needs_beta_adjustment():
    """ตลาดขยับแรงและ beta ต่างกัน: ไม่ปรับอะไรเลย ตัว beta สูงจะเข้าตะกร้าเดียวกันทุกวันที่ตลาดขยับ"""
    prices, sector = _simulate(market_sd=0.04, seed=2)
    rates = {}
    for name, kw in {"adjusted": {}, "raw": dict(demean=False, beta_adjust=False, vol_scale=False)}.items():
        b = comovement_baskets(prices, "c", top_frac=0.2, min_assets=10, **kw)
        kv = embed.train_asset2vec(b, dim=16, epochs=10, min_holders=3, weighting="weight", workers=1, seed=0)
        rates[name] = _same_sector_rate(kv, sector)
    assert rates["adjusted"] > rates["raw"] + 0.1, rates


def test_stale_prices_and_short_history_dropped():
    prices, _ = _simulate(days=120)
    stale = prices[prices["asset"] == "S0X0"].assign(asset="STALE", close=5.0)
    short = prices[prices["asset"] == "S0X1"].head(20).assign(asset="SHORT")
    r = excess_returns(pd.concat([prices, stale, short]), min_obs=60)
    assert "STALE" not in r.columns and "SHORT" not in r.columns


def test_validation_errors():
    prices, _ = _simulate(days=80)
    with pytest.raises(ValueError):
        comovement_baskets(prices, "c", top_frac=0.9)
    with pytest.raises(ValueError):
        comovement_baskets(prices, "c", min_assets=500, min_obs=10)
