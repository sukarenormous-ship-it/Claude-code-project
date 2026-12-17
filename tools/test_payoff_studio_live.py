"""ทดสอบ tools/payoff_studio_live.py กับไฟล์ราคาที่บันทึกไว้ (ไม่ต่อเครือข่าย)

    python3 -m pytest tools/test_payoff_studio_live.py -q
"""

import datetime as dt
import json
import math
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import payoff_studio_check as chk  # noqa: E402
import payoff_studio_live as L  # noqa: E402

SNAP_FILE = os.path.join(HERE, "data", "payoff_live_20261217T0345Z.json")
EP1_FILE = os.path.join(HERE, "data", "payoff_ep1_history.json")

try:
    import numpy  # noqa: F401
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False


@pytest.fixture(scope="module")
def snap():
    with open(SNAP_FILE) as f:
        return json.load(f)


@pytest.fixture(scope="module")
def smiles(snap):
    return L.build_smiles(snap)


@pytest.fixture(scope="module")
def ep1():
    with open(EP1_FILE) as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# สูตรแตะขาลง
# ---------------------------------------------------------------------------

def test_down_touch_reflection_when_drift_zero():
    S0, B, T, s = 1400.0, 1300.0, 4 / 365, 0.7
    b = math.log(B / S0)
    assert L.touch_prob(S0, B, T, s, 0.0) == pytest.approx(2 * chk.norm_cdf(b / (s * math.sqrt(T))), abs=1e-12)


def test_up_touch_matches_tested_formula():
    S0, B, T, s, mu = 1400.0, 1500.0, 4 / 365, 0.6, -0.18
    assert L.touch_prob(S0, B, T, s, mu) == pytest.approx(
        chk.touch_prob_gbm(S0, B, T, s, mu + 0.5 * s * s), abs=1e-12)


@pytest.mark.skipif(not HAS_NUMPY, reason="ต้องมี NumPy")
def test_down_touch_matches_monte_carlo():
    # S แตะลงถึง B ⇔ 1/S แตะขึ้นถึง 1/B ; log(1/S) มี drift −μ จึงตั้ง r = σ²/2 − μ ใน mc_touch
    S0, B, T, s, mu = 1396.0, 1300.0, 4 / 365, 0.77, -0.5 * 0.77 ** 2
    mc = chk.mc_touch(1 / S0, 1 / B, T, s, r=0.5 * s * s - mu, steps=40, paths=300_000, seed=9)
    assert abs(mc["touch"] - L.touch_prob(S0, B, T, s, mu)) < 4 * mc["touch_se"]


# ---------------------------------------------------------------------------
# Smile จากราคาจริง
# ---------------------------------------------------------------------------

def test_snapshot_has_both_markets(snap):
    assert len(snap["options"]) > 500
    assert {m["kind"] for m in snap["polymarket"]} == {"above", "range", "touch"}


def test_iv_nodes_reprice_option_mids(snap, smiles):
    # IV ที่ถอดได้ต้องให้ราคากลางเดิมกลับมา (ตรวจทั้งการแปลงหน่วย ETH → ดอลลาร์ และ put-call parity)
    t0 = dt.datetime.fromisoformat(snap["taken_utc"]).timestamp()
    checked = 0
    for o in snap["options"]:
        _, exp, k, cp = o["name"].split("-")
        K, F = float(k), o["underlying"]
        if exp != "18DEC26" or not o["bid"] or not o["ask"] or (cp == "C") != (K >= F):
            continue
        T = (o["expiry_ms"] / 1000 - t0) / L.YEAR
        node = dict(next(s for s in smiles if abs(s["T"] - T) < 1e-9)["nodes"])
        if K not in node:
            continue
        model = chk.bs_call(F, K, T, node[K]) - (0 if cp == "C" else F - K)
        assert model == pytest.approx(0.5 * (o["bid"] + o["ask"]) * F, abs=1e-6)
        checked += 1
    assert checked >= 15


def test_iv_extraction_agrees_with_deribit_mark_iv(snap, smiles):
    # IV จากราคากลางต้องใกล้ mark_iv ของ Deribit ใกล้ราคาปัจจุบัน
    marks = {float(o["name"].split("-")[2]): o["mark_iv"] / 100 for o in snap["options"]
             if "-18DEC26-" in o["name"] and o["name"].endswith("-C")}
    node = dict(next(s for s in smiles if 1.0 < s["T"] * 365 < 1.5)["nodes"])
    for K in (1350, 1400, 1450):
        assert node[K] == pytest.approx(marks[K], abs=0.03)


def test_total_variance_increases_with_time(smiles):
    w = [chk_iv ** 2 * s["T"] for s in smiles for chk_iv in [L.iv_at(s["nodes"], 1400.0)]]
    assert w == sorted(w)


def test_surface_returns_nodes_at_expiry(smiles):
    s = smiles[2]
    for K, iv in s["nodes"][::3]:
        assert L.surface(smiles, K, s["T"])[1] == pytest.approx(iv, abs=1e-9)


@pytest.mark.parametrize("K", [1300.0, 1350.0, 1400.0, 1450.0, 1480.0])
def test_smile_digital_inside_call_spread_bracket(smiles, K):
    # ดิจิทัลจาก smile ที่วันหมดอายุ 18 ธ.ค. ต้องอยู่ในช่วงจาก Call spread ราคาตลาด (ไม่อิงแบบจำลอง)
    # ใช้เฉพาะ Strike ที่มีจุดทั้งสองข้าง (1,500 เป็นจุดสุดท้ายหลังตัดราคาส่วนต่างกว้าง)
    s = next(x for x in smiles if 1.0 < x["T"] * 365 < 1.5)
    bracket = L.call_spread_bracket(s, K)
    assert bracket is not None
    lo, hi = bracket
    q = L.q_above(smiles, K, s["T"])
    assert lo - 0.005 <= q <= hi + 0.005


def test_q_above_is_a_distribution(smiles):
    tau = smiles[1]["T"] + 0.4 / 365
    qs = [L.q_above(smiles, K, tau) for K in range(900, 2001, 25)]
    assert all(-1e-6 <= q <= 1 + 1e-6 for q in qs)
    assert all(a >= b - 1e-6 for a, b in zip(qs, qs[1:]))
    # กล่องราคาเต็มชุดต้องรวมเป็นหนึ่ง (ตลาด Range ของ Polymarket)
    edges = [1000 + 100 * i for i in range(10)]
    probs = ([1 - L.q_above(smiles, edges[0], tau)]
             + [L.q_above(smiles, a, tau) - L.q_above(smiles, b, tau) for a, b in zip(edges, edges[1:])]
             + [L.q_above(smiles, edges[-1], tau)])
    assert sum(probs) == pytest.approx(1.0, abs=1e-9)


@pytest.mark.parametrize("q,spec", [
    ("Will the price of Ethereum be above $1,500 on December 18?", ("gt", 1500.0)),
    ("Will the price of Ethereum be between $1,300 and $1,400 on December 18?", ("range", 1300.0, 1400.0)),
    ("Will the price of Ethereum be less than $1,000 on December 18?", ("lt", 1000.0)),
    ("Will Ethereum reach $1,500 December 14-20?", ("up", 1500.0)),
    ("Will Ethereum dip to $1,300 December 14-20?", ("down", 1300.0)),
])
def test_parse_market(q, spec):
    assert L.parse_market(q) == spec


def test_compare_rows_on_saved_snapshot(snap):
    _, rows = L.compare(snap)
    assert len(rows) >= 30
    for r in rows:
        assert 0 <= r["q_lo"] <= r["q_hi"] <= 1
        assert r["bid"] <= r["ask"]
    by_q = {r["question"]: r for r in rows}
    above1500 = by_q["Will the price of Ethereum be above $1,500 on December 18?"]
    # ผลที่บันทึกในภาพราคานี้: PM ตั้งราคาหางขาขึ้นสูงกว่า Option ราว 3 เซนต์
    assert above1500["buy_no_edge"] > 0.02
    dip1300 = by_q["Will Ethereum dip to $1,300 December 14-20?"]
    # แตะขาลงที่ 1,300: ราคา PM อยู่ในช่วงของสองวิธี จึงไม่ถือว่าผิดราคา
    assert dip1300["q_lo"] <= dip1300["ask"] and dip1300["bid"] <= dip1300["q_hi"]


# ---------------------------------------------------------------------------
# EP1 ย้อนหลัง
# ---------------------------------------------------------------------------

def test_book_prices_are_consistent_with_deribit_trades(ep1):
    a = L.analyze_ep1(ep1)
    s5, s8 = a["strikes"][5000], a["strikes"][8000]
    assert s5["eth_min"] <= s5["book_eth"] <= s5["eth_max"]          # 0.1445 อยู่ในช่วงซื้อขายจริง
    assert abs(s8["book_eth"] - s8["eth_min"]) < 0.001                # 0.0320 ต่ำกว่าราคาซื้อขายต่ำสุดไม่ถึง 0.001


def test_deribit_iv_is_quoted_on_futures(ep1):
    # ราคา ETH ≈ Black(F, K, T, iv)/F — ถ้าใช้ Spot แทน F จะต่ำไปราว 7%
    ft, fc = ep1["futures"]["t"], ep1["futures"]["close"]
    for x in ep1["trades"]["5000"]:
        F = fc[max(j for j, t in enumerate(ft) if t <= x["t"])]
        T = (L.EP1_EXPIRY.timestamp() - x["t"] / 1000) / L.YEAR
        assert chk.bs_call(F, 5000, T, x["iv"] / 100) / F == pytest.approx(x["price"], rel=0.02)


def test_ep1_option_implied_touch_below_pm(ep1):
    a = L.analyze_ep1(ep1)
    qs = [a["q_touch"], a["q_touch_no_basis"], a["q_touch_reflection"]]
    assert all(0.10 < q < 0.20 for q in qs)
    assert all(q < min(p["yes"] for p in a["pm_yes"]) for q in qs)
    assert a["perp_max_after"] < 8000
