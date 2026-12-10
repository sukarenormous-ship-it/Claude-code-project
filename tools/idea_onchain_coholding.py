#!/usr/bin/env python3
"""wallet เป็นตะกร้า: นับการถือร่วมจากข้อมูล on-chain จริง (เล่ม "คำถามก่อนโมเดล" Part 5, ไอเดีย I-078)

ทำอะไร
    1. fetch    ดึงรายชื่อผู้ถือรายใหญ่ 200 อันดับแรกของ token 24 ตัวบน Ethereum
                จาก Blockscout (สาธารณะ ไม่ต้องมี API key) แล้วเก็บเป็นไฟล์ CSV หนึ่งไฟล์
    2. analyse  อ่านไฟล์ CSV นั้น มองแต่ละ address เป็นตะกร้าหนึ่งใบ
                (ตะกร้า = ชุด token ที่ address นั้นติด 200 อันดับแรก)
                แล้วนับว่า token คู่ไหนมีผู้ถือรายใหญ่ร่วมกันกี่ราย

ข้อจำกัดที่ต้องรู้ก่อนอ่านผล
    - เห็นเฉพาะผู้ถือ 200 อันดับแรกของแต่ละ token (รายใหญ่) ไม่ใช่ผู้ถือทั้งหมด
    - address หนึ่งไม่ใช่คนหนึ่งคน อาจเป็นสัญญา (contract) กระเป๋าของ exchange หรือสะพานข้ามเชน
    - ป้ายชื่อ address มาจาก Blockscout ซึ่งติดป้ายไม่ครบ
    - เป็นภาพ ณ วันเดียว ยังไม่ได้เทียบกับราคา จึงยังไม่ใช่ผลทดสอบไอเดีย
    - กลุ่มของ token ด้านล่างผู้เขียนตั้งเองก่อนดูผล ใช้เป็นไม้บรรทัดหยาบๆ เท่านั้น

รัน
    python3 tools/idea_onchain_coholding.py fetch   research/data/onchain/holders-ethereum-YYYY-MM-DD.csv
    python3 tools/idea_onchain_coholding.py analyse research/data/onchain/holders-ethereum-YYYY-MM-DD.csv
ใช้ไลบรารีมาตรฐานของ Python อย่างเดียว
"""
import csv
import json
import math
import random
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from itertools import combinations

# ที่อยู่สัญญาบน Ethereum มาจากรายการของ CoinGecko (/coins/list?include_platform=true) วันที่ 2026-12-10
# กลุ่มตั้งไว้ก่อนดูผล
TOKENS = [
    # (สัญลักษณ์, กลุ่ม, ที่อยู่สัญญา)
    ("USDT", "stable", "0xdac17f958d2ee523a2206206994597c13d831ec7"),
    ("USDC", "stable", "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"),
    ("DAI", "stable", "0x6b175474e89094c44da98b954eedeac495271d0f"),
    ("USDe", "stable", "0x4c9edd5852cd905f086c759e8383e09bff1e68b3"),
    ("WETH", "wrapped", "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2"),
    ("WBTC", "wrapped", "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599"),
    ("stETH", "wrapped", "0xae7ab96520de3a18e5e111b5eaab095312d7fe84"),
    ("wstETH", "wrapped", "0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0"),
    ("UNI", "defi", "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984"),
    ("AAVE", "defi", "0x7fc66500c84a76ad7e9c93437bfc5ac33e2ddae9"),
    ("CRV", "defi", "0xd533a949740bb3306d119cc777fa900ba034cd52"),
    ("LDO", "defi", "0x5a98fcbea516cf06857215779fd812ca3bef1b32"),
    ("SHIB", "meme", "0x95ad61b0a150d79219dcf64e1e6cc01f0b64c4ce"),
    ("PEPE", "meme", "0x6982508145454ce325ddbe47a25d4ec3d2311933"),
    ("FLOKI", "meme", "0xcf0c122c6b73ff809c693db761e7baebe62b6a2e"),
    ("MOG", "meme", "0xaaee1a9723aadb7afa2810263653a34ba2c21c7a"),
    ("LINK", "infra", "0x514910771af9ca656af840dff83e8264ecf986ca"),
    ("GRT", "infra", "0xc944e90c64b2c07662a292be6244bdf05cda44a7"),
    ("RENDER", "infra", "0x6de037ef9ad2725eb40118bb1702ebb27e4aeb24"),
    ("FET", "infra", "0xaea46a60368a7bd060eec7df8cba43b7ef41ad85"),
    ("ARB", "chain", "0xb50721bcf8d664c30412cfbc6cf7a15145234ad1"),
    ("POL", "chain", "0x455e53cbb86018ac2b8092fdcd39d8444affc3f6"),
    ("MNT", "chain", "0x3c3a81e81dc49a522a592e7622a7e711c06bf354"),
    ("IMX", "chain", "0xf57e7e7c23978c3caec3c3548e3d615c346e79ff"),
]
GROUP = {s: g for s, g, _ in TOKENS}
SYMBOLS = [s for s, _, _ in TOKENS]
TOP_N = 200
API = "https://eth.blockscout.com/api/v2/tokens/"
FIELDS = ["token", "rank", "address", "share_pct", "is_contract", "label", "tags"]


# ------------------------------------------------------------------ fetch
def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "coholding-example/1.0", "Accept": "application/json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:  # เครือข่ายสะดุด: รอแล้วลองใหม่
            wait = 2 ** (attempt + 1)
            print(f"   ลองใหม่ใน {wait} วินาที ({type(e).__name__}: {e})", file=sys.stderr)
            time.sleep(wait)
    raise SystemExit(f"ดึงไม่สำเร็จ: {url}")


def fetch(out_path):
    rows = []
    for sym, _, addr in TOKENS:
        info = get_json(API + addr)
        supply = int(info["total_supply"])
        holders, params = [], None
        while len(holders) < TOP_N:
            url = API + addr + "/holders" + ("?" + urllib.parse.urlencode(params) if params else "")
            page = get_json(url)
            holders += page["items"]
            params = page.get("next_page_params")
            time.sleep(0.4)
            if not params:
                break
        for rank, h in enumerate(holders[:TOP_N], 1):
            a = h["address"]
            tags = (a.get("metadata") or {}).get("tags") or []
            names = [t["name"] for t in tags if t.get("tagType") == "name"]
            generic = sorted({t["slug"] for t in tags if t.get("tagType") in ("generic", "protocol")})
            label = names[0] if names else (a.get("name") or a.get("ens_domain_name") or "")
            rows.append({
                "token": sym, "rank": rank, "address": a["hash"].lower(),
                "share_pct": f"{100 * int(h['value']) / supply:.4f}",
                "is_contract": int(bool(a.get("is_contract"))),
                "label": label.replace(",", " "), "tags": "|".join(generic),
            })
        print(f"{sym:7s} ผู้ถือทั้งหมด {info.get('holders_count')}  เก็บ {min(len(holders), TOP_N)} ราย", file=sys.stderr)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"เขียน {len(rows)} แถว ลง {out_path}", file=sys.stderr)


# ---------------------------------------------------------------- analyse
EXCHANGE_TAGS = {"exchange", "cex", "hot-wallet", "cold-wallet", "centralized-exchange"}


def kind(row):
    """แบ่ง address เป็นสามแบบจากป้ายของ Blockscout (ป้ายไม่ครบ จึงเป็นการแบ่งแบบหยาบ)"""
    tags = set(row["tags"].split("|")) if row["tags"] else set()
    if tags & EXCHANGE_TAGS:
        return "exchange"
    if row["is_contract"] == "1":
        return "contract"
    return "other"


def load(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def baskets_from(rows, keep=("exchange", "contract", "other")):
    b = defaultdict(set)
    for r in rows:
        if kind(r) in keep:
            b[r["address"]].add(r["token"])
    return b


def co_counts(baskets):
    held, co = Counter(), Counter()
    for toks in baskets.values():
        if len(toks) < 2:
            continue
        for t in toks:
            held[t] += 1
        for a, b in combinations(sorted(toks), 2):
            co[(a, b)] += 1
    return held, co


def pair(co, a, b):
    return co.get((a, b), 0) + co.get((b, a), 0)


def ppmi(held, co, n, a, b):
    c = pair(co, a, b)
    if c == 0 or held[a] == 0 or held[b] == 0:
        return 0.0
    return max(0.0, math.log(c * n / (held[a] * held[b])))


def neighbours(score, k=3):
    out = {}
    for a in SYMBOLS:
        ranked = sorted((b for b in SYMBOLS if b != a), key=lambda b: (-score(a, b), SYMBOLS.index(b)))
        out[a] = [b for b in ranked[:k] if score(a, b) > 0]
    return out


def same_group_share(nb, k=3, group=GROUP):
    hit = sum(1 for a, lst in nb.items() for b in lst if group[a] == group[b])
    return hit / (len(SYMBOLS) * k)


def shuffle_check(nb, rounds=5000, seed=7):
    """สลับป้ายกลุ่มของ token แบบสุ่ม แล้วดูว่าได้สัดส่วนเท่าของจริงหรือมากกว่ากี่ครั้ง"""
    rng = random.Random(seed)
    real = same_group_share(nb)
    labels = [GROUP[s] for s in SYMBOLS]
    hit = 0
    for _ in range(rounds):
        rng.shuffle(labels)
        if same_group_share(nb, group=dict(zip(SYMBOLS, labels))) >= real:
            hit += 1
    return hit, rounds


def slot_share(nb, names):
    slots = [b for lst in nb.values() for b in lst]
    return sum(1 for b in slots if b in names) / max(1, len(slots))


def report(title, rows, keep):
    baskets = baskets_from(rows, keep)
    multi = {a: t for a, t in baskets.items() if len(t) >= 2}
    held, co = co_counts(baskets)
    n = len(multi)
    print(f"\n=== {title} ===")
    print(f"address ทั้งหมด {len(baskets)}  ที่ติดอันดับของ token ตั้งแต่ 2 ตัวขึ้นไป {n}")
    sizes = Counter(len(t) for t in multi.values())
    print("ขนาดตะกร้า (จำนวน token : จำนวน address):", "  ".join(f"{k}:{sizes[k]}" for k in sorted(sizes)))
    if n == 0:
        return
    top = sorted(co.items(), key=lambda kv: -kv[1])[:12]
    print("คู่ที่มีผู้ถือรายใหญ่ร่วมกันมากที่สุด:", "  ".join(f"{a}-{b} {c}" for (a, b), c in top))
    raw = neighbours(lambda a, b: pair(co, a, b))
    pp = neighbours(lambda a, b: ppmi(held, co, n, a, b))
    print(f"เพื่อนบ้าน 3 อันดับแรกที่อยู่กลุ่มเดียวกัน (สุ่มเดาได้ {3 / 23:.1%}):"
          f"  นับดิบ {same_group_share(raw):.1%}   PPMI {same_group_share(pp):.1%}")
    most = [t for t, _ in held.most_common(3)]
    print(f"token ที่อยู่ในตะกร้ามากที่สุด 3 ตัว: {', '.join(f'{t} {held[t]}' for t in most)}"
          f"  กินช่องเพื่อนบ้าน: นับดิบ {slot_share(raw, most):.1%}   PPMI {slot_share(pp, most):.1%}")
    for name, nb in (("นับดิบ", raw), ("PPMI", pp)):
        h, r = shuffle_check(nb)
        print(f"สลับป้ายกลุ่มแบบสุ่ม {r} ครั้ง ({name}): ได้เท่าของจริงหรือมากกว่า {h} ครั้ง")
    print("token    ตะกร้า  เพื่อนบ้าน (นับดิบ)              เพื่อนบ้าน (PPMI)")
    for s in SYMBOLS:
        print(f"{s:7s} {held[s]:5d}   {', '.join(raw[s]):30s} {', '.join(pp[s])}")


def analyse(path):
    rows = load(path)
    print(f"ไฟล์ {path}: {len(rows)} แถว, token {len({r['token'] for r in rows})} ตัว")
    kinds = Counter()
    seen = {}
    for r in rows:
        seen[r["address"]] = kind(r)
    kinds.update(seen.values())
    print("ชนิดของ address (ตามป้ายของ Blockscout):", dict(kinds))

    baskets = baskets_from(rows)
    label = {}
    for r in rows:
        if r["label"]:
            label.setdefault(r["address"], r["label"])
    print("\naddress ที่ติดอันดับของ token มากที่สุด 15 ราย:")
    for a, toks in sorted(baskets.items(), key=lambda kv: -len(kv[1]))[:15]:
        print(f"  {len(toks):2d} token  {seen[a]:9s} {a[:10]}…  {label.get(a, '(ไม่มีป้าย)')}")

    for k, name in (("contract", "contract (สัญญา)"), ("other", "ไม่ใช่ contract และไม่มีป้าย exchange")):
        print(f"\naddress ชนิด {name} ที่ติดอันดับของ token มากที่สุด 12 ราย:")
        sub = [(a, t) for a, t in baskets.items() if seen[a] == k]
        for a, toks in sorted(sub, key=lambda kv: -len(kv[1]))[:12]:
            print(f"  {len(toks):2d} token  {a[:10]}…  {label.get(a, '(ไม่มีป้าย)')[:38]:38s} {' '.join(sorted(toks, key=SYMBOLS.index))}")

    print("\nสัดส่วนของอุปทานที่อยู่กับ address แต่ละชนิด (รวมเฉพาะ 200 อันดับแรกของแต่ละ token):")
    share = defaultdict(lambda: Counter())
    for r in rows:
        share[r["token"]][kind(r)] += float(r["share_pct"])
    for s_ in SYMBOLS:
        c = share[s_]
        print(f"  {s_:7s} exchange {c['exchange']:5.1f}%   contract {c['contract']:5.1f}%   อื่น {c['other']:5.1f}%   รวม {sum(c.values()):5.1f}%")

    report("ทุก address", rows, ("exchange", "contract", "other"))
    report("ตัด address ที่มีป้าย exchange", rows, ("contract", "other"))
    report("เฉพาะ contract (สัญญา)", rows, ("contract",))
    report("เฉพาะ address ที่ไม่ใช่ contract และไม่มีป้าย exchange", rows, ("other",))


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("fetch", "analyse"):
        raise SystemExit(__doc__)
    (fetch if sys.argv[1] == "fetch" else analyse)(sys.argv[2])
