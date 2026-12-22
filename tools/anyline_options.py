#!/usr/bin/env python3
"""ตรวจสะพานของเส้น IV (บท "Stat Arb บนเส้นอะไรก็ได้") ด้วยราคา option จริง → docs/anyline-options.json

กฎที่ตั้งก่อนเห็นผล
  รอบเข้าออก  ใช้รอบเดิมจาก anyline_figures.py (z ของ DVOL, 90 วัน, |z| ≥ 2)
  สิ่งที่ถือ    ขายสเตรดเดิลของเหรียญที่ IV แพง ซื้อของเหรียญที่ถูก เบี้ยเท่ากัน
              strike ใกล้ราคาที่สุด หมดอายุใกล้ 30 วันที่สุด (≥ 14) เปิดใบใหม่เมื่อเหลือ ≤ 7 วัน
  กันทิศทาง   วันละครั้ง 00:00 UTC ด้วย perpetual
  ต้นทุน      ส่วนต่างราคาซื้อขายจาก repo options-data · ค่าธรรมเนียม option 0.03% ของราคาเหรียญต่อสัญญา
              · hedge 0.05% ของมูลค่าที่ซื้อขาย
กฎ "ไม่ต่อใบใหม่" (stop) คิดขึ้นหลังเห็นผลชุดแรก จึงรายงานแยก

ราคา option มาจากราคาซื้อขายจริงรายชั่วโมงของ Deribit ±12 ชม. รอบเวลาเข้าออก แปลงเป็น IV ด้วยราคาล่วงหน้า
จาก put-call parity · เคยเทียบกับ mark_price ของไม้จริง 100 จุด (ปลายปี 2024 เป็นต้นมา): คลาดเฉลี่ย −0.2% sd 1.3%
ข้อมูลที่ใช้แช่แข็งไว้ที่ docs/anyline-options.csv และ docs/anyline-spreads.csv
    python3 tools/anyline_options.py                     # คำนวณซ้ำจากข้อมูลที่แช่แข็ง
    NQ_DATA_DIR=.../options-data/data python3 tools/anyline_options.py --fetch   # ดึงราคาใหม่ (ราว 7 นาที)
"""

import csv
import glob
import json
import math
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import numpy as np

import anyline_figures as A

POINTS = os.path.join(A.DOCS, "anyline-options.csv")
SPREADS = os.path.join(A.DOCS, "anyline-spreads.csv")
OUT = os.path.join(A.DOCS, "anyline-options.json")
API = "https://history.deribit.com/api/v2/public/"
HOUR, DAY = 3_600_000, 86_400_000
COINS = ("ETH", "BTC")
FEE, HEDGE = 0.0003, 0.0005
FETCH = "--fetch" in sys.argv

ROWS = [r for r in csv.DictReader(open(A.RAW)) if r["btc_dvol"] and r["eth_dvol"]]
# ราคาปิดของวันที่ d คือราคาที่ 00:00 UTC ของวันถัดไป
TS = [int(datetime.fromisoformat(r["date"]).replace(tzinfo=timezone.utc).timestamp() * 1000) + DAY for r in ROWS]
PX = {c: np.array([float(r[c.lower() + "_px"]) for r in ROWS]) for c in COINS}
IV = {c: np.array([float(r[c.lower() + "_dvol"]) / 100 for r in ROWS]) for c in COINS}
LINE = np.log(IV["ETH"] / IV["BTC"])


# ── ราคา option (Black-76 หน่วย USD) ──────────────────────────────────────
def _n(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def option(F, K, T, s, call):
    q = s * math.sqrt(T)
    d = math.log(F / K) / q + q / 2
    c = F * _n(d) - K * _n(d - q)
    return c if call else c - F + K


def straddle(F, K, T, s):
    q = s * math.sqrt(T)
    return option(F, K, T, s, True) + option(F, K, T, s, False), 2 * _n(math.log(F / K) / q + q / 2) - 1


def implied(F, K, T, coin_price, call):
    lo, hi = 0.05, 4.0
    f = lambda s: option(F, K, T, s, call) / F - coin_price
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


# ── ดึงราคา (ใช้เฉพาะ --fetch) ────────────────────────────────────────────
class Fetcher:
    def __init__(self):
        self.memo = {}
        self.inst = {}
        for c in COINS:
            d = self.inst[c] = {}
            for expired in ("true", "false"):
                for x in self.get("get_instruments", currency=c, kind="option", expired=expired):
                    if x["settlement_currency"] == x["base_currency"] and x["expiration_timestamp"] > TS[0]:
                        d.setdefault(x["expiration_timestamp"], {}).setdefault(x["strike"], {})[
                            x["option_type"]] = (x["instrument_name"], x["creation_timestamp"])

    def get(self, method, **q):
        host = "https://www.deribit.com/api/v2/public/" if q.get("expired") == "false" else API
        url = host + method + "?" + "&".join(f"{k}={v}" for k, v in sorted(q.items()))
        for attempt in range(5):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "research-script"})
                with urllib.request.urlopen(req, timeout=120) as r:
                    return json.loads(r.read())["result"]
            except OSError:
                if attempt == 4:
                    raise
                time.sleep(2 * attempt + 1)

    def chart(self, name, t, w):
        """ราคาปิดของชั่วโมงที่มีการซื้อขายจริงเท่านั้น"""
        key = (name, t, w)
        if key not in self.memo:
            r = self.get("get_tradingview_chart_data", instrument_name=name, start_timestamp=t - w,
                         end_timestamp=t + w - 1, resolution=60)
            self.memo[key] = {a: c for a, c, v in zip(r.get("ticks", []), r.get("close", []), r.get("volume", []))
                              if v > 0 and c > 0}
        return self.memo[key]

    def carry(self, c, E, t, w):
        """ราคาล่วงหน้า ÷ spot จาก put-call parity ในชั่วโมงเดียวกัน: F = K / (1 − (C − P))"""
        S = self.chart(c + "-PERPETUAL", t, w)
        s0 = S[min(S, key=lambda h: abs(h + HOUR - t))]
        ks = sorted((k for k, q in self.inst[c][E].items() if len(q) == 2 and abs(math.log(k / s0)) < 0.10),
                    key=lambda k: abs(k - s0))[:8]
        out = []
        for k in ks:
            a, b = (self.chart(self.inst[c][E][k][y][0], t, w) for y in ("call", "put"))
            out += [k / (1 - (a[h] - b[h])) / S[h] for h in a.keys() & b.keys() & S.keys()]
        out = [x for x in out if 0.97 < x < 1.08]
        return float(np.median(out)) if len(out) >= 2 else None

    def quote(self, c, E, K, t):
        for w in (DAY // 2, DAY):
            q = self._quote(c, E, K, t, w)
            if q:
                return q
        return None

    def _quote(self, c, E, K, t, w):
        S, fwd = self.chart(c + "-PERPETUAL", t, w), self.carry(c, E, t, w) or self.carry(c, E, t, 2 * w)
        if not fwd:
            return None
        ks = sorted(self.inst[c][E])
        p = ks.index(K)
        near = [K] if p in (0, len(ks) - 1) else [k for k in ks[p - 1:p + 2] if abs(math.log(k / K)) < 0.06]
        side = {}
        for typ in ("call", "put"):
            obs = []
            for k in near:
                x = self.inst[c][E][k].get(typ)
                for h, price in (self.chart(x[0], t, w) if x else {}).items():
                    T = (E - h - HOUR) / DAY / 365
                    if h in S and T > 0:
                        s = implied(S[h] * fwd, k, T, price, typ == "call")
                        if s:
                            obs.append((abs(h + HOUR - t), s))
            side[typ] = sorted(obs)
        med = lambda o: float(np.median([x[1] for x in o[:7]]))
        a, b = side["call"], side["put"]
        if len(a) + len(b) < 2:
            return None
        # เฉลี่ยสองฝั่งเมื่อมีครบ หักล้างเวลาที่เหลื่อมกันภายในชั่วโมง
        return ((med(a) + med(b)) / 2 if min(len(a), len(b)) >= 2 else med(sorted(a + b))), fwd

    def choose(self, c, i):
        t, S = TS[i], PX[c][i]
        listed = lambda q: all(v[1] <= t for v in q.values())
        es = sorted((E for E, d in self.inst[c].items() if 14 * DAY <= E - t < 75 * DAY
                     and any(v[1] <= t for q in d.values() for v in q.values())), key=lambda E: abs((E - t) / DAY - 30))
        for E in es[:3]:
            ks = sorted((k for k, q in self.inst[c][E].items() if len(q) == 2 and listed(q)),
                        key=lambda k: abs(math.log(k / S)))
            for K in ks[:4]:
                if abs(math.log(K / S)) > 0.06:
                    break
                if self._quote(c, E, K, t, DAY // 2):
                    return E, K
        raise LookupError(f"ไม่มีราคา {c} {ROWS[i]['date']}")


# ── ตารางราคาที่แช่แข็ง ────────────────────────────────────────────────────
class Book:
    def __init__(self):
        self.open, self.q, self.live = {}, {}, Fetcher() if FETCH else None
        if not FETCH:
            day = {r["date"]: i for i, r in enumerate(ROWS)}
            for r in csv.DictReader(open(POINTS)):
                i, E, K = day[r["date"]], int(r["expiry_ms"]), float(r["strike"])
                self.q[r["coin"], E, K, i] = (float(r["iv"]), float(r["fwd"]))
                if r["opened"] == "1":
                    self.open[r["coin"], i] = (E, K)

    def choose(self, c, i):
        if (c, i) not in self.open:
            self.open[c, i] = self.live.choose(c, i)
        return self.open[c, i]

    def quote(self, c, E, K, i):
        k = (c, E, K, i)
        if k not in self.q:
            a, b = self.live.quote(c, E, K, TS[i])
            self.q[k] = (round(a, 5), round(b, 6))
        return self.q[k]

    def save(self):
        with open(POINTS, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow("coin date expiry_ms strike iv fwd opened".split())
            for (c, E, K, i), (s, f) in sorted(self.q.items(), key=lambda x: (x[0][3], x[0][0], x[0][1])):
                w.writerow([c, ROWS[i]["date"], E, K, s, f, int(self.open.get((c, i)) == (E, K))])


def roll_day(E, i, j):
    m = i + 1
    while m < j and (E - TS[m]) / DAY > 7:
        m += 1
    return m


def leg(book, c, i, j):
    """ขายสเตรดเดิลเบี้ย 100 ตั้งแต่วัน i ถึง j → กำไร, จำนวนรอบเปิดปิด, ค่าธรรมเนียม+hedge"""
    pnl = cost = cycles = 0.0
    k = i
    while k < j:
        E, K = book.choose(c, k)
        m = roll_day(E, k, j)
        (s0, f0), (s1, f1) = book.quote(c, E, K, k), book.quote(c, E, K, m)
        mix = lambda a, b, u: a + (b - a) * (u - k) / (m - k)
        val = lambda u: straddle(PX[c][u] * mix(f0, f1, u), K, (E - TS[u]) / DAY / 365, mix(s0, s1, u))
        p0, p1, held, hedge, traded = val(k)[0], val(m)[0], 0.0, 0.0, 0.0
        for u in range(k, m):
            d = val(u)[1]
            hedge += d * (PX[c][u + 1] - PX[c][u])
            traded += abs(d - held) * PX[c][u]
            held = d
        traded += abs(held) * PX[c][m]
        pnl += 100 * (p0 - p1 + hedge) / p0
        cost += 100 * (FEE * 2 * (PX[c][k] + PX[c][m]) + HEDGE * traded) / p0
        cycles += (1 + p1 / p0) / 2
        k = m
    return pnl, cycles, cost


def study(book, T, spread):
    def one(t):
        i, j, s, _ = t
        a, b = leg(book, "ETH", i, j), leg(book, "BTC", i, j)
        return s * (a[0] - b[0]), a[1] * spread["ETH"] + b[1] * spread["BTC"], a[2] + b[2]
    with ThreadPoolExecutor(8 if FETCH else 1) as pool:
        return np.array(list(pool.map(one, T)))


def summary(R):
    return {"ก่อนต้นทุน": A.stats(R[:, 0], 1), "ส่วนต่างราคา": round(float(R[:, 1].mean()), 1),
            "ค่าธรรมเนียมและhedge": round(float(R[:, 2].mean()), 1), "หลังต้นทุน": A.stats(R[:, 0] - R[:, 1] - R[:, 2], 1)}


# ── ส่วนต่างราคาจริงจาก options-data ───────────────────────────────────────
def measure_spreads(data_dir):
    out = []
    for path in sorted(glob.glob(os.path.join(data_dir, "*", "*", "*", "*.csv"))):
        chain = {}
        for r in csv.DictReader(open(path)):
            if r["underlying"] in COINS:
                T = (datetime.fromisoformat(r["expiry"] + " 08:00:00")
                     - datetime.fromisoformat(r["snapshot_utc"])).total_seconds() / 86400
                if T >= 14:
                    chain.setdefault(r["underlying"], {}).setdefault(T, {}).setdefault(float(r["strike"]), {})[r["type"]] = r
        for c, by_t in chain.items():
            T = min(by_t, key=lambda x: abs(x - 30))
            q = {k: v for k, v in by_t[T].items() if len(v) == 2}
            F = float(next(iter(q.values()))["call"]["underlying_price"])
            pair = q[min(q, key=lambda k: abs(math.log(k / F)))].values()
            if all(r["bid"] and r["ask"] for r in pair):
                b, a = (sum(float(r[x]) for r in pair) for x in ("bid", "ask"))
                venue = next(iter(pair))["exchange"]
                out.append([os.path.basename(path)[:-4], venue, c, round(T, 1), round(200 * (a - b) / (a + b), 3)])
    with open(SPREADS, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow("date exchange coin days_left spread_pct".split())
        w.writerows(out)


def main():
    if FETCH and os.environ.get("NQ_DATA_DIR"):
        measure_spreads(os.environ["NQ_DATA_DIR"])
    sp = {}
    rows = list(csv.DictReader(open(SPREADS)))
    for r in rows:
        sp.setdefault(r["exchange"], {}).setdefault(r["coin"], []).append(float(r["spread_pct"]))
    med = {v: {c: float(np.median(x)) for c, x in d.items()} for v, d in sp.items()}

    book, T = Book(), A.trips(LINE)
    base = study(book, T, med["deribit"])
    # ไม่ต่อใบใหม่: ปิดเมื่อ z ข้ามศูนย์ หรือเมื่อใบแรกของขาใดขาหนึ่งเหลือ ≤ 7 วัน
    stop = lambda T: [(i, min(roll_day(book.choose(c, i)[0], i, j) for c in COINS), s, x) for i, j, s, x in T]
    S = stop(T)
    st = study(book, S, med["deribit"])
    grid = {}
    for L, k in A.GRID:
        g = A.trips(LINE, L, k)
        a, b = study(book, g, med["deribit"]), study(book, stop(g), med["deribit"])
        grid[f"{L}/{k}"] = {"รอบ": len(g), "ก่อน": round(float(a[:, 0].mean()), 1), "หลัง": round(float((a[:, 0] - a[:, 1] - a[:, 2]).mean()), 1),
                            "stopก่อน": round(float(b[:, 0].mean()), 1), "stopหลัง": round(float((b[:, 0] - b[:, 1] - b[:, 2]).mean()), 1)}
    if FETCH:
        book.save()
    okx = study(book, S, med["okx"])
    days = sorted({r["date"] for r in rows})
    z = A.zscore(LINE, A.LOOKBACK)
    inside = [abs(z[i]) for i, r in enumerate(ROWS) if days[0] <= r["date"] <= days[-1]]
    fig = {"options_data": {"ตั้งแต่": days[0], "ถึง": days[-1], "วัน": len(days), "z_สูงสุด": round(float(max(inside)), 2),
                            "ส่วนต่างสเตรดเดิลมัธยฐาน": {v: {c: round(x, 1) for c, x in d.items()} for v, d in med.items()}},
           "กฎหลัก": summary(base), "ไม่ต่อใบใหม่": {**summary(st), "รอบที่ถูกตัด": sum(a[1] != b[1] for a, b in zip(T, S)),
                                                  "หลังต้นทุนถ้าส่วนต่างเท่าOKX": A.stats(okx[:, 0] - okx[:, 1] - okx[:, 2], 1)},
           "พารามิเตอร์": grid}
    with open(OUT, "w") as fh:
        json.dump(fig, fh, ensure_ascii=False, indent=1)
    print(json.dumps(fig, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
