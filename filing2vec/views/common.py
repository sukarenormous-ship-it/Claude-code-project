"""ของใช้ร่วมของทุกหน้า: ที่เก็บข้อมูล, ตัวโหลดแบบ cache, สีกราฟ"""
from __future__ import annotations

import pandas as pd
import streamlit as st

from core import analyze, embed
from core.corpus import holder_counts, labels
from core.store import Store

BLUE, ORANGE, GREY = "#257de0", "#f47230", "#b5b5b5"

MARKET_NAMES = {
    "us_13f": "สหรัฐฯ — 13F",
    "th_fund": "ไทย — พอร์ตกองทุน/ผู้ถือหุ้น",
    "crypto": "Crypto — ตะกร้าถือครอง",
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
    """คลังตะกร้าที่โมเดลใช้  โมเดล co-movement ใช้คลัง <ราคา>_co ที่สร้างตอนฝึก"""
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


@st.cache_data(show_spinner="กำลังคำนวณแผนที่…", max_entries=4)
def projection(name: str, saved_at: str):
    return analyze.project_2d(model(name, saved_at).vectors)


@st.cache_data(show_spinner=False, max_entries=8)
def clusters(name: str, saved_at: str, k: int):
    return analyze.cluster(model(name, saved_at).vectors, k) + 1


@st.cache_data(show_spinner=False, max_entries=2)
def asset_info(market: str, stamp: int) -> tuple[pd.Series, pd.Series]:
    df = holdings(market, stamp)
    return labels(df), holder_counts(df)


def asset_table(name: str, saved_at: str, market: str, k: int) -> pd.DataFrame:
    """ตารางสินทรัพย์ของโมเดล: ตำแหน่งบนแผนที่, กลุ่ม, ชื่อ, จำนวนผู้ถือ (จากคลังปัจจุบัน)"""
    kv = model(name, saved_at)
    xy = projection(name, saved_at)
    lab, cnt = asset_info(market, holdings_stamp(market))
    t = pd.DataFrame({"asset": kv.index_to_key, "x": xy[:, 0], "y": xy[:, 1],
                      "cluster": clusters(name, saved_at, k)})
    t["label"] = t["asset"].map(lab).fillna(t["asset"])
    t["holders"] = t["asset"].map(cnt).fillna(0).astype(int)
    return t


@st.cache_data(show_spinner="กำลังคำนวณเวกเตอร์พอร์ต…", max_entries=2)
def _holder_table(name: str, saved_at: str, market: str, weighting: str, stamp: int):
    # ใช้ฐานเปรียบเทียบเดียวกับตอนฝึก (บันทึกไว้กับโมเดล) ให้ active tilt ตรงกัน
    return embed.holder_vectors(holdings(market, stamp), model(name, saved_at), weighting,
                                bench=store().load_bench(name))


def holder_table(meta: dict):
    """เวกเตอร์ของทุกพอร์ตในคลังปัจจุบัน (รวมพอร์ตที่อัปโหลดหลังฝึกโมเดล)"""
    market = holdings_market(meta)
    return _holder_table(meta["name"], meta["saved_at"], market, opt(meta, "weighting", "weight"),
                         holdings_stamp(market))


@st.cache_data(show_spinner=False, max_entries=8)
def crowding(market: str, stamp: int, period: str) -> pd.DataFrame:
    df = holdings(market, stamp)
    return analyze.crowding(df[df["period"] == period])


def pick_model(kinds: tuple = ("basket", "comovement")):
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
    if kind_of(meta) != "text" and holdings_market(meta) not in store().markets():
        st.warning(f"ไม่พบคลัง {holdings_market(meta)} ที่โมเดลนี้ใช้ (อาจถูกลบไปแล้ว) — "
                   "อัปโหลดข้อมูลกลับเข้ามา หรือเลือกโมเดลอื่น")
        st.stop()
    return meta


def style(fig, height: int = 420):
    fig.update_layout(height=height, margin=dict(l=10, r=10, t=40, b=10),
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                      title_font_size=15, legend=dict(orientation="h", y=1.02, x=0, yanchor="bottom"))
    fig.update_xaxes(gridcolor="rgba(128,128,128,0.15)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(128,128,128,0.15)", zeroline=False)
    return fig
