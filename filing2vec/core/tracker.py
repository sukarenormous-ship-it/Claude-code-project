"""ติดตามกองทุนข้ามไตรมาส: ซื้อใหม่ / เพิ่ม / ลด / ขายหมด ตัดสินจากจำนวนหุ้น ไม่ใช่มูลค่า

ใช้ข้อมูลถือครองตรง ๆ ไม่ต้องฝึกโมเดล  สิ่งที่ปรับก่อนเทียบเพื่อไม่ให้อ่านผิด
  แตกหุ้น/รวมหุ้น  ผู้ถือหลายรายมีจำนวนหุ้นเปลี่ยนด้วยอัตราเดียวกัน และราคาต่อหุ้นเปลี่ยนสวนทางกัน
  รหัสเปลี่ยน      CUSIP หนึ่งหายไปจากแทบทุกพอร์ต และผู้ถือเดิมส่วนใหญ่มี CUSIP ใหม่ตัวเดียวกันแทน
  ไม่มีรายงาน      เทียบเฉพาะกองทุนที่ยื่นทั้งสองงวด  รายที่ยังไม่ยื่นไม่นับว่าขาย
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

NEW, ADD, CUT, OUT, SAME, UNKNOWN = "ซื้อใหม่", "เพิ่ม", "ลด", "ขายหมด", "เท่าเดิม", "ไม่รู้จำนวนหุ้น"
BUY, SELL = (NEW, ADD), (CUT, OUT)
READY, NO_LATEST, NO_PREVIOUS = "เทียบได้", "ยังไม่มีรายงานงวดนี้", "ไม่มีรายงานงวดก่อน"

SAME_TOL = 0.001                 # จำนวนหุ้นต่างไม่ถึง 0.1% (หรือ 1 หุ้น) ถือว่าเท่าเดิม
_UP = np.array([1.25, 4 / 3, 1.5, *range(2, 31), 40, 50, 100], dtype=float)
FACTORS = np.sort(np.concatenate([1 / _UP, _UP]))
MIN_RECODE = 5                   # จำนวนผู้ถือขั้นต่ำก่อนสรุปว่าหุ้นเปลี่ยนรหัส


@dataclass
class Pair:
    """ผลเทียบสองงวด  table = หนึ่งแถวต่อ (กองทุน, หุ้น) ที่มีในงวดใดงวดหนึ่ง"""
    previous: str
    latest: str
    table: pd.DataFrame
    splits: dict = field(default_factory=dict)     # asset -> จำนวนหุ้นใหม่ต่อหุ้นเดิม
    recoded: dict = field(default_factory=dict)    # asset ใหม่ -> asset เดิม
    known: float = 1.0                             # สัดส่วนรายการที่รู้จำนวนหุ้น ในรายการที่ถือทั้งสองงวด


def periods(df: pd.DataFrame, min_share: float = 0.1) -> list[str]:
    """งวดที่มีรายงานมากพอ เรียงเก่าไปใหม่  ตัดงวดที่มีแต่ฉบับแก้ไขย้อนหลังไม่กี่ราย"""
    n = df.groupby("period")["holder"].nunique()
    n = n[n.index != ""]
    return sorted(n[n >= min_share * n.max()].index) if len(n) else []


def default_latest(df: pd.DataFrame, ps: list[str]) -> str:
    """งวดล่าสุดที่ยื่นกันเกินครึ่งแล้ว  ช่วงกลางฤดูยื่นรายงานยังไม่ควรใช้งวดใหม่เป็นค่าเริ่มต้น"""
    n = df[df["period"].isin(ps)].groupby("period")["holder"].nunique()
    return max(n[n >= 0.5 * n.max()].index)


def _nearest_factor(r: np.ndarray) -> np.ndarray:
    lf, lr = np.log(FACTORS), np.log(r)
    i = np.clip(np.searchsorted(lf, lr), 1, len(lf) - 1)
    return FACTORS[np.where(lr - lf[i - 1] < lf[i] - lr, i - 1, i)]


def _median(key: pd.Series, x: pd.Series) -> pd.Series:
    return x.groupby(key).median()


def _find_splits(m: pd.DataFrame, price0: pd.Series, price1: pd.Series) -> pd.Series:
    """m = รายการที่ถือทั้งสองงวดและรู้จำนวนหุ้น (a, s0, s1)  คืน asset -> อัตราแตกหุ้น"""
    if m.empty:
        return pd.Series(dtype=float)
    r = m["s1"] / m["s0"]
    g = pd.DataFrame({"r": _median(m["a"], r), "n": m.groupby("a").size()})
    g = g[np.abs(np.log(g["r"])) > np.log(1.1)]
    if g.empty:
        return pd.Series(dtype=float)
    g["k"] = _nearest_factor(g["r"].to_numpy())
    m = m[m["a"].isin(g.index)]
    k = m["a"].map(g["k"])
    # เผื่อการปัดเศษหุ้น 1 หุ้น แต่ไม่ให้พอร์ตที่ถือไม่กี่หุ้นตรงอัตราไหนก็ได้
    tol = np.maximum(np.minimum(1, 0.02 * m["s1"]), 0.001 * m["s1"])
    g["at_k"] = (np.abs(m["s1"] - m["s0"] * k) <= tol).groupby(m["a"]).sum()
    g["at_1"] = (np.abs(m["s1"] - m["s0"]) <= tol).groupby(m["a"]).sum()
    p = np.log(price1.reindex(g.index) / price0.reindex(g.index))
    after = np.abs(p + np.log(g["k"]))
    ok = (after < np.abs(p)) & (after < np.log(1.6))                         # ราคาเปลี่ยนสวนทางกับจำนวนหุ้น
    ok &= (g["at_k"] >= np.maximum(1, 0.1 * g["n"])) & (g["at_k"] > g["at_1"])   # มีรายที่ตรงอัตราพอดี
    ok &= np.abs(np.log(g["r"] / g["k"])) < np.log(1.3)
    ok &= (g["n"] >= 3) | (np.abs(np.log(g["k"])) >= np.log(1.99))           # ผู้ถือน้อย: เชื่อเฉพาะอัตราใหญ่
    return g.loc[ok, "k"]


def _find_recoded(d0: pd.DataFrame, d1: pd.DataFrame) -> pd.Series:
    """คืน asset เดิม -> asset ใหม่ (รวมหุ้นหรือย้ายที่จดทะเบียนมักได้ CUSIP ใหม่)"""
    n0, n1 = d0.groupby("a").size(), d1.groupby("a").size()
    gone = n0[(n0 >= MIN_RECODE) & (n1.reindex(n0.index).fillna(0) <= 0.1 * n0)]
    come = n1[(n1 >= MIN_RECODE) & (n0.reindex(n1.index).fillna(0) <= 0.1 * n1)]
    if gone.empty or come.empty:
        return pd.Series(dtype=float)
    j = d0.loc[d0["a"].isin(gone.index), ["h", "a"]].merge(d1.loc[d1["a"].isin(come.index), ["h", "a"]], on="h",
                                                           suffixes=("0", "1"))
    if j.empty:
        return pd.Series(dtype=float)
    c = j.groupby(["a0", "a1"]).size().rename("n").reset_index()
    c = c[(c["n"] >= 0.6 * c["a0"].map(gone)) & (c["n"] >= 0.5 * c["a1"].map(come))]
    c = c.sort_values("n", ascending=False).drop_duplicates("a0").drop_duplicates("a1")
    return c.set_index("a0")["a1"]


def compare(df: pd.DataFrame, previous: str, latest: str) -> Pair:
    """เทียบทุกกองทุนระหว่างสองงวด  มูลค่าและน้ำหนักมาจากไฟล์ จำนวนหุ้นงวดก่อนปรับแตกหุ้นแล้ว"""
    d = df[df["period"].isin([previous, latest])]
    h, holders = pd.factorize(d["holder"])
    a, assets = pd.factorize(d["asset"])
    shares = d["shares"].to_numpy(float) if "shares" in d else np.full(len(d), np.nan)
    t = pd.DataFrame({"h": h, "a": a, "s": np.where(shares > 0, shares, np.nan), "v": d["value"].to_numpy(float),
                      "p": (d["period"] == latest).to_numpy()})
    t["w"] = t["v"] / t.groupby(["p", "h"])["v"].transform("sum")
    names = pd.DataFrame({"a": a, "l": d["label"].to_numpy()}).value_counts(sort=True).reset_index()
    names = names.drop_duplicates("a").set_index("a")["l"]
    d0, d1 = t[~t["p"]].drop(columns="p"), t[t["p"]].drop(columns="p")
    both = np.intersect1d(d0["h"].unique(), d1["h"].unique())
    c0, c1 = d0[d0["h"].isin(both)], d1[d1["h"].isin(both)]

    recoded = _find_recoded(c0, c1)
    if len(recoded):
        d0 = d0.assign(a=d0["a"].map(recoded).fillna(d0["a"]).astype(int))
        d0 = d0.groupby(["h", "a"], as_index=False).agg(s=("s", lambda x: x.sum(min_count=len(x))), v=("v", "sum"),
                                                        w=("w", "sum")) if d0.duplicated(["h", "a"]).any() else d0
    price0, price1 = _median(d0["a"], d0["v"] / d0["s"]), _median(d1["a"], d1["v"] / d1["s"])
    m = d0.merge(d1, on=["h", "a"], how="outer", suffixes=("0", "1"))
    splits = _find_splits(m[m["s0"].notna() & m["s1"].notna()], price0, price1)
    if len(splits):
        m["s0"] = m["s0"] * m["a"].map(splits).fillna(1.0)

    in0, in1, comparable = m["v0"].notna(), m["v1"].notna(), m["h"].isin(both)
    diff = m["s1"] - m["s0"]
    small = diff.abs() <= np.maximum(1, SAME_TOL * m["s0"])
    m["status"] = np.select([~comparable, ~in0, ~in1, diff.isna(), small, diff > 0], ["", NEW, OUT, UNKNOWN, SAME, ADD], CUT)
    # ขนาดการซื้อขายต่อพอร์ต = หุ้นที่เปลี่ยน x ราคาในรายงานของกองทุนเอง  ซื้อใหม่/ขายหมดใช้น้ำหนักทั้งก้อน
    m["trade"] = np.select([m["status"] == NEW, m["status"] == OUT, m["status"].isin([ADD, CUT])],
                           [m["w1"], -m["w0"], diff / m["s1"] * m["w1"]], np.where(m["status"] == SAME, 0.0, np.nan))
    table = pd.DataFrame({
        "holder": holders.take(m["h"]), "asset": assets.take(m["a"]), "label": m["a"].map(names).to_numpy(),
        "status": m["status"], "trade": m["trade"], "shares_before": m["s0"], "shares_after": m["s1"],
        "weight_before": m["w0"], "weight_after": m["w1"], "value_after": m["v1"]})
    stay = comparable & in0 & in1
    return Pair(previous, latest, table, {assets[i]: float(k) for i, k in splits.items()},
                {assets[int(n)]: assets[int(o)] for o, n in recoded.items()},
                float(diff[stay].notna().mean()) if stay.any() else 1.0)


def note(pair: Pair, asset: str) -> str:
    """คำอธิบายการปรับของหุ้นตัวนั้น ว่าง = ไม่ได้ปรับ"""
    out = []
    if k := pair.splits.get(asset):
        out.append(f"แตกหุ้น 1:{k:g} ปรับแล้ว" if k > 1 else f"รวมหุ้น {1 / k:g}:1 ปรับแล้ว")
    if old := pair.recoded.get(asset):
        out.append(f"เปลี่ยนรหัสจาก {old}")
    return " · ".join(out)


def summary(df: pd.DataFrame, pair: Pair, funds: list[str]) -> pd.DataFrame:
    """หนึ่งแถวต่อกองทุนที่ติดตาม"""
    d = df[df["holder"].isin(funds)]
    rows = []
    for f in funds:
        mine = d[d["holder"] == f]
        now, before = mine[mine["period"] == pair.latest], mine[mine["period"] == pair.previous]
        state = NO_LATEST if now.empty else NO_PREVIOUS if before.empty else READY
        c = pair.table[pair.table["holder"] == f] if state == READY else pair.table.iloc[:0]
        n = c["status"].value_counts()
        filed = now["filed"].max() if len(now) and "filed" in now else ""
        rows.append({"กองทุน": f, "สถานะ": state, "วันที่ยื่น": filed or "", "มูลค่า": now["value"].sum() if len(now) else np.nan,
                     "จำนวนหุ้นที่ถือ": len(now), **{s: int(n.get(s, 0)) if state == READY else None for s in (NEW, ADD, CUT, OUT)},
                     "ซื้อรวม": c["trade"].clip(lower=0).sum() if state == READY else np.nan,
                     "ขายรวม": -c["trade"].clip(upper=0).sum() if state == READY else np.nan})
    return pd.DataFrame(rows)


def changes(pair: Pair, fund: str) -> pd.DataFrame:
    """รายการของกองทุนเดียว เรียงจากการซื้อขายก้อนใหญ่สุด"""
    c = pair.table[(pair.table["holder"] == fund) & (pair.table["status"] != "")].copy()
    c["note"] = [note(pair, a) for a in c["asset"]]
    return c.iloc[np.argsort(-c["trade"].abs().fillna(-1).to_numpy(), kind="stable")].reset_index(drop=True)


def together(pair: Pair, funds: list[str], min_trade: float = 0.0) -> pd.DataFrame:
    """หุ้นที่กองทุนที่ติดตามซื้อหรือขาย เรียงตามจำนวนกองทุนที่ทำแบบเดียวกัน"""
    c = pair.table[pair.table["holder"].isin(funds) & pair.table["status"].isin(BUY + SELL)]
    c = c[c["trade"].abs() >= min_trade]
    cols = ["asset", "label", "buyers", "sellers", "net", "trade", "who_buys", "who_sells", "note"]
    if c.empty:
        return pd.DataFrame(columns=cols)
    buy = c["status"].isin(BUY)
    join = lambda s: ", ".join(sorted(s))  # noqa: E731
    out = c.groupby("asset").agg(label=("label", "first"), trade=("trade", "sum"))
    out["buyers"] = c[buy].groupby("asset").size()
    out["sellers"] = c[~buy].groupby("asset").size()
    out["who_buys"], out["who_sells"] = c[buy].groupby("asset")["holder"].agg(join), c[~buy].groupby("asset")["holder"].agg(join)
    out[["buyers", "sellers"]] = out[["buyers", "sellers"]].fillna(0).astype(int)
    out[["who_buys", "who_sells"]] = out[["who_buys", "who_sells"]].fillna("")
    out["net"] = out["buyers"] - out["sellers"]
    out = out.reset_index()
    out["note"] = [note(pair, a) for a in out["asset"]]
    return out.sort_values(["net", "trade"], ascending=False).reset_index(drop=True)[cols]


def crowding_change(pair: Pair) -> pd.DataFrame:
    """จำนวนกองทุนที่ถือหุ้นแต่ละตัว งวดก่อนเทียบงวดนี้ นับเฉพาะกองทุนที่ยื่นทั้งสองงวด"""
    c = pair.table[pair.table["status"] != ""]
    s = c["status"]
    g = pd.DataFrame({"asset": c["asset"], "before": s != NEW, "after": s != OUT, "new": s == NEW, "out": s == OUT,
                      "add": s == ADD, "cut": s == CUT}).groupby("asset").sum()
    g.insert(0, "label", c.drop_duplicates("asset").set_index("asset")["label"])
    g["change"] = g["after"] - g["before"]
    return g.reset_index().sort_values(["change", "after"], ascending=False).reset_index(drop=True)


def similar_funds(pair: Pair, fund: str, n: int = 15) -> pd.DataFrame:
    """กองทุนที่พอร์ตงวดล่าสุดซ้อนทับกับ fund มากที่สุด  overlap = ผลรวมของน้ำหนักส่วนที่ถือเหมือนกัน (0-1)"""
    now = pair.table[pair.table["weight_after"].notna()]
    mine = now[now["holder"] == fund].set_index("asset")["weight_after"]
    rest = now[now["asset"].isin(mine.index) & (now["holder"] != fund)]
    common = np.minimum(rest["weight_after"], rest["asset"].map(mine))
    r = pd.DataFrame({"holder": rest["holder"], "asset": rest["asset"], "label": rest["label"], "common": common})
    g = r.groupby("holder")["common"].agg(overlap="sum", shared="size").nlargest(n, "overlap")
    top = r[r["holder"].isin(g.index)].sort_values("common", ascending=False).groupby("holder").head(5)
    g["names"] = top.groupby("holder")["label"].agg(", ".join)
    g["holdings"] = now[now["holder"].isin(g.index)].groupby("holder").size()
    return g.reset_index()
