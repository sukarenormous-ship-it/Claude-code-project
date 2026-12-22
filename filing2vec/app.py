"""Filing2Vec — รัน:  streamlit run app.py  (จากโฟลเดอร์ filing2vec)"""
import streamlit as st

st.set_page_config(page_title="Filing2Vec", layout="wide")

st.navigation({
    "": [
        st.Page("views/tracker.py", title="กองทุนของฉัน", default=True),
        st.Page("views/upload.py", title="อัปโหลด"),
    ],
    "ขั้นสูง": [
        st.Page("views/library.py", title="คลังข้อมูลและโมเดล"),
        st.Page("views/explore.py", title="สำรวจ"),
        st.Page("views/baselines.py", title="Baseline Comparison"),
        st.Page("views/backtest.py", title="ทดสอบย้อนหลัง"),
        st.Page("views/compare.py", title="เปรียบเทียบ"),
        st.Page("views/text.py", title="ข้อความ"),
    ],
}).run()
