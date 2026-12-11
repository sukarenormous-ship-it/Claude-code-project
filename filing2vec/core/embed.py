"""asset2vec: ฝึก word2vec (skip-gram) บนตะกร้าถือครอง

ตะกร้าไม่มีลำดับ จึงสุ่มลำดับใหม่ทุก epoch และใช้ window ครอบทั้งประโยค
ทุก epoch แต่ละตะกร้าถูกสุ่มแบบใส่คืน max_len ครั้ง โอกาสแปรตาม sw**alpha แล้วตัดตัวซ้ำ
(sw ดู corpus.add_sampling_weights; alpha=0 ทุกตัวเท่ากัน, 1 ตามน้ำหนักเต็ม)
ตัวน้ำหนักสูงจึงอยู่ในประโยคเกือบทุกรอบ ตัวน้ำหนักต่ำโผล่บางรอบ — มีผลทั้งตะกร้าเล็กและใหญ่
ลำดับในพอร์ตไม่มีผล สิ่งที่มีผลคือสินทรัพย์ใดถูกสุ่มเข้าประโยคบ่อย
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from gensim.models import KeyedVectors, Word2Vec
from scipy import sparse

from .corpus import TOL, add_sampling_weights, holder_counts


class BasketSentences:
    """iterable ที่ให้ประโยคชุดใหม่ (สุ่มใหม่) ทุกครั้งที่ gensim วนอ่าน"""

    def __init__(self, df: pd.DataFrame, max_len: int = 40, alpha: float = 0.5, seed: int = 0,
                 weighting: str = "active", bench: pd.Series | None = None):
        df = add_sampling_weights(df, weighting, bench)
        df = df[df["sw"] > TOL]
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
            draw = rng.choice(len(assets), size=self.max_len, replace=True, p=w / w.sum())
            _, first = np.unique(draw, return_index=True)
            yield assets[draw[np.sort(first)]].tolist()  # ตัดตัวซ้ำ คงลำดับที่สุ่มได้

    def vocab(self) -> dict:
        """asset -> จำนวนตะกร้าที่มีสินทรัพย์นั้น  ใช้สร้างคำศัพท์จากข้อมูลทั้งหมด ไม่ใช่จากการสุ่มรอบเดียว"""
        out: dict = {}
        for assets, _ in self.baskets:
            for a in assets:
                out[a] = out.get(a, 0) + 1
        return out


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
    window: int | None = None,
    bench: pd.Series | None = None,
    seed: int = 0,
    workers: int = 4,
) -> KeyedVectors:
    """df = ตารางถือครอง (HOLDING_COLS) ของตลาดเดียว คืนเวกเตอร์ของสินทรัพย์

    window=None ครอบทั้งตะกร้า (ค่าที่ถูกสำหรับเซตที่ไม่มีลำดับ)
    bench = น้ำหนักตลาดสำหรับ active tilt (corpus.market_weights) — ควรบันทึกไว้กับโมเดลแล้วส่งให้ holder_vectors ด้วย
    """
    counts = holder_counts(df)
    keep = counts[counts >= min_holders].index
    df = df[df["asset"].isin(keep)]
    sentences = BasketSentences(df, max_len=max_len, alpha=alpha, seed=seed, weighting=weighting, bench=bench)
    if len(sentences) < 2:
        raise ValueError("ตะกร้าไม่พอสำหรับฝึกโมเดล (ลองลด min_holders หรือเพิ่มข้อมูล)")
    model = Word2Vec(
        vector_size=dim,
        sg=1,
        window=window or max_len,
        shrink_windows=False,
        min_count=1,
        negative=negative,
        sample=sample,  # ค่าแบบข้อความทั่วไป (1e-4) ทิ้งข้อมูลตะกร้าเกือบหมด ใช้ active tilt คุมความถี่แทน
        seed=seed,
        workers=workers,
    )
    model.build_vocab_from_freq(sentences.vocab(), corpus_count=len(sentences))
    model.train(sentences, total_examples=len(sentences), epochs=epochs)
    return joint_vectors(model)


def joint_vectors(model: Word2Vec) -> KeyedVectors:
    """เวกเตอร์ของสินทรัพย์ = ทิศของเวกเตอร์ input + ทิศของเวกเตอร์ context (แต่ละชุดลบค่าเฉลี่ยและปรับให้ยาว 1 ก่อนรวม)

    skip-gram ฝึกให้ input ของตัวหนึ่ง คูณ context ของอีกตัว สะท้อนการอยู่ตะกร้าเดียวกัน
    เวกเตอร์ input อย่างเดียวจึงไม่จำเป็นต้องอยู่ใกล้กันแม้สองตัวจะอยู่ด้วยกันบ่อย — เมื่อจำนวนสินทรัพย์น้อย
    หรือสัญญาณอ่อน (ราคา crypto จริง 96 เหรียญ) cosine ของ input ล้วนแทบไม่ต่างจากการสุ่ม
    ผลรวมสองชุดมีพจน์ input x context อยู่ใน cosine จึงสะท้อน "อยู่ด้วยกัน" โดยตรง
    - ลบค่าเฉลี่ย: ทิศร่วมของทุกสินทรัพย์ทำให้ cosine ทุกคู่สูงโดยไม่มีความหมาย
    - ปรับให้ยาว 1 ก่อนรวม: ความยาวของเวกเตอร์ context โตตามความนิยมของสินทรัพย์ ถ้ารวมตรง ๆ
      ตัวที่ถูกถือมากที่สุดจะเป็นเพื่อนบ้านกันเองโดยไม่เกี่ยวกับกลุ่มจริง (เห็นชัดที่ขนาดข้อมูล 13F ทั้งไตรมาส)
    """
    def direction(m: np.ndarray) -> np.ndarray:
        m = m.astype(np.float64)
        m = m - m.mean(axis=0)
        return m / np.maximum(np.linalg.norm(m, axis=1, keepdims=True), 1e-12)

    v = direction(model.wv.vectors) + direction(model.syn1neg)
    v -= v.mean(axis=0)
    kv = KeyedVectors(model.vector_size)
    kv.add_vectors(model.wv.index_to_key, v.astype(np.float32))
    return kv


def holder_vectors(df: pd.DataFrame, kv: KeyedVectors, weighting: str = "active",
                   bench: pd.Series | None = None) -> tuple[pd.DataFrame, np.ndarray]:
    """เวกเตอร์ของแต่ละตะกร้า = ค่าเฉลี่ยถ่วงน้ำหนักของเวกเตอร์หน่วยของสินทรัพย์ที่ถือ

    คืน (index, matrix); index มีคอลัมน์ holder, period, n_assets, coverage
    น้ำหนักที่ใช้เฉลี่ยเป็นไปตาม weighting (ค่าเริ่มต้น active = ส่วนที่ถือเกินตลาด)
    coverage = สัดส่วนมูลค่าพอร์ตที่โมเดลรู้จัก  ตะกร้าที่ coverage = 0 ถูกตัดออก
    """
    df = add_sampling_weights(df, weighting, bench)
    idx = df[["holder", "period"]].drop_duplicates().reset_index(drop=True)
    idx["row"] = np.arange(len(idx))
    df = df.merge(idx, on=["holder", "period"])
    n_assets = df.groupby("row")["asset"].size()
    known = df[df["asset"].isin(kv.key_to_index)]
    known = known.copy()
    none = known.groupby("row")["sw"].transform("sum") <= TOL
    known.loc[none, "sw"] = known.loc[none, "weight"]
    cols = known["asset"].map(kv.key_to_index).to_numpy()
    rows = known["row"].to_numpy()
    shape = (len(idx), len(kv))
    coverage = np.asarray(sparse.csr_matrix((known["weight"].to_numpy(), (rows, cols)), shape=shape).sum(axis=1)).ravel()
    m = sparse.csr_matrix((known["sw"].to_numpy(), (rows, cols)), shape=shape)
    total = np.asarray(m.sum(axis=1)).ravel()
    # ลบเวกเตอร์เฉลี่ยของสินทรัพย์ออกก่อน ไม่งั้นทุกพอร์ตจะมีทิศร่วมกันและ cosine ใกล้ 1 หมด
    # (โมเดลใหม่ลบมาแล้วใน joint_vectors แต่โมเดลที่บันทึกไว้ก่อนหน้านั้นยังไม่ได้ลบ)
    v = kv.vectors - kv.vectors.mean(axis=0)
    v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-12)
    mat = m @ v
    idx["n_assets"] = n_assets.reindex(idx["row"]).to_numpy()
    idx["coverage"] = coverage
    ok = (coverage > 0) & (total > TOL)
    mat = mat[ok] / total[ok, None]
    return idx[ok].drop(columns="row").reset_index(drop=True), np.asarray(mat)
