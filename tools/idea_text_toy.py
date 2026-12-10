"""ตัวอย่างที่คำนวณด้วยมือได้ของ Part 5 สายเครื่องอ่านข้อความ

เอกสารห้าชิ้นสั้น ๆ แทนคำบรรยายธุรกิจใน 10-K แล้วเทียบสามวิธี:
นับจำนวนครั้ง (count) · มีหรือไม่มีคำ (0/1 แบบ TNIC) · tf-idf
ต่อด้วย LSA (SVD เก็บ 2 มิติ) ที่ทำให้เอกสารที่ไม่มีคำตรงกันเลยใกล้กันได้
และตรวจตัวอย่างของ Lazy Prices (cosine 0.91 กับ 0.40) ด้วยมือ

  python3 tools/idea_text_toy.py
"""
import math
from collections import Counter

import numpy as np

DOCS = {
    "A ธนาคาร": "bank loans deposits loans",
    "B ธนาคารบัตร": "bank deposits cards",
    "C ผู้ให้กู้": "lender loans credit",
    "D เหมือง": "mine gold copper",
    "E สินเชื่อบัตร": "lender credit cards",
}


def cos(a, b):
    num = sum(a[w] * b.get(w, 0.0) for w in a)
    return num / (math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values())))


def table(title, vec):
    names = list(vec)
    print(f"\n{title}")
    print(" " * 14 + "".join(f"{n[:1]:>7s}" for n in names))
    for a in names:
        print(f"{a:14s}" + "".join(f"{cos(vec[a], vec[b]):7.2f}" if a != b else "      –" for b in names))


def main():
    toks = {k: v.split() for k, v in DOCS.items()}
    n = len(toks)
    df = Counter(w for ws in toks.values() for w in set(ws))

    count = {k: dict(Counter(ws)) for k, ws in toks.items()}
    binary = {k: {w: 1.0 for w in set(ws)} for k, ws in toks.items()}
    tfidf = {k: {w: (1 + math.log(c)) * math.log(n / df[w]) for w, c in Counter(ws).items()} for k, ws in toks.items()}

    print("df (จำนวนเอกสารที่มีคำนี้):", ", ".join(f"{w} {d}" for w, d in sorted(df.items())))
    print("idf = log(N/df) กับ N = 5:", ", ".join(f"{w} {math.log(n / d):.2f}" for w, d in sorted(df.items())))
    table("cosine แบบนับจำนวนครั้ง", count)
    table("cosine แบบมีหรือไม่มีคำ (0/1)", binary)
    table("cosine แบบ tf-idf  (tf = 1 + log จำนวนครั้ง)", tfidf)

    # LSA: เมทริกซ์คำ × เอกสาร (นับจำนวนครั้ง) → SVD เก็บ k = 2 มิติ
    words = sorted(df)
    names = list(DOCS)
    X = np.array([[count[d].get(w, 0) for d in names] for w in words], dtype=float)
    U, S, Vt = np.linalg.svd(X, full_matrices=False)
    print("\nค่า singular:", " ".join(f"{s:.2f}" for s in S))
    k = 2
    docvec = (np.diag(S[:k]) @ Vt[:k]).T
    print(f"LSA เก็บ {k} มิติ: พิกัดของเอกสาร")
    for d, v in zip(names, docvec):
        v = np.where(np.abs(v) < 1e-9, 0.0, v)
        print(f"  {d:14s} ({v[0]:+.2f}, {v[1]:+.2f})")
    print("cosine หลัง LSA")
    print(" " * 14 + "".join(f"{nm[:1]:>7s}" for nm in names))
    for i, a in enumerate(names):
        row = ""
        for j, _ in enumerate(names):
            if i == j:
                row += "      –"
            elif min(np.linalg.norm(docvec[i]), np.linalg.norm(docvec[j])) < 1e-9:
                row += "    ไม่มี"  # เอกสารที่ไม่มีคำร่วมกับใครเลย ไม่มีพิกัดในสองมิติที่เก็บไว้
            else:
                c = docvec[i] @ docvec[j] / (np.linalg.norm(docvec[i]) * np.linalg.norm(docvec[j]))
                row += f"{c:7.2f}"
        print(f"{a:14s}" + row)

    # Lazy Prices หน้า 12–13: ประโยคตัวอย่างของผู้เขียน
    s0 = "we expect demand to increase".split()
    s1 = "we expect worldwide demand to increase".split()
    s2 = "we expect weakness in sales".split()
    v0, v1, v2 = (dict(Counter(s)) for s in (s0, s1, s2))
    print("\nLazy Prices: cosine ของ term frequency")
    print(f"  ประโยค 1 กับ 2 = 5 ÷ (√5 × √6) = {cos(v0, v1):.2f}")
    print(f"  ประโยค 1 กับ 3 = 2 ÷ (√5 × √5) = {cos(v0, v2):.2f}")
    j01 = len(set(s0) & set(s1)) / len(set(s0) | set(s1))
    j02 = len(set(s0) & set(s2)) / len(set(s0) | set(s2))
    print(f"  Jaccard: 1 กับ 2 = 5/6 = {j01:.2f}   1 กับ 3 = 2/8 = {j02:.2f}")


if __name__ == "__main__":
    main()
