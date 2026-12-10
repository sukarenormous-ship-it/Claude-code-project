import streamlit as st

from core.corpus import add_weights
from core.ingest.baskets_csv import parse_baskets_csv
from core.ingest.edgar_bulk import parse_dataset_zip
from core.ingest.sec_13f import parse_13f, to_holdings
from views.common import MARKET_NAMES, store

st.title("อัปโหลด")
st.caption("ไฟล์ที่อัปโหลดจะถูกถอดเป็นตารางถือครอง ให้ตรวจก่อน แล้วจึงบันทึกเข้าคลัง")

kind = st.radio(
    "ชนิดไฟล์",
    ["13F ฉบับเดียว (.xml / .txt)", "13F ทั้งไตรมาสจาก SEC (.zip)", "CSV ตะกร้าถือครอง (ไทย / crypto / อื่น ๆ)"],
    horizontal=True,
)

df = None
if kind.startswith("13F ฉบับเดียว"):
    up = st.file_uploader("information table (.xml) หรือไฟล์ submission เต็ม (.txt)", type=["xml", "txt"])
    if up:
        meta, raw = parse_13f(up.getvalue(), include_options=st.checkbox("รวมแถว option (put/call)", False))
        if raw.empty:
            st.error("ไม่พบตารางถือครองในไฟล์นี้ — ต้องเป็นไฟล์ information table ของ 13F")
            st.stop()
        st.caption("ไฟล์ information table อย่างเดียวไม่มีชื่อผู้จัดการและงวด ต้องกรอกเอง")
        c1, c2 = st.columns(2)
        meta["holder"] = c1.text_input("ชื่อผู้จัดการกองทุน", meta["holder"]).strip().upper()
        meta["period"] = c2.text_input("งวดรายงาน (YYYY-MM-DD)", meta["period"]).strip()
        if meta["holder"] and meta["period"]:
            df = to_holdings(meta, raw)
        else:
            st.warning("กรอกชื่อผู้จัดการและงวดก่อนบันทึก")
elif kind.startswith("13F ทั้งไตรมาส"):
    st.caption("ดาวน์โหลดไฟล์ zip รายไตรมาสจากหน้า \"Form 13F Data Sets\" ของ sec.gov แล้วอัปโหลดที่นี่ "
               "(ใช้เฉพาะ 13F-HR ฉบับล่าสุดของแต่ละผู้จัดการ ไม่รวมฉบับแก้ไขและ option)")
    up = st.file_uploader("ไฟล์ zip", type=["zip"])
    if up:
        with st.spinner("กำลังถอดไฟล์…"):
            df = parse_dataset_zip(up)
else:
    c1, c2 = st.columns([1, 2])
    choice = c1.selectbox("ตลาด", ["th_fund", "crypto", "อื่น ๆ"], format_func=lambda m: MARKET_NAMES.get(m, m))
    market = c2.text_input("ชื่อคลัง (อังกฤษ ไม่เว้นวรรค)", "custom") if choice == "อื่น ๆ" else choice
    st.caption("คอลัมน์ที่ต้องมี: ผู้ถือ (holder/fund/wallet/กองทุน) และสินทรัพย์ (asset/ticker/symbol/หุ้น) · "
               "ไม่บังคับ: มูลค่าหรือน้ำหนัก (value/weight/สัดส่วน), งวด (period/date/งวด), ชื่อ (label/name)")
    up = st.file_uploader("ไฟล์ CSV", type=["csv"])
    if up:
        try:
            df = parse_baskets_csv(up.getvalue(), market)
        except ValueError as e:
            st.error(str(e))

if df is not None:
    if df.empty:
        st.error("ถอดไฟล์แล้วไม่ได้แถวที่ใช้ได้")
        st.stop()
    baskets = df[["holder", "period"]].drop_duplicates()
    c1, c2, c3 = st.columns(3)
    c1.metric("ตะกร้า (ผู้ถือ × งวด)", f"{len(baskets):,}")
    c2.metric("สินทรัพย์ไม่ซ้ำ", f"{df['asset'].nunique():,}")
    c3.metric("แถวถือครอง", f"{len(df):,}")
    show = add_weights(df).sort_values("weight", ascending=False).head(500)
    st.dataframe(show[["holder", "period", "asset", "label", "value", "weight"]], hide_index=True,
                 column_config={"weight": st.column_config.NumberColumn("น้ำหนัก", format="percent")})
    if len(df) > 500:
        st.caption("แสดง 500 แถวแรกเรียงตามน้ำหนัก")
    if st.button("บันทึกเข้าคลัง", type="primary"):
        n = store().add_holdings(df)
        st.success(f"บันทึก {n:,} ตะกร้าเข้าคลัง {df['market'].iloc[0]} แล้ว — "
                   "ไปหน้า \"สำรวจ\" เพื่อดูตำแหน่งในโมเดล หรือหน้า \"คลังข้อมูลและโมเดล\" เพื่อฝึกใหม่")
