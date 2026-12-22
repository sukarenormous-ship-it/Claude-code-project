"""หน้าอัปโหลด: ลากวางได้หลายไฟล์พร้อมกัน ทุกชนิด แอปเดาชนิดไฟล์ ให้ตรวจ/แก้ แล้วบันทึกทีเดียว"""
import pandas as pd
import streamlit as st

from core.ingest.detect import KINDS
from core.ingest.importer import TARGET, parse_any, save_items
from views import sec_panel
from views.common import store

st.title("อัปโหลด")
sec_panel.render()
st.subheader("จากไฟล์ในเครื่อง")
st.caption(
    "ลากวางได้หลายไฟล์พร้อมกัน ทุกชนิดปนกันได้: 13F (.xml/.txt), zip รายไตรมาสของ SEC, 10-K (.htm/.txt/.pdf), "
    "56-1 One Report (.pdf/.txt), CSV ตะกร้าถือครอง, CSV ราคา, CSV ตาราง sector, CSV น้ำหนักดัชนี "
    "หรือ zip ที่รวมไฟล์เหล่านี้ไว้ · ไฟล์จำนวนมาก (หลายร้อยฉบับ) ใช้คำสั่ง "
    "`python -m core.ingest.importer <โฟลเดอร์>` จะเร็วกว่า")

if log := st.session_state.pop("saved_log", None):
    st.success("บันทึกแล้ว — 13F ดูได้ที่หน้า \"กองทุนของฉัน\" · ข้อมูลอื่นไปหน้า \"คลังข้อมูลและโมเดล\" เพื่อฝึกโมเดล")
    st.text("\n".join(log))

ups = st.file_uploader("เลือกไฟล์", accept_multiple_files=True, key=f"up_{st.session_state.get('up_round', 0)}")
if not ups:
    st.stop()

# ถอดครั้งเดียวต่อไฟล์ (เก็บตาม file_id) — หน้าจอรีเฟรชหรือกดบันทึกไม่ถอดซ้ำ
cache = st.session_state.setdefault("parsed", {})
todo = [u for u in ups if u.file_id not in cache]
if todo:
    bar = st.progress(0.0, text="กำลังถอดไฟล์…")
    for i, u in enumerate(todo):
        def page_progress(done, total, i=i):
            bar.progress((i + done / max(total, 1)) / len(todo), text=f"{u.name}: หน้า {done}/{total}")
        cache[u.file_id] = parse_any(u.name, u.getvalue(), progress=page_progress)
        bar.progress((i + 1) / len(todo), text=f"ถอดแล้ว {i + 1}/{len(todo)} ไฟล์")
    bar.empty()
live = {u.file_id for u in ups}
for k in [k for k in cache if k not in live]:
    del cache[k]
items = [it for u in ups for it in cache[u.file_id]]

FIELD_TH = {"entity": "ชื่อ", "period": "งวด"}


def _needs_th(it) -> str:
    return "ต้องกรอก " + ", ".join(FIELD_TH[n] for n in it.needs) if it.needs else ""


# ---- ตารางสรุปที่แก้ได้
rows = []
for i, it in enumerate(items):
    s = it.summary()
    rows.append({
        "i": i, "บันทึก": it.ready or bool(it.needs), "ไฟล์": s["ไฟล์"], "ชนิด": s["ชนิด"], "คลัง": it.market,
        "ผู้ถือ/บริษัท": it.entity, "งวด": it.period, "ขนาด": s["ขนาด"],
        "ตรวจ": ", ".join(FIELD_TH[g] for g in it.guessed if g in FIELD_TH),
        "หมายเหตุ": "; ".join(x for x in (s["หมายเหตุ"], _needs_th(it)) if x),
    })
table = pd.DataFrame(rows)
n_err = sum(bool(it.error) for it in items)
c1, c2, c3 = st.columns(3)
c1.metric("ไฟล์/รายการ", f"{len(items):,}")
c2.metric("พร้อมบันทึก", f"{sum(it.ready for it in items):,}")
c3.metric("ถอดไม่ได้", f"{n_err:,}")
st.caption("แก้ชื่อ งวด และคลังได้ในตาราง · ช่อง \"ตรวจ\" คือค่าที่เดามาจากชื่อไฟล์ ควรตรวจก่อนบันทึก · "
           "คลังของ CSV ตะกร้าและ CSV ราคาตั้งชื่อเองได้ (เช่น th_fund, crypto, set_px)")
edited = st.data_editor(
    table, hide_index=True, width="stretch", key="editor",
    disabled=["i", "ไฟล์", "ชนิด", "ขนาด", "ตรวจ", "หมายเหตุ"],
    column_order=["บันทึก", "ไฟล์", "ชนิด", "คลัง", "ผู้ถือ/บริษัท", "งวด", "ขนาด", "ตรวจ", "หมายเหตุ"],
    column_config={"บันทึก": st.column_config.CheckboxColumn(width="small"),
                   "หมายเหตุ": st.column_config.TextColumn(width="large")},
)
for _, r in edited.iterrows():
    it = items[int(r["i"])]
    it.market = str(r["คลัง"] or "").strip()
    it.entity = str(r["ผู้ถือ/บริษัท"] or "").strip()
    it.period = str(r["งวด"] or "").strip()

chosen = [items[int(r["i"])] for _, r in edited.iterrows() if r["บันทึก"]]
blocked = [it for it in chosen if not it.ready or (TARGET.get(it.kind) in ("holdings", "docs", "prices") and not it.market)]
if blocked:
    st.warning("ยังบันทึกไม่ได้: " + "; ".join(f"{it.name} ({it.error or _needs_th(it) or 'ต้องระบุคลัง'})"
                                             for it in blocked[:8]) + (" …" if len(blocked) > 8 else ""))

with st.expander("ดูข้อมูลที่ถอดได้ทีละไฟล์"):
    names = [f"{i + 1}. {it.name}" for i, it in enumerate(items)]
    pick = st.selectbox("ไฟล์", range(len(items)), format_func=lambda i: names[i])
    it = items[pick]
    st.caption(KINDS.get(it.kind, it.kind))
    raw = it.raw
    if isinstance(raw, pd.DataFrame):
        st.dataframe(raw.head(500), hide_index=True)
    elif isinstance(raw, tuple) and isinstance(raw[1], dict):
        meta, sections = raw
        st.json({k: v for k, v in meta.items() if not isinstance(v, (list, dict)) or v}, expanded=False)
        for k, v in sections.items():
            if v:
                st.markdown(f"**{k}** · {len(v):,} ตัวอักษร")
                st.text(v[:1200] + (" …" if len(v) > 1200 else ""))
    elif isinstance(raw, tuple):
        st.json(raw[0], expanded=False)
        st.dataframe(raw[1].head(500), hide_index=True)
    elif it.error:
        st.error(it.error)

ok = [it for it in chosen if it not in blocked]
if st.button(f"บันทึก {len(ok):,} รายการ", type="primary", disabled=not ok):
    with st.spinner("กำลังบันทึก…"):
        log = save_items(ok, store())
    st.session_state["saved_log"] = log
    st.session_state["up_round"] = st.session_state.get("up_round", 0) + 1  # ล้างช่องอัปโหลด
    st.session_state["parsed"] = {}
    st.rerun()
