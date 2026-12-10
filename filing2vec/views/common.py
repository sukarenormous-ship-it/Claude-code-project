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


@st.cache_data(show_spinner=False)
def holdings(market: str, _stamp: float) -> pd.DataFrame:
    return store().load_holdings(market)


def load_holdings(market: str) -> pd.DataFrame:
    p = store()._hpath(market)
    return holdings(market, p.stat().st_mtime if p.exists() else 0.0)


@st.cache_resource(show_spinner=False)
def model(name: str, saved_at: str):
    return store().load_model(name)


@st.cache_data(show_spinner="กำลังคำนวณแผนที่…")
def asset_table(name: str, saved_at: str, market: str, k: int) -> pd.DataFrame:
    kv = model(name, saved_at)
    df = load_holdings(market)
    xy = analyze.project_2d(kv.vectors)
    t = pd.DataFrame({"asset": kv.index_to_key, "x": xy[:, 0], "y": xy[:, 1],
                      "cluster": analyze.cluster(kv.vectors, k) + 1})
    t["label"] = t["asset"].map(labels(df)).fillna(t["asset"])
    t["holders"] = t["asset"].map(holder_counts(df)).fillna(0).astype(int)
    return t


@st.cache_data(show_spinner="กำลังคำนวณเวกเตอร์พอร์ต…")
def holder_table(name: str, saved_at: str, market: str, weighting: str = "active"):
    return embed.holder_vectors(load_holdings(market), model(name, saved_at), weighting)


def pick_model():
    """ตัวเลือกโมเดลในแถบข้าง คืน meta หรือหยุดหน้าเมื่อยังไม่มีโมเดล"""
    models = store().list_models()
    if not models:
        st.info("ยังไม่มีโมเดล — ไปที่หน้า \"คลังข้อมูลและโมเดล\" เพื่อเพิ่มข้อมูลและฝึกโมเดลก่อน")
        st.stop()
    names = [m["name"] for m in models]
    name = st.sidebar.selectbox("โมเดล", names, index=len(names) - 1)
    meta = models[names.index(name)]
    st.sidebar.caption(
        f"{market_name(meta['market'])} · {meta['n_assets']:,} สินทรัพย์ · "
        f"{meta['n_baskets']:,} ตะกร้า · ฝึกเมื่อ {meta['saved_at']}")
    return meta


def style(fig, height: int = 420):
    fig.update_layout(height=height, margin=dict(l=10, r=10, t=40, b=10),
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                      title_font_size=15, legend=dict(orientation="h", y=1.02, x=0, yanchor="bottom"))
    fig.update_xaxes(gridcolor="rgba(128,128,128,0.15)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(128,128,128,0.15)", zeroline=False)
    return fig
