"""ทดสอบย้อนหลัง: ใช้ข้อมูลถึงไตรมาส t ทายว่ากองทุนจะซื้อหุ้นใหม่ตัวไหนในไตรมาส t+1

วิธีที่เทียบ (ทุกวิธีใช้ข้อมูลถึง t เท่านั้น และไม่ทายหุ้นที่กองทุนถืออยู่แล้ว)
  w2v_funds   หุ้นที่กองทุนใกล้กันในเวกเตอร์ Word2Vec ถือ
  w2v_direct  หุ้นที่เวกเตอร์ใกล้กับเวกเตอร์พอร์ต
  overlap     หุ้นที่กองทุนซึ่งพอร์ตซ้อนทับกันจริงถือ
  popular     หุ้นที่มีคนถือมากที่สุด
  random      สุ่ม (ค่าคาดหมายที่คำนวณตรง)
คะแนน = สัดส่วนของ 20 อันดับที่กองทุนซื้อใหม่จริง  วัดว่าทายการซื้อได้ ไม่ใช่ว่าซื้อตามแล้วกำไร

command line:  python -m core.backtest [--market us_13f] [--funds 500]
"""
from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
from scipy import sparse

from . import embed, tracker
from .corpus import filter_baskets
from .options import resolve
from .train import train_basket

METHODS = {"w2v_funds": "Word2Vec: กองทุนที่คล้าย", "w2v_direct": "Word2Vec: หุ้นใกล้พอร์ต", "overlap": "พอร์ตซ้อนทับ",
           "popular": "หุ้นยอดนิยม", "random": "สุ่ม"}
W2V, BASE = ("w2v_funds", "w2v_direct"), ("overlap", "popular")
MIN_QUARTERS = 3


def _unit(m: np.ndarray) -> np.ndarray:
    return m / np.maximum(np.linalg.norm(m, axis=1, keepdims=True), 1e-12)


def predict(hist: pd.DataFrame, now: str, funds: list[str], top: int = 20, neighbors: int = 50,
            options: dict | None = None, workers: int = 4) -> tuple[dict, dict]:
    """hist = ข้อมูลถึงงวด now เท่านั้น  คืน ({วิธี: {กองทุน: [หุ้น top ตัว]}}, {กองทุน: ชุดหุ้นที่ทายได้})"""
    if (hist["period"] > now).any():
        raise ValueError("ข้อมูลที่ใช้ทายมีงวดในอนาคต")
    o = resolve("basket", options)
    r = train_basket(hist, "backtest", o, workers=workers)
    kv = r.kv
    cur = r.extras["baskets"]
    cur = cur[(cur["period"] == now) & cur["asset"].isin(kv.key_to_index)]       # จักรวาลเดียวกันทุกวิธี
    hid, holders = pd.factorize(cur["holder"])
    col = cur["asset"].map(kv.key_to_index).to_numpy()
    weight = (cur["value"] / cur.groupby("holder")["value"].transform("sum")).to_numpy()
    w = sparse.csr_matrix((weight, (hid, col)), shape=(len(holders), len(kv)))
    held, wc = (w > 0).astype(float).tocsr(), w.tocsc()
    popular = np.asarray(held.sum(axis=0)).ravel()
    idx, vec = embed.holder_vectors(cur, kv, o["weighting"], bench=r.extras.get("bench"))
    vec = _unit(vec)
    row_of = {h: i for i, h in enumerate(idx["holder"])}
    to_w = pd.Series(np.arange(len(holders)), index=holders).reindex(idx["holder"]).to_numpy()   # แถวใน vec -> แถวใน w
    assets, assets_vec = np.array(kv.index_to_key), _unit(kv.vectors)
    pos = {h: i for i, h in enumerate(holders)}
    out, cand = {m: {} for m in METHODS if m != "random"}, {}

    def best(score, mine):
        score = score + 1e-9 * popular                       # คะแนนเท่ากัน: ตัวที่นิยมกว่ามาก่อน เหมือนกันทุกวิธี
        score[mine] = -np.inf
        return assets[np.argsort(-score, kind="stable")[:top]]

    def from_neighbors(sim, rows):
        near = np.argsort(-sim, kind="stable")[:neighbors]
        return held[rows[near]].T @ np.clip(sim[near], 0, None)

    for f in funds:
        if f not in pos or f not in row_of:
            continue
        i, v = pos[f], vec[row_of[f]]
        mine = w[i].indices
        sub = wc[:, mine]
        ov = np.bincount(sub.indices, np.minimum(sub.data, np.repeat(w[i].data, np.diff(sub.indptr))), len(holders))
        ov[i] = 0
        sim = vec @ v
        sim[row_of[f]] = 0
        out["overlap"][f] = best(from_neighbors(ov, np.arange(len(holders))), mine)
        out["w2v_funds"][f] = best(from_neighbors(sim, to_w), mine)
        out["w2v_direct"][f] = best(assets_vec @ v, mine)
        out["popular"][f] = best(popular.copy(), mine)
        cand[f] = np.setdiff1d(assets, assets[mine])
    return out, cand


def run(df: pd.DataFrame, n_funds: int = 500, top: int = 20, options: dict | None = None, train_periods: int = 2,
        seed: int = 0, workers: int = 4, log=lambda s: None) -> pd.DataFrame:
    """คืนตารางหนึ่งแถวต่อ (งวดที่ทาย, กองทุน) คอลัมน์คือคะแนนของแต่ละวิธี"""
    ps = tracker.periods(df)
    if len(ps) < 2:
        raise ValueError("ต้องมีอย่างน้อย 2 งวด")
    o = resolve("basket", options)
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(1, len(ps)):
        now, nxt = ps[i - 1], ps[i]
        log(f"ฝึกจากข้อมูลถึง {now} แล้วทาย {nxt} ({i}/{len(ps) - 1})")
        hist = df[df["period"].isin(ps[max(0, i - train_periods):i])]
        if "filed" in hist:                                  # ฉบับแก้ไขที่ยื่นหลังงวดถัดไปคือข้อมูลอนาคต
            hist = hist[(hist["filed"].fillna("") == "") | (hist["filed"] <= nxt)]
        pair = tracker.compare(df, now, nxt)
        new = pair.table[pair.table["status"] == tracker.NEW]
        new = new.assign(asset=new["asset"].map(pair.recoded).fillna(new["asset"])).groupby("holder")["asset"].agg(set)
        size = filter_baskets(hist[hist["period"] == now], min_size=int(o["min_size"]), max_size=int(o["max_size"]) or None,
                              equity_only=bool(o["equity_only"])).groupby("holder").size()
        pool = np.array(sorted(set(size.index) & set(new.index)))
        if not len(pool):
            continue
        funds = rng.choice(pool, min(n_funds, len(pool)), replace=False).tolist()
        ranked, cand = predict(hist, now, funds, top=top, options=o, workers=workers)
        for f in cand:
            bought = new[f] & set(cand[f])
            if not bought:                                   # ซื้อแต่หุ้นที่ไม่มีใครถือมาก่อน ไม่มีวิธีไหนทายได้
                continue
            rows.append({"period": nxt, "holder": f, "bought": len(bought), "random": len(bought) / len(cand[f]),
                         **{m: len(bought & set(ranked[m][f])) / top for m in ranked}})
    if not rows:
        raise ValueError("ไม่มีกองทุนที่ใช้ทดสอบได้")
    return pd.DataFrame(rows)


def difference(t: pd.DataFrame, a: str, b: str, seed: int = 0, n: int = 2000) -> tuple[float, float, float]:
    """ผลต่างเฉลี่ย a - b กับช่วง 97.5% (bootstrap ทีละกองทุน เพราะกองทุนเดียวกันอยู่ได้หลายงวด)"""
    d = (t[a] - t[b]).groupby(t["holder"]).agg(["sum", "size"]).to_numpy(float)
    pick = np.random.default_rng(seed).integers(0, len(d), (n, len(d)))
    boot = d[pick, 0].sum(axis=1) / d[pick, 1].sum(axis=1)
    lo, hi = np.percentile(boot, [1.25, 98.75])
    return float(d[:, 0].sum() / d[:, 1].sum()), float(lo), float(hi)


def verdict(t: pd.DataFrame) -> tuple[bool, str]:
    """กติกาที่ตั้งไว้ก่อนเห็นผล: Word2Vec แบบใดแบบหนึ่งต้องชนะทั้งพอร์ตซ้อนทับและหุ้นยอดนิยม
    โดยช่วงความเชื่อมั่นไม่คร่อมศูนย์ (97.5% ต่อแบบ เพราะมีสองแบบให้ลอง) และมีข้อมูลอย่างน้อย 3 ไตรมาส"""
    if t["period"].nunique() < MIN_QUARTERS - 1:
        return False, f"ข้อมูลไม่พอตัดสิน ต้องมีอย่างน้อย {MIN_QUARTERS} ไตรมาส"
    for m in W2V:
        if all(difference(t, m, b)[1] > 0 for b in BASE):
            return True, f"{METHODS[m]} ชนะทั้งพอร์ตซ้อนทับและหุ้นยอดนิยม"
    return False, "Word2Vec ยังไม่ชนะทั้งพอร์ตซ้อนทับและหุ้นยอดนิยม คงไว้ในกลุ่มขั้นสูง"


def table(t: pd.DataFrame) -> pd.DataFrame:
    """คะแนนเฉลี่ยต่อวิธี แยกตามงวดที่ทาย"""
    g = t.groupby("period")[list(METHODS)].mean().T
    g.insert(0, "เฉลี่ย", t[list(METHODS)].mean())
    return g.rename(index=METHODS).rename_axis("วิธี").reset_index().sort_values("เฉลี่ย", ascending=False)


def render(t: pd.DataFrame, top: int = 20) -> str:
    L = [f"ทดสอบย้อนหลัง: ทายหุ้นที่กองทุนซื้อใหม่ในไตรมาสถัดไป ({len(t):,} ครั้ง {t['holder'].nunique():,} กองทุน)",
         f"ซื้อใหม่ต่อกองทุน ค่ากลาง {t['bought'].median():.0f} หุ้น · คะแนน = ถูกกี่ % ใน {top} อันดับ", ""]
    for r in table(t).itertuples(index=False):
        L.append(f"  {r[0]}: {r[1]:.2%}   (" + ", ".join(f"{p} {v:.2%}" for p, v in zip(sorted(t['period'].unique()), r[2:])) + ")")
    L.append("")
    for m in W2V:
        for b in BASE:
            d, lo, hi = difference(t, m, b)
            L.append(f"  {METHODS[m]} − {METHODS[b]}: {d:+.2%} (ช่วง {lo:+.2%} ถึง {hi:+.2%})")
    return "\n".join(L + ["", "ผลตัดสิน: " + verdict(t)[1]])


def main() -> None:
    from .store import Store

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--market", default="us_13f")
    ap.add_argument("--funds", type=int, default=500, help="จำนวนกองทุนที่สุ่มต่อหนึ่งไตรมาส")
    ap.add_argument("--data-dir")
    a = ap.parse_args()
    df = Store(a.data_dir).load_holdings(a.market)
    if df.empty:
        raise SystemExit(f"ไม่พบคลัง {a.market}")
    print(render(run(df, a.funds, log=print)))


if __name__ == "__main__":
    main()
