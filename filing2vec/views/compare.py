import plotly.graph_objects as go
import streamlit as st

from core import analyze
from views.common import BLUE, ORANGE, holder_table, load_holdings, pick_model, style

st.title("เปรียบเทียบ")
meta = pick_model()
name, stamp, market = meta["name"], meta["saved_at"], meta["market"]
df = load_holdings(market)
idx, mat = holder_table(name, stamp, market, meta.get("weighting", "weight"))
holders = sorted(df["holder"].unique())
PCT = lambda title: st.column_config.NumberColumn(title, format="percent")

tab_pair, tab_time = st.tabs(["สองพอร์ต", "พอร์ตเดียวข้ามงวด"])


def pick_basket(col, key, default=0):
    h = col.selectbox("ผู้ถือ", holders, index=min(default, len(holders) - 1), key=f"{key}_h")
    ps = sorted(df.loc[df["holder"] == h, "period"].unique())
    p = col.selectbox("งวด", ps, index=len(ps) - 1, key=f"{key}_p")
    return h, p, df[(df["holder"] == h) & (df["period"] == p)]


with tab_pair:
    ca, cb = st.columns(2)
    ha, pa, a = pick_basket(ca, "a")
    hb, pb, b = pick_basket(cb, "b", 1)
    ov, t = analyze.overlap(a, b)
    ra = idx[(idx["holder"] == ha) & (idx["period"] == pa)].index
    rb = idx[(idx["holder"] == hb) & (idx["period"] == pb)].index
    m1, m2, m3 = st.columns(3)
    m1.metric("น้ำหนักที่ซ้อนทับ", f"{ov:.1%}", help="ผลรวมของน้ำหนักที่น้อยกว่าในแต่ละสินทรัพย์ที่ถือร่วมกัน")
    m2.metric("สินทรัพย์ที่ถือร่วม", f"{int((t['common'] > 0).sum()):,}")
    if len(ra) and len(rb):
        sim = analyze.nearest_rows(mat[rb], mat[ra[0]], 1)["similarity"].iloc[0]
        m3.metric("ความใกล้ในโมเดล (cosine)", f"{sim:.3f}",
                  help="สูงได้แม้ไม่ถือตัวเดียวกันเลย ถ้าถือสินทรัพย์ที่อยู่ใกล้กันในโมเดล")
    else:
        m3.metric("ความใกล้ในโมเดล (cosine)", "—",
                  help="โมเดลไม่รู้จักสินทรัพย์ใดในพอร์ตนี้ (ฝึกใหม่เพื่อรวมพอร์ตนี้)")
    st.dataframe(t[["label", "asset", "weight_a", "weight_b", "common"]].head(200), hide_index=True,
                 column_config={"label": "ชื่อ", "asset": "รหัส", "weight_a": PCT("น้ำหนัก ก"),
                                "weight_b": PCT("น้ำหนัก ข"), "common": PCT("ซ้อนทับ")})

with tab_time:
    multi = idx.groupby("holder")["period"].nunique()
    multi = sorted(multi[multi >= 2].index)
    if not multi:
        st.info("ต้องมีข้อมูลอย่างน้อย 2 งวดของผู้ถือรายเดียวกัน")
        st.stop()
    h = st.selectbox("ผู้ถือ", multi, key="time_h")
    d = analyze.drift(idx, mat, h)
    ps = sorted(df.loc[df["holder"] == h, "period"].unique())
    if len(d) > 1:
        fig = go.Figure(go.Scatter(x=d["to"], y=d["similarity"], mode="lines+markers",
                                   line=dict(color=BLUE, width=2), marker=dict(size=8),
                                   hovertemplate="%{x}: %{y:.3f}<extra></extra>"))
        fig.update_xaxes(type="category")
        st.plotly_chart(style(fig.update_layout(title="ความคล้ายกับงวดก่อนหน้า (cosine, 1 = ไม่เปลี่ยน)"), 300))
    c1, c2 = st.columns(2)
    p0 = c1.selectbox("จากงวด", ps[:-1], index=len(ps) - 2)
    later = [p for p in ps if p > p0]
    p1 = c2.selectbox("ถึงงวด", later, index=len(later) - 1)
    ov, t = analyze.overlap(df[(df["holder"] == h) & (df["period"] == p0)],
                            df[(df["holder"] == h) & (df["period"] == p1)])
    m1, m2 = st.columns(2)
    m1.metric("พอร์ตที่คงเดิม", f"{ov:.1%}")
    row = d[(d["from"] == p0) & (d["to"] == p1)]
    if len(row):
        m2.metric("ความคล้ายในโมเดล (cosine)", f"{row['similarity'].iloc[0]:.3f}")
    top = t.reindex(t["diff"].abs().sort_values(ascending=False).index).head(20).iloc[::-1]
    fig = go.Figure(go.Bar(x=top["diff"], y=top["label"], orientation="h",
                           marker_color=[BLUE if v > 0 else ORANGE for v in top["diff"]],
                           hovertemplate="%{y}: %{x:+.2%}<extra></extra>"))
    fig.update_xaxes(tickformat="+.0%")
    st.plotly_chart(style(fig.update_layout(
        title="น้ำหนักที่เปลี่ยนมากที่สุด 20 ตัว (น้ำเงิน = เพิ่ม, ส้ม = ลด)"), 80 + 24 * len(top)))
