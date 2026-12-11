import io
import zipfile

import pandas as pd

from core.ingest.detect import detect
from core.ingest.importer import main, parse_any, save_items
from core.store import Store
from test_core import INFO, PRIMARY
from test_text import _html, _submission
from test_thai import _text_report


def _zip(files: dict) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for k, v in files.items():
            z.writestr(k, v)
    return buf.getvalue()


def _sec_zip() -> bytes:
    return _zip({
        "SUBMISSION.tsv": "ACCESSION_NUMBER\tFILING_DATE\tSUBMISSIONTYPE\tCIK\tPERIODOFREPORT\n"
                          "A1\t10-FEB-2025\t13F-HR\t1\t31-DEC-2024\n",
        "COVERPAGE.tsv": "ACCESSION_NUMBER\tFILINGMANAGER_NAME\nA1\tAlpha\n",
        "INFOTABLE.tsv": "ACCESSION_NUMBER\tNAMEOFISSUER\tCUSIP\tVALUE\tPUTCALL\nA1\tAPPLE\t037833100\t5\t\n",
    })


FILES = {
    "info.xml": (INFO.encode(), "13f_single"),
    "full.txt": (f"<SEC-DOCUMENT><TYPE>13F-HR<XML>{PRIMARY}</XML><XML>{INFO}</XML>".encode(), "13f_single"),
    "q4.zip": (_sec_zip(), "13f_zip"),
    "acme-20240928.htm": (_html().encode(), "10k"),
    "acme.txt": (_submission(_html()).encode(), "10k"),
    "PTT-2567.txt": (_text_report().encode(), "561"),
    "funds.csv": ("กองทุน,หุ้น,สัดส่วน\nA,PTT,5\n".encode("cp874"), "baskets_csv"),
    "px.csv": (b"date,BTC,ETH\n2025-01-01,1,2\n", "prices_csv"),
    "px_long.csv": (b"Date,Symbol,Close\n2025-01-01,BTC,1\n", "prices_csv"),
    "sectors.csv": (b"ticker,sector\nPTT,Energy\n", "sectors_csv"),
    "set50.csv": (b"symbol,weight\nPTT,10\nKBANK,5\n", "benchmark_csv"),
    "notes.bin": (b"\x00\x01garbage", "unknown"),
}


def test_detect_every_kind():
    for name, (data, kind) in FILES.items():
        assert detect(name, data) == kind, name
    assert detect("bundle.zip", _zip({"a/info.xml": INFO, "b/px.csv": "date,A\n2025-01-01,1\n"})) == "zip_bundle"


def test_parse_any_summaries_and_needs():
    got = {n: parse_any(n, d)[0] for n, (d, _) in FILES.items()}
    assert got["info.xml"].needs == ["entity", "period"]  # information table ล้วนไม่มีชื่อและงวด
    assert got["full.txt"].ready and got["full.txt"].entity == "EXAMPLE CAPITAL LP"
    assert got["q4.zip"].ready and got["acme.txt"].ready
    assert got["PTT-2567.txt"].ready and "entity" not in got["PTT-2567.txt"].needs
    assert got["set50.csv"].entity == "set50"
    assert got["notes.bin"].error and not got["notes.bin"].ready
    for it in got.values():
        assert set(it.summary()) >= {"ไฟล์", "ชนิด", "ขนาด"}


def test_zip_bundle_expands_and_skips_macos_junk():
    data = _zip({"a/info.xml": INFO, "__MACOSX/a/._info.xml": "junk", "b/px.csv": "date,A\n2025-01-01,1\n"})
    items = parse_any("bundle.zip", data)
    assert sorted(i.kind for i in items) == ["13f_single", "prices_csv"]


def test_bad_zip_and_bad_csv_are_errors_not_exceptions():
    assert parse_any("x.zip", b"PK\x03\x04broken")[0].error
    assert parse_any("x.csv", b"holder,asset\n")[0].kind == "baskets_csv"


def test_save_items_all_targets(tmp_path):
    s = Store(tmp_path)
    items = [i for n, (d, _) in FILES.items() for i in parse_any(n, d)]
    info = next(i for i in items if i.name == "info.xml")
    info.entity, info.period = "my fund", "31/12/2567"
    log = save_items(items, s)
    assert any(l.startswith("ข้าม notes.bin") for l in log)
    h = s.load_holdings("us_13f")
    assert {"MY FUND", "EXAMPLE CAPITAL LP", "ALPHA"} <= set(h["holder"])
    assert set(h.loc[h["holder"] == "MY FUND", "period"]) == {"2024-12-31"}
    assert set(s.load_docs("us_10k")["entity"]) >= {"ACME"}
    assert len(s.load_docs("th_561")) >= 1
    assert set(s.load_prices("crypto")["asset"]) == {"BTC", "ETH"}
    assert s.load_sectors().set_index("asset").loc["PTT", "sector"] == "Energy"
    assert abs(s.load_benchmark("set50").sum() - 1) < 1e-9
    assert s.markets() == ["th_fund", "us_13f"]


def test_new_holdings_item_merges(tmp_path):
    s = Store(tmp_path)
    save_items(parse_any("full.txt", FILES["full.txt"][0]), s)
    amend = PRIMARY.replace("<periodOfReport>", "<submissionType>13F-HR/A</submissionType>"
                            "<amendmentType>NEW HOLDINGS</amendmentType><periodOfReport>")
    extra = INFO.replace("037833100", "88160R101").replace("594918104", "02079K305")
    it = parse_any("amend.txt", f"<XML>{amend}</XML><XML>{extra}</XML>".encode())[0]
    assert it.mode == "merge" and it.warnings
    save_items([it], s)
    assert s.load_holdings("us_13f")["asset"].nunique() == 4


def test_command_line_folder_import(tmp_path, capsys):
    src = tmp_path / "in"
    (src / "sub").mkdir(parents=True)
    for n, (d, _) in FILES.items():
        (src / "sub" / n).write_bytes(d)
    data = tmp_path / "data"
    assert main([str(src), "--data-dir", str(data), "--prices-market", "cc"]) == 0
    out = capsys.readouterr().out
    assert "ข้าม" in out and "info.xml" in out  # ไม่มีชื่อผู้ถือ: ข้ามและแจ้ง
    s = Store(data)
    assert s.price_markets() == ["cc"] and "us_10k" in s.doc_markets()
    assert not pd.isna(s.load_holdings("us_13f")["value"]).any()
