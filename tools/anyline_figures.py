#!/usr/bin/env python3
"""สร้าง docs/anyline-figures.json และกราฟของบท "Stat Arb บนเส้นอะไรก็ได้"

คำถาม: คู่เดียวกัน (BTC กับ ETH) วาดเป็นเส้นได้หลายแบบ — เส้นไหน "กลับ" จริง
และเมื่อกลับแล้ว มีสะพานไปถึงเงินไหม

สามเส้น
  price    ln(ราคา ETH / ราคา BTC)            — Deribit perpetual ราคาปิดรายวัน (UTC)
  iv       ln(DVOL ETH / DVOL BTC)            — ดัชนี IV 30 วันของ Deribit
  funding  funding ETH − BTC เฉลี่ย 7 วัน ต่อปี — Binance USDT perpetual

กฎเดียวกันทุกเส้น: z เทียบ 90 วันก่อนหน้า (ไม่รวมวันนี้) · เข้าเมื่อ |z| ≥ 2 · ออกเมื่อ z ข้าม 0

ข้อมูลดิบแช่แข็งไว้ที่ docs/anyline-data.csv จึงรันซ้ำแล้วได้เลขเดิม
    pip install numpy
    python3 tools/anyline_figures.py            # คำนวณ + เขียนกราฟลงบท
    python3 tools/anyline_figures.py --fetch    # ดึงข้อมูลใหม่ก่อน (ตัวเลขในบทจะเปลี่ยน)
"""

import csv
import io
import json
import math
import os
import re
import sys
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timedelta, timezone

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
RAW = os.path.join(DOCS, "anyline-data.csv")
OUT = os.path.join(DOCS, "anyline-figures.json")
PAGE = os.path.join(DOCS, "statarb-any-line.html")
FONT = 'font-family="Sarabun,sans-serif"'
LOOKBACK, Z_IN, SEED, SIMS = 90, 2.0, 20261222, 2000
GRID = [(L, k) for L in (60, 90, 180) for k in (1.5, 2.0, 2.5)]
T30 = 30 / 365


# ── ดึงข้อมูล ─────────────────────────────────────────────────────────────
def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research-script"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as err:
        if err.code == 404:
            return None
        raise


def fetch():
    ms = lambda t: int(t.timestamp() * 1000)
    day = lambda t: datetime.fromtimestamp(t / 1000, timezone.utc).strftime("%Y-%m-%d")
    start = datetime(2021, 1, 1, tzinfo=timezone.utc)
    end = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    base = "https://www.deribit.com/api/v2/public/"
    data = {}
    for coin in ("BTC", "ETH"):
        px, iv, fund, s = {}, {}, {}, start
        while s < end:
            e = min(s + timedelta(days=300), end)
            q = f"start_timestamp={ms(s)}&end_timestamp={ms(e)}&resolution=1D"
            r = json.loads(_get(f"{base}get_volatility_index_data?currency={coin}&{q}"))["result"]
            iv.update({day(x[0]): x[4] for x in r["data"]})
            r = json.loads(_get(f"{base}get_tradingview_chart_data?instrument_name={coin}-PERPETUAL&{q}"))["result"]
            px.update({day(t): p for t, p in zip(r["ticks"], r["close"])})
            s = e
        for y in range(start.year, end.year + 1):
            for m in range(1, 13):
                name = f"{coin}USDT-fundingRate-{y}-{m:02d}.zip"
                blob = _get(f"https://data.binance.vision/data/futures/um/monthly/fundingRate/{coin}USDT/{name}")
                if not blob:
                    continue
                z = zipfile.ZipFile(io.BytesIO(blob))
                for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
                    if row[0].isdigit():
                        d = day(int(row[0]))
                        fund[d] = fund.get(d, 0) + float(row[-1])
        data[coin] = (px, iv, fund)
    b, e = data["BTC"], data["ETH"]
    with open(RAW, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow("date btc_px eth_px btc_dvol eth_dvol btc_funding eth_funding".split())
        for d in sorted(set(b[0]) & set(e[0])):
            f = [f"{c[2][d]:.8f}" if d in c[2] else "" for c in (b, e)]
            w.writerow([d, b[0][d], e[0][d], b[1].get(d, ""), e[1].get(d, "")] + f)


# ── เครื่องมือวัด ──────────────────────────────────────────────────────────
def half_life(x):
    x = x[~np.isnan(x)]
    phi = np.polyfit(x[:-1], x[1:], 1)[0]
    return math.log(0.5) / math.log(phi)


def adf(x, p):
    """ค่า t ของ ADF (มีค่าคงที่ p lag) — ต่ำกว่า −2.86 จึงปฏิเสธ random walk ที่ 5%"""
    x = x[~np.isnan(x)]
    dx = np.diff(x)
    y = dx[p:]
    X = np.column_stack([np.ones(len(y)), x[p:-1]] + [dx[p - k:-k] for k in range(1, p + 1)])
    B = np.linalg.lstsq(X, y, rcond=None)[0]
    u = y - X @ B
    s2 = u @ u / (len(y) - X.shape[1])
    return B[1] / math.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])


def zscore(x, L):
    """z ของวันนี้เทียบกับ L วันก่อนหน้า ไม่รวมวันนี้"""
    out = np.full(len(x), np.nan)
    w = np.lib.stride_tricks.sliding_window_view(x, L)[:-1]
    out[L:] = (x[L:] - w.mean(1)) / w.std(1, ddof=1)
    return out


def trips(x, L=LOOKBACK, k=Z_IN):
    """คืน (วันเข้า, วันออก, ทิศ, สัดส่วนที่เส้นเดินกลับเองจากระยะห่างตอนเข้า)"""
    z, i, out = zscore(x, L), L, []
    while i < len(x):
        if np.isnan(z[i]) or abs(z[i]) < k:
            i += 1
            continue
        s, j = np.sign(z[i]), i + 1
        while j < len(x) and s * z[j] > 0:
            j += 1
        if j >= len(x) or np.isnan(z[j]):
            break
        gap = s * (x[i] - x[i - L:i].mean())
        out.append((i, j, s, s * (x[i] - x[j]) / gap))
        i = j
    return out


def stats(v, nd=2):
    v = np.asarray(v, float)
    return {"จำนวน": len(v), "เฉลี่ย": round(float(v.mean()), nd),
            "คลาดเคลื่อนมาตรฐาน": round(float(v.std(ddof=1)) / math.sqrt(len(v)), nd),
            "มัธยฐาน": round(float(np.median(v)), nd),
            "ชนะเปอร์เซ็นต์": round(100 * (v > 0).mean()), "แย่สุด": round(float(v.min()), nd)}


def short_vol(iv, ret, i, j):
    """ขาย variance 30 วันอายุคงที่ จากวัน i ถึง j คิดเป็น % ของเบี้ย: (จาก IV ขยับ, จาก IV เทียบการแกว่งจริง)

    ประมาณ: ถือ vega เท่ากันในหน่วยเปอร์เซ็นต์ โครงสร้างอายุแบน ปรับอายุทุกวันโดยไม่เสียต้นทุน"""
    v0 = iv[i]
    conv = 100 * (v0 ** 2 - iv[j] ** 2) / (2 * v0 ** 2)
    carry = 100 * sum(iv[t] ** 2 / 365 - ret[t] ** 2 for t in range(i, j)) / (2 * v0 ** 2 * T30)
    return conv, carry


def study():
    rows = [r for r in csv.DictReader(open(RAW)) if r["btc_dvol"] and r["eth_dvol"]]
    col = lambda k: np.array([float(r[k]) if r[k] else np.nan for r in rows])
    pb, pe, vb, ve = col("btc_px"), col("eth_px"), col("btc_dvol") / 100, col("eth_dvol") / 100
    dfund = (col("eth_funding") - col("btc_funding")) * 100
    fund7 = np.full(len(rows), np.nan)
    fund7[6:] = np.lib.stride_tricks.sliding_window_view(dfund, 7).mean(1) * 365
    lines = {"price": np.log(pe / pb), "iv": np.log(ve / vb), "funding": fund7}
    rb, re_ = np.diff(np.log(pb)), np.diff(np.log(pe))

    fig = {"ข้อมูล": {"ตั้งแต่": rows[0]["date"], "ถึง": rows[-1]["date"], "วัน": len(rows),
                      "funding_ถึง": max(r["date"] for r in rows if r["btc_funding"])}, "เส้น": {}}
    T = {}
    for name, x in lines.items():
        T[name] = t = trips(x)
        fig["เส้น"][name] = {
            "ครึ่งชีวิตวัน": round(half_life(x), 1),
            "ADF_t": {str(p): round(adf(x, p), 2) for p in (1, 5, 10)},
            "รอบ": len(t), "วันต่อรอบ": float(np.median([a[1] - a[0] for a in t])),
            "เส้นเดินกลับเองเปอร์เซ็นต์": round(100 * float(np.median([a[3] for a in t]))),
            "รอบที่เส้นกลับถูกทาง": round(100 * float(np.mean([a[3] > 0 for a in t]))),
            "ช่วงเมื่อเปลี่ยนพารามิเตอร์": [round(100 * f(float(np.median([a[3] for a in trips(x, L, k)]))
                                                     for L, k in GRID)) for f in (min, max)]}

    rng = np.random.default_rng(SEED)
    sim = []
    for _ in range(SIMS):
        t = trips(np.cumsum(rng.standard_normal(len(rows))))
        sim.append((len(t), np.median([a[3] for a in t]), np.mean([a[3] > 0 for a in t])))
    sim = np.array(sim)
    fig["เส้นสุ่ม"] = {"จำลอง": SIMS, "รอบเฉลี่ย": round(sim[:, 0].mean(), 1),
                       "เส้นเดินกลับเองเปอร์เซ็นต์": round(100 * sim[:, 1].mean()),
                       "ช่วง90": [round(100 * v) for v in np.percentile(sim[:, 1], [5, 95])],
                       "รอบที่เส้นกลับถูกทาง": round(100 * sim[:, 2].mean()),
                       "โอกาสสูงเท่าเส้นIV": round(100 * float((sim[:, 1] >= np.median([a[3] for a in T["iv"]])).mean()), 2)}

    x = lines["price"]
    fig["สะพานราคา"] = stats([100 * s * (x[i] - x[j]) for i, j, s, _ in T["price"]])
    fig["สะพานfunding"] = stats([s * np.nansum(dfund[i + 1:j + 1]) for i, j, s, _ in T["funding"]], 3)
    fig["สะพานfunding"]["รอบที่เกิน0.40"] = sum(
        bool(s * np.nansum(dfund[i + 1:j + 1]) > 0.40) for i, j, s, _ in T["funding"])

    def iv_bridge(L, k):
        out = []
        for i, j, s, _ in trips(lines["iv"], L, k):
            a, b = short_vol(ve, re_, i, j), short_vol(vb, rb, i, j)
            out.append((s * (a[0] - b[0]), s * (a[1] - b[1])))
        return np.array(out)
    main = iv_bridge(LOOKBACK, Z_IN)
    tot = main.sum(1)
    side = np.array([a[2] for a in T["iv"]])
    fig["สะพานIV"] = {**stats(tot, 1), "จากเส้นกลับ": round(main[:, 0].mean(), 1),
                      "จากการแกว่งจริง": round(main[:, 1].mean(), 1),
                      "ETHแพง": stats(tot[side > 0], 1), "ETHถูก": stats(tot[side < 0], 1),
                      "ช่วงเมื่อเปลี่ยนพารามิเตอร์": [round(f(iv_bridge(L, k).sum(1).mean() for L, k in GRID), 1)
                                                     for f in (min, max)]}

    # สองรอบที่บทเล่าเป็นเรื่อง: funding รอบใหญ่สุด และ IV รอบแย่สุด
    fsum = [float(s * np.nansum(dfund[i + 1:j + 1])) for i, j, s, _ in T["funding"]]
    n = int(np.argmax(fsum))
    i, j = T["funding"][n][:2]
    fig["รอบfundingใหญ่สุด"] = {"เข้า": rows[i]["date"], "ออก": rows[j]["date"], "ได้": round(fsum[n], 2),
                               "รวมทุกรอบ": round(sum(fsum), 2),
                               "เฉลี่ยถ้าตัดรอบนี้": round((sum(fsum) - fsum[n]) / (len(fsum) - 1), 3)}
    n = int(np.argmin(tot))
    i, j = T["iv"][n][:2]
    fig["รอบIVแย่สุด"] = {"เข้า": rows[i]["date"], "ออก": rows[j]["date"], "ผล": round(float(tot[n]), 1),
                         "จากเส้น": round(float(main[n, 0]), 1), "จากการแกว่งจริง": round(float(main[n, 1]), 1),
                         "ราคาETH": [round(float(pe[i])), round(float(pe[j]))]}

    # ถือจนหมดอายุ: ขาย IV ฝั่งแพง ซื้อฝั่งถูก 30 วัน ไม่ซ้อนกัน หน่วยจุด vol
    rv = lambda r, i: math.sqrt(365 * np.mean(r[i:i + 30] ** 2))

    def hold(L, k):
        z, i, out = zscore(lines["iv"], L), L, []
        while i + 30 <= len(rb):
            if abs(z[i]) >= k:
                out.append(100 * np.sign(z[i]) * ((ve[i] - rv(re_, i)) - (vb[i] - rv(rb, i))))
                i += 30
            else:
                i += 1
        return out
    fig["สะพานIV_ถือจนครบ"] = {**stats(hold(LOOKBACK, Z_IN), 1),
        "ช่วงเมื่อเปลี่ยนพารามิเตอร์": [round(f(np.mean(hold(L, k)) for L, k in GRID), 1) for f in (min, max)]}
    return fig, rows, lines


# ── กราฟ ──────────────────────────────────────────────────────────────────
def chart_lines(fig, rows, lines):
    W, H, L, R, PH, GAP = 760, 520, 58, 20, 112, 46
    n = len(rows)
    X = lambda i: L + i / (n - 1) * (W - L - R)
    spec = [("price", "ราคา ETH ÷ ราคา BTC", "#6b7280", np.exp, "{:.2f}", "แยกไม่ออกจากเส้นสุ่ม"),
            ("iv", "IV ของ ETH ÷ IV ของ BTC", "#2563eb", np.exp, "{:.1f}", "ถูกดึงกลับซ้ำ ๆ"),
            ("funding", "funding ETH − BTC (จุดเปอร์เซ็นต์ต่อปี เฉลี่ย 7 วัน)", "#7c3aed", lambda v: v, "{:.0f}", "ถูกดึงกลับเร็วที่สุด")]
    out = []
    for p, (key, title, color, fn, fmt, note) in enumerate(spec):
        top = 34 + p * (PH + GAP)
        v = fn(lines[key])
        lo, hi = np.nanmin(v), np.nanmax(v)
        Y = lambda q: top + PH - (q - lo) / (hi - lo) * PH
        ticks = [lo + (hi - lo) * f for f in (0, 0.5, 1)] if key != "funding" else [lo, 0, hi]
        for q in ticks:
            out.append(f'<line x1="{L}" y1="{Y(q):.1f}" x2="{W-R}" y2="{Y(q):.1f}" stroke="#e5e7eb"/>')
            out.append(f'<text x="{L-7}" y="{Y(q)+4:.1f}" text-anchor="end" font-size="11" fill="#6b7280" {FONT}>{fmt.format(q)}</text>')
        idx = [i for i in range(0, n, 4) if not np.isnan(v[i])]
        d = "M" + " L".join(f"{X(i):.1f},{Y(v[i]):.1f}" for i in idx)
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<text x="{L}" y="{top-11}" font-size="13" font-weight="700" fill="#374151" {FONT}>{title}</text>')
        out.append(f'<text x="{W-R}" y="{top-11}" text-anchor="end" font-size="12.5" font-weight="700" fill="{color}" {FONT}>{note}</text>')
    for y in range(2022, 2027):
        i = next(k for k, r in enumerate(rows) if r["date"] >= f"{y}-01-01")
        out.append(f'<text x="{X(i):.1f}" y="{H-8}" text-anchor="middle" font-size="11" fill="#6b7280" {FONT}>ม.ค. {y}</text>')
    d = fig["ข้อมูล"]
    return _wrap(W, H, "สามเส้นของคู่ BTC กับ ETH: อัตราส่วนราคา อัตราส่วน IV และส่วนต่าง funding", out,
                 f'คู่เดียวกัน ช่วงเวลาเดียวกัน {d["วัน"]:,} วัน ({d["ตั้งแต่"]} ถึง {d["ถึง"]}) · ราคาและ IV จาก Deribit · funding จาก Binance ถึง {d["funding_ถึง"]}')


def chart_return(fig):
    W, H, L, R = 760, 236, 170, 40
    X = lambda v: L + v / 120 * (W - L - R)
    lo, hi = fig["เส้นสุ่ม"]["ช่วง90"]
    out = [f'<rect x="{X(lo):.1f}" y="40" width="{X(hi)-X(lo):.1f}" height="144" rx="6" fill="#f3f4f6"/>',
           f'<text x="{(X(lo)+X(hi))/2:.1f}" y="30" text-anchor="middle" font-size="12" fill="#6b7280" {FONT}>ช่วงที่เส้นสุ่มล้วน ๆ ทำได้ ({str(lo).replace("-", "−")} ถึง {hi}%)</text>']
    for t in range(0, 121, 20):
        out.append(f'<line x1="{X(t):.1f}" y1="40" x2="{X(t):.1f}" y2="184" stroke="#e5e7eb"/>')
        out.append(f'<text x="{X(t):.1f}" y="202" text-anchor="middle" font-size="11" fill="#6b7280" {FONT}>{t}%</text>')
    for k, (key, name, color) in enumerate((("price", "ราคา", "#6b7280"), ("iv", "IV", "#2563eb"), ("funding", "funding", "#7c3aed"))):
        y, f = 66 + k * 46, fig["เส้น"][key]
        a, b = f["ช่วงเมื่อเปลี่ยนพารามิเตอร์"]
        v = f["เส้นเดินกลับเองเปอร์เซ็นต์"]
        out.append(f'<text x="{L-14}" y="{y+5}" text-anchor="end" font-size="13.5" font-weight="700" fill="#374151" {FONT}>เส้น{name if name == "ราคา" else " " + name}</text>')
        out.append(f'<line x1="{X(a):.1f}" y1="{y}" x2="{X(b):.1f}" y2="{y}" stroke="{color}" stroke-width="4" stroke-linecap="round" opacity=".4"/>')
        out.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="7" fill="{color}" stroke="#fff" stroke-width="2"/>')
        out.append(f'<text x="{X(v):.1f}" y="{y-13}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#374151" {FONT}>{v}%</text>')
    out.append(f'<text x="{(L+W-R)/2:.0f}" y="224" text-anchor="middle" font-size="12" fill="#6b7280" {FONT}>เส้นเดินกลับเองกี่เปอร์เซ็นต์ของระยะที่ห่างตอนเข้า (มัธยฐานต่อรอบ)</text>')
    return _wrap(W, H, "สัดส่วนที่เส้นเดินกลับเอง เทียบกับช่วงที่เส้นสุ่มทำได้", out,
                 f'จุด = กฎหลัก (90 วัน, |z| ≥ 2) · แถบจาง = ช่วงผลเมื่อเปลี่ยนกฎ 9 แบบ · เส้นสุ่มจำลอง {fig["เส้นสุ่ม"]["จำลอง"]:,} เส้นด้วยกฎหลัก')


def _wrap(w, h, alt, parts, cap):
    return (f'<svg class="fig" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">\n' + "\n".join(parts)
            + f'\n</svg>\n<div class="cap">{cap}</div>')


def main():
    if "--fetch" in sys.argv:
        fetch()
    fig, rows, lines = study()
    with open(OUT, "w") as fh:
        json.dump(fig, fh, ensure_ascii=False, indent=1)
    print(json.dumps(fig, ensure_ascii=False, indent=1))
    if os.path.exists(PAGE):
        html = open(PAGE).read()
        for key, svg in (("anyline-lines", chart_lines(fig, rows, lines)), ("anyline-return", chart_return(fig))):
            html = re.sub(rf"(<!--CHART:{key}-->).*?(<!--/CHART:{key}-->)",
                          lambda m: m.group(1) + "\n" + svg + "\n" + m.group(2), html, flags=re.S)
        with open(PAGE, "w") as fh:
            fh.write(html)


if __name__ == "__main__":
    main()
