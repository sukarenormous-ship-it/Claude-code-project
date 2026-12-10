#!/usr/bin/env python3
"""I-078 คำทำนายข้อ 1: token ที่มีเจ้าของกลุ่มเดียวกัน ขยับด้วยกันมากกว่าหลังหักตลาดรวมไหม

แผนและเกณฑ์อยู่ใน result.md (เขียนก่อนรัน)

รัน
    python3 research/tests/I-078/test_p1.py fetch   <โฟลเดอร์เก็บราคา>
    python3 research/tests/I-078/test_p1.py analyse <โฟลเดอร์เก็บราคา>
ราคามาจาก CoinGecko ไม่ commit ไฟล์ราคา ดึงใหม่ได้ด้วยคำสั่ง fetch (ช่วง 365 วันล่าสุด ณ วันที่ดึง)
"""
import json
import math
import os
import sys
import time
import urllib.request
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import idea_onchain_coholding as oc  # noqa: E402

HOLDERS = os.path.join(ROOT, "research", "data", "onchain", "holders-ethereum-2026-12-10.csv")

# จักรวาลที่ใช้ตัดสิน: กำหนดไว้ใน result.md ก่อนดึงราคา
CG_ID = {
    "UNI": "uniswap", "AAVE": "aave", "CRV": "curve-dao-token", "LDO": "lido-dao",
    "SHIB": "shiba-inu", "PEPE": "pepe", "FLOKI": "floki", "MOG": "mog-coin",
    "LINK": "chainlink", "GRT": "the-graph", "RENDER": "render-token", "FET": "fetch-ai",
    "ARB": "arbitrum", "POL": "polygon-ecosystem-token", "MNT": "mantle", "IMX": "immutable-x",
}
MARKET = {"BTC": "bitcoin", "ETH": "ethereum"}
UNIV = list(CG_ID)
N_PERM = 5000
K = 3


# ------------------------------------------------------------------ fetch
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research-script/1.0", "Accept": "application/json"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:
            wait = 15 * (attempt + 1)
            print(f"   รอ {wait} วินาที ({e})", file=sys.stderr)
            time.sleep(wait)
    raise SystemExit("ดึงไม่สำเร็จ: " + url)


def fetch(outdir):
    os.makedirs(outdir, exist_ok=True)
    ids = {**CG_ID, **MARKET}
    for sym, cid in ids.items():
        path = os.path.join(outdir, f"{sym}.json")
        if os.path.exists(path):
            continue
        d = get(f"https://api.coingecko.com/api/v3/coins/{cid}/market_chart?vs_currency=usd&days=365&interval=daily")
        json.dump(d, open(path, "w"))
        print(sym, len(d.get("prices", [])), file=sys.stderr)
        time.sleep(8)
    m = get("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=" + ",".join(CG_ID.values()))
    json.dump(m, open(os.path.join(outdir, "markets.json"), "w"))


# ---------------------------------------------------------------- analyse
def load_prices(outdir):
    series = {}
    for sym in UNIV + list(MARKET):
        d = json.load(open(os.path.join(outdir, f"{sym}.json")))
        s = {}
        for ms, p in d["prices"]:
            day = time.strftime("%Y-%m-%d", time.gmtime(ms / 1000))
            s[day] = p  # ถ้ามีหลายค่าในวันเดียว (จุดล่าสุดของวันนี้) ใช้ค่าสุดท้าย
        series[sym] = s
    days = sorted(set().union(*[set(s) for s in series.values()]))
    P = np.full((len(days), len(series)), np.nan)
    names = list(series)
    for j, sym in enumerate(names):
        for i, d in enumerate(days):
            if d in series[sym]:
                P[i, j] = series[sym][d]
    R = np.diff(np.log(P), axis=0)
    return days[1:], names, R


def residuals(R, names):
    b, e = names.index("BTC"), names.index("ETH")
    out = {}
    for sym in UNIV:
        j = names.index(sym)
        ok = ~np.isnan(R[:, j]) & ~np.isnan(R[:, b]) & ~np.isnan(R[:, e])
        X = np.column_stack([np.ones(ok.sum()), R[ok, b], R[ok, e]])
        coef, *_ = np.linalg.lstsq(X, R[ok, j], rcond=None)
        res = np.full(R.shape[0], np.nan)
        res[ok] = R[ok, j] - X @ coef
        out[sym] = res
    return out


def corr_matrix(res, mask=None):
    n = len(UNIV)
    C = np.full((n, n), np.nan)
    for i in range(n):
        for j in range(n):
            a, b = res[UNIV[i]], res[UNIV[j]]
            ok = ~np.isnan(a) & ~np.isnan(b)
            if mask is not None:
                ok &= mask
            if ok.sum() > 5:
                C[i, j] = np.corrcoef(a[ok], b[ok])[0, 1]
    return C


def holding_matrices():
    rows = oc.load(HOLDERS)
    out = {}
    for name, keep in (("ตัด exchange", ("contract", "other")), ("ทุก address", ("exchange", "contract", "other"))):
        baskets = oc.baskets_from(rows, keep)
        held, co = oc.co_counts(baskets)
        nb = sum(1 for t in baskets.values() if len(t) >= 2)
        n = len(UNIV)
        PP, RAW = np.zeros((n, n)), np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                if i != j:
                    PP[i, j] = oc.ppmi(held, co, nb, UNIV[i], UNIV[j])
                    RAW[i, j] = oc.pair(co, UNIV[i], UNIV[j])
        out[name] = (PP, RAW)
    return out


def rank(x):
    order = np.argsort(x, kind="mergesort")
    r = np.empty(len(x))
    r[order] = np.arange(len(x))
    # ค่าเท่ากันได้อันดับเฉลี่ย
    xs = x[order]
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and xs[j + 1] == xs[i]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2
        i = j + 1
    return r


IU = np.triu_indices(len(UNIV), 1)


def spearman(A, B):
    a, b = A[IU], B[IU]
    ok = ~np.isnan(a) & ~np.isnan(b)
    return np.corrcoef(rank(a[ok]), rank(b[ok]))[0, 1]


def permute(M, p):
    return M[np.ix_(p, p)]


def neighbour_gap(PP, C, logcap):
    gaps = []
    for i in range(len(UNIV)):
        cand = [j for j in range(len(UNIV)) if j != i and PP[i, j] > 0]
        nb = sorted(cand, key=lambda j: -PP[i, j])[:K]
        if not nb:
            continue
        others = [j for j in range(len(UNIV)) if j != i and j not in nb]
        match = sorted(others, key=lambda j: abs(logcap[j] - logcap[i]))[:K]
        gaps.append(np.nanmean(C[i, nb]) - np.nanmean(C[i, match]))
    return float(np.mean(gaps)), gaps


def ols_coef(y, X):
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return coef


def partial_ppmi(PP, C, G):
    y = C[IU]
    X = np.column_stack([np.ones(len(y)), G[IU], PP[IU]])
    ok = ~np.isnan(y)
    return ols_coef(y[ok], X[ok])


def analyse(outdir):
    days, names, R = load_prices(outdir)
    res = residuals(R, names)
    C = corr_matrix(res)
    mk = {m["id"]: m["market_cap"] for m in json.load(open(os.path.join(outdir, "markets.json")))}
    logcap = np.array([math.log(mk[CG_ID[s]]) for s in UNIV])
    G = np.array([[1.0 if oc.GROUP[a] == oc.GROUP[b] else 0.0 for b in UNIV] for a in UNIV])
    H = holding_matrices()
    rng = np.random.default_rng(78)
    perms = [rng.permutation(len(UNIV)) for _ in range(N_PERM)]

    nobs = int(np.sum(~np.isnan(R[:, names.index('UNI')])))
    print(f"ช่วงราคา {days[0]} ถึง {days[-1]}  วัน {len(days)}  (UNI มีผลตอบแทน {nobs} วัน)")
    print("วันที่มีราคาต่อ token:", {s: int(np.sum(~np.isnan(R[:, names.index(s)]))) for s in UNIV})
    print(f"residual correlation เฉลี่ยทุกคู่ {np.nanmean(C[IU]):+.3f}  ในกลุ่มเดียวกัน {np.nanmean(C[IU][G[IU] == 1]):+.3f}"
          f"  ต่างกลุ่ม {np.nanmean(C[IU][G[IU] == 0]):+.3f}")

    for name, (PP, RAW) in H.items():
        tag = "ตัวหลัก" if name == "ตัด exchange" else "ประกอบ"
        print(f"\n=== ตะกร้า: {name} ({tag}) ===")
        s0 = spearman(PP, C)
        p = (1 + sum(spearman(permute(PP, q), C) >= s0 for q in perms)) / (N_PERM + 1)
        print(f"ก. Spearman(PPMI, residual corr) = {s0:+.3f}   p = {p:.4f}")
        r0 = spearman(RAW, C)
        pr = (1 + sum(spearman(permute(RAW, q), C) >= r0 for q in perms)) / (N_PERM + 1)
        print(f"   baseline นับดิบ: Spearman = {r0:+.3f}   p = {pr:.4f}")
        g0, gaps = neighbour_gap(PP, C, logcap)
        pg = (1 + sum(neighbour_gap(permute(PP, q), C, logcap)[0] >= g0 for q in perms)) / (N_PERM + 1)
        print(f"ข. เพื่อนบ้าน − ตัวขนาดใกล้กัน = {g0:+.3f}   p = {pg:.4f}   (บวก {sum(g > 0 for g in gaps)} จาก {len(gaps)} ตัว)")
        c0 = partial_ppmi(PP, C, G)
        pc = (1 + sum(partial_ppmi(permute(PP, q), C, G)[2] >= c0[2] for q in perms)) / (N_PERM + 1)
        print(f"ค. ถดถอยร่วม: ค่าคงที่ {c0[0]:+.3f}  กลุ่มเดียวกัน {c0[1]:+.3f}  PPMI {c0[2]:+.4f}  p(PPMI) = {pc:.4f}")

        if name == "ตัด exchange":
            print("\n   รายตัว: เพื่อนบ้าน PPMI และตัวขนาดใกล้กัน")
            for i, s in enumerate(UNIV):
                cand = [j for j in range(len(UNIV)) if j != i and PP[i, j] > 0]
                nb = sorted(cand, key=lambda j: -PP[i, j])[:K]
                others = [j for j in range(len(UNIV)) if j != i and j not in nb]
                match = sorted(others, key=lambda j: abs(logcap[j] - logcap[i]))[:K]
                print(f"   {s:6s} เพื่อนบ้าน {','.join(UNIV[j] for j in nb):18s} {np.nanmean(C[i, nb]):+.3f}"
                      f"   ขนาดใกล้ {','.join(UNIV[j] for j in match):18s} {np.nanmean(C[i, match]):+.3f}")
            # ประกอบ: วันที่ BTC ลงแรง
            btc = R[:, names.index("BTC")]
            cut = np.nanquantile(btc, 0.10)
            stress = btc <= cut
            Cs, Cn = corr_matrix(res, stress), corr_matrix(res, ~stress & ~np.isnan(btc))
            gs, gn = neighbour_gap(PP, Cs, logcap)[0], neighbour_gap(PP, Cn, logcap)[0]
            print(f"\n   ประกอบ (ไม่นับในคำตัดสิน): วันที่ BTC ลงแรงสุด 10% ({int(stress.sum())} วัน, BTC ≤ {cut:+.2%})")
            print(f"   ผลต่างข้อ ข ในวันลงแรง {gs:+.3f}   วันอื่น {gn:+.3f}")
            print(f"   residual corr เฉลี่ยในวันลงแรง {np.nanmean(Cs[IU]):+.3f}   วันอื่น {np.nanmean(Cn[IU]):+.3f}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("fetch", "analyse"):
        raise SystemExit(__doc__)
    (fetch if sys.argv[1] == "fetch" else analyse)(sys.argv[2])
