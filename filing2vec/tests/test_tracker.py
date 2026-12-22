import numpy as np
import pandas as pd
import pytest

from core import tracker as tk
from core.corpus import normalize_holdings

P0, P1 = "2025-06-30", "2025-09-30"


def book(rows):
    """rows = (กองทุน, งวด, หุ้น, จำนวนหุ้น, ราคา)"""
    return normalize_holdings(pd.DataFrame([{"holder": h, "period": p, "asset": a, "label": a + " INC", "shares": s,
                                             "value": (s or 1000) * px, "filed": "2025-11-14"}
                                            for h, p, a, s, px in rows]), "us")


def status(pair, fund):
    return pair.table[pair.table["holder"] == fund].set_index("asset")["status"].to_dict()


def test_price_rise_is_not_a_purchase():
    p = tk.compare(book([("F", P0, "A", 100, 10), ("F", P0, "B", 100, 10),
                         ("F", P1, "A", 100, 30), ("F", P1, "B", 100, 10)]), P0, P1)
    assert status(p, "F") == {"A": tk.SAME, "B": tk.SAME}


def test_new_added_reduced_sold():
    p = tk.compare(book([("F", P0, "A", 100, 10), ("F", P0, "B", 100, 10), ("F", P0, "C", 100, 10),
                         ("F", P1, "A", 150, 10), ("F", P1, "B", 40, 10), ("F", P1, "D", 100, 10)]), P0, P1)
    assert status(p, "F") == {"A": tk.ADD, "B": tk.CUT, "C": tk.OUT, "D": tk.NEW}
    t = tk.changes(p, "F").set_index("asset")
    total = 150 * 10 + 40 * 10 + 100 * 10
    assert t.loc["A", "trade"] == pytest.approx(50 * 10 / total)
    assert t.loc["B", "trade"] == pytest.approx(-60 * 10 / total)
    assert t.loc["C", "trade"] == pytest.approx(-1 / 3)


def test_split_is_adjusted_and_labelled():
    rows = []
    for i in range(10):
        rows += [(f"F{i}", P0, "A", 100 + i, 200), (f"F{i}", P0, "B", 50, 10), (f"F{i}", P1, "B", 50, 10)]
        n = (100 + i) * 10
        rows.append((f"F{i}", P1, "A", {8: n * 2, 9: n / 2}.get(i, n), 21))
    p = tk.compare(book(rows), P0, P1)
    assert p.splits == {"A": 10.0}
    assert status(p, "F0")["A"] == tk.SAME and status(p, "F8")["A"] == tk.ADD and status(p, "F9")["A"] == tk.CUT
    assert "แตกหุ้น 1:10" in tk.note(p, "A") and tk.note(p, "B") == ""


def test_everyone_doubling_at_a_steady_price_is_buying_not_a_split():
    rows = [r for i in range(10) for r in ((f"F{i}", P0, "A", 100, 20), (f"F{i}", P1, "A", 200, 21))]
    p = tk.compare(book(rows), P0, P1)
    assert not p.splits and status(p, "F0")["A"] == tk.ADD


def test_changed_cusip_is_the_same_stock():
    rows = []
    for i in range(10):
        rows += [(f"F{i}", P0, "OLD", 1000, 1), (f"F{i}", P0, "B", 50, 10), (f"F{i}", P1, "B", 50, 10),
                 (f"F{i}", P1, "NEW", 100, 10)]
    p = tk.compare(book(rows), P0, P1)
    assert p.recoded == {"NEW": "OLD"} and p.splits["NEW"] == pytest.approx(0.1)
    assert status(p, "F0") == {"NEW": tk.SAME, "B": tk.SAME}


def test_missing_latest_report_is_not_selling():
    df = book([("F", P0, "A", 100, 10), ("G", P0, "A", 100, 10), ("G", P1, "A", 100, 10), ("H", P1, "A", 5, 10)])
    p = tk.compare(df, P0, P1)
    s = tk.summary(df, p, ["F", "G", "H"]).set_index("กองทุน")
    assert s["สถานะ"].tolist() == [tk.NO_LATEST, tk.READY, tk.NO_PREVIOUS]
    assert pd.isna(s.loc["F", tk.OUT]) and s.loc["G", tk.OUT] == 0
    assert tk.changes(p, "F").empty and tk.changes(p, "H").empty
    c = tk.crowding_change(p).set_index("asset")
    assert c.loc["A", "before"] == 1 and c.loc["A", "after"] == 1        # นับเฉพาะรายที่ยื่นครบสองงวด


def test_unknown_share_count_is_never_guessed():
    df = book([("F", P0, "N", None, 10), ("F", P1, "N", None, 20), ("F", P0, "A", 5, 1), ("F", P1, "A", 5, 1)])
    p = tk.compare(df, P0, P1)
    assert status(p, "F")["N"] == tk.UNKNOWN and p.known == 0.5
    p = tk.compare(df.drop(columns="shares"), P0, P1)                      # คลังเก่า
    assert set(status(p, "F").values()) == {tk.UNKNOWN} and p.known == 0


def test_together_and_similar():
    df = book([(f, P0, "X", 10, 10) for f in "FGH"] + [(f, P1, "X", 10, 10) for f in "FG"]
              + [("F", P1, "Y", 10, 10), ("G", P1, "Y", 30, 10), ("H", P1, "Z", 10, 10)])
    p = tk.compare(df, P0, P1)
    t = tk.together(p, ["F", "G", "H"]).set_index("asset")
    assert t.loc["Y", "buyers"] == 2 and t.loc["Y", "who_buys"] == "F, G" and t.loc["X", "sellers"] == 1
    s = tk.similar_funds(p, "F").set_index("holder")
    assert s.loc["G", "overlap"] == pytest.approx(0.75) and "H" not in s.index


def test_stray_old_periods_and_half_filed_quarter_are_not_defaults():
    df = book([(f"F{i}", p, "A", 1, 1) for i in range(20) for p in (P0, P1)] + [("F0", "2023-03-31", "A", 1, 1)]
              + [(f"F{i}", "2025-12-31", "A", 1, 1) for i in range(4)])
    ps = tk.periods(df)
    assert ps == [P0, P1, "2025-12-31"] and tk.default_latest(df, ps) == P1


def test_no_split_when_only_one_fund_trades_and_shares_are_nan_safe():
    df = book([("F", P0, "A", 100, 10), ("F", P1, "A", 200, 5), ("F", P0, "B", 7, 1), ("F", P1, "B", 7, 1)])
    p = tk.compare(df, P0, P1)                   # ราคาลดครึ่งพอดีและหุ้นเพิ่มเท่าตัวพอดี = แตกหุ้น แม้มีรายเดียว
    assert p.splits == {"A": 2.0} and status(p, "F")["A"] == tk.SAME
    assert np.isfinite(tk.changes(p, "F")["trade"]).all()


def test_home_page_remembers_funds_by_cik(tmp_path, monkeypatch):
    from streamlit.testing.v1 import AppTest

    from core.store import Store
    monkeypatch.setenv("F2V_DATA_DIR", str(tmp_path))
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    assert not at.exception and at.info                                   # ยังไม่มีข้อมูล: บอกให้ไปอัปโหลด
    df = book([(f, p, a, n, 10) for f in ("ALPHA", "BETA") for p in (P0, P1) for a, n in (("X", 10), ("Y", 20))]
              + [("ALPHA", P1, "Z", 5, 10), ("BETA", P1, "Z", 9, 10)])
    df["cik"] = df["holder"].map({"ALPHA": "11", "BETA": "22"})
    s = Store(tmp_path)
    s.add_holdings(df)
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    at.multiselect[0].set_value(["ALPHA", "BETA"]).run()
    assert not at.exception
    assert s.load_settings()["watchlist"]["us"] == [{"cik": "11", "name": "ALPHA"}, {"cik": "22", "name": "BETA"}]
    s.add_holdings(book([("ALPHA RENAMED", "2025-12-31", "X", 10, 10)]).assign(cik="11"))      # เปลี่ยนชื่อ
    at = AppTest.from_file("../app.py", default_timeout=60).run()
    assert not at.exception and at.multiselect[0].value == ["ALPHA RENAMED", "BETA"]
