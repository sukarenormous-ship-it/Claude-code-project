"""13F filings from EDGAR can include several amendments for the same report period."""

import pytest

from core.ingest.edgar_fetch import pick_filings
from core.ingest.importer import main, parse_any, save_items
from core.store import Store


def test_pick_13f_counts_periods_and_keeps_every_distinct_accession():
    # A late amendment for an older period must not consume a slot in --last.
    recent = {
        "form": ["13F-HR/A", "13F-HR", "13F-HR/A", "13F-HR/A", "13F-HR/A", "13F-HR"],
        "accessionNumber": ["old-add", "base", "add2", "add1", "add2", "old"],
        "primaryDocument": ["primary_doc.xml"] * 6,
        "reportDate": ["2024-09-30"] + ["2024-12-31"] * 4 + ["2024-09-30"],
        "filingDate": ["2025-04-01", "2025-02-01", "2025-03-01", "2025-02-10", "2025-03-01", "2024-11-01"],
    }
    sub = {"filings": {"recent": recent}}
    forms = ("13F-HR", "13F-HR/A")
    one = pick_filings(sub, forms, 1)
    assert sorted(f["accession"] for f in one) == ["add1", "add2", "base"]
    assert {f["accession"] for f in pick_filings(sub, forms, 2)} == {"base", "add1", "add2", "old", "old-add"}


def _filing(asset, filed, amendment="", number=None, time="100000"):
    form = "13F-HR/A" if amendment else "13F-HR"
    number_tag = f"<amendmentNo>{number}</amendmentNo>" if number is not None else ""
    return f"""<SEC-DOCUMENT>
<ACCEPTANCE-DATETIME>{filed}{time}
FILED AS OF DATE: {filed}
<XML><edgarSubmission>
<submissionType>{form}</submissionType><periodOfReport>12-31-2024</periodOfReport>
<filingManager><name>Example Capital</name></filingManager>
{number_tag}<amendmentType>{amendment}</amendmentType>
</edgarSubmission></XML>
<XML><informationTable><infoTable><cusip>{asset}</cusip><value>100</value>
</infoTable></informationTable></XML>""".encode()


@pytest.mark.parametrize("via_cli", [False, True])
def test_13f_out_of_order_import(tmp_path, via_cli):
    # The restatement supersedes both the original and the first addition. The
    # two later additions must survive, including the one filed on the same day.
    submissions = [
        _filing("000000005", "20250302", "NEW HOLDINGS", 4),
        _filing("000000004", "20250301", "NEW HOLDINGS", 3),
        _filing("000000003", "20250301", "RESTATEMENT", 2),
        _filing("000000002", "20250215", "NEW HOLDINGS", 1),
        _filing("000000001", "20250210"),
    ]
    store = Store(tmp_path / "data")
    if via_cli:
        src = tmp_path / "filings"
        src.mkdir()
        for i, data in enumerate(submissions):
            (src / f"{i}.txt").write_bytes(data)
        assert main([str(src), "--data-dir", str(store.root)]) == 0
    else:
        save_items([parse_any(f"{i}.txt", data)[0] for i, data in enumerate(submissions)], store)
    assert sorted(store.load_holdings("us_13f")["asset"]) == ["000000003", "000000004", "000000005"]


def test_same_day_amendments_can_use_acceptance_time(tmp_path):
    store = Store(tmp_path)
    late = _filing("000000002", "20250301", "NEW HOLDINGS", time="124500")
    early = _filing("000000001", "20250301", "RESTATEMENT", time="094500")
    save_items(parse_any("late.txt", late) + parse_any("early.txt", early), store)
    assert sorted(store.load_holdings("us_13f")["asset"]) == ["000000001", "000000002"]
