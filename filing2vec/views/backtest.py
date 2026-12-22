"""ทดสอบย้อนหลัง: Word2Vec ทายการซื้อของกองทุนได้ดีกว่าวิธีง่ายหรือไม่"""
import streamlit as st

from core import backtest, tracker
from views.common import holdings_stamp, load_holdings, market_name, store

s = store()
st.title("ทดสอบย้อนหลัง")
st.write("ใช้ข้อมูลถึงไตรมาสหนึ่ง ทายว่ากองทุนจะซื้อหุ้นใหม่ตัวไหนในไตรมาสถัดไป แล้วเทียบกับที่ซื้อจริง "
         "ผลนี้บอกว่าทายการซื้อได้แค่ไหน ไม่ได้บอกว่าซื้อตามแล้วกำไร")
markets = [m for m in s.markets() if not m.endswith("_co")]
if not markets:
    st.info("ยังไม่มีข้อมูล — ดึง 13F ในหน้าอัปโหลดก่อน")
    st.stop()
market = st.selectbox("คลัง", markets, index=markets.index("us_13f") if "us_13f" in markets else 0, format_func=market_name)
df = load_holdings(market)
quarters = len(tracker.periods(df))
if quarters < 2:
    st.info("ต้องมีอย่างน้อย 2 งวด")
    st.stop()
if quarters < backtest.MIN_QUARTERS:
    st.warning(f"มี {quarters} งวด ทดสอบได้แต่ยังตัดสินไม่ได้ ต้องมีอย่างน้อย {backtest.MIN_QUARTERS}")
st.caption(f"ฝึกโมเดลใหม่ {quarters - 1} ครั้งโดยไม่ให้เห็นอนาคต ข้อมูล 13F ทั้งไตรมาสใช้เวลาหลายนาที")

key = (market, holdings_stamp(market))
if st.button("เริ่มทดสอบ", type="primary"):
    error = ""
    with st.status("กำลังทดสอบ…", expanded=True) as status:
        try:
            st.session_state["backtest"] = (key, backtest.run(df, log=st.write))
            status.update(label="เสร็จแล้ว", state="complete", expanded=False)
        except ValueError as e:
            status.update(label="ทดสอบไม่ได้", state="error")
            error = str(e)
    if error:
        st.error(error)
saved = st.session_state.get("backtest")
if not saved or saved[0] != key:
    st.stop()
result = saved[1]
won, text = backtest.verdict(result)
(st.success if won else st.info)(text)
t = backtest.table(result)
st.dataframe(t, hide_index=True, column_config={c: st.column_config.NumberColumn(c, format="percent") for c in t.columns[1:]})
report = backtest.render(result)
st.download_button("ดาวน์โหลดผลเป็นข้อความ", report, f"backtest_{market}.txt")
st.code(report, language=None)
