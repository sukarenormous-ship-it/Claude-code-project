"""เปรียบเทียบเพื่อนบ้านบนตะกร้าชุดฝึกเดียวกัน โดยไม่ฝึก Word2Vec ซ้ำ"""
from __future__ import annotations

import numpy as np
import pandas as pd
from gensim.models import KeyedVectors
from scipy import sparse
from scipy.stats import spearmanr
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize

from .corpus import add_sampling_weights, holder_counts

MAX_ASSETS = 1500  # จำกัดขนาดเมทริกซ์ความคล้ายและ correlation ก่อนสร้างตาราง n x n


def _features(baskets, kv, bench, min_holders):
    """แถว = สินทรัพย์ในโมเดล คอลัมน์ = (holder, period) เก็บแบบ sparse"""
    counts = holder_counts(baskets)
    eligible = counts[counts >= min_holders].index
    df = add_sampling_weights(baskets[["holder", "period", "asset", "value"]],
                              "active", bench, eligible_assets=eligible)
    # คำนวณน้ำหนักก่อนตัดเหลือคำในโมเดล เพราะสินทรัพย์บางตัวอาจผ่าน min_holders
    # แต่ไม่ปรากฏร่วมกับสินทรัพย์อื่นในประโยคที่ใช้ฝึก
    rows = pd.Index(kv.index_to_key).get_indexer(df["asset"])
    cols = df.groupby(["holder", "period"], sort=False).ngroup().to_numpy()
    known = rows >= 0
    active = sparse.csr_matrix((np.sqrt(df["sw"].to_numpy(dtype=np.float32)[known]),
                                (rows[known], cols[known])), shape=(len(kv), int(cols.max()) + 1 if len(cols) else 0))
    binary = active.copy()
    binary.data.fill(1)  # รวมรายการที่ถือจริงแม้ active เป็นศูนย์
    active.eliminate_zeros()
    return binary, active


def _top(sim, k):
    # แถวและคอลัมน์เรียงแบบสุ่มด้วย seed เดียวกันแล้ว เพื่อไม่ให้ชื่อ/sector ชี้ขาดเมื่อคะแนนเท่ากัน
    scores = sim.copy()
    np.fill_diagonal(scores, -np.inf)
    return np.argsort(-scores, axis=1, kind="stable")[:, :k]


def _overlap(a, b):
    return float(np.mean([np.isin(x, y).mean() for x, y in zip(a, b)])) if len(a) else np.nan


def compare_baselines(baskets: pd.DataFrame, kv: KeyedVectors, *, bench: pd.Series | None = None,
                      min_holders: int = 1, sectors: pd.Series | None = None, returns: pd.DataFrame | None = None,
                      k: int = 5, seed: int = 0, max_assets: int = MAX_ASSETS) -> tuple[pd.DataFrame, pd.DataFrame]:
    """คืนคะแนนรวมและเพื่อนบ้าน top-k ของ 4 วิธี บนชุดสินทรัพย์ร่วม

    baskets ต้องผ่านตัวกรองพอร์ตของโมเดลแล้ว แต่ยังไม่ตัดสินทรัพย์ตาม min_holders
    returns เป็นผลตอบแทนส่วนเกิน (วัน x สินทรัพย์) ที่ประมวลผลเหมือนตอนสร้างตะกร้า
    """
    if k < 1:
        raise ValueError("k ต้องเป็นบวก")
    binary, active = _features(baskets, kv, bench, min_holders)
    common = np.flatnonzero((active.getnnz(axis=1) > 0) & (np.linalg.norm(kv.vectors, axis=1) > 0))
    if min(len(common), max_assets) < 3 or active.shape[1] < 2:
        raise ValueError("ต้องมีอย่างน้อย 2 ตะกร้าและ 3 สินทรัพย์ที่มีน้ำหนัก Active และเวกเตอร์ในโมเดล")
    # ย่อมิติจากข้อมูลเต็มก่อนสุ่มเฉพาะสินทรัพย์ที่จะวัดผล
    dim = min(kv.vector_size, len(common) - 1, active.shape[1] - 1)
    svd = TruncatedSVD(n_components=dim, random_state=seed).fit_transform(active)
    usable = common[np.linalg.norm(svd[common], axis=1) > 0]
    idx = np.random.default_rng(seed).permutation(usable)[:max_assets]
    keys = np.asarray(kv.index_to_key)[idx]
    n = len(keys)
    if n < 3:
        raise ValueError("มีสินทรัพย์ที่ใช้เปรียบเทียบร่วมกันไม่ถึง 3 ตัว")
    k = min(k, n - 1)
    features = {"Word2Vec": kv.vectors[idx], "Active Cosine": active[idx],
                "Co-occurrence": binary[idx], "SVD": svd[idx]}

    labels = (pd.Series(dtype=str) if sectors is None else sectors).reindex(keys)
    valid = labels.notna() & labels.fillna("").astype(str).str.strip().ne("")
    labeled = np.flatnonzero(valid)
    groups = labels[valid].to_numpy()
    corr = None
    if returns is not None:
        corr = returns.reindex(columns=keys).corr(min_periods=30).to_numpy(copy=True)
        np.fill_diagonal(corr, np.nan)
        pairs = np.triu(np.isfinite(corr), 1)
        anchors = np.isfinite(corr).sum(axis=1) >= k
        price_top = _top(np.where(np.isfinite(corr), corr, -np.inf), k)[anchors]

    summary, neighbors = [], []
    reference = None
    for method, x in features.items():
        unit = normalize(x)
        sim = unit @ unit.T
        if sparse.issparse(sim):
            sim = sim.toarray()
        top = _top(sim, k)
        if reference is None:
            reference = top
        row = dict(method=method, assets=n, k=k, dimensions=x.shape[1],
                   word2vec_overlap=_overlap(top, reference), sector_assets=len(labeled), sector_precision=np.nan)
        if len(labeled) > k and len(pd.unique(groups)) >= 2:
            sector_top = _top(sim[np.ix_(labeled, labeled)], k)
            row["sector_precision"] = float(np.mean(groups[sector_top] == groups[:, None]))
        if corr is not None:
            scores, target = sim[pairs], corr[pairs]
            rho = np.nan
            if len(target) >= 3 and np.ptp(scores) > 0 and np.ptp(target) > 0:
                rho = float(spearmanr(scores, target).statistic)
            ranked = _top(np.where(np.isfinite(corr), sim, -np.inf), k)[anchors]
            row.update(price_pairs=len(target), spearman=rho, price_assets=int(anchors.sum()),
                       price_overlap=_overlap(ranked, price_top))
        summary.append(row)
        neighbors.append(pd.DataFrame({"method": method, "asset": np.repeat(keys, k),
                                       "rank": np.tile(np.arange(1, k + 1), n),
                                       "neighbor": keys[top].ravel(),
                                       "cosine": np.take_along_axis(sim, top, axis=1).ravel()}))
    return pd.DataFrame(summary), pd.concat(neighbors, ignore_index=True)
