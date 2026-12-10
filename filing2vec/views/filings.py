import pandas as pd
import streamlit as st

from core.sec import bot
from core.sec.items import ITEMS_10K, STATUS_TH, item_label
from views.common import store

st.title("เอกสาร 10-K")
st.caption("10-K ที่ดึงจาก SEC แยกเป็น Item แล้ว · อ่านทีละฉบับ หรือเทียบ Item เดียวกันข้ามบริษัทและข้ามปี · "
           "ดึงเพิ่มได้ที่หน้า \"ดึงจาก SEC\"")

s = store()


@st.cache_data(show_spinner=False)
def _items(stamp: float) -> pd.DataFrame:
    return s.load_items()


p = s.filings_dir / "items.parquet"
items = _items(p.stat().st_mtime if p.exists() else 0.0)
log = s.fetch_log()
docs = log[(log["kind"] == "document")] if len(log) else log

if not len(docs):
    st.info("ยังไม่มีเอกสาร — ไปหน้า \"ดึงจาก SEC\" แท็บ \"10-K และเอกสารอื่น\"")
    st.stop()

tab_one, tab_cross, tab_cov = st.tabs(["อ่านทีละฉบับ", "เทียบ Item ข้ามบริษัท", "ความครบของการแยก"])
ORDER = {k: i for i, (k, _, _) in enumerate(ITEMS_10K)}

with tab_one:
    recs = docs.sort_values(["company", "filed"], ascending=[True, False]).to_dict("records")
    d = st.selectbox("เอกสาร", recs, format_func=lambda r: f"{r['company']} · {r['form']} · {r.get('period') or r['filed']}")
    mine = items[items["accession"] == d["accession"]].copy()
    if mine.empty:
        text = open(d["path"], encoding="utf-8").read()
        if d["form"].upper().startswith("10-K"):
            st.warning(STATUS_TH["none"])
        st.text_area("ข้อความ (20,000 ตัวอักษรแรก)", text[:20000], height=480)
    else:
        mine["o"] = mine["item"].map(ORDER)
        mine = mine.sort_values("o")
        stt = d.get("items_status") if isinstance(d.get("items_status"), str) else ""
        if stt:
            st.caption(f"สถานะการแยก: {STATUS_TH[stt]}")
        left, right = st.columns([2, 5])
        with left:
            st.dataframe(
                mine.assign(หมายเหตุ=mine["ref"].map({True: "อ้างอิงที่อื่น", False: ""}))[["item", "title", "chars", "หมายเหตุ"]],
                hide_index=True, height=560,
                column_config={"item": "Item", "title": "หัวข้อ", "chars": st.column_config.NumberColumn("ตัวอักษร", format="%d")})
        with right:
            pick = st.selectbox("Item", mine["item"].tolist(), format_func=item_label,
                                index=mine["item"].tolist().index("1A") if "1A" in set(mine["item"]) else 0)
            row = mine[mine["item"] == pick].iloc[0]
            if row["ref"]:
                st.info("ส่วนนี้บอกว่าเนื้อหาอยู่ที่อื่นในเอกสาร (หรือใน proxy statement) จึงสั้น")
            st.text_area(f"{item_label(pick)} — {row['chars']:,} ตัวอักษร", row["text"], height=500)
            st.download_button("ดาวน์โหลด Item นี้ (.txt)", row["text"],
                               file_name=f"{d['company'][:30]}_{d['accession']}_item{pick}.txt")
    st.caption(f"ต้นฉบับ: {d['source']}")

with tab_cross:
    if items.empty:
        st.info("ยังไม่มี 10-K ที่แยก Item ได้")
    else:
        have = sorted(items["item"].unique(), key=ORDER.get)
        pick = st.selectbox("Item", have, format_func=item_label, index=have.index("1A") if "1A" in have else 0, key="xitem")
        sub = items[(items["item"] == pick)].sort_values(["company", "period"], ascending=[True, False])
        hide_ref = st.checkbox("ซ่อนส่วนที่เป็นแค่การอ้างอิง", True)
        if hide_ref:
            sub = sub[~sub["ref"]]
        st.caption(f"{len(sub)} ฉบับ · {sub['company'].nunique()} บริษัท")
        ev = st.dataframe(sub[["company", "form", "period", "chars"]], hide_index=True, on_select="rerun",
                          selection_mode="single-row", key="xtable",
                          column_config={"company": "บริษัท", "period": "งวด",
                                         "chars": st.column_config.ProgressColumn("ความยาว (ตัวอักษร)", format="%d",
                                                                                  min_value=0, max_value=int(sub["chars"].max() or 1))})
        if ev.selection.rows:
            row = sub.iloc[ev.selection.rows[0]]
            st.text_area(f"{row['company']} · {item_label(pick)} · {row['period']}", row["text"], height=460)
        else:
            st.caption("เลือกแถวเพื่ออ่าน")

with tab_cov:
    tk = docs[docs["form"].str.upper().str.startswith("10-K")]
    if "items_status" not in tk or tk["items_status"].isna().any():
        st.warning("บางฉบับดึงมาก่อนมีตัวแยก Item")
        if st.button("แยก Item ให้ทุกฉบับตอนนี้"):
            bot.resplit_all(s)
            st.rerun()
    if len(items):
        grid = items.assign(v=items["ref"].map({True: "→", False: "●"})).pivot_table(
            index=["company", "period"], columns="item", values="v", aggfunc="first").fillna("")
        grid = grid[sorted(grid.columns, key=ORDER.get)]
        st.caption("● มีเนื้อหา · → อ้างอิงที่อื่น · ว่าง = ไม่พบหัวข้อ")
        st.dataframe(grid, height=520)
    bad = tk[tk["items_status"] == "none"] if "items_status" in tk else tk.iloc[0:0]
    if len(bad):
        st.markdown("**แยกไม่ได้:** " + ", ".join(sorted(bad["company"].unique())))
        st.caption(STATUS_TH["none"])
