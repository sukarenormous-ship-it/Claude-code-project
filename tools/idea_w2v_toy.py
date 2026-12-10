#!/usr/bin/env python3
"""ตัวอย่างเล็กสำหรับสายเครื่องมือ Word2Vec ของเล่ม "คำถามก่อนโมเดล" (Part 5)

ข้อมูลสมมติทั้งหมด ใช้ดูกลไกของเครื่องมือ ไม่ใช่ผลจากตลาดจริง

ส่วน ก  ตะกร้า 6 ใบ สินทรัพย์ 6 ตัว นับการถือร่วมด้วยมือได้ (ใช้กับภาพ F5-4)
ส่วน ข  สินทรัพย์ 63 ตัว มีกลุ่มซ่อนอยู่ 6 กลุ่ม กลุ่มละ 10 ตัว
        และมีสินทรัพย์ยอดนิยม 3 ตัวที่เกือบทุกตะกร้าถือ ทำสองแบบ:
        แบบชัด  ตะกร้า 400 ใบ ถือ 7 ตัวจากกลุ่มหลัก และ 4 ตัวจากกลุ่มอื่น
        แบบพร่า ตะกร้า 150 ใบ ถือ 4 ตัวจากกลุ่มหลัก และ 7 ตัวจากกลุ่มอื่น
        เทียบสี่วิธีหาเพื่อนบ้าน: นับการถือร่วมดิบ, PPMI, PPMI + SVD,
        และ skip-gram with negative sampling แบบ item2vec (ทุกคู่ในตะกร้าเป็นคู่บวก)
        วัดด้วยสัดส่วนของเพื่อนบ้าน 5 อันดับแรกที่อยู่กลุ่มซ่อนเดียวกัน

รัน:  python3 tools/idea_w2v_toy.py
ใช้ numpy อย่างเดียว
"""
import numpy as np

# ---------------------------------------------------------------- ส่วน ก
BASKETS_A = {
    "ตะกร้า 1": "A B C",
    "ตะกร้า 2": "A B D",
    "ตะกร้า 3": "A B C",
    "ตะกร้า 4": "D E F",
    "ตะกร้า 5": "C E F",
    "ตะกร้า 6": "D E F",
}


def part_a():
    names = sorted({x for v in BASKETS_A.values() for x in v.split()})
    idx = {n: i for i, n in enumerate(names)}
    m = np.zeros((len(BASKETS_A), len(names)), dtype=int)
    for r, v in enumerate(BASKETS_A.values()):
        for x in v.split():
            m[r, idx[x]] = 1
    co = m.T @ m
    print("ส่วน ก: จำนวนตะกร้าที่ถือสองตัวนี้พร้อมกัน (แนวทแยงคือจำนวนตะกร้าที่ถือตัวนั้น)")
    print("    " + "  ".join(names))
    for i, n in enumerate(names):
        print(f"  {n} " + "  ".join(str(co[i, j]) for j in range(len(names))))
    np.fill_diagonal(co, -1)
    print("  เพื่อนบ้านอันดับหนึ่ง:", ", ".join(f"{n}→{names[int(np.argmax(co[i]))]}" for i, n in enumerate(names)))
    print()


# ---------------------------------------------------------------- ส่วน ข
N_GROUPS, PER_GROUP, N_POPULAR = 6, 10, 3
N_STYLE = N_GROUPS * PER_GROUP
V = N_STYLE + N_POPULAR
TOPK = 5
CONFIGS = {"แบบชัด": (400, 7, 4), "แบบพร่า": (150, 4, 7)}


def make_baskets(rng, n_baskets, n_own, n_noise):
    """ตะกร้าหนึ่งใบมีสไตล์หลักหนึ่งกลุ่ม ถือ n_own ตัวจากกลุ่มนั้น n_noise ตัวจากกลุ่มอื่นแบบสุ่ม
    และถือสินทรัพย์ยอดนิยมแต่ละตัวด้วยความน่าจะเป็น 0.9"""
    baskets = []
    for _ in range(n_baskets):
        g = rng.integers(N_GROUPS)
        own = rng.choice(np.arange(g * PER_GROUP, (g + 1) * PER_GROUP), size=n_own, replace=False)
        others = np.setdiff1d(np.arange(N_STYLE), np.arange(g * PER_GROUP, (g + 1) * PER_GROUP))
        noise = rng.choice(others, size=n_noise, replace=False)
        pop = N_STYLE + np.flatnonzero(rng.random(N_POPULAR) < 0.9)
        baskets.append(np.concatenate([own, noise, pop]))
    return baskets


def cooccurrence(baskets):
    m = np.zeros((len(baskets), V))
    for r, b in enumerate(baskets):
        m[r, b] = 1
    co = m.T @ m
    return co, m.sum(0)


def ppmi(co, held, n):
    with np.errstate(divide="ignore", invalid="ignore"):
        pmi = np.log(co * n / np.outer(held, held))
    pmi[~np.isfinite(pmi)] = 0
    return np.maximum(pmi, 0)


def cosine(x):
    x = x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)
    return x @ x.T


def neighbours(sim):
    s = sim.copy().astype(float)
    np.fill_diagonal(s, -np.inf)
    return np.argsort(-s, axis=1)[:, :TOPK]


def precision(nb):
    """สัดส่วนของเพื่อนบ้าน TOPK ตัวแรกที่อยู่กลุ่มซ่อนเดียวกัน คิดเฉพาะสินทรัพย์ 60 ตัวที่มีกลุ่ม"""
    hit = 0
    for i in range(N_STYLE):
        hit += sum(1 for j in nb[i] if j < N_STYLE and j // PER_GROUP == i // PER_GROUP)
    return hit / (N_STYLE * TOPK)


def popular_share(nb):
    """สัดส่วนของช่องเพื่อนบ้านที่ถูกสินทรัพย์ยอดนิยมครอง"""
    return float((nb[:N_STYLE] >= N_STYLE).mean())


def sgns(baskets, held, seed, dim=16, epochs=30, k=5, lr=0.05):
    """skip-gram with negative sampling แบบ item2vec: ไม่สนลำดับ ทุกคู่ในตะกร้าเป็นคู่บวก
    ตัวอย่างลบสุ่มตามความนิยมยกกำลัง 0.75 ตามที่ Mikolov และคณะ (2013) ใช้"""
    rng = np.random.default_rng(seed)
    w_in = (rng.random((V, dim)) - 0.5) / dim
    w_out = np.zeros((V, dim))
    p_neg = held ** 0.75
    p_neg = p_neg / p_neg.sum()
    for _ in range(epochs):
        for bi in rng.permutation(len(baskets)):
            b = baskets[bi]
            c, o = np.meshgrid(b, b, indexing="ij")
            keep = c != o
            c, o = c[keep], o[keep]
            neg = rng.choice(V, size=(len(c), k), p=p_neg)
            vc = w_in[c]
            # คู่บวก
            g_pos = 1 / (1 + np.exp(-np.sum(vc * w_out[o], axis=1))) - 1
            # คู่ลบ
            g_neg = 1 / (1 + np.exp(-np.einsum("pd,pkd->pk", vc, w_out[neg])))
            grad_c = g_pos[:, None] * w_out[o] + np.einsum("pk,pkd->pd", g_neg, w_out[neg])
            np.add.at(w_out, o, -lr * g_pos[:, None] * vc)
            np.add.at(w_out, neg.ravel(), -lr * (g_neg[:, :, None] * vc[:, None, :]).reshape(-1, dim))
            np.add.at(w_in, c, -lr * grad_c)
    return w_in


def part_b(label, n_baskets, n_own, n_noise, n_rounds=10):
    rows = {"นับการถือร่วมดิบ": [], "PPMI": [], "PPMI + SVD 8 มิติ": [], "skip-gram (item2vec) 16 มิติ": []}
    pop = {k: [] for k in rows}
    overlap = []
    for seed in range(n_rounds):
        rng = np.random.default_rng(seed)
        baskets = make_baskets(rng, n_baskets, n_own, n_noise)
        co, held = cooccurrence(baskets)
        pp = ppmi(co, held, len(baskets))
        u, s, _ = np.linalg.svd(pp)
        emb1 = sgns(baskets, held, seed=1000 + seed)
        emb2 = sgns(baskets, held, seed=2000 + seed)
        nbs = {
            "นับการถือร่วมดิบ": neighbours(co),
            "PPMI": neighbours(cosine(pp)),
            "PPMI + SVD 8 มิติ": neighbours(cosine(u[:, :8] * s[:8])),
            "skip-gram (item2vec) 16 มิติ": neighbours(cosine(emb1)),
        }
        for k, nb in nbs.items():
            rows[k].append(precision(nb))
            pop[k].append(popular_share(nb))
        nb2 = neighbours(cosine(emb2))
        overlap.append(np.mean([len(set(nbs["skip-gram (item2vec) 16 มิติ"][i]) & set(nb2[i])) / TOPK for i in range(N_STYLE)]))

    print(f"ส่วน ข {label}: ค่าเฉลี่ยจาก {n_rounds} รอบ (ตะกร้า {n_baskets} ใบ ถือในกลุ่ม {n_own} นอกกลุ่ม {n_noise} · สินทรัพย์ {V} ตัว เพื่อนบ้าน {TOPK} อันดับแรก)")
    print(f"  ถ้าเดาสุ่ม สัดส่วนที่อยู่กลุ่มเดียวกันคือ {(PER_GROUP - 1) / (V - 1):.1%}")
    print(f"  {'วิธี':<30}{'อยู่กลุ่มเดียวกัน':>18}{'ถูกตัวยอดนิยมครอง':>20}")
    for k in rows:
        print(f"  {k:<30}{np.mean(rows[k]):>17.1%}{np.mean(pop[k]):>19.1%}")
    print(f"  skip-gram สองรอบที่ต่างกันแค่ seed ได้เพื่อนบ้านตรงกันเฉลี่ย {np.mean(overlap):.1%} (ต่ำสุด {np.min(overlap):.1%})")
    print()


if __name__ == "__main__":
    part_a()
    for name, cfg in CONFIGS.items():
        part_b(name, *cfg)
