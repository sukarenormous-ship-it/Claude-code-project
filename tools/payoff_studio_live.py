#!/usr/bin/env python3
"""ดึงราคาจริงจาก Deribit และ Polymarket แล้วเทียบโอกาสที่สองตลาดตั้งราคาไว้

    python3 tools/payoff_studio_live.py                 # ดึงภาพราคาตอนนี้ บันทึก แล้ววิเคราะห์
    python3 tools/payoff_studio_live.py analyze FILE    # วิเคราะห์ไฟล์ที่บันทึกไว้ (ไม่ต่อเครือข่าย)
    python3 tools/payoff_studio_live.py ep1             # ตรวจราคากรณีศึกษา EP1 (15 ส.ค. 2025) กับข้อมูลย้อนหลัง

แหล่งข้อมูล (API สาธารณะ ไม่ต้องใช้บัญชี ไม่ส่งข้อมูลผู้ใช้)
  Deribit   chain Option ETH, ราคาฟิวเจอร์ส, แท่งราคา ETH-PERPETUAL, การซื้อขายย้อนหลัง
  Polymarket  ตลาด Above / Range / Touch ที่เล่มอ้าง (Gamma) สมุดคำสั่ง (CLOB) และราคาย้อนหลัง (data-api)

Binance ตอบ HTTP 451 จากตำแหน่งของเครื่องนี้ จึงใช้ Deribit แทน ทั้งที่ Polymarket ตัดสินด้วย Binance ETH/USDT
ผลจึงมีความต่างของแหล่งราคา (USD กับ USDT, ดัชนีหลายตลาดกับตลาดเดียว) ต้องเผื่อไว้เสมอ

Q ในที่นี้คือความน่าจะเป็นภายใต้มาตรวัดกำหนดราคาที่ถอดจาก Option ไม่ใช่โอกาสเกิดจริง
"""

import argparse
import datetime as dt
import json
import math
import os
import re
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from payoff_studio_check import bs_call, implied_vol, norm_cdf, touch_prob_gbm  # noqa: E402

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
DERIBIT = "https://www.deribit.com/api/v2/public/"
DERIBIT_HIST = "https://history.deribit.com/api/v2/public/"
GAMMA = "https://gamma-api.polymarket.com/"
CLOB = "https://clob.polymarket.com/"
PM_DATA = "https://data-api.polymarket.com/"
YEAR = 365.0 * 86400.0

PM_EVENTS = {  # slug ตามหน้า 111 ของเล่ม
    "above": "ethereum-above-on-december-18-2026",
    "range": "ethereum-price-on-december-18-2026",
    "touch": "what-price-will-ethereum-hit-december-14-20-2026",
}
TOUCH_WINDOW_START = dt.datetime(2026, 12, 14, 5, 0, tzinfo=dt.timezone.utc)   # 00:00 ET


# ---------------------------------------------------------------------------
# เครือข่าย
# ---------------------------------------------------------------------------

def fetch(url, params=None, tries=4):
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "payoff-studio-check/1.0"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 ** i)


def ms(t):
    return int(t.timestamp() * 1000)


# ---------------------------------------------------------------------------
# เก็บภาพราคา
# ---------------------------------------------------------------------------

def take_snapshot():
    now = dt.datetime.now(dt.timezone.utc)
    chain = fetch(DERIBIT + "get_book_summary_by_currency", {"currency": "ETH", "kind": "option"})["result"]
    instr = fetch(DERIBIT + "get_instruments", {"currency": "ETH", "kind": "option", "expired": "false"})["result"]
    expiry = {i["instrument_name"]: i["expiration_timestamp"] for i in instr}
    options = [{
        "name": o["instrument_name"], "expiry_ms": expiry.get(o["instrument_name"]),
        "bid": o.get("bid_price"), "ask": o.get("ask_price"), "mark": o.get("mark_price"),
        "mark_iv": o.get("mark_iv"), "underlying": o.get("underlying_price"),
        "open_interest": o.get("open_interest"), "time_ms": o.get("creation_timestamp"),
    } for o in chain if o["instrument_name"] in expiry]
    index = fetch(DERIBIT + "get_index_price", {"index_name": "eth_usd"})["result"]["index_price"]
    perp = fetch(DERIBIT + "get_tradingview_chart_data", {
        "instrument_name": "ETH-PERPETUAL", "resolution": "1",
        "start_timestamp": ms(TOUCH_WINDOW_START), "end_timestamp": ms(now)})["result"]
    markets = []
    for kind, slug in PM_EVENTS.items():
        for ev in fetch(GAMMA + "events", {"slug": slug}):
            for mk in ev.get("markets", []):
                tokens = json.loads(mk.get("clobTokenIds") or "[]")
                row = {"kind": kind, "question": mk["question"], "slug": mk["slug"],
                       "closed": bool(mk.get("closed")), "end": mk.get("endDate"),
                       "outcome_prices": mk.get("outcomePrices"), "yes_token": tokens[0] if tokens else None}
                if not row["closed"] and row["yes_token"]:
                    book = fetch(CLOB + "book", {"token_id": row["yes_token"]})
                    bids = sorted(book.get("bids", []), key=lambda x: -float(x["price"]))
                    asks = sorted(book.get("asks", []), key=lambda x: float(x["price"]))
                    row["bids"] = [(float(b["price"]), float(b["size"])) for b in bids[:5]]
                    row["asks"] = [(float(a["price"]), float(a["size"])) for a in asks[:5]]
                markets.append(row)
    return {"taken_utc": now.isoformat(), "deribit_index": index, "options": options,
            "perp_1m": {"high": max(perp["high"]), "low": min(perp["low"]),
                        "from_utc": TOUCH_WINDOW_START.isoformat(), "bars": len(perp["ticks"])},
            "polymarket": markets}


# ---------------------------------------------------------------------------
# Smile และความน่าจะเป็นจาก Option
# ---------------------------------------------------------------------------

def build_smiles(snap, max_rel_spread=0.6):
    """แต่ละวันหมดอายุ: [(K, IV กลาง)] จาก Option ฝั่ง OTM ที่มีทั้ง Bid และ Ask

    ราคา Deribit เป็น ETH แปลงเป็นดอลลาร์ด้วยราคาอ้างอิง (forward) แล้วถอด IV แบบ Black r = 0
    ตัดราคาที่ส่วนต่าง Bid–Ask เกิน max_rel_spread ของราคากลางทิ้ง — Option ปลายปีกมักเสนอกันแค่
    1–4 tick (0.0001 ETH) ทำให้ IV กลางกระโดดและความหนาแน่นที่ถอดได้ติดลบ
    """
    t0 = dt.datetime.fromisoformat(snap["taken_utc"]).timestamp()
    by_exp = {}
    for o in snap["options"]:
        _, exp, k, cp = o["name"].split("-")
        K, F = float(k), o["underlying"]
        T = (o["expiry_ms"] / 1000 - t0) / YEAR
        if T <= 0 or not o["bid"] or not o["ask"] or (cp == "C") != (K >= F):
            continue
        if (o["ask"] - o["bid"]) > max_rel_spread * 0.5 * (o["bid"] + o["ask"]):
            continue
        mid = 0.5 * (o["bid"] + o["ask"]) * F
        call = mid if cp == "C" else mid + F - K
        try:
            iv = implied_vol(F, K, T, call)
        except ValueError:
            continue
        e = by_exp.setdefault(exp, {"T": T, "F": F, "nodes": []})
        e["nodes"].append((K, iv))
    for e in by_exp.values():
        e["nodes"].sort()
    return sorted(by_exp.values(), key=lambda e: e["T"])


def iv_at(nodes, K):
    """เส้นตรงระหว่างจุด ค่าคงที่นอกช่วง"""
    if K <= nodes[0][0]:
        return nodes[0][1]
    if K >= nodes[-1][0]:
        return nodes[-1][1]
    for (k1, v1), (k2, v2) in zip(nodes, nodes[1:]):
        if k1 <= K <= k2:
            return v1 + (v2 - v1) * (K - k1) / (k2 - k1)


def surface(smiles, K, tau):
    """(F, σ) ที่ระยะเวลา tau ปี — ความแปรปรวนรวม σ²T เป็นเส้นตรงในเวลาที่ Strike เดียวกัน"""
    if tau <= smiles[0]["T"]:
        return smiles[0]["F"], iv_at(smiles[0]["nodes"], K)
    if tau >= smiles[-1]["T"]:
        return smiles[-1]["F"], iv_at(smiles[-1]["nodes"], K)
    for a, b in zip(smiles, smiles[1:]):
        if a["T"] <= tau <= b["T"]:
            wa = iv_at(a["nodes"], K) ** 2 * a["T"]
            wb = iv_at(b["nodes"], K) ** 2 * b["T"]
            x = (tau - a["T"]) / (b["T"] - a["T"])
            w = wa + (wb - wa) * x
            F = a["F"] + (b["F"] - a["F"]) * x
            return F, math.sqrt(max(w, 1e-12) / tau)


def q_above(smiles, K, tau, h=0.5):
    """Q(S_tau > K) = −∂C/∂K บนพื้นผิว IV (รวมผลความชันของ smile)"""
    def call(k):
        F, s = surface(smiles, k, tau)
        return bs_call(F, k, tau, s)
    return -(call(K + h) - call(K - h)) / (2 * h)


def call_spread_bracket(smile, K):
    """ช่วงของ Q(S_T > K) ที่วันหมดอายุของ smile จาก Call spread รอบ K (ราคากลาง, ไม่อิงแบบจำลอง)

    (C(K) − C(K+Δ))/Δ ≤ Q(S_T > K) ≤ (C(K−Δ) − C(K))/Δ เพราะราคา Call นูนใน Strike
    """
    F, T = smile["F"], smile["T"]
    price = {k: bs_call(F, k, T, v) for k, v in smile["nodes"]}
    ks = sorted(price)
    if K not in price or K == ks[0] or K == ks[-1]:
        return None
    i = ks.index(K)
    lo = (price[K] - price[ks[i + 1]]) / (ks[i + 1] - K)
    hi = (price[ks[i - 1]] - price[K]) / (K - ks[i - 1])
    return lo, hi


def touch_prob(S0, B, tau, sigma, mu_log):
    """Q(แตะ B ภายใน tau) ทั้งขาขึ้นและขาลง — log S มี drift mu_log"""
    if tau <= 0:
        return 0.0
    if B >= S0:
        r = mu_log + 0.5 * sigma * sigma
        return touch_prob_gbm(S0, B, tau, sigma, r)
    b = math.log(B / S0)
    v = sigma * math.sqrt(tau)
    return (norm_cdf((b - mu_log * tau) / v)
            + math.exp(2 * mu_log * b / (sigma * sigma)) * norm_cdf((b + mu_log * tau) / v))


# ---------------------------------------------------------------------------
# เทียบกับ Polymarket
# ---------------------------------------------------------------------------

def parse_market(q):
    s = q.replace(",", "")
    if m := re.search(r"above \$(\d+)", s):
        return ("gt", float(m.group(1)))
    if m := re.search(r"between \$(\d+) and \$(\d+)", s):
        return ("range", float(m.group(1)), float(m.group(2)))
    if m := re.search(r"less than \$(\d+)", s):
        return ("lt", float(m.group(1)))
    if m := re.search(r"greater than \$(\d+)", s):
        return ("gt", float(m.group(1)))
    if m := re.search(r"reach \$(\d+)", s):
        return ("up", float(m.group(1)))
    if m := re.search(r"dip to \$(\d+)", s):
        return ("down", float(m.group(1)))
    return None


def compare(snap):
    smiles = build_smiles(snap)
    t0 = dt.datetime.fromisoformat(snap["taken_utc"])
    spot = snap["deribit_index"]
    hi, lo = snap["perp_1m"]["high"], snap["perp_1m"]["low"]
    rows = []
    for mk in snap["polymarket"]:
        spec = parse_market(mk["question"])
        if mk["closed"] or not spec or not mk.get("bids") or not mk.get("asks"):
            continue
        tau = (dt.datetime.fromisoformat(mk["end"].replace("Z", "+00:00")) - t0).total_seconds() / YEAR
        kind = spec[0]
        note = ""
        if kind == "gt":
            q_lo = q_hi = q_above(smiles, spec[1], tau)
        elif kind == "lt":
            q_lo = q_hi = 1 - q_above(smiles, spec[1], tau)
        elif kind == "range":
            q_lo = q_hi = q_above(smiles, spec[1], tau) - q_above(smiles, spec[2], tau)
        else:
            B = spec[1]
            already = hi >= B if kind == "up" else lo <= B
            if already:
                q_lo = q_hi = 1.0
                note = "แตะแล้วตาม ETH-PERPETUAL"
            else:
                # สองวิธีที่ให้ขอบเขต: GBM ที่ IV ของเกณฑ์ (เกินจริงเมื่อ skew ชัน)
                # กับ 2 × ดิจิทัลจาก smile (หลักสะท้อน ใช้ความเอียงของ smile ทั้งเส้น)
                F, s = surface(smiles, B, tau)
                gbm = touch_prob(spot, B, tau, s, math.log(F / spot) / tau - 0.5 * s * s)
                d = q_above(smiles, B, tau)
                refl = min(1.0, 2 * (d if kind == "up" else 1 - d))
                q_lo, q_hi = min(gbm, refl), max(gbm, refl)
                gap = (B - hi) if kind == "up" else (lo - B)
                note = f"ห่างจุดสุดขั้วที่ผ่านมา {gap:,.1f}"
        bid, ask = mk["bids"][0][0], mk["asks"][0][0]
        rows.append({"kind": mk["kind"], "question": mk["question"], "q_lo": q_lo, "q_hi": q_hi,
                     "bid": bid, "ask": ask, "bid_size": mk["bids"][0][1], "ask_size": mk["asks"][0][1],
                     "buy_yes_edge": q_lo - ask, "buy_no_edge": bid - q_hi, "note": note})
    return smiles, rows


def report(snap):
    smiles, rows = compare(snap)
    print("=" * 78)
    print(f"ภาพราคา {snap['taken_utc'][:19]} UTC · ดัชนี Deribit {snap['deribit_index']:,.2f}"
          f" · ช่วงแตะตั้งแต่ 14 ธ.ค.: สูง {snap['perp_1m']['high']:,.2f} ต่ำ {snap['perp_1m']['low']:,.2f}")
    print("=" * 78)
    print("วันหมดอายุที่ใช้: " + ", ".join(
        f"{s['T'] * 365:.2f} วัน ({len(s['nodes'])} Strike)" for s in smiles[:6]))
    print(f"\n{'ตลาด':<44}{'Bid':>6}{'Ask':>6}{'Q Option':>14}{'ซื้อ YES':>10}{'ซื้อ NO':>9}")
    for r in rows:
        q = r["question"].replace("Will the price of Ethereum be ", "").replace("Will Ethereum ", "")
        q = q.replace(" on December 18?", "").replace(" December 14-20?", "")
        flag = " ◀" if max(r["buy_yes_edge"], r["buy_no_edge"]) > 0.02 else ""
        band = f"{r['q_lo']:.3f}" if r["q_lo"] == r["q_hi"] else f"{r['q_lo']:.3f}–{r['q_hi']:.3f}"
        print(f"[{r['kind']:<5}] {q:<36}{r['bid']:>6.3f}{r['ask']:>6.3f}{band:>14}"
              f"{r['buy_yes_edge']:>+10.3f}{r['buy_no_edge']:>+9.3f}{flag}  {r['note']}")
    print("\nซื้อ YES = Q ต่ำ − Ask, ซื้อ NO = Bid − Q สูง (ต่อหุ้น ก่อนค่าธรรมเนียม) ◀ = เกิน 2 เซนต์")
    print("Touch แสดงช่วงระหว่าง GBM ที่ IV ของเกณฑ์ กับ 2 × ดิจิทัลจาก smile — ใช้ขอบที่ระวังกว่าเสมอ")
    print("ยังไม่รวม: ความต่าง Binance USDT กับ Deribit USD, ความลึกของสมุด, ค่าธรรมเนียม, Q ≠ โอกาสจริง")
    return rows


# ---------------------------------------------------------------------------
# EP1 — ตรวจราคาในเล่มกับข้อมูลย้อนหลัง
# ---------------------------------------------------------------------------

EP1_DAY = dt.datetime(2025, 8, 15, tzinfo=dt.timezone.utc)
EP1_STRIKES = (5000, 5800, 6200, 7500, 8000)
EP1_BOOK_USD = {5000: 671.21, 8000: 148.64}               # หน้า 15
EP1_PM_TOKEN_YES = "74506979693843962080154121859467197249348465510614170753380333192495557936975"
EP1_EXPIRY = dt.datetime(2025, 12, 26, 8, 0, tzinfo=dt.timezone.utc)
EP1_PM_END = dt.datetime(2026, 1, 1, 4, 59, tzinfo=dt.timezone.utc)   # 31 ธ.ค. 2025 23:59 ET


def fetch_ep1(hours=6):
    """การซื้อขาย Option 26DEC25 ช่วง hours ชั่วโมงแรกของ 15 ส.ค. 2025 + ฟิวเจอร์ส + ราคา PM + ผลจริง"""
    start, end = ms(EP1_DAY), ms(EP1_DAY + dt.timedelta(hours=hours))
    trades = {}
    for K in EP1_STRIKES:
        res = fetch(DERIBIT_HIST + "get_last_trades_by_instrument_and_time", {
            "instrument_name": f"ETH-26DEC25-{K}-C", "start_timestamp": start,
            "end_timestamp": end, "count": 1000, "sorting": "asc"})["result"]["trades"]
        trades[K] = [{"t": x["timestamp"], "price": x["price"], "iv": x["iv"],
                      "index": x["index_price"], "side": x["direction"]} for x in res]
    fut = fetch(DERIBIT + "get_tradingview_chart_data", {
        "instrument_name": "ETH-26DEC25", "resolution": "60", "start_timestamp": start,
        "end_timestamp": end})["result"]
    pm = []
    for h in range(0, 24, 3):
        as_of = int((EP1_DAY + dt.timedelta(hours=h)).timestamp())
        d = fetch(PM_DATA + "v2/prices-history", {"token_id": EP1_PM_TOKEN_YES, "as_of": as_of})["data"]
        if d:
            pm.append({"as_of": as_of, "bucket": d[0]["timestamp"], "yes": d[0]["price"]})
    realized = fetch(DERIBIT + "get_tradingview_chart_data", {
        "instrument_name": "ETH-PERPETUAL", "resolution": "1D", "start_timestamp": ms(EP1_DAY),
        "end_timestamp": ms(EP1_PM_END)})["result"]
    return {"trades": trades, "futures": {"t": fut["ticks"], "close": fut["close"]},
            "pm_yes": pm, "perp_max_after": max(realized["high"]), "fetched_utc": dt.datetime.now(dt.timezone.utc).isoformat()}


def analyze_ep1(h, book_spot=4645.07):
    """สรุปการซื้อขายจริงเทียบราคาในเล่ม แล้วประมาณ Q(แตะ 8,000) สองวิธี

    Deribit ถอด IV ด้วย Black บนราคาฟิวเจอร์ส (ราคา ETH ≈ Black(F)/F) ส่วนเล่มแปลงราคา ETH
    เป็นดอลลาร์ด้วย Spot 4,645.07 (671.21 ÷ 4,645.07 = 0.1445 ETH พอดี) จึงเทียบกันที่หน่วย ETH
    """
    fut_t, fut_c = h["futures"]["t"], h["futures"]["close"]

    def futures_at(t):
        return fut_c[max([j for j, x in enumerate(fut_t) if x <= t] or [0])]

    out = {}
    for K, ts in h["trades"].items():
        K = int(K)
        if not ts:
            continue
        px = sorted(x["price"] for x in ts)
        ivs = sorted(x["iv"] for x in ts)
        out[K] = {"n": len(ts), "eth_median": px[len(px) // 2], "eth_min": px[0], "eth_max": px[-1],
                  "iv_median": ivs[len(ivs) // 2] / 100,
                  "book_eth": EP1_BOOK_USD[K] / book_spot if K in EP1_BOOK_USD else None}
    trades8000 = h["trades"].get(8000) or h["trades"]["8000"]
    ref = trades8000[0]
    F, S = futures_at(ref["t"]), ref["index"]
    t_ref = dt.datetime.fromtimestamp(ref["t"] / 1000, dt.timezone.utc)
    T_fut = (EP1_EXPIRY - t_ref).total_seconds() / YEAR
    T_pm = (EP1_PM_END - t_ref).total_seconds() / YEAR
    sigma = out[8000]["iv_median"]
    basis = math.log(F / S) / T_fut
    q_gbm = touch_prob(S, 8000, T_pm, sigma, basis - 0.5 * sigma * sigma)
    q_no_basis = touch_prob(S, 8000, T_pm, sigma, -0.5 * sigma * sigma)
    # 2 × ดิจิทัลที่วันหมดอายุ Option โดย IV เป็นเส้นตรงระหว่าง 7,500 กับ 8,000 (รวมความชัน smile)
    q_refl = None
    if 7500 in out:
        slope = (out[8000]["iv_median"] - out[7500]["iv_median"]) / 500
        iv = lambda k: sigma + slope * (k - 8000)
        call = lambda k: bs_call(F, k, T_fut, iv(k))
        q_refl = 2 * (-(call(8000.5) - call(7999.5)))
    return {"strikes": out, "F": F, "S": S, "basis_annual": basis, "t_ref": t_ref.isoformat(),
            "q_touch": q_gbm, "q_touch_no_basis": q_no_basis, "q_touch_reflection": q_refl,
            "pm_yes": h["pm_yes"], "perp_max_after": h["perp_max_after"]}


def report_ep1(h):
    a = analyze_ep1(h)
    print("=" * 78)
    print("EP1 · ราคาในเล่มเทียบข้อมูลจริง 15 ส.ค. 2025 (6 ชั่วโมงแรก UTC)")
    print("=" * 78)
    print(f"อ้างอิง {a['t_ref'][11:16]} UTC: ดัชนี {a['S']:,.2f}  ฟิวเจอร์ส ETH-26DEC25 {a['F']:,.2f}"
          f"  ส่วนต่างต่อปี {a['basis_annual']:.2%}")
    print(f"{'Call 26DEC25':<14}{'ซื้อขาย':>8}{'ราคากลาง ETH':>14}{'ช่วง ETH':>20}{'IV Deribit':>12}{'เล่ม (ETH)':>12}")
    for K, s in sorted(a["strikes"].items()):
        book = f"{s['book_eth']:.4f}" if s["book_eth"] else "ถอดย้อน"
        print(f"{K:<14}{s['n']:>8}{s['eth_median']:>14.4f}{s['eth_min']:>11.4f}–{s['eth_max']:<8.4f}"
              f"{s['iv_median']:>12.1%}{book:>12}")
    print("เล่มแปลงเป็นดอลลาร์ด้วย Spot 4,645.07: 0.1445 ETH = 671.21, 0.0320 ETH = 148.64")
    print(f"\nQ(แตะ 8,000 ถึง 31 ธ.ค. 2025)  GBM ที่ IV 8,000 + ส่วนต่างฟิวเจอร์ส {a['q_touch']:.3f}"
          f" | ไม่นับส่วนต่าง {a['q_touch_no_basis']:.3f}"
          + (f" | 2 × ดิจิทัล (ถึงวันหมดอายุ) {a['q_touch_reflection']:.3f}" if a["q_touch_reflection"] else ""))
    print("ราคา YES บน Polymarket (data-api ให้เป็นช่วงละ 12 ชม.):")
    seen = set()
    for p in a["pm_yes"]:
        if p["bucket"] in seen:
            continue
        seen.add(p["bucket"])
        t = dt.datetime.fromtimestamp(p["bucket"], dt.timezone.utc).strftime("%m-%d %H:%M")
        print(f"   ช่วงเริ่ม {t} UTC  YES {p['yes']:.3f}  → NO ≈ {1 - p['yes']:.3f}  (เล่มใช้ NO 0.77)")
    print(f"ผลจริง: ราคาสูงสุด ETH-PERPETUAL 15 ส.ค.–31 ธ.ค. 2025 = {a['perp_max_after']:,.2f}"
          " → ไม่แตะ 8,000 ตลาดตัดสิน NO (ผลครั้งเดียว ใช้พิสูจน์ว่าราคาผิดไม่ได้)")
    return a


# ---------------------------------------------------------------------------

def save(obj, name):
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, name)
    with open(path, "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cmd", nargs="?", default="live", choices=["live", "analyze", "ep1"])
    ap.add_argument("file", nargs="?")
    args = ap.parse_args(argv)
    if args.cmd == "analyze":
        with open(args.file) as f:
            report(json.load(f))
    elif args.cmd == "ep1":
        if args.file:
            with open(args.file) as f:
                h = json.load(f)
        else:
            h = fetch_ep1()
            print("บันทึก", save(h, "payoff_ep1_history.json"))
        report_ep1(h)
    else:
        snap = take_snapshot()
        stamp = snap["taken_utc"][:16].replace("-", "").replace(":", "")
        print("บันทึก", save(snap, f"payoff_live_{stamp}Z.json"))
        report(snap)
    return 0


if __name__ == "__main__":
    sys.exit(main())
