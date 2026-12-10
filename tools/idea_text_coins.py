"""เครื่องอ่านข้อความกับคำอธิบายเหรียญ: ตัวอย่างประกอบ Part 5 สายเครื่องอ่านข้อความ

ใช้ token 24 ตัวชุดเดียวกับ tools/idea_onchain_coholding.py
ขั้นนี้เป็นการดูว่าเครื่องอ่านเห็นอะไร ไม่ใช่การทดสอบกับราคา

  python3 tools/idea_text_coins.py fetch <โฟลเดอร์>     ดึงคำอธิบายและ category จาก CoinGecko
  python3 tools/idea_text_coins.py analyse <โฟลเดอร์> [holders.csv]

ไฟล์ที่ดึงมาเป็นข้อความของบุคคลอื่น ไม่ต้อง commit ให้บันทึกวันที่ดึงแทน
"""
import json
import math
import os
import re
import sys
import time
import urllib.request
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import idea_onchain_coholding as oc  # noqa: E402

CG_ID = {
    "USDT": "tether", "USDC": "usd-coin", "DAI": "dai", "USDe": "ethena-usde",
    "WETH": "weth", "WBTC": "wrapped-bitcoin", "stETH": "staked-ether", "wstETH": "wrapped-steth",
    "UNI": "uniswap", "AAVE": "aave", "CRV": "curve-dao-token", "LDO": "lido-dao",
    "SHIB": "shiba-inu", "PEPE": "pepe", "FLOKI": "floki", "MOG": "mog-coin",
    "LINK": "chainlink", "GRT": "the-graph", "RENDER": "render-token", "FET": "fetch-ai",
    "ARB": "arbitrum", "POL": "polygon-ecosystem-token", "MNT": "mantle", "IMX": "immutable-x",
}
SYMBOLS = list(CG_ID)
K = 3

# คำที่เจอในเกือบทุกคำอธิบายของเหรียญ หรือไม่ได้บอกว่าโปรเจกต์ทำอะไร
# ตั้งไว้ก่อนอ่านคำอธิบาย: คำเชื่อมภาษาอังกฤษทั่วไป กับคำทั่วไปของวงการ
STOP = set("""
a an the and or but if of to in on at by for with from as is are was were be been being it its this that these those
which who whom whose what when where why how all any both each few more most other some such no nor not only own same
so than too very can will just should now also into over under after before about between through during out up down
than then there here their them they he she his her we our you your i me my us has have had do does did doing
one two three new first can may might must would could via per while within without across among
token tokens coin coins crypto cryptocurrency cryptocurrencies blockchain blockchains network networks project projects
platform platforms protocol protocols ecosystem ecosystems community communities users user holders holder price market
markets launched launch based built allows allow enables enable provides provide used use using ethereum eth chain chains
web3 decentralized decentralised digital asset assets
""".split())


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "research-script/1.0", "Accept": "application/json"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            wait = 15 * (attempt + 1)
            print(f"   รอ {wait} วินาที ({e})", file=sys.stderr)
            time.sleep(wait)
    raise SystemExit("ดึงไม่สำเร็จ: " + url)


def fetch(outdir):
    os.makedirs(outdir, exist_ok=True)
    for sym, cid in CG_ID.items():
        path = os.path.join(outdir, sym + ".json")
        if os.path.exists(path):
            continue
        d = get(f"https://api.coingecko.com/api/v3/coins/{cid}?localization=false&tickers=false"
                "&market_data=false&community_data=false&developer_data=false&sparkline=false")
        keep = {"id": d.get("id"), "symbol": d.get("symbol"), "categories": d.get("categories") or [],
                "description": (d.get("description") or {}).get("en", "")}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(keep, f, ensure_ascii=False)
        print(sym, len(keep["description"].split()), "คำ", len(keep["categories"]), "category")
        time.sleep(8)
    with open(os.path.join(outdir, "fetched_on.txt"), "w") as f:
        f.write(time.strftime("%Y-%m-%d") + "\n")


def words(text):
    text = re.sub(r"<[^>]+>", " ", text)          # ตัดแท็ก HTML ในคำอธิบาย
    text = re.sub(r"&[a-z]+;|&#\d+;", " ", text)  # ตัดรหัส HTML เช่น &nbsp;
    text = re.sub(r"https?://\S+", " ", text)
    out = []
    for w in re.findall(r"[a-z][a-z\-]+", text.lower()):
        w = w.strip("-")
        if len(w) < 3 or w in STOP:
            continue
        out.append(w)
    return out


def load(outdir):
    docs, cats = {}, {}
    for s in SYMBOLS:
        with open(os.path.join(outdir, s + ".json"), encoding="utf-8") as f:
            d = json.load(f)
        docs[s] = words(d["description"])
        cats[s] = set(d["categories"])
    return docs, cats


def vectors(docs, kind):
    """kind = 'tfidf' (log tf × log(N/df)) หรือ 'binary' (มีหรือไม่มีคำ แบบ TNIC)"""
    n = len(docs)
    df = Counter(w for ws in docs.values() for w in set(ws))
    vec = {}
    for s, ws in docs.items():
        tf = Counter(ws)
        if kind == "binary":
            # ตัดคำที่อยู่ในเกินครึ่งของเอกสาร คล้ายขั้น "ตัดคำที่เจอบ่อย" ของ TNIC
            vec[s] = {w: 1.0 for w in tf if df[w] <= n / 2}
        else:
            vec[s] = {w: (1 + math.log(c)) * math.log(n / df[w]) for w, c in tf.items() if df[w] < n}
    return vec


def cosine(a, b):
    num = sum(v * b.get(w, 0.0) for w, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return num / (na * nb) if na and nb else 0.0


def jaccard(a, b):
    return len(a & b) / len(a | b) if a | b else 0.0


def neighbours(score):
    out = {}
    for a in SYMBOLS:
        ranked = sorted((b for b in SYMBOLS if b != a), key=lambda b: (-score[a][b], SYMBOLS.index(b)))
        out[a] = [b for b in ranked[:K] if score[a][b] > 0]  # คำอธิบายว่างไม่มีเพื่อนบ้าน
    return out


def same_group_share(nb):
    hits = sum(oc.GROUP[b] == oc.GROUP[a] for a in nb for b in nb[a])
    return hits, sum(len(v) for v in nb.values())


def onchain_neighbours(csv_path):
    """เพื่อนบ้าน PPMI จากผู้ถือรายใหญ่ ไม่นับกระเป๋า exchange (ชุดเดียวกับการทดสอบ I-078)"""
    rows = oc.load(csv_path)
    baskets = oc.baskets_from(rows, ("contract", "other"))
    held, co = oc.co_counts(baskets)
    n = sum(1 for t in baskets.values() if len(t) >= 2)
    return oc.neighbours(lambda a, b: oc.ppmi(held, co, n, a, b))


def analyse(outdir, holders=None):
    docs, cats = load(outdir)
    with open(os.path.join(outdir, "fetched_on.txt")) as f:
        day = f.read().strip()
    print(f"คำอธิบายจาก CoinGecko ดึงวันที่ {day}")
    print("\nความยาวหลังตัดคำทั่วไป (คำ):")
    print("  " + "  ".join(f"{s} {len(docs[s])}" for s in SYMBOLS))

    results = {}
    for kind in ("tfidf", "binary"):
        vec = vectors(docs, kind)
        score = {a: {b: cosine(vec[a], vec[b]) for b in SYMBOLS if b != a} for a in SYMBOLS}
        nb = neighbours(score)
        h, t = same_group_share(nb)
        results[kind] = (score, nb)
        print(f"\n[{kind}] เพื่อนบ้านสามอันดับแรก (cosine)")
        for a in SYMBOLS:
            print(f"  {a:7s} ({oc.GROUP[a]:7s}) " + ", ".join(f"{b} {score[a][b]:.2f}" for b in nb[a]))
        k, r = oc.shuffle_check(nb)
        print(f"  อยู่กลุ่มเดียวกับที่จัดไว้ล่วงหน้า {h}/{t} = {h / t:.0%} (เดาสุ่ม 3/23 = 13%)"
              f"  สลับป้ายกลุ่ม {r} ครั้ง ได้เท่าหรือมากกว่า {k} ครั้ง")

    cat_score = {a: {b: jaccard(cats[a], cats[b]) for b in SYMBOLS if b != a} for a in SYMBOLS}
    cat_nb = neighbours(cat_score)
    h, t = same_group_share(cat_nb)
    print(f"\n[category] เพื่อนบ้านจาก Jaccard ของป้าย category: อยู่กลุ่มเดียวกัน {h}/{t} = {h / t:.0%}")
    for a in SYMBOLS:
        print(f"  {a:7s} " + ", ".join(f"{b} {cat_score[a][b]:.2f}" for b in cat_nb[a]))
    print("  จำนวนป้ายต่อเหรียญ: " + "  ".join(f"{s} {len(cats[s])}" for s in SYMBOLS))

    tf_nb = results["tfidf"][1]
    agree_cat = sum(len(set(tf_nb[a]) & set(cat_nb[a])) for a in SYMBOLS)
    print(f"\nเพื่อนบ้าน tf-idf ที่ตรงกับเพื่อนบ้านจาก category: {agree_cat}/{K * len(SYMBOLS)}")
    if holders:
        on_nb = onchain_neighbours(holders)
        agree_on = sum(len(set(tf_nb[a]) & set(on_nb[a])) for a in SYMBOLS)
        print(f"เพื่อนบ้าน tf-idf ที่ตรงกับเพื่อนบ้าน PPMI on-chain: {agree_on}/{K * len(SYMBOLS)}")
        print("\nตารางเทียบ (tf-idf | PPMI on-chain ไม่นับ exchange):")
        for a in SYMBOLS:
            both = set(tf_nb[a]) & set(on_nb[a])
            print(f"  {a:7s} {', '.join(tf_nb[a]):24s} | {', '.join(on_nb[a]):24s} ตรงกัน {len(both)}")

    # คำที่ทำให้คู่ใกล้กันที่สุด: ส่วนที่แต่ละคำบวกให้ cosine ของคู่
    vec = vectors(docs, "tfidf")
    print("\nคำที่ดันคู่ให้ใกล้กัน (สามคำแรก):")
    for a, b in (("AAVE", "CRV"), ("SHIB", "FLOKI"), ("ARB", "POL"), ("LINK", "GRT"), ("RENDER", "FET")):
        na = math.sqrt(sum(v * v for v in vec[a].values()))
        nb_ = math.sqrt(sum(v * v for v in vec[b].values()))
        contrib = sorted(((vec[a][w] * vec[b][w] / (na * nb_), w) for w in vec[a] if w in vec[b]), reverse=True)[:3]
        print(f"  {a}–{b} cosine {results['tfidf'][0][a][b]:.2f}: " + ", ".join(f"{w} {c:.2f}" for c, w in contrib))
    analyse_no_peg(docs, holders, cats)


# สินทรัพย์ที่ผูกราคาหรือห่อไว้: เพื่อนบ้านของมันเป็นกลไก (สัญญาเดียวกัน ตรึงราคาเดียวกัน) ไม่ใช่คู่สำหรับ stat arb
PEGGED = {"USDT", "USDC", "DAI", "USDe", "WETH", "WBTC", "stETH", "wstETH"}


def analyse_no_peg(docs, holders, cats=None, rounds=5000, seed=7):
    import random
    univ = [s for s in SYMBOLS if s not in PEGGED]

    def nbrs(score):
        out = {}
        for a in univ:
            r = sorted((b for b in univ if b != a), key=lambda b: (-score(a, b), univ.index(b)))
            out[a] = [b for b in r[:K] if score(a, b) > 0]
        return out

    def share(nb, g=None):
        g = g or oc.GROUP
        return sum(g[a] == g[b] for a in nb for b in nb[a]), sum(len(v) for v in nb.values())

    def perm(nb):
        rng = random.Random(seed)
        h0 = share(nb)[0]
        lab = [oc.GROUP[s] for s in univ]
        hit = 0
        for _ in range(rounds):
            rng.shuffle(lab)
            if share(nb, dict(zip(univ, lab)))[0] >= h0:
                hit += 1
        return hit

    print(f"\n[ตัดสินทรัพย์ที่ผูกราคา 8 ตัว เหลือ {len(univ)} ตัว สี่กลุ่ม กลุ่มละ 4 เดาสุ่ม 3/15 = 20%]")
    sub = {s: docs[s] for s in univ}
    res = {}
    for kind in ("tfidf", "binary"):
        vec = vectors(sub, kind)
        nb = nbrs(lambda a, b: cosine(vec[a], vec[b]))
        h, t = share(nb)
        res[kind] = nb
        print(f"  {kind:7s} {h}/{t} = {h / t:.0%}  สลับป้ายกลุ่ม {rounds} ครั้ง ได้เท่าหรือมากกว่า {perm(nb)} ครั้ง")
    if cats:
        cn = nbrs(lambda a, b: jaccard(cats[a], cats[b]))
        h, t = share(cn)
        print(f"  category {h}/{t} = {h / t:.0%}  (วนเป็นวงกลม ใช้เทียบเท่านั้น)")
    if holders:
        rows = oc.load(holders)
        bk = {a: {x for x in t if x in univ} for a, t in oc.baskets_from(rows, ("contract", "other")).items()}
        held, co = oc.co_counts(bk)
        n = sum(1 for t in bk.values() if len(t) >= 2)
        on = nbrs(lambda a, b: oc.ppmi(held, co, n, a, b))
        h, t = share(on)
        print(f"  PPMI    {h}/{t} = {h / t:.0%}  สลับป้ายกลุ่ม {rounds} ครั้ง ได้เท่าหรือมากกว่า {perm(on)} ครั้ง")
        ov = sum(len(set(res["tfidf"][a]) & set(on[a])) for a in univ)
        print(f"  เพื่อนบ้าน tf-idf ตรงกับ PPMI {ov}/{sum(len(v) for v in res['tfidf'].values())}")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("fetch", "analyse"):
        raise SystemExit(__doc__)
    if sys.argv[1] == "fetch":
        fetch(sys.argv[2])
    else:
        analyse(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
