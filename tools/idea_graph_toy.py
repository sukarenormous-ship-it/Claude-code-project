"""ตัวเลขของ Part 5 สายเครือข่าย (GNN)

สองส่วน
  toy               ตัวอย่างหกบริษัทที่นับด้วยมือได้: ส่งข้อมูลหนึ่งรอบ, label propagation,
                    และอาการทุกจุดกลายเป็นค่าเดียวกันเมื่อส่งหลายรอบ (over-smoothing)
  real <holders.csv> [<โฟลเดอร์คำอธิบาย CoinGecko>]
                    กราฟเหรียญจริงจากการถือร่วม (และข้อความ ถ้ามี) ถามว่าเพื่อนบ้านในกราฟ
                    อยู่กลุ่มเดียวกันพอให้ GNN ใช้ได้ไหม ไม่ได้ทดสอบกับราคา

ใช้แค่ไลบรารีมาตรฐาน
    python3 tools/idea_graph_toy.py toy
    python3 tools/idea_graph_toy.py real research/data/onchain/holders-ethereum-2026-12-10.csv [cg_desc/]
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import idea_onchain_coholding as oc  # noqa: E402

# ───────────────────────── ส่วนที่ 1: หกบริษัท ─────────────────────────
NODES = ["A", "B", "C", "D", "E", "F"]
NAMES = {"A": "ธนาคาร 1", "B": "ธนาคาร 2", "C": "ธนาคาร 3", "D": "เหมือง 1", "E": "เหมือง 2", "F": "เหมือง 3"}
EDGES = [("A", "B"), ("A", "C"), ("B", "C"), ("D", "E"), ("D", "F"), ("E", "F"), ("C", "D")]


def adj_with_self():
    nb = {v: {v} for v in NODES}
    for a, b in EDGES:
        nb[a].add(b)
        nb[b].add(a)
    return nb


def step_mean(x, nb):
    """แต่ละจุดเอาค่าเฉลี่ยของตัวเองกับเพื่อนบ้าน"""
    return {v: sum(x[u] for u in nb[v]) / len(nb[v]) for v in NODES}


def step_kipf(x, nb):
    """แบบของ Kipf และ Welling: หารด้วยรากของดีกรีทั้งสองฝั่ง (นับตัวเองด้วย)"""
    d = {v: len(nb[v]) for v in NODES}
    return {v: sum(x[u] / math.sqrt(d[v] * d[u]) for u in nb[v]) for v in NODES}


def fmt(x):
    return "  ".join(f"{v} {x[v]:.3f}" for v in NODES)


def toy():
    nb = adj_with_self()
    print("กราฟ: ธนาคาร A–B–C เชื่อมกันครบ เหมือง D–E–F เชื่อมกันครบ และสะพานเส้นเดียว C–D")
    print("ดีกรีรวมตัวเอง: " + "  ".join(f"{v} {len(nb[v])}" for v in NODES))

    x0 = {v: 0.0 for v in NODES}
    x0["A"] = 3.0
    print("\n[ส่งข้อมูล] วันนี้มีข่าวดีของ A เท่านั้น ค่าเริ่ม: " + fmt(x0))
    x = dict(x0)
    for k in (1, 2, 3):
        x = step_mean(x, nb)
        print(f"  เฉลี่ยกับเพื่อนบ้าน รอบที่ {k}: " + fmt(x))
    y = step_kipf(x0, nb)
    print("  แบบ Kipf รอบที่ 1:         " + fmt(y))

    print("\n[over-smoothing] ค่าเริ่มที่ต่างกันมาก: ธนาคาร +1 เหมือง −1")
    x = {v: (1.0 if v in "ABC" else -1.0) for v in NODES}
    for k in range(1, 41):
        x = step_mean(x, nb)
        if k in (1, 2, 5, 10, 20, 40):
            gap = (x["A"] + x["B"] + x["C"]) / 3 - (x["D"] + x["E"] + x["F"]) / 3
            print(f"  รอบที่ {k:2d}: " + fmt(x) + f"   ช่องว่างธนาคาร−เหมือง {gap:.3f}")

    print("\n[label propagation] รู้กลุ่มแค่ A (ธนาคาร = 1) กับ F (เหมือง = 0) ที่เหลือเริ่ม 0.5")
    x = {v: 0.5 for v in NODES}
    x["A"], x["F"] = 1.0, 0.0
    for k in range(1, 201):
        x = step_mean(x, nb)
        x["A"], x["F"] = 1.0, 0.0
        if k in (1, 2, 200):
            print(f"  รอบที่ {k:3d}: " + fmt(x))
    print("  ค่ามากกว่า 0.5 ทายว่าธนาคาร: " + ", ".join(
        f"{v}={'ธนาคาร' if x[v] > 0.5 else 'เหมือง'}" for v in NODES if v not in "AF"))


# ───────────────────────── ส่วนที่ 2: กราฟเหรียญจริง ─────────────────────────
PEGGED = {"USDT", "USDC", "DAI", "USDe", "WETH", "WBTC", "stETH", "wstETH"}


def holder_graph(path, univ):
    rows = oc.load(path)
    bk = {a: {x for x in t if x in univ} for a, t in oc.baskets_from(rows, ("contract", "other")).items()}
    held, co = oc.co_counts(bk)
    n = sum(1 for t in bk.values() if len(t) >= 2)
    return {(a, b): oc.ppmi(held, co, n, a, b) for a in univ for b in univ if a < b}


def text_graph(desc_dir, univ):
    import idea_text_coins as tc
    docs, _ = tc.load(desc_dir)
    sub = {s: docs[s] for s in univ}
    vec = tc.vectors(sub, "tfidf")
    return {(a, b): tc.cosine(vec[a], vec[b]) for a in univ for b in univ if a < b}


def w(g, a, b):
    return g.get((a, b), g.get((b, a), 0.0))


def edge_homophily(g, univ, group):
    tot = sum(v for v in g.values())
    same = sum(v for (a, b), v in g.items() if group[a] == group[b])
    return same / tot if tot else float("nan")


def propagate(g, univ, group, known, iters=50):
    labs = sorted(set(group[s] for s in univ))
    f = {s: ({l: 1.0 if l == group[s] else 0.0 for l in labs} if s in known else {l: 0.0 for l in labs}) for s in univ}
    for _ in range(iters):
        nf = {}
        for s in univ:
            if s in known:
                nf[s] = f[s]
                continue
            tot = {l: 0.0 for l in labs}
            ws = 0.0
            for u in univ:
                if u == s:
                    continue
                x = w(g, s, u)
                if x > 0:
                    ws += x
                    for l in labs:
                        tot[l] += x * f[u][l]
            nf[s] = {l: tot[l] / ws for l in labs} if ws else tot
        f = nf
    hit = 0
    for s in univ:
        if s in known:
            continue
        best = max(f[s].values())
        if best > 0:
            winners = [l for l, v in f[s].items() if v == best]
            hit += (group[s] in winners) / len(winners)
    return hit / (len(univ) - len(known))


def accuracy(g, univ, group, splits, seed):
    rng = random.Random(seed)
    tot = 0.0
    for _ in range(splits):
        known = set(rng.sample(univ, len(univ) // 2))
        tot += propagate(g, univ, group, known)
    return tot / splits


def evaluate(title, g, univ, splits=400, shuffles=200, seed=7):
    group = {s: oc.GROUP[s] for s in univ}
    k = len(set(group.values()))
    size = len(univ) // k
    chance_edge = (size - 1) / (len(univ) - 1)
    h = edge_homophily(g, univ, group)
    acc = accuracy(g, univ, group, splits, seed)
    rng = random.Random(seed + 1)
    labels = [group[s] for s in univ]
    beat = 0
    for _ in range(shuffles):
        rng.shuffle(labels)
        if accuracy(g, univ, dict(zip(univ, labels)), 40, seed) >= acc:
            beat += 1
    isolated = [s for s in univ if not any(w(g, s, u) > 0 for u in univ if u != s)]
    print(f"\n[{title}] {len(univ)} ตัว {k} กลุ่ม กลุ่มละ {size}")
    print(f"  น้ำหนักเส้นที่อยู่ในกลุ่มเดียวกัน {h:.0%} (ถ้าเส้นสุ่ม {chance_edge:.0%})")
    print(f"  label propagation รู้กลุ่มครึ่งหนึ่ง ทายอีกครึ่ง: ถูก {acc:.0%} (เดาสุ่ม {1 / k:.0%})"
          f"  สลับป้ายกลุ่ม {shuffles} รอบ ได้เท่าหรือมากกว่า {beat} รอบ")
    if isolated:
        print(f"  ไม่มีเส้นเลย (ทายไม่ได้ นับว่าผิด): {', '.join(isolated)}")


def real(holders, desc_dir=None):
    full = list(oc.SYMBOLS)
    nopeg = [s for s in full if s not in PEGGED]
    for name, univ in (("ทั้ง 24 ตัว", full), ("ตัดตัวที่ผูกราคา", nopeg)):
        evaluate(f"การถือร่วม PPMI ไม่นับ exchange · {name}", holder_graph(holders, univ), univ)
        if desc_dir:
            evaluate(f"ข้อความ tf-idf · {name}", text_graph(desc_dir, univ), univ)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "toy":
        toy()
    elif len(sys.argv) >= 3 and sys.argv[1] == "real":
        real(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else:
        print(__doc__)
