"""ท่อข้อความ (อังกฤษและไทย): ตารางเอกสาร -> ประโยค -> word2vec -> เวกเตอร์เอกสาร การเปลี่ยนข้ามปี และแนวคิด (concept)

หนึ่งแถวของตารางเอกสาร = หัวข้อหนึ่งของเอกสารหนึ่งฉบับ (เช่น Item 1A ของบริษัทหนึ่งในปีหนึ่ง)
ขนานกับ HOLDING_COLS ใน corpus.py: entity เทียบได้กับ holder, period คือวันสิ้นงวด, text คือเนื้อหา

ข้อจำกัดที่ต้องบอกผู้ใช้ตรง ๆ: 10-K ฉบับเดียวหรือไม่กี่ฉบับ "ฝึกโมเดลที่มีความหมายไม่ได้"
word2vec เรียนจากการที่คำปรากฏร่วมกันซ้ำ ๆ ในบริบทหลากหลาย ฉบับเดียวมีราว 3-6 หมื่นคำ ซึ่งน้อยเกินไปมาก
เวกเตอร์ที่ได้จะสะท้อนสำนวนของบริษัทนั้น ไม่ใช่ความหมายของคำ  เรียก corpus_stats ก่อนฝึกทุกครั้ง
และแสดง warning ของมันให้ผู้ใช้เห็น  ส่วนตัววัดเชิงคำ (cosine_tf, jaccard ใน year_over_year
และ concept_exposure) ไม่ใช้โมเดล จึงใช้ได้แม้มีเอกสารเพียงสองฉบับ
"""
from __future__ import annotations

import re
import warnings
from collections import Counter

import numpy as np
import pandas as pd
from gensim.models import KeyedVectors, Word2Vec
from gensim.models.phrases import Phrases
from scipy import sparse

DOC_COLS = ["market", "entity", "period", "section", "text"]

# เกณฑ์เตือนขนาดคลัง — เป็นกฎหัวแม่มือ ไม่ได้มาจากการทดสอบกับ 10-K จริง
# (10-K ฉบับหนึ่ง เฉพาะ Item 1, 1A, 7 มีราว 3-6 หมื่นคำ; 50 ฉบับ ≈ 2 ล้านคำ)
WARN_MIN_FILINGS = 50
WARN_MIN_TOKENS = 2_000_000

_POSSESSIVE = re.compile(r"[’']s\b")
_SENT_SPLIT = re.compile(r"\n+|(?<=[.!?;])(?<!\b[A-Z]\.)[\"”’')\]]*\s+(?=[\"“‘'(\[]*[A-Z])")
_TOKEN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_HAS_LETTER = re.compile(r"[a-z]")


def normalize_docs(df: pd.DataFrame, market: str | None = None) -> pd.DataFrame:
    """จัดคอลัมน์ตาม DOC_COLS ตัดแถวที่ไม่มีข้อความหรือไม่มี entity แถวซ้ำ (entity, period, section) ใช้แถวหลังสุด"""
    df = df.copy()
    if market is not None:
        df["market"] = market
    for c, default in (("period", ""), ("section", "full")):
        if c not in df:
            df[c] = default
    for c in DOC_COLS:
        df[c] = df[c].fillna("").astype(str).str.strip()
    df = df[(df["text"] != "") & (df["entity"] != "")]
    df = df.drop_duplicates(["market", "entity", "period", "section"], keep="last")
    return df[DOC_COLS].reset_index(drop=True)


# ---- ตัดคำ --------------------------------------------------------------
def sentences(text: str, min_len: int = 2, stopwords: bool = False) -> list[list[str]]:
    """ข้อความ -> รายการประโยค แต่ละประโยคเป็นรายการคำ

    ข้อความไทย (อักษรไทยเกิน 20% ของตัวอักษร) ส่งไป tokenize_th (pythainlp newmm)
    ข้อความอังกฤษ: ตัวพิมพ์เล็ก เก็บคำที่มีตัวอักษรและคำที่มีขีดกลาง (long-term, covid-19, 10-k)
    ตัดตัวเลขล้วน คำยาว 1 ตัวอักษร และ 's  การแบ่งประโยคเป็นแบบหยาบ (จุด/ขึ้นบรรทัด ตามด้วยตัวพิมพ์ใหญ่)
    stopwords=True ตัดคำทั่วไป (the, and / และ, ที่) ออก   ประโยคที่เหลือคำน้อยกว่า min_len ถูกทิ้ง
    """
    from .tokenize_th import thai_ratio, tokenize_th

    if thai_ratio(text[:5000]) > 0.2:
        return tokenize_th(text, stopwords=stopwords, min_len=min_len)
    stop = _en_stopwords() if stopwords else frozenset()
    out = []
    for part in _SENT_SPLIT.split(_POSSESSIVE.sub("", text)):
        toks = [t for t in _TOKEN.findall(part.lower())
                if len(t) > 1 and _HAS_LETTER.search(t) and t not in stop]
        if len(toks) >= min_len:
            out.append(toks)
    return out


def _en_stopwords() -> frozenset[str]:
    from gensim.parsing.preprocessing import STOPWORDS

    return frozenset(STOPWORDS)


def _bigrams(words) -> set[str]:
    return {w for w in words if "_" in w}


def _merge(sent: list[str], bigrams: set[str]) -> list[str]:
    """รวมคำคู่ที่อยู่ใน bigrams เป็นคำเดียว (a_b) จากซ้ายไปขวา"""
    out, i = [], 0
    while i < len(sent):
        pair = f"{sent[i]}_{sent[i + 1]}" if i + 1 < len(sent) else ""
        out.append(pair if pair in bigrams else sent[i])
        i += 2 if pair in bigrams else 1
    return out


def tokens(text: str, vocab=None) -> list[str]:
    """คำทั้งหมดของข้อความเรียงตามลำดับ  vocab (เช่น KeyedVectors หรือรายการคำ) ที่มีวลี a_b จะถูกใช้รวมคำคู่ให้ตรงกับโมเดล"""
    words = vocab.key_to_index if isinstance(vocab, KeyedVectors) else (vocab or ())
    bigrams = _bigrams(words)
    return [t for s in sentences(text, min_len=1) for t in (_merge(s, bigrams) if bigrams else s)]


def learn_phrases(sents: list[list[str]], min_count: int = 5, threshold: float = 0.6) -> set[str]:
    """หาคำคู่ที่ควรนับเป็นคำเดียว (supply_chain) ด้วย gensim Phrases แบบ NPMI (-1 ถึง 1; ยิ่งสูงยิ่งเข้ม)"""
    return set(Phrases(sents, min_count=min_count, threshold=threshold, scoring="npmi").export_phrases())


def _size_warning(filings: int, n_tokens: int) -> str:
    """ข้อความเตือนเมื่อคลังเล็กกว่าเกณฑ์ (สตริงว่าง = ผ่านเกณฑ์)"""
    if filings >= WARN_MIN_FILINGS and n_tokens >= WARN_MIN_TOKENS:
        return ""
    return (
        f"คลังมี {filings:,} ฉบับ {n_tokens:,} คำ — น้อยกว่าเกณฑ์ขั้นต่ำ ({WARN_MIN_FILINGS:,} ฉบับ และ {WARN_MIN_TOKENS:,} คำ) "
        "เวกเตอร์คำที่ฝึกได้จะสะท้อนสำนวนของเอกสารไม่กี่ฉบับ ไม่ใช่ความหมายของคำ ผลเพื่อนบ้านและเวกเตอร์เอกสารจึงเชื่อไม่ได้ "
        "ใช้ได้เฉพาะตัววัดเชิงคำ (cosine_tf, jaccard, concept_exposure)"
    )


def corpus_stats(docs: pd.DataFrame, min_count: int = 5, stopwords: bool = False) -> dict:
    """ขนาดคลังก่อนฝึก: docs, filings (entity x period), entities, sentences, tokens, vocab, vocab_kept

    ok = False เมื่อ filings < WARN_MIN_FILINGS หรือ tokens < WARN_MIN_TOKENS และ warning อธิบายเหตุผล
    (สตริงว่างเมื่อ ok)  เกณฑ์เป็นกฎหัวแม่มือ: ผ่านเกณฑ์ไม่ได้แปลว่าโมเดลดี แต่ไม่ผ่านแปลว่าไม่ควรเชื่อเพื่อนบ้านของคำ
    """
    counts: Counter = Counter()
    n_sent = 0
    for text in docs["text"]:
        for s in sentences(text, stopwords=stopwords):
            counts.update(s)
            n_sent += 1
    stats = {
        "docs": len(docs),
        "filings": docs[["entity", "period"]].drop_duplicates().shape[0],
        "entities": docs["entity"].nunique(),
        "sentences": n_sent,
        "tokens": sum(counts.values()),
        "vocab": len(counts),
        "vocab_kept": sum(c >= min_count for c in counts.values()),
        "min_filings": WARN_MIN_FILINGS,
        "min_tokens": WARN_MIN_TOKENS,
    }
    stats["warning"] = _size_warning(stats["filings"], stats["tokens"])
    stats["ok"] = not stats["warning"]
    return stats


# ---- ฝึกโมเดล -----------------------------------------------------------
def train_text2vec(
    docs: pd.DataFrame,
    dim: int = 100,
    epochs: int = 10,
    min_count: int = 5,
    window: int = 5,
    phrases: bool = True,
    phrase_threshold: float = 0.6,
    negative: int = 10,
    sample: float = 1e-3,
    stopwords: bool = False,
    seed: int = 0,
    workers: int = 4,
) -> KeyedVectors:
    """docs = ตารางเอกสาร (DOC_COLS) คืนเวกเตอร์ของคำ (skip-gram)

    stopwords=True ตัดคำทั่วไปออกก่อนฝึก (ไม่มีเวกเตอร์ของคำเหล่านั้น)

    phrases=True รวมคำคู่ที่พบร่วมกันบ่อยเป็นคำเดียว (a_b) ก่อนฝึก วลีอยู่ในคำศัพท์ของโมเดล
    ฟังก์ชันอื่นจึงตัดคำให้ตรงกันได้จาก KeyedVectors อย่างเดียว
    ฟังก์ชันนี้ไม่ปฏิเสธคลังเล็ก แต่จะออก UserWarning (ข้อความเดียวกับ corpus_stats) — ฝึกได้ไม่ได้แปลว่าผลมีความหมาย
    """
    sents = [s for text in docs["text"] for s in sentences(text, stopwords=stopwords)]
    if warning := _size_warning(docs[["entity", "period"]].drop_duplicates().shape[0], sum(map(len, sents))):
        warnings.warn(warning, UserWarning, stacklevel=2)
    if phrases and sents:
        bigrams = learn_phrases(sents, min_count=min_count, threshold=phrase_threshold)
        sents = [_merge(s, bigrams) for s in sents]
    model = Word2Vec(vector_size=dim, sg=1, window=window, min_count=min_count, negative=negative,
                     sample=sample, seed=seed, workers=workers)
    if sents:
        model.build_vocab(sents)
    if len(model.wv) < 2:
        raise ValueError("ข้อความไม่พอสำหรับฝึกโมเดล (ลองลด min_count หรือเพิ่มเอกสาร)")
    model.train(sents, total_examples=len(sents), epochs=epochs)
    return model.wv


def doc_vectors(docs: pd.DataFrame, kv: KeyedVectors, weighting: str = "tfidf") -> tuple[pd.DataFrame, np.ndarray]:
    """เวกเตอร์ของแต่ละเอกสาร = ค่าเฉลี่ยถ่วงน้ำหนัก TF-IDF ของเวกเตอร์หน่วยของคำ (หลังลบเวกเตอร์เฉลี่ยของคำทั้งหมดออก)
    weighting="mean" ใช้ความถี่ของคำอย่างเดียว (ไม่มี IDF)

    คืน (index, matrix); index มีคอลัมน์ entity, period, section, n_tokens, coverage
    coverage = สัดส่วนคำในเอกสารที่โมเดลรู้จัก  เอกสารที่ coverage = 0 ถูกตัดออก
    IDF = log((1 + N) / (1 + df)) คิดจาก docs ที่ส่งเข้ามา: คำที่อยู่ในทุกเอกสารได้น้ำหนักศูนย์
    เวกเตอร์จึงขึ้นกับชุดเอกสารที่ส่งเข้ามาด้วย (เอกสารที่ทุกคำได้น้ำหนักศูนย์ เช่น ส่งมาฉบับเดียว ถอยไปใช้ TF)
    """
    docs = docs.reset_index(drop=True)
    rows, cols, vals, n_tokens = [], [], [], []
    bigrams = _bigrams(kv.key_to_index)
    for r, text in enumerate(docs["text"]):
        c = Counter(tokens(text, bigrams))
        n_tokens.append(sum(c.values()))
        for w, k in c.items():
            j = kv.key_to_index.get(w)
            if j is not None:
                rows.append(r)
                cols.append(j)
                vals.append(k)
    tf = sparse.csr_matrix((np.asarray(vals, dtype=float), (rows, cols)), shape=(len(docs), len(kv)))
    known = np.asarray(tf.sum(axis=1)).ravel()
    df = np.asarray((tf > 0).sum(axis=0)).ravel()
    m = tf.multiply(np.log((1 + len(docs)) / (1 + df))).tocsr() if weighting == "tfidf" else tf.copy()
    total = np.asarray(m.sum(axis=1)).ravel()
    flat = total <= 0
    if flat.any():
        m = (m + sparse.diags(flat.astype(float)) @ tf).tocsr()
        total = np.where(flat, known, total)
    # ลบเวกเตอร์เฉลี่ยของคำออกก่อน (เหตุผลเดียวกับ embed.holder_vectors) ไม่งั้นทุกเอกสารมีทิศร่วมกันและ cosine ใกล้ 1 หมด
    v = kv.vectors - kv.vectors.mean(axis=0)
    v = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-12)
    idx = docs[["entity", "period", "section"]].copy()
    idx["n_tokens"] = n_tokens
    idx["coverage"] = known / np.maximum(n_tokens, 1)
    ok = known > 0
    mat = np.asarray((m @ v)[ok] / total[ok, None])
    return idx[ok].reset_index(drop=True), mat


# ---- การเปลี่ยนข้ามปี ---------------------------------------------------
def _cos(a: np.ndarray, b: np.ndarray) -> float:
    n = float(np.linalg.norm(a) * np.linalg.norm(b))
    return float(a @ b) / n if n else float("nan")


def year_over_year(docs: pd.DataFrame, entity: str, section: str, kv: KeyedVectors | None = None,
                   vectors: tuple[pd.DataFrame, np.ndarray] | None = None) -> pd.DataFrame:
    """ความคล้ายของหัวข้อเดียวกันของบริษัทเดียวระหว่างงวดติดกัน (1 = ไม่เปลี่ยน)

    cosine_tf   cosine ของเวกเตอร์ความถี่คำ  และ  jaccard = คำร่วม / คำทั้งหมด (ชุดคำไม่ซ้ำ)
                เป็นตัววัดเชิงคำแบบงาน "Lazy Prices" (Cohen, Malloy, Nguyen 2020) ไม่ต้องใช้โมเดล
    cosine_embed  cosine ของเวกเตอร์เอกสารจาก doc_vectors — มีค่าเมื่อส่ง kv (หรือ vectors ที่คำนวณไว้แล้ว)
                  และเชื่อได้เท่าที่โมเดลเชื่อได้ (ดู corpus_stats); ไม่ส่งจะเป็น NaN
    IDF ของ cosine_embed คิดจาก docs ทั้งหมดที่ส่งเข้ามา จึงควรส่งทั้งคลัง ไม่ใช่เฉพาะของบริษัทนี้
    """
    sel = docs[(docs["entity"] == entity) & (docs["section"] == section)].sort_values("period")
    emb = {}
    if vectors is None and kv is not None:
        vectors = doc_vectors(docs, kv)
    if vectors is not None:
        idx, mat = vectors
        hit = idx[(idx["entity"] == entity) & (idx["section"] == section)]
        emb = {p: mat[i] for p, i in zip(hit["period"], hit.index)}
    bags = [Counter(tokens(t)) for t in sel["text"]]
    periods = sel["period"].tolist()
    rows = []
    for i in range(1, len(sel)):
        a, b = bags[i - 1], bags[i]
        dot = sum(k * b[w] for w, k in a.items() if w in b)
        norm = (sum(k * k for k in a.values()) * sum(k * k for k in b.values())) ** 0.5
        both = periods[i - 1] in emb and periods[i] in emb
        rows.append({
            "from": periods[i - 1],
            "to": periods[i],
            "cosine_embed": _cos(emb[periods[i - 1]], emb[periods[i]]) if both else float("nan"),
            "cosine_tf": dot / norm if norm else float("nan"),
            "jaccard": len(a.keys() & b.keys()) / len(a.keys() | b.keys()) if a or b else float("nan"),
            "n_tokens_from": sum(a.values()),
            "n_tokens_to": sum(b.values()),
        })
    return pd.DataFrame(rows, columns=["from", "to", "cosine_embed", "cosine_tf", "jaccard",
                                       "n_tokens_from", "n_tokens_to"])


# ---- แนวคิด (concept) ---------------------------------------------------
def _norm_words(words) -> list[str]:
    """ตัวพิมพ์เล็ก และวลีที่เว้นวรรคกลายเป็น a_b ("Supply Chain" -> supply_chain)"""
    out = ["_".join(str(w).lower().split()) for w in words]
    return list(dict.fromkeys(w for w in out if w))


def known_words(kv: KeyedVectors, words) -> tuple[list[str], list[str]]:
    """แบ่งคำเป็น (ที่โมเดลรู้จัก, ที่ไม่รู้จัก)  วลีที่โมเดลไม่ได้รวมเป็นคำเดียวจะถูกแตกเป็นคำย่อย"""
    known, missing = [], []
    for w in _norm_words(words):
        for part in ([w] if w in kv.key_to_index else w.split("_")):
            (known if part in kv.key_to_index else missing).append(part)
    return list(dict.fromkeys(known)), list(dict.fromkeys(missing))


def _count(kv: KeyedVectors, word: str) -> int:
    try:
        return int(kv.get_vecattr(word, "count"))
    except (KeyError, ValueError, AttributeError):  # เวกเตอร์ที่ไม่ได้มาจาก train_text2vec ไม่มีความถี่
        return 0


def expand_concept(kv: KeyedVectors, seed_words, n: int = 30) -> pd.DataFrame:
    """คำที่ใกล้ค่าเฉลี่ยของคำตั้งต้นที่สุด คืนคอลัมน์ word, similarity, count (ความถี่ในคลังที่ฝึก)

    ไม่รวมคำตั้งต้นเอง  ถ้าโมเดลไม่รู้จักคำตั้งต้นเลยคืนตารางว่าง (ดู known_words)
    รายการที่ได้เป็นข้อเสนอให้คนคัด ไม่ใช่พจนานุกรมสำเร็จรูป — คำตรงข้ามมักอยู่ใกล้กันในโมเดลแบบนี้
    """
    known, _ = known_words(kv, seed_words)
    rows = kv.most_similar(positive=known, topn=n) if known else []
    out = pd.DataFrame(rows, columns=["word", "similarity"])
    out["count"] = [_count(kv, w) for w in out["word"]]
    return out


def concept_exposure(docs: pd.DataFrame, words, by_section: bool = False) -> pd.DataFrame:
    """สัดส่วนคำของแต่ละ (entity, period) ที่อยู่ในรายการคำ — นับคำตรง ๆ ไม่ใช้โมเดล

    คืนคอลัมน์ entity, period, [section,] n_tokens, hits, share  (share = hits / n_tokens)
    วลีในรายการ (supply_chain หรือ "supply chain") นับเป็นหนึ่งคำทั้งใน hits และ n_tokens
    """
    wanted = set(_norm_words(words))
    keys = ["entity", "period"] + (["section"] if by_section else [])
    rows = []
    for key, g in docs.groupby(keys, sort=True):
        toks = [t for text in g["text"] for t in tokens(text, wanted)]
        hits = sum(t in wanted for t in toks)
        rows.append({**dict(zip(keys, key)), "n_tokens": len(toks), "hits": hits,
                     "share": hits / len(toks) if toks else 0.0})
    return pd.DataFrame(rows, columns=keys + ["n_tokens", "hits", "share"])
