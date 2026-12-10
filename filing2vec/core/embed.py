"""asset2vec: ฝึก word2vec (skip-gram) บนตะกร้าถือครอง

ตะกร้าไม่มีลำดับ จึงสุ่มลำดับใหม่ทุก epoch และใช้ window ครอบทั้งประโยค
ตะกร้าใหญ่ (เช่น กองทุนดัชนีถือ 3,000 ตัว) ถูกสุ่มเหลือ max_len ตัวต่อ epoch
โดยโอกาสถูกเลือกแปรตาม sw**alpha  (sw ดู corpus.add_sampling_weights; alpha=1 ตามน้ำหนักเต็ม)
ลำดับในพอร์ตจึงไม่มีผล สิ่งที่มีผลคือสินทรัพย์ใดถูกสุ่มเข้าประโยคบ่อย
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from gensim.models import KeyedVectors, Word2Vec
from scipy import sparse

from .corpus import add_sampling_weights, holder_counts


class BasketSentences:
    """iterable ที่ให้ประโยคชุดใหม่ (สุ่มใหม่) ทุกครั้งที่ gensim วนอ่าน"""

    def __init__(self, df: pd.DataFrame, max_len: int = 40, alpha: float = 0.5, seed: int = 0,
                 weighting: str = "active"):
        df = add_sampling_weights(df, weighting)
        df = df[df["sw"] > 0]
        self.baskets = [
            (g["asset"].to_numpy(), g["sw"].to_numpy() ** alpha)
            for _, g in df.groupby(["holder", "period"], sort=True)
            if len(g) >= 2
        ]
        self.max_len = max_len
        self.seed = seed
        self._pass = 0

    def __len__(self) -> int:
        return len(self.baskets)

    def __iter__(self):
        rng = np.random.default_rng(self.seed + self._pass)
        self._pass += 1
        for assets, w in self.baskets:
            k = min(len(assets), self.max_len)
            idx = rng.choice(len(assets), size=k, replace=False, p=w / w.sum())
            yield assets[idx].tolist()


def train_asset2vec(
    df: pd.DataFrame,
    dim: int = 64,
    epochs: int = 30,
    min_holders: int = 5,
    max_len: int = 40,
    alpha: float = 0.5,
    weighting: str = "active",
    negative: int = 10,
    sample: float = 0.0,
    seed: int = 0,
    workers: int = 4,
) -> KeyedVectors:
    """df = ตารางถือครอง (HOLDING_COLS) ของตลาดเดียว คืนเวกเตอร์ของสินทรัพย์"""
    counts = holder_counts(df)
    keep = counts[counts >= min_holders].index
    df = df[df["asset"].isin(keep)]
    sentences = BasketSentences(df, max_len=max_len, alpha=alpha, seed=seed, weighting=weighting)
    if len(sentences) < 2:
        raise ValueError("ตะกร้าไม่พอสำหรับฝึกโมเดล (ลองลด min_holders หรือเพิ่มข้อมูล)")
    model = Word2Vec(
        vector_size=dim,
        sg=1,
        window=max_len,
        shrink_windows=False,
        min_count=1,
        negative=negative,
        sample=sample,  # ค่าแบบข้อความทั่วไป (1e-4) ทิ้งข้อมูลตะกร้าเกือบหมด ใช้ active tilt คุมความถี่แทน
        seed=seed,
        workers=workers,
    )
    model.build_vocab(sentences)
    model.train(sentences, total_examples=len(sentences), epochs=epochs)
    return model.wv


def holder_vectors(df: pd.DataFrame, kv: KeyedVectors,
                   weighting: str = "active") -> tuple[pd.DataFrame, np.ndarray]:
    """เวกเตอร์ของแต่ละตะกร้า = ค่าเฉลี่ยถ่วงน้ำหนักของเวกเตอร์หน่วยของสินทรัพย์ที่ถือ

    คืน (index, matrix); index มีคอลัมน์ holder, period, n_assets, coverage
    น้ำหนักที่ใช้เฉลี่ยเป็นไปตาม weighting (ค่าเริ่มต้น active = ส่วนที่ถือเกินตลาด)
    coverage = สัดส่วนมูลค่าพอร์ตที่โมเดลรู้จัก  ตะกร้าที่ coverage = 0 ถูกตัดออก
    """
    df = add_sampling_weights(df, weighting)
    idx = df[["holder", "period"]].drop_duplicates().reset_index(drop=True)
    idx["row"] = np.arange(len(idx))
    df = df.merge(idx, on=["holder", "period"])
    n_assets = df.groupby("row")["asset"].size()
    known = df[df["asset"].isin(kv.key_to_index)]
    known = known.copy()
    none = known.groupby("row")["sw"].transform("sum") <= 0
    known.loc[none, "sw"] = known.loc[none, "weight"]
    cols = known["asset"].map(kv.key_to_index).to_numpy()
    rows = known["row"].to_numpy()
    shape = (len(idx), len(kv))
    coverage = np.asarray(sparse.csr_matrix((known["weight"].to_numpy(), (rows, cols)), shape=shape).sum(axis=1)).ravel()
    m = sparse.csr_matrix((known["sw"].to_numpy(), (rows, cols)), shape=shape)
    total = np.asarray(m.sum(axis=1)).ravel()
    # ลบเวกเตอร์เฉลี่ยของสินทรัพย์ออกก่อน ไม่งั้นทุกพอร์ตจะมีทิศร่วมกันและ cosine ใกล้ 1 หมด
    v = kv.vectors - kv.vectors.mean(axis=0)
    v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-12)
    mat = m @ v
    idx["n_assets"] = n_assets.reindex(idx["row"]).to_numpy()
    idx["coverage"] = coverage
    ok = coverage > 0
    mat = mat[ok] / total[ok, None]
    return idx[ok].drop(columns="row").reset_index(drop=True), np.asarray(mat)
