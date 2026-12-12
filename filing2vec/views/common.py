"""ของใช้ร่วมของทุกหน้า: ที่เก็บข้อมูล, ตัวโหลดแบบ cache, สีกราฟ"""
from __future__ import annotations

import pandas as pd
import streamlit as st

from core import analyze, embed
from core.corpus import filter_baskets, holder_counts, labels
from core.store import Store


MARKET_NAMES = {
    "us_13f": "สหรัฐฯ — 13F",
    "th_fund": "ไทย — พอร์ตกองทุน/ผู้ถือหุ้น",
    "crypto": "Crypto",
    "us_10k": "สหรัฐฯ — 10-K",
    "th_561": "ไทย — 56-1 One Report",
    "demo": "ตัวอย่างสังเคราะห์",
}


def store() -> Store:
    return Store()


def market_name(m: str) -> str:
    return MARKET_NAMES.get(m, m)


def holdings_stamp(market: str) -> int:
    """เวลาแก้ไขล่าสุดของไฟล์คลัง ใช้เป็นส่วนหนึ่งของ cache key  เปลี่ยนเมื่อมีการอัปโหลดเพิ่ม"""
    return store().stamp("holdings", market)


def kind_of(meta: dict) -> str:
    return meta.get("kind", "basket")


def holdings_market(meta: dict) -> str:
    """รหัสคลังตะกร้า โมเดลราคาเก่าอ่านจากคลัง <ราคา>_co ส่วนรุ่นใหม่อ่านจากสำเนาตอนฝึก"""
    return meta.get("holdings_market", meta["market"])


def opt(meta: dict, key: str, default=None):
    """ค่าตัวเลือกที่ใช้ฝึก (รองรับ meta รุ่นเก่าที่เก็บไว้ชั้นบนสุด)"""
    return meta.get("options", {}).get(key, meta.get(key, default))


@st.cache_data(show_spinner=False, max_entries=2)
def holdings(market: str, stamp: int) -> pd.DataFrame:
    return store().load_holdings(market)


def load_holdings(market: str) -> pd.DataFrame:
    return holdings(market, holdings_stamp(market))


@st.cache_resource(show_spinner=False, max_entries=4)
def model(name: str, saved_at: str):
    return store().load_model(name)


@st.cache_data(show_spinner="กำลังคำนวณแผนที่…", max_entries=6)
def projection(name: str, saved_at: str, method: str = "auto", n_neighbors: int = 15, min_dist: float = 0.15):
    return analyze.project_2d(model(name, saved_at).vectors, method=method, n_neighbors=n_neighbors,
                              min_dist=min_dist)


@st.cache_data(show_spinner=False, max_entries=8)
def clusters(name: str, saved_at: str, k: int, method: str = "kmeans"):
    return analyze.cluster(model(name, saved_at).vectors, k, method=method) + 1


def training_table(name: str, key: str) -> pd.DataFrame:
    """เมื่อสำเนาหาย ห้ามนำข้อมูลจากโมเดลอื่นหรือคลังปัจจุบันมาใช้แทน"""
    data = store().load_extra(name, key)
    if data is None:
        st.warning(f"ไม่พบข้อมูลฝึก {key} ของโมเดล {name} กรุณาฝึกโมเดลใหม่")
        st.stop()
    return data


@st.cache_data(show_spinner=False, max_entries=2)
def asset_info(market: str, stamp: int | str, snapshot: str | None = None) -> tuple[pd.Series, pd.Series]:
    df = training_table(snapshot, "baskets") if snapshot else holdings(market, stamp)
    return labels(df), holder_counts(df)


def sectors_stamp() -> int:
    p = store().root / "ref" / "sectors.parquet"
    return p.stat().st_mtime_ns if p.exists() else 0


@st.cache_data(show_spinner=False, max_entries=2)
def _sectors(stamp: int) -> pd.Series:
    t = store().load_sectors()
    return t.set_index("asset")["sector"]


def sectors() -> pd.Series:
    """asset -> sector จากตารางที่อัปโหลด (ว่างถ้ายังไม่มี)"""
    return _sectors(sectors_stamp())


def display_options(units: str = "สินทรัพย์") -> dict:
    """ตัวเลือกการแสดงผลในแถบข้าง (จำข้ามหน้า)"""
    with st.sidebar.expander("การแสดงผล", expanded=False):
        o = {}
        o["k"] = st.slider("จำนวนกลุ่ม", 2, 30, 8, key="disp_k")
        o["cluster"] = st.radio("วิธีจัดกลุ่ม", ["kmeans", "hierarchical"], key="disp_cluster", horizontal=True,
                                format_func={"kmeans": "k-means", "hierarchical": "ลำดับชั้น"}.get,
                                help="ลำดับชั้น (average linkage บน cosine) ให้กลุ่มขนาดต่างกันมากได้ · k-means ให้กลุ่มขนาดใกล้กัน")
        o["method"] = st.radio("วิธีย่อเหลือ 2 มิติ", ["umap", "pca"], key="disp_method", horizontal=True,
                               format_func={"umap": "UMAP", "pca": "PCA"}.get,
                               help="UMAP เก็บกลุ่มเล็ก ๆ ได้ดีกว่า · PCA เร็วและระยะห่างระหว่างกลุ่มตีความได้ตรงกว่า")
        o["n_neighbors"], o["min_dist"] = 15, 0.15
        if o["method"] == "umap":
            o["n_neighbors"] = st.slider("UMAP n_neighbors", 5, 100, 15, key="disp_nn",
                                         help="น้อย = เน้นโครงสร้างใกล้ตัว · มาก = เน้นภาพรวม")
            o["min_dist"] = st.slider("UMAP min_dist", 0.0, 0.99, 0.15, 0.05, key="disp_md",
                                      help="น้อย = จุดในกลุ่มเกาะกันแน่น")
        o["label"] = st.radio("ป้ายชื่อ", ["name", "code"], key="disp_label", horizontal=True,
                              format_func={"name": "ชื่อ", "code": "รหัส"}.get)
    return o


def asset_table(meta: dict, disp: dict) -> pd.DataFrame:
    """จำนวนผู้ถือมาจากคลังปัจจุบัน เว้นแต่โมเดลราคาซึ่งนับวันที่ติดตะกร้าตอนฝึก"""
    name, saved_at, market = meta["name"], meta["saved_at"], holdings_market(meta)
    kv = model(name, saved_at)
    xy = projection(name, saved_at, disp["method"], disp["n_neighbors"], disp["min_dist"])
    if kind_of(meta) == "comovement" and meta.get("training_snapshot"):
        lab, cnt = asset_info(market, saved_at, snapshot=name)
    else:
        lab, cnt = asset_info(market, holdings_stamp(market))
    t = pd.DataFrame({"asset": kv.index_to_key, "x": xy[:, 0], "y": xy[:, 1],
                      "cluster": clusters(name, saved_at, disp["k"], disp["cluster"])})
    t["label"] = t["asset"].map(lab).fillna(t["asset"]) if disp.get("label", "name") == "name" else t["asset"]
    t["holders"] = t["asset"].map(cnt).fillna(0).astype(int)
    sec = sectors()
    t["sector"] = t["asset"].map(sec) if len(sec) else None
    return t


def download(df: pd.DataFrame, filename: str, label: str = "ดาวน์โหลด CSV", key: str | None = None):
    st.download_button(label, df.to_csv(index=False).encode("utf-8-sig"), filename, "text/csv",
                       key=key or f"dl_{filename}")


@st.cache_data(show_spinner="กำลังคำนวณเวกเตอร์พอร์ต…", max_entries=2)
def _holder_table(name: str, saved_at: str, market: str, weighting: str, stamp: int, equity_only: bool):
    # ใช้ฐานเปรียบเทียบเดียวกับตอนฝึก (บันทึกไว้กับโมเดล) ให้ active tilt ตรงกัน
    df = holdings(market, stamp)
    if equity_only and "asset_class" in df:
        df = filter_baskets(df, equity_only=True)
    return embed.holder_vectors(df, model(name, saved_at), weighting, bench=store().load_bench(name))


def holder_table(meta: dict):
    """เวกเตอร์ของทุกพอร์ตในคลังปัจจุบัน (รวมพอร์ตที่อัปโหลดหลังฝึกโมเดล)"""
    market = holdings_market(meta)
    return _holder_table(meta["name"], meta["saved_at"], market, opt(meta, "weighting", "weight"),
                         holdings_stamp(market), opt(meta, "equity_only", False))


@st.cache_data(show_spinner="กำลังคำนวณแผนที่พอร์ต…", max_entries=2)
def _holder_projection(name, saved_at, market, weighting, stamp, equity_only, method, n_neighbors, min_dist):
    _, mat = _holder_table(name, saved_at, market, weighting, stamp, equity_only)
    return analyze.project_2d(mat, method=method, n_neighbors=n_neighbors, min_dist=min_dist)


def holder_projection(meta: dict, disp: dict):
    """ตำแหน่งบนแผนที่ของทุกพอร์ตทุกงวด (ย่อพร้อมกัน เส้นทางข้ามงวดจึงเทียบกันได้)"""
    market = holdings_market(meta)
    return _holder_projection(meta["name"], meta["saved_at"], market, opt(meta, "weighting", "weight"),
                              holdings_stamp(market), opt(meta, "equity_only", False),
                              disp["method"], disp["n_neighbors"], disp["min_dist"])


@st.cache_data(show_spinner=False, max_entries=8)
def crowding(market: str, stamp: int, period: str) -> pd.DataFrame:
    df = holdings(market, stamp)
    return analyze.crowding(df[df["period"] == period])


def pick_model(kinds: tuple = ("basket", "comovement"), *, require_market: bool = True):
    """ตัวเลือกโมเดลในแถบข้าง (เฉพาะชนิดที่หน้านั้นใช้ได้) คืน meta หรือหยุดหน้าเมื่อยังไม่มีโมเดล"""
    models = [m for m in store().list_models() if kind_of(m) in kinds]
    if not models:
        what = "ข้อความ" if kinds == ("text",) else "ตะกร้า"
        st.info(f"ยังไม่มีโมเดล{what} — ไปที่หน้า \"คลังข้อมูลและโมเดล\" เพื่อเพิ่มข้อมูลและฝึกโมเดลก่อน")
        st.stop()
    models = sorted(models, key=lambda m: m.get("saved_at", ""))
    names = [m["name"] for m in models]
    # จำโมเดลที่เลือกไว้ข้ามหน้า  ถ้ายังไม่เคยเลือกใช้โมเดลที่ฝึกล่าสุด
    keep = st.session_state.get("model_name")
    name = st.sidebar.selectbox("โมเดล", names, index=names.index(keep) if keep in names else len(names) - 1)
    st.session_state["model_name"] = name
    meta = models[names.index(name)]
    unit = ("คำ", "ฉบับ") if kind_of(meta) == "text" else ("สินทรัพย์", "ตะกร้า")
    st.sidebar.caption(
        f"{market_name(meta['market'])} · {meta['n_assets']:,} {unit[0]} · "
        f"{meta['n_baskets']:,} {unit[1]} · ฝึกเมื่อ {meta['saved_at']}")
    if not require_market or kind_of(meta) == "text":
        return meta
    if kind_of(meta) == "comovement":
        if meta.get("training_snapshot"):
            return meta
        st.warning("โมเดลราคานี้ยังใช้คลังตะกร้าและราคาร่วมกัน ข้อมูลอาจเปลี่ยนไปหลังฝึก "
                   "กรุณาฝึกใหม่เพื่อเก็บสำเนาแยกตามโมเดล")
    if holdings_market(meta) not in store().markets():
        st.warning(f"ไม่พบคลัง {holdings_market(meta)} ที่โมเดลนี้ใช้ (อาจถูกลบไปแล้ว) — "
                   "อัปโหลดข้อมูลกลับเข้ามา หรือเลือกโมเดลอื่น")
        st.stop()
    return meta

