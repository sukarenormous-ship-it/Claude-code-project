"""ส่วน "ดึงจาก SEC" ในหน้าอัปโหลด: ดาวน์โหลด 13F รายไตรมาส ตรวจ แล้วนำเข้าคลังในปุ่มเดียว"""
import os
import urllib.error
import zipfile

import streamlit as st

from core.ingest import edgar_fetch
from core.ingest.check_13f import check_zip, problems, render as render_report
from core.ingest.edgar_bulk import parse_dataset_zip
from views.common import store

MARKET = "us_13f"


def _run(contact: str, quarters: int) -> None:
    s = store()
    folder = s.root / "downloads"
    reports, bad, error = [], [], ""
    with st.status("กำลังดาวน์โหลดจาก SEC…", expanded=True) as status:
        try:
            fetcher = edgar_fetch.Fetcher(edgar_fetch.user_agent(contact))
            files = edgar_fetch.fetch_13f_datasets(fetcher, quarters, folder, log=st.write)
            for i, p in enumerate(reversed(files), 1):      # เก่าก่อน ฉบับแก้ไขที่ยื่นทีหลังจะได้ทับของเดิม
                status.update(label=f"กำลังตรวจและนำเข้า {p.name} ({i}/{len(files)})")
                r = check_zip(p)
                reports.append(render_report(r))
                bad += [f"{p.name}: {x}" for x in problems(r)]
                n = s.add_holdings(parse_dataset_zip(p, MARKET))
                st.write(f"{p.name}: นำเข้า {n:,} พอร์ต")
            status.update(label=f"เสร็จ {len(files)} ไฟล์", state="complete", expanded=False)
        except (edgar_fetch.SecError, ValueError) as e:
            status.update(label="ดาวน์โหลดหรือนำเข้าไม่สำเร็จ", state="error")
            error = str(e)
        except (urllib.error.URLError, OSError) as e:
            status.update(label="ติดต่อ SEC ไม่ได้", state="error")
            error = f"ติดต่อ SEC ไม่ได้: {e}  ไฟล์ที่โหลดเสร็จแล้วยังอยู่ กดใหม่เพื่อทำต่อ"
        except zipfile.BadZipFile:
            p.unlink(missing_ok=True)       # ไม่งั้นกดใหม่จะเจอไฟล์เสียเดิมและไม่โหลดซ้ำ
            status.update(label="ไฟล์ที่ดาวน์โหลดเสีย", state="error")
            error = f"{p.name} ไม่ใช่ไฟล์ zip ที่สมบูรณ์ ลบออกแล้ว กดใหม่เพื่อโหลดอีกครั้ง"
    if error:                       # นอกกล่องสถานะ เพราะกล่องพับเองเมื่อจบ
        st.error(error)
    if reports:
        (folder / "check_report.txt").write_text("\n\n".join(reports), encoding="utf-8")
        st.session_state["sec_result"] = bad


def render() -> None:
    s = store()
    saved = s.load_settings().get("sec_contact", "") or os.environ.get("SEC_USER_AGENT", "")
    with st.expander("ดึง 13F ทั้งไตรมาสจาก SEC", expanded=MARKET not in s.markets()):
        st.caption("SEC บังคับให้ระบุชื่อและอีเมลผู้ติดต่อ แอปส่งให้ sec.gov เท่านั้น · "
                   "หนึ่งไตรมาสราว 100 MB ไฟล์ที่เคยโหลดแล้วไม่โหลดซ้ำ")
        with st.form("sec_fetch"):
            c1, c2 = st.columns([3, 1])
            contact = c1.text_input("ชื่อและอีเมล (อักษรอังกฤษ)", value=saved, placeholder="Somchai Jaidee you@example.com")
            quarters = c2.number_input("จำนวนชุดล่าสุด", 1, 12, 4, help="หนึ่งชุด = รายงานที่ยื่นในช่วง 3 เดือน "
                                       "ต้องมีอย่างน้อย 2 ไตรมาสจึงเห็นการซื้อขาย และ 3 ไตรมาสจึงทดสอบย้อนหลังได้")
            remember = st.checkbox("จำผู้ติดต่อไว้ในเครื่องนี้", value="sec_contact" in s.load_settings())
            go = st.form_submit_button("ดาวน์โหลดและนำเข้า", type="primary")
        if go:
            s.save_setting("sec_contact", contact.strip() if remember and contact.strip() else None)
            _run(contact, int(quarters))
        report = s.root / "downloads" / "check_report.txt"
        if report.exists():
            bad = st.session_state.get("sec_result")
            if bad:
                st.warning("ตัวตรวจพบสิ่งที่ควรดู:\n" + "\n".join(f"- {b}" for b in bad))
            elif bad == []:
                st.success("ตัวตรวจผ่านทุกไฟล์ — ไปหน้า \"กองทุนของฉัน\" ได้เลย")
            text = report.read_text(encoding="utf-8")
            st.download_button("ดาวน์โหลดรายงานตรวจไฟล์", text, "check_13f.txt")
            if st.toggle("แสดงรายงานตรวจไฟล์"):
                st.code(text, language=None)
