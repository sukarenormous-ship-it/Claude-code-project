import zipfile

import pytest
from test_shares import make_zip

from core.ingest import edgar_fetch as ef
from core.ingest.check_13f import check_zip, problems, render
from core.store import Store


def add_summary(buf, rows):
    with zipfile.ZipFile(buf, "a") as z:
        z.writestr("SUMMARYPAGE.tsv", "ACCESSION_NUMBER\tTABLEENTRYTOTAL\tTABLEVALUETOTAL\n"
                   + "".join(f"{a}\t{n}\t{v}\n" for a, n, v in rows))
    buf.seek(0)
    return buf


def sample(scale_of_last=1):
    subs = [(f"A{i}", "14-NOV-2025", "13F-HR", str(i + 1), "30-SEP-2025", f"Fund {i}", "") for i in range(8)]
    subs.append(("N1", "20-NOV-2025", "13F-HR/A", "99", "30-JUN-2025", "Other", "NEW HOLDINGS"))   # ไม่มีต้นฉบับ
    infos = []
    for i in range(8):
        k = scale_of_last if i == 7 else 1
        infos += [(f"A{i}", "APPLE", "037833100", 200_000 * k, 1000, "SH", ""),
                  (f"A{i}", "MSFT", "594918104", 400_000 * k, 1000, "SH", "")]
    infos += [("A0", "TSLA", "88160R101", 5000, 10, "SH", "Put"), ("A1", "BAD", "0", 7000, 10, "SH", ""),
              ("N1", "X", "111111111", 1, 1, "SH", "")]
    totals = {f"A{i}": [2, 600_000 * (scale_of_last if i == 7 else 1)] for i in range(8)}
    totals["A0"] = [3, 605_000]
    totals["A1"] = [3, 607_000]
    return add_summary(make_zip(subs, infos), [(a, *t) for a, t in totals.items()])


def test_every_row_is_accounted_for_and_totals_match():
    r = check_zip(sample())
    assert sum(r["reasons"].values()) == r["rows"] == 19
    assert r["reasons"] == {"ใช้": 16, "option (put/call)": 1, "CUSIP เสีย": 1, "ฉบับที่ถูกแทนที่หรือไม่ใช้": 1}
    assert r["additions_without_base"] == 1 and r["stored_rows"] == 16
    assert r["values"]["compared"] == 8 and r["values"]["value_ok"] == 1 and r["values"]["rows_ok"] == 1
    assert r["units"] == {"checked": 8, "thousands": 0, "other": 0}
    assert "ฉบับเพิ่มรายการที่ไม่มีต้นฉบับในไฟล์นี้ 1" in render(r)


def test_filing_reported_in_thousands_is_flagged():
    r = check_zip(sample(scale_of_last=0.001))
    assert r["units"]["thousands"] == 1


def test_wrong_totals_are_a_problem():
    subs = [("A", "14-NOV-2025", "13F-HR", "1", "30-SEP-2025", "F", "")]
    z = add_summary(make_zip(subs, [("A", "APPLE", "037833100", 5, 1, "SH", "")]), [("A", 9, 9000)])
    assert any("หน้าสรุป" in p for p in problems(check_zip(z)))


def test_dataset_links_are_newest_first_whatever_the_page_order():
    page = "".join(f'<a href="/f/{n}">x</a>' for n in
                   ("2023q4_form13f.zip", "01jun2025-31aug2025_form13f.zip", "01mar2026-31may2026_form13f.zip"))
    assert [x.rsplit("/", 1)[-1][:9] for x in ef.dataset_links(page, 9)] == ["01mar2026", "01jun2025", "2023q4_fo"]


def test_interrupted_download_leaves_no_complete_looking_file(tmp_path, monkeypatch):
    f = ef.Fetcher("A b@example.com", pause=0)

    def boom(url):
        raise OSError("หลุด")
    monkeypatch.setattr(f, "get", boom)
    with pytest.raises(OSError):
        f.save("u", tmp_path / "x.zip")
    assert not (tmp_path / "x.zip").exists()


def test_settings_roundtrip(tmp_path):
    s = Store(tmp_path)
    s.save_setting("watchlist", ["1"])
    s.save_setting("sec_contact", "A b@example.com")
    s.save_setting("sec_contact", None)
    assert Store(tmp_path).load_settings() == {"watchlist": ["1"]}


def test_sec_panel_downloads_checks_and_imports(tmp_path, monkeypatch):
    """กดปุ่มในหน้าอัปโหลดจริง โดยแทนเครือข่ายด้วยไฟล์จำลอง"""
    import io
    from streamlit.testing.v1 import AppTest
    monkeypatch.setenv("F2V_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("SEC_USER_AGENT", raising=False)
    asked = []

    def fake(url, ua, timeout=300):
        asked.append((url, ua))
        if url == ef.DATASETS_PAGE:
            return io.BytesIO(b'<a href="/files/01sep2025-30nov2025_form13f.zip">z</a>')
        return sample()
    monkeypatch.setattr(ef, "download", fake)
    at = AppTest.from_file("../views/upload.py", default_timeout=60).run()
    at.text_input[0].set_value("No Email")
    at.button[0].click().run()
    assert at.error and not asked                          # ไม่มีอีเมล: ไม่ส่งคำขอเลย
    at.text_input[0].set_value("Test Person t@example.com")
    at.button[0].click().run()
    assert not at.exception and not at.error
    assert all(u.startswith("https://www.sec.gov/") and ua == "Test Person t@example.com" for u, ua in asked)
    s = Store(tmp_path)
    h = s.load_holdings("us_13f")
    assert h["holder"].nunique() == 8 and h["shares"].notna().all()
    assert "sec_contact" not in s.load_settings()          # ไม่ได้ติ๊กให้จำ
    report = (tmp_path / "downloads" / "check_report.txt").read_text(encoding="utf-8")
    assert "t@example.com" not in report


def test_fetcher_sends_contact_and_explains_refusal():
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer
    seen = []

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            seen.append(self.headers["User-Agent"])
            self.send_response(403 if self.path == "/no" else 200)
            self.end_headers()
            self.wfile.write(b"ok")

        def log_message(self, *a):
            pass
    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        f = ef.Fetcher("Test Person t@example.com", pause=0)
        base = f"http://127.0.0.1:{srv.server_port}"
        assert f.get(base + "/yes") == b"ok" and seen == ["Test Person t@example.com"]
        with pytest.raises(ef.SecError, match="403"):
            f.get(base + "/no")
    finally:
        srv.shutdown()
