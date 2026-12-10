import numpy as np
import plotly.graph_objects as go
import streamlit as st

from core import analyze
from core.corpus import add_weights
from views.common import (BLUE, GREY, ORANGE, asset_table, crowding, holder_table, holdings_stamp,
                          load_holdings, model, pick_model, style)

st.title("สำรวจ")
meta = pick_model()
name, stamp, market = meta["name"], meta["saved_at"], meta["market"]
kv = model(name, stamp)
df = load_holdings(market)
k = st.sidebar.slider("จำนวนกลุ่ม", 2, 20, 8)
assets = asset_table(name, stamp, market, k)
by_asset = assets.set_index("asset")

tab_asset, tab_holder, tab_crowd = st.tabs(["สินทรัพย์", "ผู้ถือ", "ความแออัด"])

with tab_asset:
    c1, c2 = st.columns([3, 1])
    order = assets.sort_values("holders", ascending=False)["asset"].tolist()
    pick = c1.selectbox("สินทรัพย์", order, format_func=lambda a: f"{by_asset.at[a, 'label']} · {a}")
    n = c2.number_input("จำนวนเพื่อนบ้าน", 5, 50, 15)
    nb = analyze.neighbors(kv, pick, n).merge(assets[["asset", "label", "holders", "cluster"]], on="asset")
    left, right = st.columns([2, 3])
    with left:
        st.markdown(f"**ถูกถือคู่กับ {by_asset.at[pick, 'label']} บ่อยที่สุด**")
        st.dataframe(nb[["label", "asset", "similarity", "holders", "cluster"]], hide_index=True, height=460,
                     column_config={"label": "ชื่อ", "asset": "รหัส", "holders": "ผู้ถือ", "cluster": "กลุ่ม",
                                    "similarity": st.column_config.ProgressColumn(
                                        "ความใกล้ (cosine)", min_value=0, max_value=1, format="%.2f")})
    with right:
        is_nb = assets["asset"].isin(nb["asset"])
        is_pick = assets["asset"] == pick
        fig = go.Figure()
        for mask, color, size, label in [(~is_nb & ~is_pick, GREY, 5, "สินทรัพย์อื่น"),
                                         (is_nb, BLUE, 9, "เพื่อนบ้าน"), (is_pick, ORANGE, 14, "ตัวที่เลือก")]:
            t = assets[mask]
            fig.add_scatter(x=t["x"], y=t["y"], mode="markers", name=label,
                            marker=dict(color=color, size=size, line=dict(width=1, color="white"),
                                        opacity=0.55 if color == GREY else 1),
                            customdata=np.stack([t["label"], t["asset"], t["holders"], t["cluster"]], axis=1),
                            hovertemplate="%{customdata[0]}<br>%{customdata[1]} · ผู้ถือ %{customdata[2]} · "
                                          "กลุ่ม %{customdata[3]}<extra></extra>")
        fig.update_xaxes(showticklabels=False)
        fig.update_yaxes(showticklabels=False)
        st.markdown("**แผนที่สินทรัพย์ (ย่อเหลือ 2 มิติ)**")
        st.plotly_chart(style(fig, 460))
        st.caption("จุดใกล้กัน = มักอยู่ในพอร์ตเดียวกัน · ตำแหน่งบนแผนที่เป็นการย่อมิติ "
                   "ระยะที่เชื่อได้คือค่า cosine ในตาราง")
    with st.expander("สมาชิกของแต่ละกลุ่ม"):
        g = st.selectbox("กลุ่ม", sorted(assets["cluster"].unique()), index=int(by_asset.at[pick, "cluster"]) - 1)
        st.dataframe(assets[assets["cluster"] == g].sort_values("holders", ascending=False)
                     [["label", "asset", "holders"]], hide_index=True,
                     column_config={"label": "ชื่อ", "asset": "รหัส", "holders": "ผู้ถือ"})

with tab_holder:
    idx, mat = holder_table(name, stamp, market, meta.get("weighting", "weight"))
    if idx.empty:
        st.info("ไม่มีพอร์ตใดที่โมเดลรู้จักสินทรัพย์")
        st.stop()
    c1, c2 = st.columns([3, 1])
    holders = sorted(idx["holder"].unique())
    h = c1.selectbox("ผู้ถือ", holders)
    hp = sorted(idx.loc[idx["holder"] == h, "period"])
    p = c2.selectbox("งวด", hp, index=len(hp) - 1)
    row = idx[(idx["holder"] == h) & (idx["period"] == p)].index[0]
    cov = idx.at[row, "coverage"]
    m1, m2 = st.columns(2)
    m1.metric("จำนวนสินทรัพย์ที่ถือ", f"{idx.at[row, 'n_assets']:,}")
    m2.metric("สัดส่วนพอร์ตที่โมเดลรู้จัก", f"{cov:.0%}")
    if cov < 0.5:
        st.warning("โมเดลรู้จักไม่ถึงครึ่งของพอร์ตนี้ ตำแหน่งที่ได้จึงสะท้อนเพียงบางส่วนของพอร์ต")
    left, right = st.columns(2)
    with left:
        st.markdown("**ถืออะไร**")
        mine = add_weights(df[(df["holder"] == h) & (df["period"] == p)]).sort_values("weight", ascending=False)
        mine["cluster"] = mine["asset"].map(by_asset["cluster"])
        st.dataframe(mine[["label", "asset", "weight", "cluster"]].head(50), hide_index=True, height=420,
                     column_config={"label": "ชื่อ", "asset": "รหัส", "cluster": "กลุ่ม",
                                    "weight": st.column_config.NumberColumn("น้ำหนัก", format="percent")})
    with right:
        st.markdown("**พอร์ตที่คล้ายที่สุด (งวดเดียวกัน)**")
        same = idx[idx["period"] == p]
        near = analyze.nearest_rows(mat[same.index], mat[row], 21)
        near = near.assign(holder=same["holder"].to_numpy()[near["row"]],
                           n_assets=same["n_assets"].to_numpy()[near["row"]])
        near = near[near["holder"] != h].head(20)
        st.dataframe(near[["holder", "similarity", "n_assets"]], hide_index=True, height=420,
                     column_config={"holder": "ผู้ถือ", "n_assets": "จำนวนสินทรัพย์",
                                    "similarity": st.column_config.ProgressColumn(
                                        "ความใกล้ (cosine)", min_value=0, max_value=1, format="%.3f")})
    byc = mine.groupby("cluster")["weight"].sum().sort_values()
    if len(byc):
        fig = go.Figure(go.Bar(x=byc.values, y=[f"กลุ่ม {int(c)}" for c in byc.index], orientation="h",
                               marker_color=BLUE, hovertemplate="%{y}: %{x:.1%}<extra></extra>"))
        fig.update_xaxes(tickformat=".0%")
        st.plotly_chart(style(fig.update_layout(title="น้ำหนักพอร์ตตามกลุ่มของโมเดล"), 60 + 28 * len(byc)))

with tab_crowd:
    periods = sorted(df["period"].unique())
    p = st.selectbox("งวด", periods, index=len(periods) - 1, key="crowd_period")
    c = crowding(market, holdings_stamp(market), p)
    st.dataframe(c, hide_index=True,
                 column_config={"label": "ชื่อ", "asset": "รหัส", "holders": "ผู้ถือ",
                                "value": st.column_config.NumberColumn("มูลค่ารวม", format="compact"),
                                "mean_weight": st.column_config.NumberColumn("น้ำหนักเฉลี่ยในพอร์ต", format="percent"),
                                "holder_hhi": st.column_config.NumberColumn(
                                    "การกระจุกของผู้ถือ (HHI)", format="%.3f",
                                    help="ใกล้ 1 = มูลค่าเกือบทั้งหมดอยู่กับผู้ถือรายเดียว")})
