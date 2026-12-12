"""เทียบ Word2Vec กับวิธีพื้นฐานจากข้อมูลที่บันทึกพร้อมโมเดล"""
import streamlit as st

from core.baselines import MAX_ASSETS, compare_baselines
from core.train import model_returns
from views.common import (download, kind_of, model, pick_model, sectors, sectors_stamp,
                          store, training_table)


@st.cache_data(show_spinner="กำลังคำนวณเพื่อนบ้านทั้ง 4 วิธี…", max_entries=2)
def evaluate(name, saved_at, options, is_price, k, sector_stamp):
    baskets = training_table(name, "baskets")
    returns = model_returns(training_table(name, "prices"), options) if is_price else None
    bench = store().load_bench(name)
    if not is_price and options["weighting"] == "active" and bench is None:
        raise ValueError("ไม่พบฐานเปรียบเทียบที่ใช้ฝึก กรุณาฝึกโมเดลใหม่")
    return compare_baselines(baskets, model(name, saved_at), bench=bench, sectors=sectors(),
                             returns=returns, min_holders=int(options["min_holders"]),
                             seed=int(options["seed"]), k=k)


st.title("Baseline Comparison")
meta = pick_model(require_market=False)
if not meta.get("training_snapshot"):
    st.info("โมเดลเก่านี้ไม่มีสำเนาข้อมูลฝึก กรุณาฝึกใหม่ในหน้าคลังข้อมูลและโมเดลก่อนเปรียบเทียบ")
    st.stop()

name, stamp = meta["name"], meta["saved_at"]
is_price = kind_of(meta) == "comovement"
options = meta["options"]
st.write(f"เทียบเพื่อนบ้านจากข้อมูลตอนฝึก **{name}** · Word2Vec ใช้น้ำหนักแบบ **{options['weighting']}**")
with st.expander("ทั้ง 4 วิธีต่างกันอย่างไร"):
    st.markdown("""
- **Word2Vec** ใช้เวกเตอร์จากโมเดลที่เลือก
- **Active Cosine** เทียบรากที่สองของน้ำหนักส่วนเกินในแต่ละตะกร้า ใช้ฐานเดียวกับโมเดล active
  หรือใช้ฐานรวมทุกตะกร้าถ้าโมเดลไม่ได้เก็บฐานไว้
- **Co-occurrence** ใช้จำนวนตะกร้าที่อยู่ด้วยกัน หารด้วยรากที่สองของผลคูณจำนวนตะกร้าของแต่ละตัว
- **SVD** ย่อเมทริกซ์เดียวกับ Active Cosine ก่อนวัด cosine ใช้มิติเท่า Word2Vec เท่าที่ข้อมูลรองรับ
    """)
    st.caption("คะแนนทั้งหมดวัดจากข้อมูลย้อนหลังในชุดฝึก ยังบอกไม่ได้ว่าจะทำนายงวดถัดไปได้ดีเพียงใด")

with st.form("baseline_options"):
    k = st.number_input("จำนวนเพื่อนบ้าน (k)", 1, 30, 5)
    run = st.form_submit_button("เปรียบเทียบทั้ง 4 วิธี", type="primary")

config = (name, stamp, k, sectors_stamp())
if run:
    st.session_state["baseline_config"] = config
if st.session_state.get("baseline_config") != config:
    st.stop()
try:
    summary, neighbors = evaluate(name, stamp, options, is_price, k, config[-1])
except ValueError as exc:
    st.warning(str(exc))
    st.stop()

first = summary.iloc[0]
n, k = int(first.assets), int(first.k)
st.subheader(f"ผลเปรียบเทียบ · Top {k}")
st.caption(f"ใช้ {n:,} จาก {meta['n_assets']:,} สินทรัพย์ที่โมเดลรู้จัก · เลือกเฉพาะตัวที่คำนวณได้ครบทั้ง 4 วิธี "
           f"สุ่มด้วย seed {options['seed']} เมื่อเกิน {MAX_ASSETS:,} ตัว")
if k == n - 1:
    st.warning("k ครอบคลุมเพื่อนบ้านทุกตัว คะแนนการซ้อนทับจะเป็น 100% ลองลด k เพื่อดูความต่าง")
cols = ["method", "dimensions", "word2vec_overlap"]
if summary.sector_precision.notna().any():
    cols.append("sector_precision")
if is_price:
    cols += ["spearman", "price_overlap"]
pct = st.column_config.NumberColumn
st.dataframe(summary[cols], hide_index=True, column_config={
    "method": "วิธี", "dimensions": "มิติ", "word2vec_overlap": pct("ตรงกับ Word2Vec", format="percent"),
    "sector_precision": pct("ตรง sector", format="percent"),
    "spearman": pct("Spearman", format="%.3f"), "price_overlap": pct("ตรงกับราคา", format="percent")})
st.caption("ตรงกับ Word2Vec = สัดส่วนเพื่อนบ้านที่ซ้ำกับโมเดล ใช้วัดความเห็นตรงกันเท่านั้น")
if "sector_precision" in cols:
    st.caption(f"ตรง sector = สัดส่วนเพื่อนบ้านในกลุ่มเดียวกัน จัดอันดับใหม่เฉพาะ {first.sector_assets:,} ตัว"
               "ที่มี sector ในตารางปัจจุบัน")
else:
    st.info(f"ต้องมี sector อย่างน้อย 2 กลุ่ม ครอบคลุมมากกว่า {k} สินทรัพย์ จึงจะวัดความตรงกับ sector ได้")
if is_price:
    st.caption(f"Spearman เทียบอันดับ cosine กับ correlation ของผลตอบแทนส่วนเกิน {first.price_pairs:,} คู่ "
               f"ที่มีข้อมูลร่วมอย่างน้อย 30 งวด · ตรงกับราคา = สัดส่วนเพื่อนบ้านที่ตรงกับอันดับ correlation "
               f"ของ {first.price_assets:,} ตัวที่มีคู่เทียบครบ {k} คู่ · ช่องว่างหมายถึงคำนวณไม่ได้")
download(summary, f"baseline_{name}.csv", "ดาวน์โหลดคะแนน (CSV)")

st.subheader("เพื่อนบ้านรายสินทรัพย์")
asset = st.selectbox("สินทรัพย์", sorted(neighbors.asset.unique()))
table = neighbors[neighbors.asset == asset].pivot(index="rank", columns="method", values="neighbor")
st.dataframe(table[summary.method.tolist()], column_config={"rank": "อันดับ"})
st.caption("แสดงอันดับจากสินทรัพย์ร่วมทั้งหมด ก่อนกรองตาม sector หรือจำนวนงวดที่มีข้อมูลราคา")
download(neighbors, f"baseline_neighbors_{name}.csv", "ดาวน์โหลดทุกอันดับพร้อมค่า cosine (CSV)")
