"""Filing2Vec — รัน:  streamlit run app.py  (จากโฟลเดอร์ filing2vec)"""
import streamlit as st

st.set_page_config(page_title="Filing2Vec", layout="wide")

pages = [
    st.Page("views/upload.py", title="อัปโหลด", default=True),
    st.Page("views/library.py", title="คลังข้อมูลและโมเดล"),
    st.Page("views/explore.py", title="สำรวจ"),
    st.Page("views/baselines.py", title="Baseline Comparison"),
    st.Page("views/compare.py", title="เปรียบเทียบ"),
    st.Page("views/text.py", title="ข้อความ"),
]
st.navigation(pages).run()
