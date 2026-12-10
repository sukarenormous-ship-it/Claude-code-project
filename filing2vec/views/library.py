import streamlit as st

from core import embed
from core.corpus import holder_counts
from core.demo import make_demo
from views.common import load_holdings, market_name, store

st.title("คลังข้อมูลและโมเดล")
s = store()
markets = s.markets()

if not markets:
    st.info("คลังยังว่าง — อัปโหลดไฟล์ที่หน้า \"อัปโหลด\" หรือสร้างข้อมูลตัวอย่างเพื่อลองใช้")
if st.button("สร้างข้อมูลตัวอย่างสังเคราะห์", help="กองทุนสมมติ 400 ราย × 2 งวด บนสินทรัพย์สมมติ 150 ตัว ไม่ใช่ข้อมูลจริง"):
    s.add_holdings(make_demo())
    st.rerun()

if markets:
    st.subheader("คลัง")
    rows = []
    for m in markets:
        d = load_holdings(m)
        rows.append({"คลัง": market_name(m), "รหัส": m, "ผู้ถือ": d["holder"].nunique(),
                     "งวด": ", ".join(sorted(d["period"].unique())[-4:]),
                     "สินทรัพย์": d["asset"].nunique(), "แถว": len(d)})
    st.dataframe(rows, hide_index=True)

    st.subheader("ฝึกโมเดล")
    market = st.selectbox("คลังที่ใช้ฝึก", markets, format_func=market_name)
    df = load_holdings(market)
    periods = sorted(df["period"].unique())
    use = st.multiselect("งวดที่ใช้", periods, default=periods)
    df = df[df["period"].isin(use)]
    n_baskets = df[["holder", "period"]].drop_duplicates().shape[0]
    c1, c2, c3, c4 = st.columns(4)
    min_holders = c1.number_input("ผู้ถือขั้นต่ำต่อสินทรัพย์", 1, 1000, 5,
                                  help="สินทรัพย์ที่มีผู้ถือน้อยกว่านี้ถูกตัดออก เพราะข้อมูลน้อยเกินจะได้เวกเตอร์ที่เชื่อได้")
    dim = c2.select_slider("มิติของเวกเตอร์", [16, 32, 64, 100, 128, 200], 64)
    epochs = c3.number_input("รอบการฝึก", 1, 200, 30)
    max_len = c4.number_input("ตัวอย่างต่อตะกร้าต่อรอบ", 5, 200, 40,
                              help="พอร์ตที่ใหญ่กว่านี้ถูกสุ่มเลือกตามน้ำหนักในแต่ละรอบ")
    weighting = st.radio(
        "วิธีถ่วงน้ำหนักในพอร์ต", ["active", "weight", "equal"], horizontal=True,
        format_func={"active": "ส่วนที่ถือเกินตลาด (active tilt)", "weight": "น้ำหนักในพอร์ต",
                     "equal": "เท่ากันทุกตัว"}.get,
        help="active tilt = น้ำหนักในพอร์ต ลบ น้ำหนักของสินทรัพย์นั้นในพอร์ตรวมของทุกผู้ถือ นับเฉพาะส่วนที่เกิน "
             "ช่วยตัดผลของหุ้นใหญ่ที่ทุกคนถือ และลดเสียงของกองทุนดัชนี")
    alpha = st.slider("ความแรงของการถ่วงน้ำหนัก (0 = ทุกตัวที่เข้าเกณฑ์เท่ากัน, 1 = ตามน้ำหนักเต็ม)", 0.0, 1.0, 0.5, 0.1)
    n_assets = int((holder_counts(df) >= min_holders).sum()) if len(df) else 0
    st.caption(f"จะฝึกบน {n_baskets:,} ตะกร้า · {n_assets:,} สินทรัพย์ที่ผ่านเกณฑ์")
    if n_baskets < 200:
        st.warning("ตะกร้าน้อยกว่า 200 — เวกเตอร์ที่ได้จะไม่เสถียร ควรเพิ่มข้อมูลก่อนเชื่อผล")
    name = st.text_input("ชื่อโมเดล", f"{market}_{(use[-1] if use else 'all') or 'all'}")
    if st.button("ฝึกโมเดล", type="primary", disabled=n_assets < 2):
        with st.spinner("กำลังฝึก…"):
            kv = embed.train_asset2vec(df, dim=dim, epochs=epochs, min_holders=min_holders,
                                       max_len=max_len, alpha=alpha, weighting=weighting)
            s.save_model(name, kv, {"market": market, "periods": use, "n_baskets": n_baskets,
                                    "n_assets": len(kv), "dim": dim, "epochs": epochs,
                                    "min_holders": min_holders, "max_len": max_len, "alpha": alpha, "weighting": weighting})
        st.success(f"บันทึกโมเดล {name} แล้ว ({len(kv):,} สินทรัพย์)")

    models = s.list_models()
    if models:
        st.subheader("โมเดลที่มี")
        st.dataframe([{"ชื่อ": m["name"], "คลัง": market_name(m["market"]), "สินทรัพย์": m["n_assets"],
                       "ตะกร้า": m["n_baskets"], "มิติ": m["dim"], "ฝึกเมื่อ": m["saved_at"]} for m in models],
                     hide_index=True)
