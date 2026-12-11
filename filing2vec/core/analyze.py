"""การวิเคราะห์บนเวกเตอร์: เพื่อนบ้าน, กลุ่ม, แผนที่ 2 มิติ, ความแออัด, การซ้อนทับ, การเปลี่ยนข้ามงวด"""
from __future__ import annotations

import numpy as np
import pandas as pd
from gensim.models import KeyedVectors

from .corpus import add_weights


def _unit(m: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(m, axis=1, keepdims=True)
    return m / np.where(n == 0, 1, n)


def neighbors(kv: KeyedVectors, asset: str, n: int = 15, label: pd.Series | None = None) -> pd.DataFrame:
    rows = kv.most_similar(asset, topn=n)
    out = pd.DataFrame(rows, columns=["asset", "similarity"])
    if label is not None:
        out.insert(1, "label", out["asset"].map(label).fillna(out["asset"]))
    return out


def nearest_rows(mat: np.ndarray, query: np.ndarray, n: int = 15) -> pd.DataFrame:
    """แถวของ mat ที่ cosine ใกล้ query ที่สุด คืนคอลัมน์ row, similarity"""
    q = query / (np.linalg.norm(query) or 1)
    sim = _unit(mat) @ q
    order = np.argsort(-sim)[:n]
    return pd.DataFrame({"row": order, "similarity": sim[order]})


def project_2d(mat: np.ndarray, seed: int = 0, method: str = "auto", n_neighbors: int = 15,
               min_dist: float = 0.15) -> np.ndarray:
    """ย่อเหลือ 2 มิติ  method = auto (UMAP เมื่อมีอย่างน้อย 50 จุด ไม่งั้น PCA) / umap / pca"""
    if len(mat) < 3:
        return np.zeros((len(mat), 2))
    x = _unit(mat)
    if (method == "umap" and len(mat) >= 10) or (method == "auto" and len(mat) >= 50):  # UMAP ใช้ไม่ได้กับจุดน้อยมาก
        import umap

        return umap.UMAP(n_neighbors=max(2, min(n_neighbors, len(mat) - 1)), min_dist=min_dist, metric="cosine",
                         random_state=seed, n_jobs=1, compatibility_layout=True).fit_transform(x)
    from sklearn.decomposition import PCA

    return PCA(n_components=2, random_state=seed).fit_transform(x)


def cluster(mat: np.ndarray, k: int = 8, seed: int = 0, method: str = "kmeans") -> np.ndarray:
    """แบ่งกลุ่มบนเวกเตอร์หน่วย  method = kmeans / hierarchical (average linkage, cosine)"""
    k = max(1, min(k, len(mat)))
    if method == "hierarchical" and len(mat) > 1:
        from sklearn.cluster import AgglomerativeClustering

        return AgglomerativeClustering(n_clusters=k, metric="cosine", linkage="average").fit_predict(_unit(mat))
    from sklearn.cluster import KMeans

    return KMeans(n_clusters=k, n_init=10, random_state=seed).fit_predict(_unit(mat))


def neighbor_overlap(kv_a: KeyedVectors, kv_b: KeyedVectors, k: int = 10, max_assets: int = 3000) -> pd.DataFrame:
    """เทียบสองโมเดล: ต่อสินทรัพย์ที่มีในทั้งคู่ สัดส่วนเพื่อนบ้าน top-k ที่ตรงกัน (นับเฉพาะเพื่อนบ้านที่มีในทั้งคู่)

    ใช้สินทรัพย์ร่วมไม่เกิน max_assets ตัวแรกตามลำดับความถี่ของโมเดล ก (เมทริกซ์ความคล้ายโต n²)
    """
    sb = [a for a in kv_a.index_to_key if a in kv_b.key_to_index][:max_assets]
    if len(sb) < 3:
        return pd.DataFrame(columns=["asset", "overlap", "only_a", "only_b"])
    rows = []
    ia = [kv_a.key_to_index[a] for a in sb]
    ib = [kv_b.key_to_index[a] for a in sb]
    ua, ub = _unit(kv_a.vectors[ia]), _unit(kv_b.vectors[ib])
    sim_a, sim_b = ua @ ua.T, ub @ ub.T
    np.fill_diagonal(sim_a, -np.inf)
    np.fill_diagonal(sim_b, -np.inf)
    kk = min(k, len(sb) - 1)
    top_a = np.argsort(-sim_a, axis=1)[:, :kk]
    top_b = np.argsort(-sim_b, axis=1)[:, :kk]
    for i, a in enumerate(sb):
        na, nb = {sb[j] for j in top_a[i]}, {sb[j] for j in top_b[i]}
        rows.append({"asset": a, "overlap": len(na & nb) / kk,
                     "only_a": ", ".join(sorted(na - nb)[:5]), "only_b": ", ".join(sorted(nb - na)[:5])})
    return pd.DataFrame(rows).sort_values("overlap").reset_index(drop=True)


def stability_k(n_assets: int) -> int:
    """จำนวนเพื่อนบ้านที่ใช้วัดความเสถียร: 20 แต่ไม่เกินราวหนึ่งในสามของจักรวาล
    (จักรวาลเล็ก top-20 คือแทบทุกตัว ทุกรอบจึงตรงกันหมดโดยไม่มีความหมาย)"""
    return max(1, min(20, max(5, (n_assets - 1) // 3), n_assets - 1))


def stability(runs: list[KeyedVectors], k: int | None = None) -> pd.DataFrame:
    """เพื่อนบ้าน top-k ของทุกสินทรัพย์ในทุกรอบฝึก (seed ต่างกัน)  คอลัมน์ asset, neighbor, hits, mean_similarity

    hits = จำนวนรอบที่ neighbor ติด top-k ของ asset  ค่าเท่าจำนวนรอบ = เพื่อนบ้านที่เสถียร
    k ไม่ระบุ = stability_k(จำนวนสินทรัพย์)
    """
    k = k or stability_k(len(runs[0]))
    parts = []
    for kv in runs:
        kk = min(k, len(kv) - 1)
        idx, sim = _top_k(_unit(kv.vectors), kk)
        keys = np.asarray(kv.index_to_key)
        parts.append(pd.DataFrame({"asset": np.repeat(keys, kk), "neighbor": keys[idx.ravel()],
                                   "similarity": sim.ravel().astype(float)}))
    t = pd.concat(parts, ignore_index=True)
    return (t.groupby(["asset", "neighbor"]).agg(hits=("similarity", "size"), mean_similarity=("similarity", "mean"))
            .reset_index())


def _top_k(u: np.ndarray, k: int, chunk: int = 2048) -> tuple[np.ndarray, np.ndarray]:
    """เพื่อนบ้าน k ตัวที่ cosine สูงสุดของทุกแถว (ไม่นับตัวเอง) ทำทีละช่วงแถว
    เมทริกซ์ความคล้ายเต็มของสินทรัพย์ 14,000 ตัวกินหน่วยความจำ 1.5 GB ต่อรอบฝึก"""
    n = len(u)
    idx = np.empty((n, k), dtype=np.int64)
    val = np.empty((n, k), dtype=np.float32)
    for s in range(0, n, chunk):
        sim = u[s:s + chunk] @ u.T
        sim[np.arange(len(sim)), np.arange(s, s + len(sim))] = -np.inf
        top = np.argpartition(-sim, k - 1, axis=1)[:, :k]
        idx[s:s + chunk] = top
        val[s:s + chunk] = np.take_along_axis(sim, top, axis=1)
    return idx, val


def crowding(df: pd.DataFrame) -> pd.DataFrame:
    """ต่อสินทรัพย์: จำนวนผู้ถือ, มูลค่ารวม, น้ำหนักเฉลี่ยในพอร์ต, การกระจุกตัวของผู้ถือ (HHI)"""
    df = add_weights(df)
    tot = df.groupby("asset")["value"].transform("sum")
    df["share"] = df["value"] / tot
    out = df.groupby("asset").agg(
        label=("label", "first"),
        holders=("holder", "nunique"),
        value=("value", "sum"),
        mean_weight=("weight", "mean"),
        holder_hhi=("share", lambda s: float((s**2).sum())),
    )
    return out.sort_values("holders", ascending=False).reset_index()


def overlap(a: pd.DataFrame, b: pd.DataFrame) -> tuple[float, pd.DataFrame]:
    """การซ้อนทับของสองตะกร้า = ผลรวมของ min(weight_a, weight_b)  (0 ถึง 1)"""
    wa = add_weights(a).set_index("asset")[["label", "weight"]]
    wb = add_weights(b).set_index("asset")[["label", "weight"]]
    t = wa.join(wb, how="outer", lsuffix="_a", rsuffix="_b")
    t["label"] = t["label_a"].fillna(t["label_b"])
    t = t[["label", "weight_a", "weight_b"]].fillna({"weight_a": 0.0, "weight_b": 0.0})
    t["common"] = t[["weight_a", "weight_b"]].min(axis=1)
    t["diff"] = t["weight_b"] - t["weight_a"]
    return float(t["common"].sum()), t.sort_values("common", ascending=False).reset_index()


def drift(idx: pd.DataFrame, mat: np.ndarray, holder: str) -> pd.DataFrame:
    """cosine ระหว่างเวกเตอร์พอร์ตของผู้ถือรายเดียวในงวดติดกัน (1 = ไม่เปลี่ยน)"""
    sel = idx[idx["holder"] == holder].sort_values("period")
    u = _unit(mat[sel.index.to_numpy()])
    rows = []
    for i in range(1, len(sel)):
        rows.append({
            "from": sel["period"].iloc[i - 1],
            "to": sel["period"].iloc[i],
            "similarity": float(u[i] @ u[i - 1]),
        })
    return pd.DataFrame(rows, columns=["from", "to", "similarity"])


def corr_vs_similarity(returns: pd.DataFrame, kv: KeyedVectors, max_pairs: int = 20000,
                       min_overlap: int = 30, seed: int = 0) -> tuple[pd.DataFrame, float]:
    """ทุกคู่สินทรัพย์ที่มีในโมเดล: correlation ของผลตอบแทน (ตาราง วัน x สินทรัพย์) เทียบ cosine ในโมเดล

    คืน (ตารางคอลัมน์ a, b, corr, similarity, n_obs, Spearman rank correlation ของสองค่า)
    คู่ที่มีวันร่วมกันน้อยกว่า min_overlap ถูกตัด  คู่เกิน max_pairs สุ่มเลือก (กราฟจุดไม่ช้า)
    """
    from scipy.stats import spearmanr

    cols = [a for a in returns.columns if a in kv.key_to_index]
    empty = pd.DataFrame(columns=["a", "b", "corr", "similarity", "n_obs"])
    if len(cols) < 3:
        return empty, float("nan")
    r = returns[cols]
    corr = r.corr(min_periods=min_overlap).to_numpy()
    valid = r.notna().astype(float).to_numpy()
    n_obs = valid.T @ valid
    u = _unit(kv.vectors[[kv.key_to_index[a] for a in cols]])
    sim = u @ u.T
    i, j = np.triu_indices(len(cols), 1)
    keep = ~np.isnan(corr[i, j]) & (n_obs[i, j] >= min_overlap)
    i, j = i[keep], j[keep]
    if len(i) > max_pairs:
        pick = np.random.default_rng(seed).choice(len(i), max_pairs, replace=False)
        i, j = i[pick], j[pick]
    t = pd.DataFrame({"a": np.asarray(cols)[i], "b": np.asarray(cols)[j], "corr": corr[i, j],
                      "similarity": sim[i, j], "n_obs": n_obs[i, j].astype(int)})
    rho = float(spearmanr(t["corr"], t["similarity"]).statistic) if len(t) > 2 else float("nan")
    return t, rho
