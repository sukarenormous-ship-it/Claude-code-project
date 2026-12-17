"""ทดสอบ tools/payoff_studio_check.py

    python3 -m pytest tools/test_payoff_studio_check.py -q

แบ่งสามกลุ่ม: ตัวเลขในเล่มต้องตรงทุกรายการ, สูตรราคาต้องผ่านเอกลักษณ์ที่รู้คำตอบ,
และ Monte Carlo ต้องตรงกับสูตรปิดภายใน 4 เท่าของความคลาดเคลื่อนมาตรฐาน
"""

import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import payoff_studio_check as m  # noqa: E402

try:
    import numpy  # noqa: F401
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False
needs_numpy = pytest.mark.skipif(not HAS_NUMPY, reason="Monte Carlo ต้องมี NumPy")


# ---------------------------------------------------------------------------
# ตัวเลขในเล่ม
# ---------------------------------------------------------------------------

CHECKS = m.book_checks()


@pytest.mark.parametrize("page,label,got,want,tol", CHECKS,
                         ids=[f"p{c[0]}-{c[1]}" for c in CHECKS])
def test_book_figure(page, label, got, want, tol):
    assert m.matches(got, want, tol), f"หน้า {page} {label}: ได้ {got} เล่มพิมพ์ {want}"


def test_book_check_count():
    # กันการลบรายการตรวจโดยไม่ตั้งใจ
    assert len(CHECKS) >= 100


def test_derived_leg_prices_are_consistent():
    # ราคาที่ถอดจากหน้า 7, 25, 31 ต้องเรียง Strike อย่างไม่มี arbitrage
    prices = [m.C5000_ASK, m.C5800_ASK, m.C6200_ASK, m.C7500_BID, m.C8000_BID]
    assert prices == sorted(prices, reverse=True)
    assert m.C5800_ASK == pytest.approx(443.65, abs=1e-9)
    assert m.C7500_BID == pytest.approx(185.81, abs=1e-9)


def test_p34_infimum_is_not_attained():
    # หน้า 34: −14.22 เป็นค่าที่เข้าใกล้จากด้านขวาของ S = 90 ไม่ใช่ค่าที่ราคาใดให้พอดี
    at_90 = m.p34_worst(10, 3, 1, (10,))
    assert at_90 == pytest.approx(-14.22, abs=1e-6)
    S = 90.0
    exact = S - 100 + 10 * (0.1 * m.pos(90 - S) - 0.25) + 3 * (0 - 0.40) + 1 * (1 - 0.52)
    assert exact > -14.22 + 0.5  # ที่ 90 พอดี NO ยังจ่าย


def test_crossing_point_does_not_depend_on_price():
    # หน้า 17: n = L − W ไม่ว่า p เป็นเท่าไร ราคาเปลี่ยนแค่ระดับของค่าต่ำสุด
    W, L = -m.D, 3000 - m.D
    for p in (0.2, 0.5, 0.77, 0.95):
        n = L - W
        assert W + (1 - p) * n == pytest.approx(L - p * n)


# ---------------------------------------------------------------------------
# สูตรราคา
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("K", [3000, 4645.07, 6000, 9000])
@pytest.mark.parametrize("sigma", [0.3, 0.75, 1.5])
def test_implied_vol_round_trip(K, sigma):
    T = 0.4
    price = m.bs_call(m.SPOT, K, T, sigma, 0.03)
    assert m.implied_vol(m.SPOT, K, T, price, 0.03) == pytest.approx(sigma, abs=1e-8)


def test_implied_vol_rejects_arbitrage_price():
    with pytest.raises(ValueError):
        m.implied_vol(100, 90, 0.5, 9.0)  # ต่ำกว่ามูลค่าในเงิน


def test_digital_is_limit_of_call_spread():
    S, K, T, s = m.SPOT, 8000, 0.36, 0.74
    h = 0.01
    spread = (m.bs_call(S, K - h, T, s) - m.bs_call(S, K + h, T, s)) / (2 * h)
    assert spread == pytest.approx(m.bs_digital(S, K, T, s), abs=1e-6)


def test_smile_adjusted_digital_matches_finite_difference():
    # เมื่อ IV เป็นเส้นตรงใน K ดิจิทัล = −dC/dK รวมผลของ smile
    S, T, K = m.SPOT, 0.36, 8000.0
    slope, base = 4e-5, 0.74
    sig = lambda k: base + slope * (k - K)
    h = 0.5
    fd = -(m.bs_call(S, K + h, T, sig(K + h)) - m.bs_call(S, K - h, T, sig(K - h))) / (2 * h)
    adj = m.bs_digital(S, K, T, base) - m.bs_vega(S, K, T, base) * slope
    assert adj == pytest.approx(fd, abs=1e-6)


def test_touch_reflection_principle_when_log_drift_is_zero():
    # log drift = r − σ²/2 = 0 → Q(แตะ) = 2 Q(S_T ≥ B) ตามหลักสะท้อนพอดี
    sigma, T, B = 0.7, 0.38, 8000.0
    r = 0.5 * sigma * sigma
    b = math.log(B / m.SPOT)
    reflection = 2 * (1 - m.norm_cdf(b / (sigma * math.sqrt(T))))
    assert m.touch_prob_gbm(m.SPOT, B, T, sigma, r) == pytest.approx(reflection, abs=1e-12)


def test_touch_probability_properties():
    T, s = 0.38, 0.75
    assert m.touch_prob_gbm(m.SPOT, m.SPOT * 0.99, T, s) == 1.0
    probs = [m.touch_prob_gbm(m.SPOT, B, T, s) for B in (6000, 7000, 8000, 9000)]
    assert probs == sorted(probs, reverse=True)
    # แตะได้ง่ายกว่าปิดเหนือเสมอ
    assert m.touch_prob_gbm(m.SPOT, 8000, T, s) > m.bs_digital(m.SPOT, 8000, T, s)


def test_merton_reduces_to_black_scholes():
    for K in (5000, 8000):
        assert m.merton_call(m.SPOT, K, 0.36, 0.74, 0.0, 0.1, 0.2) == pytest.approx(
            m.bs_call(m.SPOT, K, 0.36, 0.74), abs=1e-9)


def test_merton_is_martingale_consistent():
    # Call ที่ K → 0 ต้องมีมูลค่าเท่าราคาปัจจุบัน
    assert m.merton_call(m.SPOT, 1e-6, 0.36, 0.4, 3.0, 0.2, 0.15) == pytest.approx(m.SPOT, rel=1e-9)


@pytest.mark.parametrize("name,mu_j,dj,bracket", m.TWO_STRIKE_CASES,
                         ids=[c[0] for c in m.TWO_STRIKE_CASES])
def test_two_strike_calibration_reproduces_both_quotes(name, mu_j, dj, bracket):
    T = m.HOURS_OPT / 8760
    s, lam = m.calibrate_merton_two_strikes(m.SPOT, T, 5000, m.C5000_ASK, 8000, m.C8000_BID,
                                            mu_j, dj, *bracket)
    assert m.merton_call(m.SPOT, 5000, T, s, lam, mu_j, dj) == pytest.approx(m.C5000_ASK, abs=1e-4)
    assert m.merton_call(m.SPOT, 8000, T, s, lam, mu_j, dj) == pytest.approx(m.C8000_BID, abs=1e-4)
    assert 0 < s < 1 and bracket[0] <= lam <= bracket[1]


def test_wilson_interval_known_value():
    lo, hi = m.wilson(0.5, 100)
    assert lo == pytest.approx(0.4038, abs=1e-4)
    assert hi == pytest.approx(0.5962, abs=1e-4)


def test_market_estimates_book_inputs():
    est = m.market_estimates()
    assert est["ivs"][5000] == pytest.approx(0.727, abs=0.001)
    assert est["ivs"][8000] == pytest.approx(0.746, abs=0.001)
    # PM ต่อเวลาอีก 141 ชม. จึงต้องแตะได้มากกว่าถึงวันชำระ Option
    assert est["touch_pm"] > est["touch_opt"]
    assert 0.15 < est["touch_pm"] < 0.20


# ---------------------------------------------------------------------------
# Monte Carlo (ต้องมี NumPy)
# ---------------------------------------------------------------------------

@needs_numpy
def test_mc_bridge_matches_closed_form_even_with_coarse_steps():
    # Brownian bridge ทำให้ใช้ก้าวหยาบ (50 ก้าว) แล้วยังเฝ้าดูได้ต่อเนื่อง
    T, s = m.HOURS_PM / 8760, 0.746
    mc = m.mc_touch(m.SPOT, 8000, T, s, steps=50, paths=400_000, seed=11)
    exact = m.touch_prob_gbm(m.SPOT, 8000, T, s)
    assert abs(mc["touch"] - exact) < 4 * mc["touch_se"]


@needs_numpy
def test_mc_call_price_matches_merton():
    # การกระโดดเฉลี่ยไม่เป็นศูนย์ — กรณีนี้จับบั๊กคูณ e^{(r_k−r)T} ซ้ำได้ (ราคาเกินราว 2%)
    T = m.HOURS_OPT / 8760
    lam, mu_j, dj, s = 3.0, 0.15, 0.10, 0.64
    for K in (5000, 8000):
        mc = m.mc_touch(m.SPOT, 8000, T, s, lam=lam, mu_j=mu_j, delta_j=dj,
                        steps=100, paths=300_000, seed=5, K_check=K)
        exact = m.merton_call(m.SPOT, K, T, s, lam, mu_j, dj)
        assert abs(mc["call"] - exact) < 4 * mc["call_se"], (K, mc["call"], exact)


@needs_numpy
def test_every_model_fitted_to_c8000_prices_touch_below_pm():
    # ทุกแบบจำลองที่ปรับให้ C8000 ตรงตลาด ให้ Q(แตะ) ต่ำกว่า 0.23 ที่ราคา NO 0.77 สื่อ
    rows = m.model_sensitivity(paths=80_000, seed=3)
    assert all(r["touch_pm"] < 1 - m.NO_PRICE for r in rows)
    gbm, jumps = rows[0], rows[1:]
    # การกระโดดไม่ทำให้ Q(แตะ) สูงกว่า GBM เมื่อราคา C8000 เท่ากัน — overshoot ลดอัตราส่วนแตะต่อปิดเหนือ
    assert all(r["touch_pm"] <= gbm["touch_pm"] + 0.005 for r in jumps)
    assert all(r["ratio"] < gbm["ratio"] for r in jumps)
    # แบบจำลองที่ตรงทั้งสอง Strike ให้คำตอบใกล้กันแม้ขนาดการกระโดดต่างกันมาก
    fitted = [r["touch_pm"] for r in rows if "สอง Strike" in r["name"]]
    assert len(fitted) == len(m.TWO_STRIKE_CASES) and max(fitted) - min(fitted) < 0.01


@needs_numpy
def test_overlap_effective_sample_size():
    # ช่วงที่ทับกันให้ข้อมูลอิสระมากกว่ากฎหยาบ แต่น้อยกว่าจำนวนช่วงมาก
    sim = m.simulate_overlap(n_windows=378, sims=300, seed=2)
    assert m.effective_n_rule(378) < sim["n_eff"] < 100
