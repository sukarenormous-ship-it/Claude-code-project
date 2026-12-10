"""ทดสอบตัวแยก Item ของ 10-K ด้วยเอกสารสังเคราะห์ที่รวมปัญหาที่เจอจริง:
สารบัญ, หัวกระดาษซ้ำทุกหน้า (Microsoft), การอ้างอิงกลางเนื้อหา, ท้ายกระดาษมีเลขหน้า,
Item สั้นที่อ้างไปส่วนการเงิน (Chevron), และรูปแบบ cross-reference index (GE)"""
from core.sec import bot, items
from core.sec.items import split_10k, status
from core.store import Store

BODY_ITEMS = [
    ("1", "Business"), ("1A", "Risk Factors"), ("1B", "Unresolved Staff Comments"), ("1C", "Cybersecurity"),
    ("2", "Properties"), ("3", "Legal Proceedings"), ("4", "Mine Safety Disclosures"),
    ("5", "Market for Registrant’s Common Equity"), ("6", "[Reserved]"),
    ("7", "Management’s Discussion and Analysis of Financial Condition and Results of Operations"),
    ("7A", "Quantitative and Qualitative Disclosures About Market Risk"),
    ("8", "Financial Statements and Supplementary Data"), ("9", "Changes in and Disagreements with Accountants"),
    ("9A", "Controls and Procedures"), ("9B", "Other Information"), ("10", "Directors, Executive Officers"),
    ("11", "Executive Compensation"), ("15", "Exhibits and Financial Statement Schedules"),
]
PARA = "Our business faces many risks that could materially affect results of operations and financial condition. "
_page = [0]


def footer() -> str:
    _page[0] += 1
    return f"\n\nExample Corp | 2026 Form 10-K | {_page[0]}\n\nTable of Contents\n\n"


def body_for(item: str, stubs: tuple = ()) -> str:
    if item in stubs:
        return "See the Financial Section on pages FS-1 to FS-60."
    if item in ("10", "11"):
        return "The information required by this item is incorporated by reference to our 2027 Proxy Statement."
    if item in ("1B", "4", "6", "9", "9B"):
        return "None."
    paras = []
    for k in range(8):
        paras.append(PARA * 6)
        if item in ("7", "8") and k % 3 == 1:
            paras.append(f"PART II\n\nItem {item}")  # หัวกระดาษซ้ำ (แบบ Microsoft)
        if k % 3 == 2:
            paras.append(footer().strip())
    if item == "1":
        paras.insert(2, "See Item 7 of this report for segment results.")  # อ้างอิงกลางเนื้อหา (ขึ้นต้นบรรทัด)
        paras.insert(3, "Item 1A of this Form 10-K describes risks in more detail.")
    return "\n\n".join(paras)


def make_10k(toc: bool = True, stubs: tuple = ()) -> str:
    _page[0] = 0
    parts = ["UNITED STATES SECURITIES AND EXCHANGE COMMISSION", "FORM 10-K", "Example Corp"]
    if toc:
        parts.append("TABLE OF CONTENTS")
        parts += [f"Item {k}. | {t} | {i + 3}" for i, (k, t) in enumerate(BODY_ITEMS)]
    for k, t in BODY_ITEMS:
        parts.append(f"PART {'I' if k[0] in '1234' and len(k) <= 2 and k not in ('10', '11', '15') else 'II'}")
        parts.append(f"Item {k}. {t}")
        parts.append(body_for(k, stubs))
    parts.append("SIGNATURES")
    return "\n\n".join(parts) + "\n"


def test_split_standard_10k():
    text = make_10k()
    sec = split_10k(text, "Example Corp")
    d = {s["item"]: s for s in sec}
    assert [s["item"] for s in sec] == [k for k, _ in BODY_ITEMS]
    toc_end = text.index("Item 15. | Exhibits")
    assert all(s["start"] > toc_end for s in sec)  # ไม่หยิบจากสารบัญ
    assert d["1A"]["text"].startswith("Item 1A. Risk Factors")
    assert d["1"]["text"].count("See Item 7") == 1  # การอ้างอิงไม่ถูกตัดเป็นหัวข้อใหม่
    for k in ("7", "8"):  # หัวกระดาษซ้ำไม่ทำให้ส่วนถูกตัดก่อนเวลา และถูกลบออกจากข้อความ
        assert d[k]["chars"] > 3000
        assert "\nPART II\n" not in d[k]["text"] and f"\nItem {k}\n" not in d[k]["text"]
    assert "Form 10-K |" not in d["1A"]["text"] and "Table of Contents" not in d["1A"]["text"]
    assert d["10"]["ref"] and d["11"]["ref"] and not d["1A"]["ref"] and not d["1B"]["ref"]
    assert status(sec) == "ok"


def test_short_stub_items_are_not_mistaken_for_toc():
    """แบบ Chevron: Item 4–9A เป็นประโยคสั้นติดกันในเนื้อหา ไม่ใช่สารบัญ"""
    sec = split_10k(make_10k(toc=False, stubs=("5", "7", "7A", "8", "9A")))
    d = {s["item"]: s for s in sec}
    assert {"4", "5", "7", "7A", "8", "9", "9A"} <= set(d)
    assert d["7"]["ref"] and d["8"]["ref"]
    assert status(sec) == "partial"


def test_cross_reference_index_format():
    """แบบ GE / Morgan Stanley: เนื้อหาไม่มีหัวข้อ Item มีแต่ตารางอ้างเลขหน้าท้ายเล่ม"""
    text = "Annual report narrative.\n\n" + (PARA * 400) + "\n\nForm 10-K Cross Reference Index\n\n"
    text += "\n\n".join(f"Item {k}. | {t} | {i * 7 + 4}" for i, (k, t) in enumerate(BODY_ITEMS))
    assert split_10k(text) == []
    assert status([]) == "none"


def test_store_and_resplit(tmp_path):
    s = Store(tmp_path)
    doc = tmp_path / "doc.txt"
    doc.write_text(make_10k(), encoding="utf-8")
    rec = {"kind": "document", "cik": 1, "company": "Example Corp", "form": "10-K", "accession": "A-1",
           "filed": "2027-02-01", "period": "2026-12-31", "path": str(doc), "source": "x", "chars": 1}
    r = bot.split_items(s, rec)
    assert r["items"] == len(BODY_ITEMS) and r["items_status"] == "ok"
    assert bot.split_items(s, {**rec, "form": "8-K"}) == {**rec, "form": "8-K"}  # ไม่ใช่ 10-K ไม่แยก
    s.log_fetch(r)
    s.save_items({**rec, "accession": "B-2"}, split_10k(make_10k())[:3])
    t = bot.resplit_all(s)  # แยกซ้ำต้องแทนที่ ไม่ซ้อน
    it = s.load_items()
    assert len(t) == 1 and (it["accession"] == "A-1").sum() == len(BODY_ITEMS) and (it["accession"] == "B-2").sum() == 3
    assert set(s.load_items(with_text=False).columns) == set(Store.ITEM_COLS) - {"text"}
