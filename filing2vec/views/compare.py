"""เปรียบเทียบสองพอร์ต หรือพอร์ตเดียวข้ามงวด"""
import pandas as pd
import streamlit as st

from core import analyze
from views import charts
from views.common import download, holder_table, holdings_market, load_holdings, pick_model

st.title("เปรียบเทียบ")
meta = pick_model(kinds=("basket",))
df = load_holdings(holdings_market(meta))
idx, mat = holder_table(meta)
holders = sorted(df["holder"].unique())
PCT = lambda title: st.column_config.NumberColumn(title, format="percent")  # noqa: E731
COLS = {"label": "ชื่อ", "asset": "รหัส", "weight_a": PCT("น้ำหนัก ก"), "weight_b": PCT("น้ำหนัก ข"),
        "common": PCT("ซ้อนทับ"), "diff": st.column_config.NumberColumn("ข − ก", format="percent")}

tab_pair, tab_time = st.tabs(["สองพอร์ต", "พอร์ตเดียวข้ามงวด"])


def pick_basket(col, key, default=0):
    h = col.selectbox("ผู้ถือ", holders, index=min(default, len(holders) - 1), key=f"{key}_h")
    ps = sorted(df.loc[df["holder"] == h, "period"].unique())
    p = col.selectbox("งวด", ps, index=len(ps) - 1, key=f"{key}_p")
    return h, p, df[(df["holder"] == h) & (df["period"] == p)]


def model_similarity(ha, pa, hb, pb) -> float | None:
    ra = idx[(idx["holder"] == ha) & (idx["period"] == pa)].index
    rb = idx[(idx["holder"] == hb) & (idx["period"] == pb)].index
    if len(ra) and len(rb):
        return float(analyze.nearest_rows(mat[rb], mat[ra[0]], 1)["similarity"].iloc[0])
    return None


with tab_pair:
    ca, cb = st.columns(2)
    ha, pa, a = pick_basket(ca, "a")
    hb, pb, b = pick_basket(cb, "b", 1)
    ov, t = analyze.overlap(a, b)
    m1, m2, m3 = st.columns(3)
    m1.metric("น้ำหนักที่ซ้อนทับ", f"{ov:.1%}", help="ผลรวมของน้ำหนักที่น้อยกว่าในแต่ละสินทรัพย์ที่ถือร่วมกัน")
    m2.metric("สินทรัพย์ที่ถือร่วม", f"{int((t['common'] > 0).sum()):,}")
    sim = model_similarity(ha, pa, hb, pb)
    m3.metric("ความใกล้ในโมเดล (cosine)", "—" if sim is None else f"{sim:.3f}",
              help="สูงได้แม้ไม่ถือตัวเดียวกันเลย ถ้าถือสินทรัพย์ที่อยู่ใกล้กันในโมเดล"
              if sim is not None else "โมเดลไม่รู้จักสินทรัพย์ใดในพอร์ตนี้ (ฝึกใหม่เพื่อรวมพอร์ตนี้)")
    left, right = st.columns([3, 2])
    left.plotly_chart(charts.weight_scatter(t, f"{ha} {pa}", f"{hb} {pb}",
                                            title="น้ำหนักต่อสินทรัพย์ (จุดบนเส้นประ = ถือเท่ากัน)"), key="ws")
    right.plotly_chart(charts.change_bars(t, "diff", 20, title="ต่างกันมากที่สุด (น้ำเงิน = ข มากกว่า, ส้ม = ก มากกว่า)"),
                       key="pair_diff")
    st.dataframe(t[["label", "asset", "weight_a", "weight_b", "common", "diff"]].head(300), hide_index=True,
                 column_config=COLS)
    download(t, f"compare_{ha}_{pa}__{hb}_{pb}.csv")

with tab_time:
    multi = idx.groupby("holder")["period"].nunique()
    multi = sorted(multi[multi >= 2].index)
    if not multi:
        st.info("ต้องมีข้อมูลอย่างน้อย 2 งวดของผู้ถือรายเดียวกัน")
    else:
        h = st.selectbox("ผู้ถือ", multi, key="time_h")
        d = analyze.drift(idx, mat, h)
        ps = sorted(df.loc[df["holder"] == h, "period"].unique())
        # ค่ากลางของทุกผู้ถือในช่วงเดียวกัน ใช้เป็นเส้นอ้างอิง
        ref = pd.concat([analyze.drift(idx, mat, x) for x in multi[:300]])
        med = ref.groupby("to")["similarity"].median().reset_index().assign(series="ค่ากลางของผู้ถือทั้งหมด")
        both = pd.concat([d.assign(series=h)[["to", "similarity", "series"]], med])
        st.plotly_chart(charts.lines(both, "to", "similarity", series="series",
                                     y_title="cosine กับงวดก่อน (1 = ไม่เปลี่ยน)",
                                     title="สไตล์พอร์ตเปลี่ยนแค่ไหนจากงวดก่อน"), key="drift")
        if len(multi) > 300:
            st.caption("ค่ากลางคิดจากผู้ถือ 300 รายแรก")
        c1, c2 = st.columns(2)
        p0 = c1.selectbox("จากงวด", ps[:-1], index=len(ps) - 2)
        later = [p for p in ps if p > p0]
        p1 = c2.selectbox("ถึงงวด", later, index=len(later) - 1)
        ov, t = analyze.overlap(df[(df["holder"] == h) & (df["period"] == p0)],
                                df[(df["holder"] == h) & (df["period"] == p1)])
        m1, m2 = st.columns(2)
        m1.metric("พอร์ตที่คงเดิม", f"{ov:.1%}")
        sim = model_similarity(h, p0, h, p1)
        m2.metric("ความคล้ายในโมเดล (cosine)", "—" if sim is None else f"{sim:.3f}")
        st.plotly_chart(charts.change_bars(t, "diff", 20,
                                           title=f"น้ำหนักที่เปลี่ยนมากที่สุด {p0} → {p1} (น้ำเงิน = เพิ่ม, ส้ม = ลด)"),
                        key="time_diff")
        st.dataframe(t[["label", "asset", "weight_a", "weight_b", "diff"]].head(300), hide_index=True,
                     column_config={**COLS, "weight_a": PCT(f"น้ำหนัก {p0}"), "weight_b": PCT(f"น้ำหนัก {p1}")})
        download(t, f"change_{h}_{p0}_{p1}.csv")
