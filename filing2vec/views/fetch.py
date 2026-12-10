import os
from pathlib import Path

import pandas as pd
import streamlit as st

from core.sec import bot, edgar
from core.sec.client import UA_ENV, SecClient, SecError
from views.common import store

st.title("ดึงจาก SEC")
st.caption("ดึง 13F, 10-K และเอกสารอื่นจาก SEC EDGAR เข้าคลังโดยตรง ไม่ต้องดาวน์โหลดไฟล์เอง · "
           "ใช้จาก command line หรือตั้งเวลาให้รันเองได้ด้วย `python -m core.sec.bot`")

ua = st.text_input(
    "User-Agent (ชื่อ อีเมล)", st.session_state.get("sec_ua", os.environ.get(UA_ENV, "")),
    placeholder="Somchai Research somchai@example.com",
    help="SEC บังคับให้ระบุชื่อและอีเมลติดต่อในทุก request ค่านี้ส่งไปที่ SEC เท่านั้น "
         f"ตั้งค่าล่วงหน้าได้ด้วยตัวแปร {UA_ENV}")
st.session_state["sec_ua"] = ua
try:
    client = SecClient(ua, cache_dir=store().sec_cache_dir)
except SecError as e:
    st.info(str(e))
    st.stop()


@st.cache_data(ttl=3600, show_spinner="กำลังค้น…")
def _search(q: str) -> list[dict]:
    return edgar.search(client, q, limit=15)


@st.cache_data(ttl=3600, show_spinner="กำลังโหลดรายการ filing…")
def _filings(cik: int, forms: tuple[str, ...], limit: int) -> pd.DataFrame:
    return edgar.list_filings(client, cik, list(forms), limit=limit)


def pick_entity(key: str, hint: str):
    q = st.text_input("ค้นจากชื่อ, ticker หรือ CIK", key=f"q_{key}", placeholder=hint)
    if not q.strip():
        return None
    try:
        hits = _search(q.strip())
    except SecError as e:
        st.error(str(e))
        return None
    if not hits:
        st.warning("ไม่พบ ลองพิมพ์ชื่อให้ยาวขึ้นหรือใช้ CIK")
        return None
    return st.selectbox("ผู้ยื่น", hits, key=f"e_{key}",
                        format_func=lambda h: f"{h['name']} · CIK {h['cik']}" + (f" · {h['tickers']}" if h["tickers"] else ""))


def pick_rows(t: pd.DataFrame, have: set[str], key: str) -> list[dict]:
    t = t.assign(ในคลัง=t["accession"].isin(have).map({True: "✓", False: ""}))
    ev = st.dataframe(t[["form", "filed", "period", "accession", "ในคลัง"]], hide_index=True, key=f"t_{key}",
                      on_select="rerun", selection_mode="multi-row")
    return t.iloc[ev.selection.rows].to_dict("records")


s = store()
tab_13f, tab_set, tab_doc, tab_log = st.tabs(["13F รายผู้จัดการ", "13F ทั้งตลาด", "10-K และเอกสารอื่น", "ประวัติการดึง"])

with tab_13f:
    st.caption("เลือกกองทุน แล้วเลือกไตรมาสที่ต้องการ บันทึกเข้าคลัง us_13f (ไม่รวมฉบับแก้ไข 13F-HR/A และ option)")
    who = pick_entity("13f", "เช่น Berkshire, Bridgewater Associates, 1067983")
    if who:
        n = st.number_input("แสดงย้อนหลัง (ฉบับ)", 1, 200, 12, key="n13f")
        t = _filings(who["cik"], ("13F-HR",), int(n))
        if t.empty:
            st.warning("ผู้ยื่นรายนี้ไม่มี 13F-HR — 13F ยื่นโดยผู้จัดการกองทุน ไม่ใช่บริษัทที่ถูกถือหุ้น")
        else:
            rows = pick_rows(t, s.fetched("13f"), "13f")
            if st.button(f"ดึง {len(rows)} ฉบับเข้าคลัง", type="primary", disabled=not rows, key="go13f"):
                bar = st.progress(0.0)
                for i, r in enumerate(rows, 1):
                    try:
                        k = bot.save_13f(client, s, r)
                        st.write(f"✓ {r['period']} — {k:,} หลักทรัพย์")
                    except SecError as e:
                        st.error(f"{r['accession']}: {e}")
                    bar.progress(i / len(rows))
                st.success("เสร็จ — ไปหน้า \"คลังข้อมูลและโมเดล\" เพื่อฝึกโมเดลใหม่")

with tab_set:
    st.caption("ชุดข้อมูลที่ SEC รวม 13F ของผู้จัดการทุกรายตามช่วงวันที่ยื่น (ไฟล์ละ ~100 MB, หลายพันกองทุน) "
               "นี่คือคลังพื้นฐานที่ใช้ฝึกโมเดล — ช่วงที่ยื่นครอบงวดรายงานไตรมาสก่อนหน้า")
    try:
        sets = edgar.list_13f_datasets(client)
    except SecError as e:
        st.error(str(e))
        sets = []
    if sets:
        have = s.fetched("13f_dataset")
        ds = st.selectbox("ชุดข้อมูล", sets, format_func=lambda d: d["name"] + ("  ✓ ในคลังแล้ว" if d["name"] in have else ""))
        keep = st.checkbox("เก็บไฟล์ zip ไว้หลังถอด", False)
        if st.button("ดาวน์โหลดและบันทึกเข้าคลัง", type="primary"):
            bar = st.progress(0.0, "กำลังดาวน์โหลด…")
            try:
                with st.spinner("ดาวน์โหลดแล้วถอดไฟล์ อาจใช้เวลาหลายนาที…"):
                    n, rows = bot.save_dataset(client, s, ds, keep_zip=keep,
                                               progress=lambda d, t: bar.progress(min(d / t, 1.0) if t else 0.0,
                                                                                  f"ดาวน์โหลด {d / 1e6:,.0f} MB"))
                st.success(f"บันทึก {n:,} ตะกร้า ({rows:,} แถว) เข้าคลัง us_13f แล้ว")
            except SecError as e:
                st.error(str(e))

with tab_doc:
    st.caption("เก็บเอกสารหลักของ filing เป็น HTML ต้นฉบับ + ข้อความล้วน ใน data/filings/ "
               "(เตรียมไว้สำหรับท่อข้อความขั้นต่อไป)")
    who = pick_entity("doc", "เช่น AAPL, NVIDIA, 320193")
    if who:
        c1, c2 = st.columns([3, 1])
        forms = c1.multiselect("ประเภท", ["10-K", "10-Q", "8-K", "20-F", "40-F", "DEF 14A", "S-1", "10-K/A"],
                               ["10-K"], key="forms")
        n = c2.number_input("แสดงย้อนหลัง (ฉบับ)", 1, 200, 10, key="ndoc")
        if forms:
            t = _filings(who["cik"], tuple(forms), int(n))
            rows = pick_rows(t, s.fetched("document"), "doc") if len(t) else []
            if t.empty:
                st.warning("ไม่พบ filing ประเภทนี้")
            if st.button(f"ดึง {len(rows)} ฉบับ", type="primary", disabled=not rows, key="godoc"):
                for r in rows:
                    try:
                        rec = bot.save_document(client, s, r)
                        st.write(f"✓ {r['form']} {r['period'] or r['filed']} — {rec['chars']:,} ตัวอักษร")
                    except SecError as e:
                        st.error(f"{r['accession']}: {e}")

    log = s.fetch_log()
    docs = log[log["kind"] == "document"] if len(log) else log
    if len(docs):
        st.subheader("เอกสารในคลัง")
        d = st.selectbox("เปิดอ่าน", docs.to_dict("records"),
                         format_func=lambda r: f"{r['company']} · {r['form']} · {r.get('period') or r['filed']}")
        p = Path(d["path"])
        if p.exists():
            text = p.read_text(encoding="utf-8")
            st.download_button("ดาวน์โหลด .txt", text, file_name=f"{d['accession']}.txt")
            st.text_area("ข้อความ (20,000 ตัวอักษรแรก)", text[:20000], height=420)
            st.caption(f"ต้นฉบับ: {d['source']}")

with tab_log:
    log = s.fetch_log()
    if len(log):
        cols = [c for c in ["fetched_at", "kind", "company", "form", "period", "accession", "rows", "chars"] if c in log]
        st.dataframe(log[cols].sort_values("fetched_at", ascending=False), hide_index=True)
    else:
        st.caption("ยังไม่ได้ดึงอะไร")
