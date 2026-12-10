import io
import math

import numpy as np
import pandas as pd
import pytest

from core import text
from core.ingest.sec_10k import MIN_SECTION_CHARS, find_sections, parse_10k, to_docs


# ---- 10-K สังเคราะห์ ----------------------------------------------------
def _body(mark: str, n: int = 12) -> str:
    return "".join(f"<p>{mark} paragraph {i} describes the company and\nits operations in detail.</p>\n" for i in range(n))


HIDDEN = """<div style="display:none"><ix:header><ix:hidden>
<ix:nonNumeric name="dei:EntityCentralIndexKey" contextRef="c1">0000123456</ix:nonNumeric>
</ix:hidden><ix:resources><xbrli:context id="c1">HIDDENJUNK</xbrli:context></ix:resources></ix:header></div>"""

COVER_DEI = """<div>FORM 10-K</div>
<div>For the fiscal year ended <ix:nonNumeric name="dei:DocumentPeriodEndDate" contextRef="c1">September&nbsp;28, 2024</ix:nonNumeric></div>
<div><ix:nonNumeric name="dei:EntityRegistrantName" contextRef="c1">Acme Widgets Inc.</ix:nonNumeric></div>
<div>(Exact name of registrant as specified in its charter)</div>
<div>Trading symbol: <ix:nonNumeric name="dei:TradingSymbol" contextRef="c1">acme</ix:nonNumeric></div>"""

COVER_PLAIN = """<div>FORM 10-K</div><div>For the fiscal year ended September&nbsp;28, 2024</div>
<div>Acme Widgets Inc.</div><div>(Exact name of registrant as specified in its charter)</div>"""

TOC = """<div>TABLE OF CONTENTS</div><table>
<tr><td>Item 1.</td><td>Business</td><td>3</td></tr>
<tr><td>Item 1A.</td><td>Risk Factors</td><td>9</td></tr>
<tr><td>Item 1B.</td><td>Unresolved Staff Comments</td><td>20</td></tr>
<tr><td>Item 7.</td><td>Management’s Discussion and Analysis of Financial Condition and Results of Operations</td><td>25</td></tr>
<tr><td>Item 7A.</td><td>Quantitative and Qualitative Disclosures About Market Risk</td><td>40</td></tr>
<tr><td>Item 8.</td><td>Financial Statements and Supplementary Data</td><td>42</td></tr>
</table>"""

NUM_TABLE = """<table><tr><td>Net sales</td><td>391,035</td><td>383,285</td><td>394,328</td></tr>
<tr><td>Cost of sales</td><td>210,352</td><td>214,137</td><td>223,546</td></tr></table>"""

BODY = f"""<div>PART I</div>
<p><b>Item</b><b>&nbsp;1.</b> <b>Business</b></p>
<p>Firstbiz sentence. As discussed in Part I, Item 1A. Risk Factors and in Item 7, demand varies.</p>
{_body("BUSINESSMARK")}
<div>12</div><div><a href="#toc">Table of Contents</a></div>
<div>ITEM 1A.</div><div>RISK FACTORS</div><!-- หัวข้อแยกสองบล็อก -->
{_body("RISKMARK")}
<p>Item 1B. Unresolved Staff Comments</p><p>None.</p>
<div>PART II</div>
<table><tr><td>Item&nbsp;7&nbsp;—</td><td>Management’s Discussion and Analysis of Financial Condition and Results of Operations</td></tr></table>
<p>Firstmda sentence. Net sales were $<ix:nonFraction name="us-gaap:Revenues" contextRef="c1">1,234</ix:nonFraction> million.</p>
{NUM_TABLE}
<p>Item 8 of this Form 10-K contains the audited statements CROSSREFMARK.</p>
{_body("MDAMARK")}
<p>Item 7A. Quantitative and Qualitative Disclosures About Market Risk</p>
{_body("MARKETRISKMARK", 3)}
<p>Item 8. Financial Statements and Supplementary Data</p>
{_body("FINSTATMARK", 3)}"""


def _html(cover: str = COVER_DEI, hidden: str = HIDDEN) -> str:
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<html xmlns:ix="http://www.xbrl.org/2013/inlineXBRL">'
            f"<head><title>acme-20240928</title><style>p {{color: red}}</style></head><body>{hidden}{cover}{TOC}{BODY}</body></html>")


def _submission(doc_text: str, doc_type: str = "10-K") -> str:
    return f"""<SEC-DOCUMENT>0000123456-24-000001.txt : 20241101
<SEC-HEADER>0000123456-24-000001.hdr.sgml : 20241101
CONFORMED SUBMISSION TYPE:\t{doc_type}
CONFORMED PERIOD OF REPORT:\t20240928
FILER:
\tCOMPANY DATA:
\t\tCOMPANY CONFORMED NAME:\t\t\tACME WIDGETS INC
\t\tCENTRAL INDEX KEY:\t\t\t0000123456
\t\tFISCAL YEAR END:\t\t\t0928
</SEC-HEADER>
<DOCUMENT>
<TYPE>EX-21.1
<SEQUENCE>2
<TEXT>
<html><body><p>Item 1. Business</p>{_body("EXHIBITMARK", 30)}</body></html>
</TEXT>
</DOCUMENT>
<DOCUMENT>
<TYPE>{doc_type}
<SEQUENCE>1
<FILENAME>acme-20240928.htm
<TEXT>
{doc_text}
</TEXT>
</DOCUMENT>
</SEC-DOCUMENT>
"""


def _check_sections(sec: dict) -> None:
    assert sec["item1"].startswith("Firstbiz sentence.")  # ตัดชื่อหัวข้อออกแล้ว
    assert "BUSINESSMARK paragraph 11" in sec["item1"] and "RISKMARK" not in sec["item1"]
    assert "Item 1A. Risk Factors and in Item 7, demand" in sec["item1"]  # การอ้างอิงกลางย่อหน้าไม่ตัดหัวข้อ
    assert sec["item1a"].startswith("RISKMARK paragraph 0")
    assert "RISKMARK paragraph 11" in sec["item1a"] and "Unresolved" not in sec["item1a"]
    assert sec["item7"].startswith("Firstmda sentence.")
    assert "CROSSREFMARK" in sec["item7"] and "MDAMARK paragraph 11" in sec["item7"]  # "Item 8 of this…" ไม่ใช่หัวข้อ
    assert "MARKETRISKMARK" not in sec["item7"] and "FINSTATMARK" not in sec["item7"]
    for mark in ("BUSINESSMARK", "RISKMARK", "MDAMARK", "FINSTATMARK"):
        assert mark in sec["full"]


def test_10k_inline_xbrl_html():
    meta, sec = parse_10k(_html().encode(), "acme-20240928.htm")
    assert meta == {"company": "Acme Widgets Inc.", "period": "2024-09-28", "cik": "0000123456",
                    "ticker": "ACME", "form": "", "source": "html", "guessed": []}
    _check_sections(sec)
    assert set(sec) == {"item1", "item1a", "item7", "full"}
    assert "HIDDENJUNK" not in sec["full"] and "color: red" not in sec["full"]  # ix:header และ style ถูกตัด
    assert "Net sales were $1,234 million." in sec["item7"]  # แท็ก ix: ถูกลอก ข้อความยังอยู่
    assert "\xa0" not in sec["full"] and "and\nits" not in sec["full"]  # &nbsp; และขึ้นบรรทัดในซอร์สเป็นช่องว่าง
    assert "391,035" not in sec["full"]  # ตารางตัวเลขถูกตัด แต่ตารางสารบัญและตารางหัวข้อยังอยู่
    assert "391,035" in parse_10k(_html(), drop_numeric_tables=False)[1]["item7"]
    assert not any(ln.strip() in ("12", "Table of Contents") for ln in sec["full"].split("\n"))


def test_10k_meta_fallbacks():
    # ไม่มี dei: — ชื่อบริษัทและงวดมาจากหน้าปก ticker เดาจากชื่อไฟล์แบบ EDGAR
    meta, sec = parse_10k(_html(COVER_PLAIN, ""), "acme-20240928.htm")
    assert (meta["company"], meta["period"], meta["ticker"], meta["cik"]) == ("Acme Widgets Inc.", "2024-09-28", "ACME", "")
    assert meta["guessed"] == ["ticker"]
    _check_sections(sec)
    meta, _ = parse_10k(_html("", ""), "annual_report.html")
    assert (meta["company"], meta["period"], meta["ticker"], meta["cik"], meta["guessed"]) == ("", "", "", "", [])
    meta, _ = parse_10k(_html("", ""), "acme-20240928.htm")
    assert meta["period"] == "2024-09-28" and meta["guessed"] == ["ticker", "period"]


def test_10k_full_submission_txt():
    meta, sec = parse_10k(_submission(_html()).encode(), "0000123456-24-000001.txt")
    assert meta == {"company": "ACME WIDGETS INC", "period": "2024-09-28", "cik": "0000123456",
                    "ticker": "ACME", "form": "10-K", "source": "submission", "guessed": []}
    _check_sections(sec)
    assert "EXHIBITMARK" not in sec["full"]  # เอกสารแนบไม่ถูกนำมาใช้ แม้จะมาก่อนและยาวกว่า
    with pytest.raises(ValueError, match="10-K"):
        parse_10k(_submission(_html(), doc_type="13F-HR"), "x.txt")


def test_10k_plain_text_submission():
    lines = lambda mark, n=12: "\n".join(f"{mark} line {i} of plain text describing the business." for i in range(n))
    plain = (f"<PAGE>\n   TABLE OF CONTENTS\nITEM 1.  BUSINESS ........ 3\nITEM 1A. RISK FACTORS ........ 9\n"
             f"ITEM 2.  PROPERTIES ........ 20\n\n                 PART I\n   ITEM 1.  BUSINESS\n\n{lines('BIZ')}\n"
             f"   ITEM 1A. RISK FACTORS\n{lines('RISK')}\n   ITEM 2.  PROPERTIES\n{lines('PROP', 3)}\n")
    meta, sec = parse_10k(_submission(plain, doc_type="10-K405"), "old.txt")
    assert meta["source"] == "submission" and meta["form"] == "10-K405"
    assert sec["item1"].startswith("BIZ line 0") and "RISK line" not in sec["item1"]
    assert sec["item1a"].startswith("RISK line 0") and "PROP line" not in sec["item1a"]
    assert sec["item7"] == ""  # ไม่มี Item 7 ในไฟล์


def test_10k_toc_only_gives_empty_sections():
    # มีแต่สารบัญ (เนื้อหาไม่ใช้คำว่า Item) — ต้องได้สตริงว่าง ไม่ใช่บรรทัดสารบัญ
    meta, sec = parse_10k(f"<html><body>{TOC}{_body('NOHEADINGS', 20)}</body></html>", "x.htm")
    assert sec["item1"] == "" and sec["item1a"] == "" and len(sec["full"]) > MIN_SECTION_CHARS
    docs = to_docs({**meta, "ticker": "X", "period": "2024-12-31"}, sec)
    assert list(docs["section"]) == ["full"]  # หาหัวข้อย่อยไม่เจอเลย จึงเก็บทั้งฉบับแทน
    assert find_sections("Item 7. Management's Discussion and Analysis\nshort") == {"item1": "", "item1a": "", "item7": ""}


def test_10k_pdf():
    canvas = pytest.importorskip("reportlab.pdfgen.canvas")
    pages = [
        ["FORM 10-K", "For the fiscal year ended December 31, 2023", "Acme Widgets Inc.",
         "(Exact name of registrant as specified in its charter)", "TABLE OF CONTENTS",
         "Item 1. Business 2", "Item 1A. Risk Factors 3", "Item 7. Management's Discussion and Analysis 4", "1"],
        ["Item 1. Business"] + [f"BUSINESSMARK line {i} describes the company in detail." for i in range(20)] + ["2"],
        ["Item 1A. Risk Factors"] + [f"RISKMARK line {i} describes a risk in detail." for i in range(20)] + ["3"],
        ["Item 7. Management's Discussion and Analysis of Financial Condition"] +
        [f"MDAMARK line {i} discusses results in detail." for i in range(20)] + ["Item 8. Financial Statements", "4"],
    ]
    buf = io.BytesIO()
    c = canvas.Canvas(buf)
    for page in pages:
        for i, line in enumerate(page):
            c.drawString(72, 760 - 18 * i, line)
        c.showPage()
    c.save()
    meta, sec = parse_10k(buf.getvalue(), "acme_2023.pdf")
    assert (meta["source"], meta["company"], meta["period"]) == ("pdf", "Acme Widgets Inc.", "2023-12-31")
    assert sec["item1"].startswith("BUSINESSMARK line 0") and "RISKMARK" not in sec["item1"]
    assert "RISKMARK line 19" in sec["item1a"] and "MDAMARK" not in sec["item1a"]
    assert "MDAMARK line 19" in sec["item7"] and "Financial Statements" not in sec["item7"]


@pytest.mark.parametrize("heading", [
    "Item 1A. Risk Factors", "ITEM 1A.", "ITEM 1A — RISK FACTORS", "Item 1A: Risk Factors", "Item 1A – Risk Factors",
    "Item 1A Risk Factors", "Item 1A.\nRisk Factors", "Item\n1A. Risk Factors", "Part I, Item 1A. Risk Factors",
    "Items 1A and 1B. Risk Factors and Unresolved Staff Comments",
])
def test_heading_variants(heading):
    txt = ("Item 1. Business 3\nItem 1A. Risk Factors 9\nItem 2. Properties 20\n"  # สารบัญ
           "Item 1. Business\n" + "Bizbody text here. " * 40 + "\n" + heading + "\n" + "Riskbody text here. " * 40
           + "\nItem 2. Properties\nNone.")
    sec = find_sections(txt)
    assert sec["item1"].startswith("Bizbody") and "Riskbody" not in sec["item1"]
    assert sec["item1a"].endswith("Riskbody text here.") and "Bizbody" not in sec["item1a"] and "None." not in sec["item1a"]


@pytest.mark.parametrize("line", [
    "Item 1A of this report describes the risks", "Item 5.02 Departure of Directors", "Item 601 of Regulation S-K",
    "Item 7, including the liquidity discussion, is relevant",
])
def test_cross_references_are_not_headings(line):
    txt = ("Item 1. Business\n" + "Bizbody text here. " * 40 + "\n" + line + " TAILMARK\n" + "More bizbody. " * 40
           + "\nItem 1A. Risk Factors\n" + "Riskbody text here. " * 40 + "\nItem 2. Properties\nNone.")
    sec = find_sections(txt)
    assert "TAILMARK" in sec["item1"] and sec["item1"].endswith("More bizbody.") and sec["item1a"].startswith("Riskbody")


def test_unclosed_inline_tags_do_not_truncate():
    # ไฟล์รุ่นเก่า: <font>/<b> เปิดแล้วไม่ปิดหลายพันครั้ง — ข้อความต้องครบ; ถ้าบล็อกซ้อนลึกเกินต้องแจ้ง ไม่ใช่คืนข้อความไม่ครบ
    deep = "".join(f"<FONT size=2><b>Para {i} text. " for i in range(5000))
    _, sec = parse_10k(f"<html><body>{deep}<p>Item 1. Business</p>{_body('BUSINESSMARK', 12)}</body></html>", "old.htm")
    assert "Para 4999 text." in sec["full"] and "BUSINESSMARK paragraph 11" in sec["item1"]
    with pytest.raises(ValueError, match="ลึกเกิน"):
        parse_10k("<html><body>" + "<div>x " * 5000 + "</body></html>", "bad.htm")


def test_to_docs():
    meta, sec = parse_10k(_html(), "acme-20240928.htm")
    docs = to_docs(meta, sec)
    assert list(docs.columns) == text.DOC_COLS
    assert list(docs["section"]) == ["item1", "item1a", "item7"]
    assert set(docs["entity"]) == {"ACME"} and set(docs["period"]) == {"2024-09-28"} and set(docs["market"]) == {"us_10k"}
    assert list(to_docs(meta, sec, entity="Acme", include_full=True)["section"])[-1] == "full"


# ---- ตัดคำ --------------------------------------------------------------
def test_sentences_and_tokens():
    s = text.sentences("The U.S. Securities and Exchange Commission’s rules apply. We hedge long-term COVID-19 risk "
                       "in 2024; Net sales rose 5% to $1,234 million!\nSupply chain costs (see Item 1A) fell.")
    assert s == [["the", "securities", "and", "exchange", "commission", "rules", "apply"],
                 ["we", "hedge", "long-term", "covid-19", "risk", "in"],
                 ["net", "sales", "rose", "to", "million"],
                 ["supply", "chain", "costs", "see", "item", "1a", "fell"]]
    assert text.sentences("12 345. 2024!") == []
    assert text.tokens("Supply chain and supply risk.", ["supply_chain"]) == ["supply_chain", "and", "supply", "risk"]
    assert text.tokens("Supply chain.") == ["supply", "chain"]


def test_normalize_docs():
    raw = pd.DataFrame({"entity": ["A", "A", "B", ""], "period": ["p1", "p1", "p1", "p1"],
                        "text": [" old ", "new", "", "x"]})
    docs = text.normalize_docs(raw, "m")
    assert list(docs.columns) == text.DOC_COLS and len(docs) == 1
    assert docs.iloc[0].to_dict() == {"market": "m", "entity": "A", "period": "p1", "section": "full", "text": "new"}


# ---- คลังสังเคราะห์: เอกสารแต่ละฉบับมาจากหัวเรื่องเดียว คำของหัวเรื่องไม่ซ้ำกัน -----
TOPICS = ["bank", "chip", "drug", "ship", "farm"]
COMMON = ["the", "of", "and", "to", "in", "our", "we", "may", "that", "could"]


def _topic_words(topic: str, n: int = 30) -> list[str]:
    return [f"{topic}{chr(97 + i // 26)}{chr(97 + i % 26)}" for i in range(n)]


def _doc_text(rng, topic: str, n_sent: int = 40) -> str:
    out = []
    for _ in range(n_sent):
        words = list(rng.permutation(list(rng.choice(_topic_words(topic), 8)) + list(rng.choice(COMMON, 6))))
        if rng.random() < 0.5:
            words += ["supply", "chain"]  # วลีที่ปรากฏคู่กันเสมอ ในทุกหัวเรื่อง
        out.append(" ".join(words).capitalize() + ".")
    return " ".join(out)


def _corpus(n_docs: int = 60, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = [{"entity": f"{TOPICS[d % 5].upper()}{d:02d}", "period": "2024-12-31", "section": "item1a",
             "text": _doc_text(rng, TOPICS[d % 5])} for d in range(n_docs)]
    return text.normalize_docs(pd.DataFrame(rows), "synthetic")


@pytest.fixture(scope="module")
def trained():
    docs = _corpus()
    with pytest.warns(UserWarning, match="น้อยกว่าเกณฑ์ขั้นต่ำ"):  # คลังสังเคราะห์เล็กกว่าเกณฑ์ ต้องเตือนเสมอ
        kv = text.train_text2vec(docs, dim=32, epochs=20, min_count=2, window=5, workers=1, seed=1)
    return docs, kv


def test_corpus_stats_warns_on_small_corpus(monkeypatch):
    docs = _corpus(10)
    st = text.corpus_stats(docs, min_count=2)
    assert st["docs"] == st["filings"] == st["entities"] == 10 and st["sentences"] == 400
    assert st["tokens"] == sum(len(text.tokens(t)) for t in docs["text"])
    assert st["vocab"] == st["vocab_kept"] == 5 * 30 + len(COMMON) + 2
    assert not st["ok"] and "10 ฉบับ" in st["warning"]
    assert (st["min_filings"], st["min_tokens"]) == (text.WARN_MIN_FILINGS, text.WARN_MIN_TOKENS)
    # ฉบับเดียวต้องโดนเตือนเสมอ
    assert not text.corpus_stats(docs.head(1))["ok"]
    monkeypatch.setattr(text, "WARN_MIN_FILINGS", 5)
    monkeypatch.setattr(text, "WARN_MIN_TOKENS", 1000)
    st = text.corpus_stats(docs)
    assert st["ok"] and st["warning"] == ""


@pytest.mark.filterwarnings("ignore::UserWarning")
def test_text2vec_recovers_planted_topics(trained):
    docs, kv = trained
    hits = total = 0
    for topic in TOPICS:
        for w in _topic_words(topic):
            for other, _ in kv.most_similar(w, topn=5):
                hits += other.startswith(topic)
                total += 1
    assert total == 5 * 30 * 5 and hits / total > 0.9, hits / total  # สุ่มเดาจะได้ราว 0.2
    assert "supply_chain" in kv.key_to_index  # Phrases รวมวลีที่ปลูกไว้
    assert not [k for k in kv.index_to_key if "_" in k and k != "supply_chain"]
    plain = text.train_text2vec(docs, dim=8, epochs=1, min_count=2, phrases=False, workers=1)
    assert "supply_chain" not in plain.key_to_index and "supply" in plain.key_to_index
    with pytest.raises(ValueError):
        text.train_text2vec(docs.head(1).assign(text="one two"), min_count=5)


def test_doc_vectors(trained):
    docs, kv = trained
    extra = pd.DataFrame({"market": "synthetic", "entity": ["HALF", "NONE"], "period": "2024-12-31", "section": "item1a",
                          "text": ["Bankaa bankab zzzunknown qqqunknown.", "Zzzunknown qqqunknown yyyunknown."]})
    idx, mat = text.doc_vectors(pd.concat([docs, extra], ignore_index=True), kv)
    assert list(idx.columns) == ["entity", "period", "section", "n_tokens", "coverage"]
    assert mat.shape == (len(docs) + 1, kv.vector_size) and len(idx) == len(mat)  # NONE ถูกตัด
    assert np.isfinite(mat).all() and "NONE" not in set(idx["entity"])
    cov = idx.set_index("entity")["coverage"]
    assert cov["HALF"] == 0.5 and (cov.drop("HALF") == 1.0).all()
    assert idx.set_index("entity")["n_tokens"]["HALF"] == 4
    # เอกสารหัวเรื่องเดียวกันต้องใกล้กัน และต่างหัวเรื่องต้องไม่มีทิศร่วม (cosine ไม่ใกล้ 1)
    keep = (idx["entity"] != "HALF").to_numpy()
    u = mat[keep] / np.linalg.norm(mat[keep], axis=1, keepdims=True)
    topic = idx["entity"][keep].str[:4].to_numpy()
    same = topic[:, None] == topic[None, :]
    sim = u @ u.T
    assert sim[same & ~np.eye(len(u), dtype=bool)].mean() > 0.9
    assert sim[~same].mean() < 0.1  # ไม่ลบค่าเฉลี่ยจะได้ราว 0.34, ไม่ใช้ IDF ราว 0.2
    # เอกสารฉบับเดียว: IDF เป็นศูนย์ทั้งหมด ต้องถอยไปใช้ TF ไม่ใช่ได้ NaN
    one_idx, one = text.doc_vectors(docs.head(1), kv)
    assert one.shape == (1, kv.vector_size) and np.isfinite(one).all() and np.linalg.norm(one) > 0


def test_year_over_year(trained):
    docs, kv = trained
    rng = np.random.default_rng(7)
    base = _doc_text(rng, "bank")
    changed = base[: len(base) // 2] + " " + _doc_text(rng, "drug", 20)
    firm = pd.DataFrame({"market": "synthetic", "entity": "FIRM", "section": "item1a",
                         "period": ["2024-12-31", "2022-12-31", "2023-12-31"], "text": [changed, base, base]})
    firm = pd.concat([firm, firm.assign(section="item7", text="Other section text.")], ignore_index=True)
    allocs = pd.concat([docs, firm], ignore_index=True)
    lex = text.year_over_year(allocs, "FIRM", "item1a")
    assert list(lex.columns) == ["from", "to", "cosine_embed", "cosine_tf", "jaccard", "n_tokens_from", "n_tokens_to"]
    assert list(lex["from"]) == ["2022-12-31", "2023-12-31"] and list(lex["to"]) == ["2023-12-31", "2024-12-31"]
    assert lex["cosine_embed"].isna().all()  # ไม่มีโมเดล = ไม่มีค่า ไม่ใช่ค่าปลอม
    assert math.isclose(lex["cosine_tf"][0], 1.0) and lex["jaccard"][0] == 1.0
    assert 0.2 < lex["cosine_tf"][1] < 0.95 and 0.2 < lex["jaccard"][1] < 0.8
    emb = text.year_over_year(allocs, "FIRM", "item1a", kv)
    assert math.isclose(emb["cosine_embed"][0], 1.0, abs_tol=1e-6) and emb["cosine_embed"][1] < 0.95
    pd.testing.assert_frame_equal(emb, text.year_over_year(allocs, "FIRM", "item1a", vectors=text.doc_vectors(allocs, kv)))
    assert len(text.year_over_year(allocs, "BANK00", "item1a", kv)) == 0  # งวดเดียวเทียบไม่ได้
    # ตรวจกับค่าที่คิดมือ: a = {x:2, y:1}, b = {x:1, z:1}
    two = pd.DataFrame({"market": "m", "entity": "E", "section": "s", "period": ["1", "2"],
                        "text": ["Xx xx yy.", "Xx zz."]})
    r = text.year_over_year(two, "E", "s").iloc[0]
    assert math.isclose(r["cosine_tf"], 2 / (5 ** 0.5 * 2 ** 0.5)) and math.isclose(r["jaccard"], 1 / 3)
    assert (r["n_tokens_from"], r["n_tokens_to"]) == (3, 2)


def test_concepts(trained):
    docs, kv = trained
    seeds = _topic_words("bank")[:3]
    out = text.expand_concept(kv, seeds + ["Not A Word"], n=10)
    assert list(out.columns) == ["word", "similarity", "count"] and len(out) == 10
    assert out["word"].str.startswith("bank").all() and not set(out["word"]) & set(seeds)
    assert out["similarity"].is_monotonic_decreasing and (out["count"] > 0).all()
    assert text.known_words(kv, ["Supply Chain", "bankaa", "zzz", "risk factors"]) == (
        ["supply_chain", "bankaa"], ["zzz", "risk", "factors"])
    assert text.expand_concept(kv, ["zzz"]).empty

    small = pd.DataFrame({"market": "m", "entity": ["A", "A", "B"], "period": ["p1", "p1", "p1"],
                          "section": ["item1", "item7", "item1"],
                          "text": ["Cyber attack risk. Supply chain risk.", "Growth and supply.", "Nothing relevant here at all."]})
    ex = text.concept_exposure(small, ["cyber", "Supply Chain"]).set_index("entity")
    assert list(ex.columns) == ["period", "n_tokens", "hits", "share"]
    assert (ex.loc["A", "n_tokens"], ex.loc["A", "hits"]) == (8, 2)  # supply_chain นับเป็นคำเดียว; "supply" เดี่ยวไม่นับ
    assert math.isclose(ex.loc["A", "share"], 0.25) and ex.loc["B", "share"] == 0.0
    by = text.concept_exposure(small, ["cyber", "supply chain"], by_section=True)
    assert list(by["section"]) == ["item1", "item7", "item1"] and list(by["hits"]) == [2, 0, 0]
    # คำของหัวเรื่อง bank ต้องกระจุกในเอกสาร bank
    topic = text.concept_exposure(docs, _topic_words("bank"))
    is_bank = topic["entity"].str.startswith("BANK")
    assert topic.loc[is_bank, "share"].min() > 0.4 and topic.loc[~is_bank, "share"].max() == 0.0
