"""ทดสอบบอต SEC โดยไม่ต่อเน็ต: แทนที่ตัวเรียกเครือข่ายด้วย dict ของ url -> คำตอบ"""
import json

import pytest

from core.sec import bot, edgar
from core.sec import client as client_mod
from core.sec.client import SecClient, SecError, check_user_agent
from core.store import Store
from test_core import INFO, PRIMARY

UA = "Test Bot test@example.com"
CIK = 1234567
ACC = ["0000950123-26-000003", "0000950123-26-000002", "0000950123-26-000001"]


class FakeSec:
    def __init__(self, routes: dict):
        self.routes = routes
        self.calls: list[str] = []

    def __call__(self, url, headers):
        assert headers["User-Agent"] == UA
        self.calls.append(url)
        r = self.routes.get(url, (404, b""))
        if isinstance(r, list):  # ลำดับคำตอบ สำหรับทดสอบการลองใหม่
            r = r.pop(0) if len(r) > 1 else r[0]
        status, body = r
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        return status, body.encode() if isinstance(body, str) else body


def submission_txt(period: str) -> str:
    primary = PRIMARY.replace("12-31-2024", period)
    return f"<SEC-DOCUMENT>\n<DOCUMENT>\n<XML>\n{primary}\n</XML>\n</DOCUMENT>\n<DOCUMENT>\n<XML>\n{INFO}\n</XML>\n</DOCUMENT>"


@pytest.fixture
def sec(tmp_path, monkeypatch):
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: None)
    sub = {
        "name": "EXAMPLE CAPITAL LP", "tickers": [],
        "filings": {
            "recent": {
                "form": ["13F-HR", "10-K", "13F-HR/A", "13F-HR"],
                "accessionNumber": [ACC[0], "0000950123-26-000009", "0000950123-26-000008", ACC[1]],
                "filingDate": ["2026-11-14", "2026-10-01", "2026-09-01", "2026-08-14"],
                "reportDate": ["2026-09-30", "2026-06-30", "2026-06-30", "2026-06-30"],
                "primaryDocument": ["xslForm13F_X02/primary_doc.xml", "ex-10k.htm", "primary_doc.xml", "primary_doc.xml"],
            },
            "files": [{"name": f"CIK{CIK:010d}-submissions-001.json", "filingFrom": "2020-01-01", "filingTo": "2026-05-30"}],
        },
    }
    older = {"form": ["13F-HR"], "accessionNumber": [ACC[2]], "filingDate": ["2026-05-15"],
             "reportDate": ["2026-03-31"], "primaryDocument": ["primary_doc.xml"]}
    routes = {
        f"https://data.sec.gov/submissions/CIK{CIK:010d}.json": (200, sub),
        f"https://data.sec.gov/submissions/CIK{CIK:010d}-submissions-001.json": (200, older),
        "https://www.sec.gov/files/company_tickers.json": (200, {"0": {"cik_str": 320193, "ticker": "AAPL", "title": "Apple Inc."}}),
    }
    for acc, period in zip(ACC, ["09-30-2026", "06-30-2026", "03-31-2026"]):
        routes[f"{edgar.archive_dir(CIK, acc)}/{acc}.txt"] = (200, submission_txt(period))
    routes[f"{edgar.archive_dir(CIK, '0000950123-26-000009')}/ex-10k.htm"] = (200, TENK)
    fake = FakeSec(routes)
    store = Store(tmp_path)
    return SecClient(UA, cache_dir=store.sec_cache_dir, fetcher=fake), fake, store


TENK = """<?xml version="1.0"?><html xmlns:ix="http://www.xbrl.org/2013/inlineXBRL"><body>
<div style="display:none"><ix:header>HIDDEN XBRL CONTEXT</ix:header></div>
<p>FORM&#160;10-K</p><p>Item 1A.&nbsp;Risk Factors</p>
<table><tr><td>Total net sales</td><td>$</td><td>478,834</td><td></td><td>416,161</td></tr></table>
<script>var x = 1;</script></body></html>"""


def test_user_agent_required(monkeypatch):
    monkeypatch.delenv(client_mod.UA_ENV, raising=False)
    for bad in ["", "python-urllib", "someone@example.com"]:
        with pytest.raises(SecError):
            check_user_agent(bad)
    with pytest.raises(SecError):
        SecClient()
    monkeypatch.setenv(client_mod.UA_ENV, UA)
    assert SecClient().user_agent == UA


def test_retry_then_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(client_mod.time, "sleep", lambda s: None)
    url = "https://www.sec.gov/Archives/edgar/data/1/x.txt"
    fake = FakeSec({url: [(429, b""), (503, b""), (200, b"ok")]})
    c = SecClient(UA, cache_dir=tmp_path, fetcher=fake)
    assert c.get(url, ttl=None) == b"ok"
    assert c.get(url, ttl=None) == b"ok"  # ครั้งที่สองมาจาก cache
    assert len(fake.calls) == 3
    with pytest.raises(SecError, match="ไม่พบ"):
        c.get("https://www.sec.gov/missing")


def test_list_filings_filters_and_pages(sec):
    client, fake, _ = sec
    t = edgar.list_filings(client, CIK, ["13F-HR"])
    assert t["accession"].tolist() == ACC  # ไม่รวม 13F-HR/A และ 10-K, ต่อหน้าเก่าให้เอง
    assert t["company"].iloc[0] == "EXAMPLE CAPITAL LP"
    fake.calls.clear()
    t2 = edgar.list_filings(client, CIK, ["13F-HR"], limit=2)
    assert len(t2) == 2 and not any("submissions-001" in u for u in fake.calls)  # พอแล้วไม่เปิดหน้าเก่า


def test_fetch_13f_into_store(sec):
    client, _, store = sec
    rows = edgar.list_filings(client, CIK, ["13F-HR"], limit=1).to_dict("records")
    n = bot.save_13f(client, store, rows[0])
    h = store.load_holdings("us_13f")
    assert n == 2 and set(h["holder"]) == {"EXAMPLE CAPITAL LP"}
    assert set(h["period"]) == {"2026-09-30"}
    assert store.fetched("13f") == {ACC[0]}


def test_update_fetches_only_new(sec):
    client, fake, store = sec
    watch = {"managers": [{"who": str(CIK), "last": 2}], "companies": [{"who": str(CIK), "forms": ["10-K"]}]}
    c1 = bot.update(client, store, watch, echo=lambda *_: None)
    assert (c1["13f"], c1["documents"], c1["errors"]) == (2, 1, 0)
    archive_calls = sum("/Archives/" in u for u in fake.calls)
    c2 = bot.update(client, store, {**watch, "managers": [{"who": str(CIK), "last": 3}]}, echo=lambda *_: None)
    assert (c2["13f"], c2["documents"]) == (1, 0)  # ได้เฉพาะไตรมาสที่สามที่ยังไม่มี
    assert sum("/Archives/" in u for u in fake.calls) == archive_calls + 1
    assert sorted(store.load_holdings("us_13f")["period"].unique()) == ["2026-03-31", "2026-06-30", "2026-09-30"]


def test_document_text(sec):
    client, _, store = sec
    row = edgar.list_filings(client, CIK, ["10-K"]).to_dict("records")[0]
    rec = bot.save_document(client, store, row)
    text = open(rec["path"], encoding="utf-8").read()
    assert "HIDDEN" not in text and "var x" not in text
    assert "FORM 10-K" in text and "Item 1A. Risk Factors" in text
    assert "Total net sales | 478,834 | 416,161" in text


def test_dataset_links(tmp_path):
    page = ('<a href="/files/structureddata/data/form-13f-data-sets/01mar2026-31may2026_form13f.zip">x</a>'
            '<a href="https://www.sec.gov/files/x/01jun2026-31aug2026_form13f.zip">y</a>'
            '<a href="/files/structureddata/data/form-13f-data-sets/01mar2026-31may2026_form13f.zip">dup</a>'
            '<a href="/files/old/2023q4_form13f.zip">old</a>')
    c = SecClient(UA, cache_dir=tmp_path, fetcher=FakeSec({edgar.DATASETS_PAGE: (200, page)}))
    sets = edgar.list_13f_datasets(c)
    assert [s["name"] for s in sets] == ["01mar2026-31may2026", "01jun2026-31aug2026", "2023q4"]
    assert all(s["url"].startswith("https://www.sec.gov/files/") for s in sets)


def test_search_by_ticker_and_cik(sec):
    client, fake, _ = sec
    fake.routes["https://efts.sec.gov/LATEST/search-index?keysTyped=aapl"] = (200, {"hits": {"hits": [
        {"_id": "320193", "_source": {"entity": "Apple Inc. (AAPL)", "tickers": "AAPL"}},
        {"_id": "999", "_source": {"entity": "AAPL ETF TRUST"}}]}})
    hits = edgar.search(client, "aapl")
    assert hits[0]["cik"] == 320193 and [h["cik"] for h in hits] == [320193, 999]
    assert edgar.resolve(client, str(CIK))["name"] == "EXAMPLE CAPITAL LP"
