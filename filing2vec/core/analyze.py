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


def project_2d(mat: np.ndarray, seed: int = 0) -> np.ndarray:
    """UMAP (cosine) เมื่อมีจุดพอ ไม่งั้นใช้ PCA"""
    if len(mat) < 3:
        return np.zeros((len(mat), 2))
    x = _unit(mat)
    if len(mat) >= 50:
        import umap

        return umap.UMAP(n_neighbors=min(15, len(mat) - 1), min_dist=0.15, metric="cosine",
                         random_state=seed, n_jobs=1, compatibility_layout=True).fit_transform(x)
    from sklearn.decomposition import PCA

    return PCA(n_components=2, random_state=seed).fit_transform(x)


def cluster(mat: np.ndarray, k: int = 8, seed: int = 0) -> np.ndarray:
    from sklearn.cluster import KMeans

    k = max(1, min(k, len(mat)))
    return KMeans(n_clusters=k, n_init=10, random_state=seed).fit_predict(_unit(mat))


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
