#!/usr/bin/env python3
"""ตรวจ Payoff Studio เล่ม 2 (ฉบับ 2.2) — คำนวณซ้ำ เทียบตลาด และตรวจขนาดตัวอย่าง

สามส่วนในไฟล์เดียว
  book    คำนวณตัวเลขที่เล่มอ้างซ้ำจากสูตร/การไล่ครบ แล้วเทียบกับค่าที่พิมพ์ในเล่ม
  market  ถอด IV จากราคา Option ในเล่ม แล้วประมาณ Q(แตะ 8,000) เทียบราคา NO 0.77
          ทั้งแบบ GBM (สูตรปิด + Monte Carlo) และแบบมีการกระโดด (Merton) ที่ปรับให้
          ราคา Call 8,000 ตรงตลาด เพื่อดูว่าคำตอบไวต่อแบบจำลองแค่ไหน
  sample  ช่วง 139 วันที่เริ่มทุกสัปดาห์ทับกันมาก — จำลองว่าข้อมูลอิสระจริงมีกี่ช่วง
          แล้วให้ช่วงความเชื่อมั่นของสัดส่วนแตะ 129/378 และ 33/188

    python3 tools/payoff_studio_check.py            # ทุกส่วน
    python3 tools/payoff_studio_check.py book       # เฉพาะส่วนเดียว
    python3 -m pytest tools/test_payoff_studio_check.py

ส่วน book และสูตรทั้งหมดใช้ไลบรารีมาตรฐาน ส่วน Monte Carlo ต้องมี NumPy
ราคาในเล่มเป็นของผู้เขียน (EP1 15 ส.ค. 2025 และ Binance 17 ธ.ค. 2569) สคริปต์ไม่ดึงข้อมูลจากเครือข่าย
"""

import argparse
import math
import sys
from itertools import product

# ---------------------------------------------------------------------------
# ตัวช่วยพื้นฐาน
# ---------------------------------------------------------------------------

def pos(u):
    return u if u > 0 else 0.0


def norm_cdf(z):
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def norm_pdf(z):
    return math.exp(-0.5 * z * z) / math.sqrt(2.0 * math.pi)


def bs_call(S, K, T, sigma, r=0.0):
    """Black–Scholes Call บนสินทรัพย์ไม่มีรายได้ อัตราดอกเบี้ยต่อเนื่อง r"""
    if T <= 0 or sigma <= 0:
        return pos(S - K * math.exp(-r * max(T, 0.0)))
    v = sigma * math.sqrt(T)
    d1 = (math.log(S / K) + (r + 0.5 * sigma * sigma) * T) / v
    return S * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d1 - v)


def bs_digital(S, K, T, sigma, r=0.0):
    """ราคาสิทธิจ่าย 1 เมื่อ S_T > K (ไม่ปรับ smile) = e^{-rT} N(d2)"""
    v = sigma * math.sqrt(T)
    d2 = (math.log(S / K) + (r - 0.5 * sigma * sigma) * T) / v
    return math.exp(-r * T) * norm_cdf(d2)


def bs_vega(S, K, T, sigma, r=0.0):
    v = sigma * math.sqrt(T)
    d1 = (math.log(S / K) + (r + 0.5 * sigma * sigma) * T) / v
    return S * norm_pdf(d1) * math.sqrt(T)


def implied_vol(S, K, T, price, r=0.0, lo=1e-4, hi=5.0):
    """ถอด IV ด้วยการแบ่งครึ่ง — ราคาต้องอยู่ระหว่างขอบล่างกับ S"""
    if not (pos(S - K * math.exp(-r * T)) < price < S):
        raise ValueError("ราคาอยู่นอกช่วงที่ไม่มี arbitrage")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if bs_call(S, K, T, mid, r) < price:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def touch_prob_gbm(S0, B, T, sigma, r=0.0):
    """Q(max_{t≤T} S_t ≥ B) สำหรับ GBM เฝ้าดูต่อเนื่อง B > S0

    log S มี drift μ = r − σ²/2 ใช้สูตร first-passage ของ Brownian motion มี drift
    """
    if B <= S0:
        return 1.0
    b = math.log(B / S0)
    mu = r - 0.5 * sigma * sigma
    v = sigma * math.sqrt(T)
    return (norm_cdf((-b + mu * T) / v)
            + math.exp(2.0 * mu * b / (sigma * sigma)) * norm_cdf((-b - mu * T) / v))


def merton_call(S, K, T, sigma, lam, mu_j, delta_j, r=0.0, kmax=80):
    """Merton jump-diffusion: ln(1+J) ~ N(mu_j, delta_j²), จำนวนกระโดด ~ Poisson(lam·T)

    ปรับ drift ให้ราคาส่วนลดเป็น martingale ภายใต้ Q แล้วรวม BS ถ่วงด้วย Poisson
    สูตร Merton (1976): C = Σ_k Pois(k; λ'T) · BS(S, K, T, σ_k, r_k) โดย λ' = λ(1+κ)
    และ BS ส่วนลดด้วย r_k เอง — น้ำหนัก λ' ดูดซับ e^{(r_k−r)T} ไว้แล้ว ห้ามคูณซ้ำ
    """
    kappa = math.exp(mu_j + 0.5 * delta_j * delta_j) - 1.0
    lam_p = lam * (1.0 + kappa)
    total = 0.0
    weight = math.exp(-lam_p * T)
    for k in range(kmax + 1):
        if k > 0:
            weight *= lam_p * T / k
        sig_k = math.sqrt(sigma * sigma + k * delta_j * delta_j / T)
        r_k = r - lam * kappa + k * math.log(1.0 + kappa) / T
        total += weight * bs_call(S, K, T, sig_k, r_k)
    return total


def calibrate_merton_sigma(S, K, T, price, lam, mu_j, delta_j, r=0.0):
    """หาค่า σ ของส่วนต่อเนื่องที่ทำให้ราคา Merton ของ K เท่ากับราคาตลาด"""
    lo, hi = 1e-4, 3.0
    if merton_call(S, K, T, lo, lam, mu_j, delta_j, r) > price:
        raise ValueError("การกระโดดอย่างเดียวก็ทำให้ราคาเกินตลาดแล้ว")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if merton_call(S, K, T, mid, lam, mu_j, delta_j, r) < price:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def calibrate_merton_two_strikes(S, T, K_lo, price_lo, K_hi, price_hi, mu_j, delta_j,
                                 lam_lo, lam_hi, r=0.0):
    """หา (σ, λ) ที่ทำให้ราคา Merton ตรงสอง Strike — ตรึงขนาดการกระโดด (mu_j, delta_j)

    ในแต่ละ λ ปรับ σ ให้ K_hi ตรงก่อน แล้วแบ่งครึ่ง λ จนส่วนต่างที่ K_lo เป็นศูนย์
    ผู้เรียกต้องให้ช่วง [lam_lo, lam_hi] ที่ส่วนต่างเปลี่ยนเครื่องหมาย
    """
    def gap(lam):
        s = calibrate_merton_sigma(S, K_hi, T, price_hi, lam, mu_j, delta_j, r)
        return merton_call(S, K_lo, T, s, lam, mu_j, delta_j, r) - price_lo, s

    g_lo, g_hi = gap(lam_lo)[0], gap(lam_hi)[0]
    if g_lo * g_hi > 0:
        raise ValueError("ช่วง λ ไม่คร่อมคำตอบ")
    for _ in range(60):
        mid = 0.5 * (lam_lo + lam_hi)
        g_mid = gap(mid)[0]
        if g_mid * g_lo > 0:
            lam_lo, g_lo = mid, g_mid
        else:
            lam_hi = mid
    lam = 0.5 * (lam_lo + lam_hi)
    return gap(lam)[1], lam


def wilson(p_hat, n, z=1.96):
    """ช่วงความเชื่อมั่นแบบ Wilson — ใช้ n ไม่เป็นจำนวนเต็มได้ (ขนาดตัวอย่างมีผล)"""
    den = 1.0 + z * z / n
    centre = (p_hat + z * z / (2 * n)) / den
    half = z * math.sqrt(p_hat * (1 - p_hat) / n + z * z / (4 * n * n)) / den
    return centre - half, centre + half


# ---------------------------------------------------------------------------
# ข้อมูลจากเล่ม
# ---------------------------------------------------------------------------

# ภาคแรก (EP1 15 ส.ค. 2025)
SPOT = 4645.07
C5000_ASK = 671.21
C8000_BID = 148.64
D = C5000_ASK - C8000_BID            # 522.57 เบี้ยสุทธิ Bull Call Spread
NO_PRICE = 0.77
HOURS_OPT = 3188                     # หน้า 42 — ชั่วโมงถึงชำระ Option
HOURS_PM = 3329                      # หน้า 42 — ชั่วโมงถึงสิ้นหน้าต่าง PM (ต่างกัน 141 ชม.)
RATE = 0.0422                        # ต้นทุนเงินที่เล่มใช้
BARRIER = 8000.0

# ราคาขาอื่นที่ถอดย้อนได้จากตัวเลขในเล่ม (ไม่ได้พิมพ์ตรง ๆ)
C7500_BID = C5000_ASK - 485.40       # หน้า 7: ขายเพดาน 7,500 แทน เบี้ยเหลือ 485.40
C5800_ASK = (506.00 - 210.99) + C8000_BID   # หน้า 31: 0.23×2,200 − D = 210.99
C6200_ASK = 158.92 / 0.9 + C7500_BID        # หน้า 25: 0.9 ชุด เสีย 158.92 ในกรณี ก

# ภาคใหม่ (Binance 17 ธ.ค. 2569, หน้า 45–51)
ETH_INDEX = 1390.6816
ETH_SPOT_BID = 1390.60
OPT_QUOTES = {                       # (ชนิด, strike, ข้างที่ใช้): ราคา
    ("C", 1400, "bid"): 16.00,
    ("P", 1400, "bid"): 25.60,
    ("P", 1340, "ask"): 6.00,
    ("C", 1460, "ask"): 2.40,
}


def eth_open_fee(premium):
    """หน้า 51: ค่าต่ำกว่าระหว่าง 0.024% ของดัชนี กับ 10% ของเบี้ย ต่อหน่วย"""
    return min(0.00024 * ETH_INDEX, 0.10 * premium)


def eth_settle_fee(X, intrinsic):
    """หน้า 51: ค่าต่ำกว่าระหว่าง 0.015% ของ X กับ 10% ของมูลค่าในเงิน (คิดทั้งขาซื้อและขาย)"""
    return min(0.00015 * X, 0.10 * intrinsic)


def pm_fee(shares, p):
    """หน้า 51: 0.01 × หุ้น × p(1−p) ต่อฝั่ง ปัดห้าตำแหน่ง"""
    return round(0.01 * shares * p * (1 - p), 5)


def option_pnl(legs, X):
    """legs = [(จำนวน +ซื้อ/−ขาย, ชนิด, strike, เบี้ย)] → กำไรสุทธิหลังค่าธรรมเนียมเมื่อชำระที่ X"""
    total = 0.0
    for qty, kind, K, prem in legs:
        intrinsic = pos(X - K) if kind == "C" else pos(K - X)
        n = abs(qty)
        total += qty * (intrinsic - prem)
        total -= n * (eth_open_fee(prem) + eth_settle_fee(X, intrinsic))
    return total


S1_LEGS = [(-1, "C", 1400, 16.00), (-1, "P", 1400, 25.60)]
S6_LEGS = S1_LEGS + [(+1, "P", 1340, 6.00), (+1, "C", 1460, 2.40)]


# ---------------------------------------------------------------------------
# ส่วนที่ 1 — ตัวเลขในเล่ม
# ---------------------------------------------------------------------------

def spread_payoff(S, lo=5000, hi=8000):
    return pos(S - lo) - pos(S - hi)


def grid_portfolios_p24():
    """หน้า 24: Spread ทีละ 0.1 ถึง 1, NO 0–3,000 หุ้น ผ่านเงื่อนไข ข และ ค"""
    count, best = 0, None
    for i in range(11):
        x = i / 10
        for n in range(3001):
            if -D * x - 0.77 * n >= -1000 - 1e-9 and (2500 - D) * x - 0.77 * n >= 1000 - 1e-9:
                count += 1
                v = -D * x + 0.23 * n
                if best is None or v > best[0] + 1e-12:
                    best = (v, x, n)
    return count, best


def best_pair_p25(debit, payoff_7500, n_cap=3000):
    """หน้า 25: ตรึงคู่ Strike หนึ่งคู่ ไล่ x ทีละ 0.1 และ n 0–n_cap ทำให้กรณี ก ดีที่สุด (n_cap = 0 คือห้าม PM)"""
    best = None
    for i in range(1, 11):
        x = i / 10
        for n in range(n_cap + 1):
            b = -debit * x - 0.77 * n
            c = (payoff_7500 - debit) * x - 0.77 * n
            if b >= -1000 - 1e-9 and c >= 1000 - 1e-9:
                a = -debit * x + 0.23 * n
                if best is None or a > best[0] + 1e-12:
                    best = (a, x, n)
    return best


def two_claims_worst(x, y, fixed=0.0):
    """หน้า 28–33: พอร์ตเดิม −1/−1/+5 สัญญาราคา 0.40 จ่าย 1 ในฝั่งตัวเอง"""
    down = -1 + 0.6 * x - 0.4 * y
    up = -1 - 0.4 * x + 0.6 * y
    mid = 5 - 0.4 * x - 0.4 * y
    return min(down, up, mid) - fixed


def best_integer_two_claims(budget, cap=12, fixed_cost=0.0):
    best = None
    for x, y in product(range(cap + 1), repeat=2):
        opened = (x > 0) + (y > 0)
        cost = 0.40 * (x + y) + fixed_cost * opened
        if cost <= budget + 1e-9:
            v = two_claims_worst(x, y, fixed_cost * opened)
            if best is None or v > best[0] + 1e-12:
                best = (v, x, y)
    return best


def p34_worst(k, y, n, d_set):
    """หน้า 34: Spot 100 + Put 90 (ล็อต 0.1) + YES แตะ ≤95 + NO ปิด ≤100 บนราคา PM = S + d

    ค่าต่ำสุดเป็น infimum: ตรวจจุดหัก จุดเท่ากับ และค่าที่เข้าใกล้ทั้งสองข้าง
    """
    eps = 1e-9
    worst = math.inf
    for d in d_set:
        pts = {0.0, 200.0}
        for bp in (90.0, 95.0 - d, 100.0 - d):
            for s in (bp - eps, bp, bp + eps):
                if 0 <= s <= 200:
                    pts.add(s)
        for S in pts:
            ref = S + d
            close_flag = 1.0 if ref <= 100 else 0.0
            for touch in ((1.0,) if ref <= 95 else (0.0, 1.0)):
                P = (S - 100 + k * (0.1 * pos(90 - S) - 0.25)
                     + y * (touch - 0.40) + n * (close_flag - 0.52))
                worst = min(worst, P)
    return worst


def p34_best(d_set):
    best = None
    for k, y, n in product(range(11), range(4), range(11)):
        if 0.25 * k + 0.40 * y + 0.52 * n <= 4.50 + 1e-9:
            v = p34_worst(k, y, n, d_set)
            if best is None or v > best[0] + 1e-12:
                best = (v, (k, y, n))
    return best


def weighted_extra_p32(h):
    num = den = 0.0
    for S in range(3000, 11001, 10):
        w = math.exp(-abs(S - SPOT) / h)
        num += w * min(pos(S - 5000), 200)
        den += w
    return num / den


def p49_integer(with_fees):
    """หน้า 49: เลือก a (NO ปิด>1,300) และ b (YES ปิด>1,500) เต็มหุ้น 0–100 ใช้เงินน้อยสุด"""
    if with_fees:
        lower = option_pnl(S1_LEGS, 1300)
        upper = option_pnl(S1_LEGS, 1510)
        middle = option_pnl(S1_LEGS, 1400)
    else:
        lower, upper, middle = 41.60 - 100, 41.60 - 110, 41.60
    best = None
    for a, b in product(range(101), repeat=2):
        cost = 0.150 * a + 0.054 * b
        if with_fees:
            cost += pm_fee(a, 0.150) + pm_fee(b, 0.054)
        if (lower + a - cost >= -30 - 1e-9 and upper + b - cost >= -30 - 1e-9
                and middle - cost >= 25 - 1e-9):
            if best is None or cost < best[0] - 1e-12:
                best = (cost, a, b, middle - cost)
    return best


def t1_profit(iv):
    """หน้า 108: ขาย C1400 18 ธ.ค. ที่ 16.00 ซื้อ C1400 25 ธ.ค. ที่ 55.80 ขายคืนเมื่อขาแรกจบที่ 1,400"""
    resale = max(bs_call(1400, 1400, 7 / 365, iv) - 1.0, 0.0)
    fees = eth_open_fee(16.00) + eth_open_fee(55.80) + min(0.00024 * 1400, 0.10 * resale)
    return resale, resale - 39.80 - fees


def book_checks():
    """คืนรายการ (หน้า, รายการ, ค่าที่คำนวณ, ค่าในเล่ม, ค่าคลาดเคลื่อนที่ยอม)"""
    out = []

    def add(page, label, got, want, tol=0.006):
        out.append((page, label, got, want, tol))

    # หน้า 5–7
    for S, want in ((4000, -522.57), (7500, 1977.43), (9000, 2477.43)):
        add(5, f"Spread ที่ {S}", spread_payoff(S) - D, want)
    add(5, "Call เดี่ยวที่ 9,000", 9000 - 5000 - C5000_ASK, 3328.79)
    add(5, "จุดคุ้มทุน Spread", 5000 + D, 5522.57)
    add(7, "r คุ้มทุนโลกสองราคา (%)", 100 * D / 2500, 20.90)
    add(7, "0.6 ชุด: เบี้ย", 0.6 * D, 313.54)
    add(7, "0.6 ชุด: กำไรที่ 7,500", 0.6 * (2500 - D), 1186.46)
    # หน้า 9–14
    add(10, "ไม่แตะ: Spread + NO 500", 2500 - D + 500 - 385, 2092.43)
    add(10, "เคยแตะ: Spread + NO 500", 2500 - D - 385, 1592.43)
    n_min = math.ceil((D - 400) / 0.23)
    n_max = math.floor((1000 - D) / 0.77)
    add(12, "จำนวนหุ้นต่ำสุด", n_min, 533, 0)
    add(12, "จำนวนหุ้นสูงสุด", n_max, 620, 0)
    add(12, "533 หุ้น แตะแล้วชำระต่ำ", -D - 0.77 * 533, -932.98)
    add(12, "620 หุ้น ไม่แตะชำระต่ำ", -D + 0.23 * 620, -379.97)
    add(12, "0.76 ชุด กำไรที่ 7,500", 0.76 * (2500 - D), 1502.85)
    sp = lambda S: S - 4607.08 + pos(4600 - S) - 666.18
    add(13, "Spot + Put ที่ 3,000", sp(3000), -673.26)
    add(13, "เพิ่ม NO 3,500 ชำระ 8,000 เคยแตะ", sp(8000) - 3500 * 0.77, 31.74)
    add(14, "ปิดก่อนกำหนด", 610 + 0.65 * 533 - (D + 0.77 * 533), 23.47)
    add(15, "ต้นทุนต่อเพดาน 1 ดอลลาร์", D / 3000, 0.17419, 6e-6)
    # หน้า 16–19
    for case, (S, H, want) in {"A": (4600, 0, 167.43), "B": (7500, 0, 2667.43),
                               "C": (8000, 1, 167.43), "D": (7500, 1, -332.57),
                               "E": (4600, 1, -2832.57)}.items():
        add(16, f"กรณี {case} ที่ n = 3,000", spread_payoff(S) - D + (1 - H - 0.77) * 3000, want)
    W, L = -D, 3000 - D
    add(17, "จุดตัด n = L − W", L - W, 3000)
    add(17, "กำไรต่ำสุดที่จุดตัด", W + 0.23 * (L - W), 167.43)
    add(19, "หุ้นขั้นต่ำเพื่อจ่ายเบี้ยครบ", math.ceil(D / 0.23), 2273, 0)
    add(19, "เพดานราคา p ≤ 1 − D/B", 1 - D / 1000, 0.47743, 6e-6)
    add(19, "เพดานราคาเมื่อล็อก 3,000 หุ้น", (1000 - D) / 3000, 0.15914, 6e-6)
    # หน้า 23–25
    x_star = 2000 / 2500
    add(23, "x ที่จุดตัด", x_star, 0.8, 1e-12)
    add(23, "n ที่จุดตัด", (1000 - D * x_star) / 0.77, 755.77)
    count, best = grid_portfolios_p24()
    add(24, "จำนวนชุดที่ผ่าน", count, 2807, 0)
    add(24, "ชุดที่ดีที่สุด: x", best[1], 0.8, 1e-12)
    add(24, "ชุดที่ดีที่สุด: n", best[2], 755, 0)
    add(24, "ชุดที่ดีที่สุด: กรณี ก", best[0], -244.41)
    add(24, "ขนาดต่ำสุดเมื่อห้าม PM", 1000 / (2500 - D), 0.5057, 6e-5)
    a, x, n = best_pair_p25(C5800_ASK - C7500_BID, 1700)
    add(25, "คู่ 5,800/7,500: x, n", (x, n), (1.0, 574), 0)
    add(25, "คู่ 5,800/7,500: กรณี ก", a, -125.82)
    a, x, n = best_pair_p25(C6200_ASK - C7500_BID, 1300, n_cap=0)
    add(25, "คู่ 6,200/7,500 ห้าม PM: x", x, 0.9, 1e-12)
    add(25, "คู่ 6,200/7,500 ห้าม PM: กรณี ก", a, -158.92)
    add(25, "คู่ 6,200/7,500 ห้าม PM: ที่ 7,500", 0.9 * (1300 - (C6200_ASK - C7500_BID)), 1011.08)
    add(25, "แตะแล้วชำระ 6,000 (5,800/7,500)", 200 - (C5800_ASK - C7500_BID) - 0.77 * 574, -499.82)
    # หน้า 27–33
    add(28, "x = y = 6 กำไรต่ำสุด", two_claims_worst(6, 6), 0.20)
    add(29, "LP งบ 4.60 ขาละ", 4.60 / 0.80, 5.75, 1e-12)
    add(29, "LP งบ 4.60 กำไรต่ำสุด", two_claims_worst(5.75, 5.75), 0.15)
    v, x, y = best_integer_two_claims(4.60)
    add(29, "จำนวนเต็มที่ดีที่สุด", (v, x, y), (0.0, 5, 5), 1e-9)
    add(29, "ใช้เงินหมด 6 กับ 5", two_claims_worst(6, 5), -0.40)
    add(30, "Shadow price ก่อน 4.80", (two_claims_worst(2.5, 2.5) - two_claims_worst(2, 2)) / 0.4, 0.25)
    add(31, "5,800/8,000 NO 2,200", min(2200, 2200) - (C5800_ASK - C8000_BID) - 0.77 * 2200, 210.99)
    add(32, "5,200/8,000 ตรึง NO 3,000", 2800 - 455.35 - 2310, 34.65)
    for h, want in ((500, 41.29), (1000, 70.18), (2000, 99.37)):
        add(32, f"เงินรับเพิ่มถ่วงน้ำหนัก h = {h}", weighted_extra_p32(h), want)
    v, x, y = best_integer_two_claims(5.10, fixed_cost=0.12)
    add(33, "ค่าเปิด 0.12/ขา งบ 5.10", (round(v, 10), x, y), (-0.04, 6, 6), 1e-9)
    # หน้า 34
    add(34, "จำนวนชุดจำนวนเต็มในงบ",
        sum(1 for k, y, n in product(range(11), range(4), range(11))
            if 0.25 * k + 0.40 * y + 0.52 * n <= 4.50 + 1e-9), 246, 0)
    for d_set, want_best, want_old in (((0,), -10.22, -10.22), ((0, 6), -11.06, -13.22),
                                       ((0, 10), -12.50, -14.22)):
        add(34, f"d ∈ {set(d_set)}: ค่าต่ำสุดใหม่", p34_best(d_set)[0], want_best)
        add(34, f"d ∈ {set(d_set)}: ถือ (10,3,1) ต่อ", p34_worst(10, 3, 1, d_set), want_old)
    # หน้า 35–40
    add(35, "ผลรวม 378 ช่วง", 167.43 + 184.01 - 235.21 - 48.85, 67.38)
    add(35, "ผลรวม 188 ช่วง", 167.43 + 259.68 - 123.44 - 48.42, 255.25)
    add(36, "ES95 ตัวอย่าง 100 รอบ", 500 + 20 * 2500 / 100, 1000)
    add(37, "จุดพลิกของ 185 ช่วง", math.ceil(533.4253 / 0.2176515), 2451, 0)
    add(37, "2,450 หุ้น", -533.4253 + 2450 * 0.2176515, -0.1791, 6e-5)
    add(39, "ราคาเฉลี่ยสูงสุดของ NO ที่เหลือ", (3000 - 770 - 580 - 50) / 2000, 0.80, 1e-12)
    add(40, "เฉลย ก", (20, -3.60 + 0.22 * 20), (20, 0.80), 1e-9)
    add(40, "เฉลย ข", (18, -3.60 + 0.22 * 18), (18, 0.36), 1e-9)
    add(40, "เฉลย ค (ขั้นต่ำ, เพดาน)", (math.ceil(3.60 / 0.22), math.floor(6.40 / 0.78)), (17, 8), 0)
    # หน้า 45–50, 57, 108, 110 — แบบจำลองค่าธรรมเนียมหน้า 51
    S1_TABLE = {1200: (-159.25, -28.40), 1300: (-59.26, -28.43), 1340: (-19.27, -28.24),
                1400: (40.93, 31.96), 1460: (-19.29, -28.26), 1500: (-59.29, -28.49),
                1600: (-159.31, -28.52)}
    for X, (base, alt) in S1_TABLE.items():
        add(57, f"S1 เดิมที่ {X}", option_pnl(S1_LEGS, X), base)
        add(57, f"S1 ทางเลือกที่ {X}", option_pnl(S6_LEGS, X), alt)
    pm_cost = 40 * 0.150 + 40 * 0.054 + pm_fee(40, 0.150) + pm_fee(40, 0.054)
    add(57, "ส่วนเพิ่ม PM เมื่อไม่จ่าย", -pm_cost, -8.23)
    add(57, "ส่วนเพิ่ม PM เมื่อจ่ายหนึ่งฝั่ง", 40 - pm_cost, 31.77)
    add(48, "ขาดทุนสูงสุดขั้นต้นเมื่อซื้อปีก", 60 - 33.20, 26.80)
    cost, a, b, mid = p49_integer(False)
    add(49, "ก่อนค่าธรรมเนียม (a, b)", (a, b), (37, 47), 0)
    add(49, "ก่อนค่าธรรมเนียม จ่าย PM", cost, 8.088, 6e-4)
    cost, a, b, mid = p49_integer(True)
    add(49, "รวมค่าธรรมเนียม (a, b)", (a, b), (38, 48), 0)
    add(49, "รวมค่าธรรมเนียม จ่าย PM", cost, 8.365, 6e-4)
    add(49, "รวมค่าธรรมเนียม กำไรกลาง", mid, 32.568, 6e-4)
    add(50, "SET50 ไม่มีปีก ที่ 1,040 (บาท)", (60 - 19.7) * 200, 8060, 1e-6)
    add(50, "SET50 มีปีก ขาดทุนสูงสุด (บาท)", (30 - 15.7) * 200, 2860, 1e-6)
    for iv, (resale, profit) in ((0.50, (37.67, -3.14)), (0.80, (60.85, 20.04)),
                                 (1.10, (84.00, 43.20))):
        got = t1_profit(iv)
        add(108, f"T1 IV {int(iv * 100)}% ราคาขายคืน", got[0], resale)
        add(108, f"T1 IV {int(iv * 100)}% กำไร", got[1], profit)
    pts = (1300, 1360, 1400, 1440, 1500)
    for w, want in (((5, 15, 60, 15, 5), 13.85), ((10, 20, 40, 20, 10), 3.79)):
        ev = sum(wi / 100 * option_pnl(S6_LEGS, X) for wi, X in zip(w, pts))
        add(110, f"S6 เฉลี่ยน้ำหนัก {'/'.join(map(str, w))}", ev, want)
    return out


def matches(got, want, tol):
    if isinstance(want, tuple):
        return len(got) == len(want) and all(matches(g, w, tol) for g, w in zip(got, want))
    return abs(got - want) <= tol + 1e-12


def report_book():
    rows = book_checks()
    bad = [r for r in rows if not matches(r[2], r[3], r[4])]
    print("=" * 72)
    print("ส่วนที่ 1 · คำนวณตัวเลขในเล่มซ้ำ")
    print("=" * 72)
    for page, label, got, want, tol in rows:
        ok = matches(got, want, tol)
        fmt = (lambda v: str(tuple(round(e, 4) if isinstance(e, float) else e for e in v))
               if isinstance(v, tuple) else f"{v:,.4f}".rstrip("0").rstrip("."))
        print(f"{'ผ่าน' if ok else 'ไม่ตรง':>6}  หน้า {page:>3}  {label:<38} ได้ {fmt(got):>16}  เล่ม {fmt(want)}")
    print(f"\nตรวจ {len(rows)} รายการ ผ่าน {len(rows) - len(bad)} ไม่ตรง {len(bad)}")
    return not bad


# ---------------------------------------------------------------------------
# ส่วนที่ 2 — เทียบราคา PM กับราคาที่ Option บอก
# ---------------------------------------------------------------------------

def implied_vols(r=0.0):
    T = HOURS_OPT / 8760
    quotes = {5000: C5000_ASK, 5800: C5800_ASK, 6200: C6200_ASK, 7500: C7500_BID, 8000: C8000_BID}
    return {K: implied_vol(SPOT, K, T, p, r) for K, p in quotes.items()}


def market_estimates(r=0.0):
    """ตัวเลขหลักของการเทียบตลาด (ไม่ใช้ Monte Carlo)"""
    T_opt, T_pm = HOURS_OPT / 8760, HOURS_PM / 8760
    ivs = implied_vols(r)
    sig = ivs[8000]
    dsig_dK = (ivs[8000] - ivs[7500]) / 500
    digital_flat = bs_digital(SPOT, BARRIER, T_opt, sig, r)
    digital_smile = digital_flat - bs_vega(SPOT, BARRIER, T_opt, sig, r) * dsig_dK
    spread_digital = (C7500_BID - C8000_BID) / 500
    return {
        "ivs": ivs,
        "digital_flat": digital_flat,
        "digital_smile": digital_smile,
        "spread_digital": spread_digital,
        "touch_opt": touch_prob_gbm(SPOT, BARRIER, T_opt, sig, r),
        "touch_pm": touch_prob_gbm(SPOT, BARRIER, T_pm, sig, r),
        "discount_pm": math.exp(-RATE * T_pm),
    }


def mc_touch(S0, B, T, sigma, r=0.0, lam=0.0, mu_j=0.0, delta_j=0.0,
             steps=600, paths=100_000, seed=1, K_check=None):
    """Monte Carlo ของ Q(แตะ B ภายใน T) — ใช้ Brownian bridge ระหว่างก้าวเพื่อเฝ้าดูต่อเนื่อง

    ถ้าให้ K_check จะคืนราคา Call ที่ K_check (ส่วนลดแล้ว) จากเส้นทางเดียวกันด้วย ใช้ตรวจการปรับเทียบ
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    dt = T / steps
    kappa = math.exp(mu_j + 0.5 * delta_j * delta_j) - 1.0
    drift = (r - lam * kappa - 0.5 * sigma * sigma) * dt
    b = math.log(B / S0)
    x = np.zeros(paths)
    hit = np.zeros(paths, dtype=bool)
    for _ in range(steps):
        x_pre = x + drift + sigma * math.sqrt(dt) * rng.standard_normal(paths)
        alive = ~hit
        # Brownian bridge: โอกาสข้าม b ระหว่าง x กับ x_pre โดยไม่เห็นที่ปลาย
        both_below = alive & (x < b) & (x_pre < b)
        p_cross = np.exp(-2.0 * (b - x[both_below]) * (b - x_pre[both_below]) / (sigma * sigma * dt))
        crossed = np.zeros(paths, dtype=bool)
        crossed[both_below] = rng.random(both_below.sum()) < p_cross
        hit |= alive & ((x_pre >= b) | crossed)
        if lam > 0:
            nj = rng.poisson(lam * dt, paths)
            jumps = np.where(nj > 0, mu_j * nj + delta_j * np.sqrt(nj) * rng.standard_normal(paths), 0.0)
            x_pre = x_pre + jumps
            hit |= x_pre >= b
        x = x_pre
    out = {"touch": float(hit.mean()), "touch_se": float(hit.std() / math.sqrt(paths)),
           "terminal": float((x > b).mean())}
    if K_check is not None:
        payoff = np.maximum(S0 * np.exp(x) - K_check, 0.0) * math.exp(-r * T)
        out["call"] = float(payoff.mean())
        out["call_se"] = float(payoff.std() / math.sqrt(paths))
    return out


JUMP_CASES = [  # ปรับ σ ให้ C8000 ตรงอย่างเดียว: (ชื่อ, λ ต่อปี, μ_J, δ_J)
    ("กระโดดใหญ่ สมมาตร", 3.0, 0.00, 0.20),
    ("กระโดดใหญ่ เอียงลง", 3.0, -0.10, 0.20),
]
TWO_STRIKE_CASES = [  # ปรับ (σ, λ) ให้ C5000 และ C8000 ตรง: (ชื่อ, μ_J, δ_J, ช่วงค้น λ)
    ("ขึ้นถี่ +10% ตรงสอง Strike", 0.10, 0.10, (6.0, 8.0)),
    ("ขึ้น +15% ตรงสอง Strike", 0.15, 0.10, (3.0, 4.0)),
    ("ขึ้นแรง +20% ตรงสอง Strike", 0.20, 0.15, (1.0, 1.5)),
]


def report_market(paths=100_000, seed=1):
    print("\n" + "=" * 72)
    print("ส่วนที่ 2 · ราคา Option บอกโอกาสแตะ 8,000 เท่าไร เทียบ NO 0.77")
    print("=" * 72)
    for r in (0.0, RATE):
        m = market_estimates(r)
        print(f"\nดอกเบี้ยในแบบจำลอง r = {r:.2%} (ถอด IV จาก Spot ในเล่ม — Deribit จริงใช้ราคาฟิวเจอร์ส"
              " IV จึงต่ำกว่านี้ ดูข้อมูลจริงที่ payoff_studio_live.py ep1)")
        print("  IV ที่ถอดได้: " + "  ".join(f"{K:,}: {v:.1%}" for K, v in m["ivs"].items()))
        print(f"  Q(ปิด > 8,000 ที่วันชำระ)  BS ไม่ปรับ smile {m['digital_flat']:.3f}"
              f" | ปรับ smile {m['digital_smile']:.3f} | (C7500−C8000)/500 = {m['spread_digital']:.3f}")
        print(f"  Q(แตะ 8,000) GBM ถึงวันชำระ Option {m['touch_opt']:.3f}"
              f" | ถึงสิ้นหน้าต่าง PM (+141 ชม.) {m['touch_pm']:.3f}")
        fair_no = m["discount_pm"] * (1 - m["touch_pm"])
        print(f"  ราคา NO ที่สอดคล้องภายใต้ Q (หักส่วนลด {RATE:.2%}) ≈ {fair_no:.3f}"
              f" เทียบราคาซื้อ {NO_PRICE:.2f} → ส่วนต่าง {fair_no - NO_PRICE:+.3f} ต่อหุ้น")
    try:
        import numpy  # noqa: F401
    except ImportError:
        print("\n(ไม่มี NumPy — ข้าม Monte Carlo)")
        return True
    T_opt, T_pm = HOURS_OPT / 8760, HOURS_PM / 8760
    sig = implied_vols()[8000]
    mc = mc_touch(SPOT, BARRIER, T_pm, sig, steps=555, paths=paths, seed=seed)
    print(f"\nMonte Carlo GBM σ = {sig:.1%}, {paths:,} เส้นทาง: Q(แตะ) = {mc['touch']:.3f} ± {1.96 * mc['touch_se']:.3f}"
          f" (สูตรปิด {touch_prob_gbm(SPOT, BARRIER, T_pm, sig):.3f})")
    print("\nความไวต่อแบบจำลอง: ทุกแถวปรับให้ราคา C8000 = 148.64 พอดี (r = 0)")
    print(f"  {'กรณี':<26}{'σ ต่อเนื่อง':>11}{'λ/ปี':>6}{'C5000 จำลอง':>13}{'Q(แตะ) PM':>11}{'Q(ปิด>8,000)':>14}{'อัตราส่วน':>10}")
    for row in model_sensitivity(paths=paths, seed=seed):
        print(f"  {row['name']:<26}{row['sigma']:>11.1%}{row['lam']:>6.2f}{row['c5000']:>13.2f}"
              f"{row['touch_pm']:>11.3f}{row['terminal']:>14.3f}{row['ratio']:>10.2f}")
    print(f"  C5000 ตลาด = {C5000_ASK} — แถวที่ห่างมากไม่เข้ากับ smile ทั้งเส้น สามแถวท้ายปรับให้ตรงทั้งสอง Strike")
    print("  อัตราส่วน = Q(แตะถึงวันชำระ) ÷ Q(ปิดเหนือ 8,000) — การกระโดดข้ามเกณฑ์ (overshoot) ทำให้ต่ำลง")
    return True


def model_sensitivity(paths=100_000, seed=1):
    """แต่ละแบบจำลองที่ราคา C8000 ตรงตลาด: Q(แตะ) ถึงสิ้นหน้าต่าง PM และอัตราส่วนแตะต่อปิดเหนือ"""
    T_opt, T_pm = HOURS_OPT / 8760, HOURS_PM / 8760
    cases = [("GBM (ไม่มีการกระโดด)", implied_vols()[8000], 0.0, 0.0, 0.0)]
    for name, lam, mu_j, dj in JUMP_CASES:
        cases.append((name, calibrate_merton_sigma(SPOT, BARRIER, T_opt, C8000_BID, lam, mu_j, dj),
                      lam, mu_j, dj))
    for name, mu_j, dj, (lam_lo, lam_hi) in TWO_STRIKE_CASES:
        s, lam = calibrate_merton_two_strikes(SPOT, T_opt, 5000, C5000_ASK, BARRIER, C8000_BID,
                                              mu_j, dj, lam_lo, lam_hi)
        cases.append((name, s, lam, mu_j, dj))
    rows = []
    for name, s, lam, mu_j, dj in cases:
        mopt = mc_touch(SPOT, BARRIER, T_opt, s, lam=lam, mu_j=mu_j, delta_j=dj,
                        steps=531, paths=paths, seed=seed)
        mpm = mc_touch(SPOT, BARRIER, T_pm, s, lam=lam, mu_j=mu_j, delta_j=dj,
                       steps=555, paths=paths, seed=seed)
        rows.append({"name": name, "sigma": s, "lam": lam,
                     "c5000": merton_call(SPOT, 5000, T_opt, s, lam, mu_j, dj),
                     "touch_pm": mpm["touch"], "terminal": mopt["terminal"],
                     "ratio": mopt["touch"] / mopt["terminal"]})
    return rows


# ---------------------------------------------------------------------------
# ส่วนที่ 3 — ข้อมูลอิสระจริงในช่วงที่ทับกัน
# ---------------------------------------------------------------------------

def effective_n_rule(n_windows, step_days=7, window_days=139):
    """กฎหยาบ: จำนวนช่วงอิสระ ≈ ช่วงเวลาที่ข้อมูลครอบคลุม ÷ ความยาวหนึ่งช่วง"""
    return n_windows * step_days / window_days


def simulate_overlap(n_windows=378, sims=400, sigma=0.80, step_days=7, window_days=139,
                     bars_per_day=6, seed=7):
    """จำลอง GBM แท่ง 4 ชม. แล้วนับสัดส่วนช่วงที่เคยขึ้นถึง +ln(8000/4645.07) จากจุดเริ่มช่วง

    คืนค่าเฉลี่ยของสัดส่วน, ส่วนเบี่ยงเบนข้ามการจำลอง และ n อิสระที่เทียบเท่า p(1−p)/var
    """
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view
    rng = np.random.default_rng(seed)
    dt = 1 / (365 * bars_per_day)
    w = window_days * bars_per_day
    step = step_days * bars_per_day
    length = (n_windows - 1) * step + w + 1
    level = math.log(BARRIER / SPOT)
    freqs = np.empty(sims)
    for i in range(sims):
        z = rng.standard_normal(length - 1)
        x = np.concatenate([[0.0], np.cumsum(-0.5 * sigma * sigma * dt + sigma * math.sqrt(dt) * z)])
        win = sliding_window_view(x, w + 1)[::step][:n_windows]
        freqs[i] = ((win.max(axis=1) - win[:, 0]) >= level).mean()
    p, sd = float(freqs.mean()), float(freqs.std(ddof=1))
    return {"p": p, "sd": sd, "n_eff": p * (1 - p) / (sd * sd)}


def report_sample(sims=400, seed=7):
    print("\n" + "=" * 72)
    print("ส่วนที่ 3 · ช่วง 139 วันที่เริ่มทุกสัปดาห์ มีข้อมูลอิสระจริงกี่ช่วง")
    print("=" * 72)
    rule = {n: effective_n_rule(n) for n in (378, 188)}
    print(f"กฎหยาบ (ครอบคลุม ÷ ความยาวช่วง): 378 ช่วง ≈ {rule[378]:.1f} อิสระ, 188 ช่วง ≈ {rule[188]:.1f}")
    ratio = {}
    try:
        for n in (378, 188):
            sim = simulate_overlap(n_windows=n, sims=sims, seed=seed)
            ratio[n] = sim["n_eff"]
            print(f"จำลอง GBM σ 80% {sims} รอบ ({n} ช่วง): สัดส่วนแตะเฉลี่ย {sim['p']:.3f}"
                  f" ส่วนเบี่ยงเบน {sim['sd']:.3f} → เทียบเท่า {sim['n_eff']:.1f} ช่วงอิสระ")
    except ImportError:
        print("(ไม่มี NumPy — ใช้กฎหยาบอย่างเดียว)")
    print("\nช่วงความเชื่อมั่น 95% (Wilson) ของสัดส่วนแตะในเล่ม")
    for label, k, n in (("ทั้งหมด", 129, 378), ("แท่งครบ", 33, 188)):
        p_hat = k / n
        line = f"  {label:<8} {k}/{n} = {p_hat:.3f}  ถ้านับทุกช่วงอิสระ {wilson(p_hat, n)[0]:.2f}–{wilson(p_hat, n)[1]:.2f}"
        ne = ratio.get(n, rule[n])
        lo, hi = wilson(p_hat, ne)
        line += f"  | ใช้ n อิสระ {ne:.1f}: {lo:.2f}–{hi:.2f}"
        print(line)
    print(f"  ราคา NO {NO_PRICE} เทียบเท่าโอกาสแตะ {1 - NO_PRICE:.2f} — หน้า 11 ต้องแยกโอกาสไม่แตะ 74% กับ 80%")
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("section", nargs="?", default="all", choices=["all", "book", "market", "sample"])
    ap.add_argument("--paths", type=int, default=100_000, help="จำนวนเส้นทาง Monte Carlo ส่วนที่ 2")
    ap.add_argument("--sims", type=int, default=400, help="จำนวนรอบจำลองส่วนที่ 3")
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args(argv)
    ok = True
    if args.section in ("all", "book"):
        ok &= report_book()
    if args.section in ("all", "market"):
        ok &= report_market(paths=args.paths, seed=args.seed)
    if args.section in ("all", "sample"):
        ok &= report_sample(sims=args.sims, seed=args.seed + 6)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
