"""จำนวนหุ้น, CIK และวันที่ยื่นของ 13F: ตั้งแต่ตัวถอดไฟล์จนถึงคลัง"""
import io
import zipfile

import numpy as np
import pandas as pd

from core.corpus import normalize_holdings
from core.ingest.edgar_bulk import parse_dataset_zip
from core.ingest.sec_13f import parse_13f, to_holdings
from core.store import Store


def make_zip(subs, infos):
    """subs = (accession, filed, form, cik, period, ชื่อ, ชนิดฉบับแก้ไข)  infos = (accession, ชื่อหุ้น, cusip, value, shares, SH/PRN, putcall)"""
    buf = io.BytesIO()
    tsv = lambda cols, rows: pd.DataFrame(rows, columns=cols).to_csv(sep="\t", index=False)  # noqa: E731
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("SUBMISSION.tsv", tsv(["ACCESSION_NUMBER", "FILING_DATE", "SUBMISSIONTYPE", "CIK", "PERIODOFREPORT"],
                                         [s[:5] for s in subs]))
        z.writestr("COVERPAGE.tsv", tsv(["ACCESSION_NUMBER", "FILINGMANAGER_NAME", "AMENDMENTTYPE"],
                                        [(s[0], s[5], s[6]) for s in subs]))
        z.writestr("INFOTABLE.tsv", tsv(["ACCESSION_NUMBER", "NAMEOFISSUER", "CUSIP", "VALUE", "SSHPRNAMT", "SSHPRNAMTTYPE",
                                         "PUTCALL", "TITLEOFCLASS"], [(*i, "COM") for i in infos]))
    buf.seek(0)
    return buf


def test_zip_keeps_shares_cik_filed():
    df = parse_dataset_zip(make_zip(
        [("A", "14-NOV-2025", "13F-HR", "0000123", "30-SEP-2025", "Alpha", "")],
        [("A", "APPLE", "037833100", "100", "1,000", "SH", ""), ("A", "APPLE", "037833100", "50", "500", "SH", ""),
         ("A", "BOND", "111111111", "70", "70000", "PRN", ""), ("A", "MSFT", "594918104", "10", "9", "SH", "Put")]))
    t = df.set_index("asset")
    assert t.loc["037833100", "shares"] == 1500 and t.loc["037833100", "value"] == 150     # แถวซ้ำรวมกัน
    assert np.isnan(t.loc["111111111", "shares"])                                          # เงินต้นหุ้นกู้ไม่ใช่จำนวนหุ้น
    assert "594918104" not in t.index
    assert set(t["cik"]) == {"123"} and set(t["filed"]) == {"2025-11-14"}


def test_partly_unknown_shares_are_unknown():
    df = normalize_holdings(pd.DataFrame({"holder": "H", "period": "2025-09-30", "asset": ["A", "A", "B"],
                                          "value": [1, 1, 1], "shares": [10, None, 5]}), "m").set_index("asset")
    assert np.isnan(df.loc["A", "shares"]) and df.loc["B", "shares"] == 5


def test_single_filing_shares_and_cik():
    info = ("<informationTable><infoTable><nameOfIssuer>APPLE</nameOfIssuer><cusip>037833100</cusip><value>5</value>"
            "<shrsOrPrnAmt><sshPrnamt>1,200</sshPrnamt><sshPrnamtType>SH</sshPrnamtType></shrsOrPrnAmt>"
            "</infoTable></informationTable>")
    primary = ("<edgarSubmission><headerData><filerInfo><filer><credentials><cik>0001067983</cik></credentials></filer>"
               "<periodOfReport>09-30-2025</periodOfReport></filerInfo></headerData><formData><coverPage><filingManager>"
               "<name>Example</name></filingManager></coverPage></formData></edgarSubmission>")
    body = f"<XML>{primary}</XML><XML>{info}</XML>"
    header = "FILED AS OF DATE: 20251114\nCENTRAL INDEX KEY:\t\t\t0001067983\n"
    for txt in (body, header + body):
        meta, raw = parse_13f(txt)
        h = to_holdings(meta, raw)
        assert meta["cik"] == "1067983" and h["cik"].tolist() == ["1067983"] and h["shares"].tolist() == [1200]
    assert h["filed"].tolist() == ["2025-11-14"]


def _h(holder, period, cik, filed, shares=10.0, asset="A"):
    return normalize_holdings(pd.DataFrame([{"holder": holder, "period": period, "asset": asset, "value": 1.0,
                                             "shares": shares, "cik": cik, "filed": filed}]), "us")


def test_renamed_fund_stays_one_holder(tmp_path):
    s = Store(tmp_path)
    s.add_holdings(_h("OLD NAME", "2025-06-30", "7", "2025-08-14"))
    s.add_holdings(_h("NEW NAME", "2025-09-30", "7", "2025-11-14"))
    assert set(s.load_holdings("us")["holder"]) == {"NEW NAME"}
    # นำเข้างวดเก่าซ้ำหลังเปลี่ยนชื่อ: แทนที่ ไม่เพิ่มเป็นตะกร้าที่สาม
    s.add_holdings(_h("OLD NAME", "2025-06-30", "7", "2025-08-14", shares=11))
    h = s.load_holdings("us")
    assert len(h) == 2 and set(h["holder"]) == {"NEW NAME"} and 11 in h["shares"].tolist()


def test_same_name_different_cik_across_files(tmp_path):
    s = Store(tmp_path)
    s.add_holdings(_h("SAME", "2025-06-30", "1", "2025-08-14"))
    s.add_holdings(_h("SAME", "2025-06-30", "2", "2025-08-14"))
    assert set(s.load_holdings("us")["holder"]) == {"SAME [CIK 1]", "SAME [CIK 2]"}


def test_older_filing_does_not_replace_newer(tmp_path):
    s = Store(tmp_path)
    s.add_holdings(_h("F", "2025-06-30", "1", "2025-10-01", shares=99))     # ฉบับแก้ไข
    assert s.add_holdings(_h("F", "2025-06-30", "1", "2025-08-14")) == 0     # ต้นฉบับ นำเข้าทีหลัง
    assert s.load_holdings("us")["shares"].tolist() == [99]


def test_original_imported_after_its_additions_is_kept(tmp_path):
    s = Store(tmp_path)
    s.add_holdings(_h("F", "2025-06-30", "1", "2025-10-01", asset="NEW"), mode="merge")
    s.add_holdings(_h("F", "2025-06-30", "1", "2025-08-14", asset="BASE"))
    assert "BASE" in s.load_holdings("us")["asset"].tolist()


def test_store_without_shares_still_opens(tmp_path):
    s = Store(tmp_path)
    s.add_holdings(normalize_holdings(pd.DataFrame({"holder": ["F"], "period": ["2025-06-30"], "asset": ["A"],
                                                    "value": [1.0]}), "us"))
    s.add_holdings(_h("G", "2025-06-30", "1", "2025-08-14"))
    h = s.load_holdings("us").set_index("holder")
    assert np.isnan(h.loc["F", "shares"]) and h.loc["F", "cik"] == "" and h.loc["G", "shares"] == 10
