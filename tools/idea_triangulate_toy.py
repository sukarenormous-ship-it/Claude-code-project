#!/usr/bin/env python3
"""ตัวอย่างนับมือของ triangulated stat arb (เล่ม "คำถามก่อนโมเดล" Part 5, ใช้กับภาพ F5-8)

ตัวเลข z-score ทั้งหมดเป็นตัวเลขสมมติที่ตั้งขึ้นเพื่อสอน ไม่ได้มาจากตลาด
กติกาการโหวตทำตามโค้ดของคอร์ส (popquants_strategy3_2026_teaching.py, ฟังก์ชัน signals_backtest):
    spread ของคู่ (a, b) คือ log ราคา a ลบ log ราคา b
    ถ้า z ของ spread เป็น +2  ตัว a ได้โหวต +2 (แพงเทียบกับ b)  ตัว b ได้โหวต -2 (ถูกเทียบกับ a)
    สัญญาณรายตัว = ค่าเฉลี่ยของโหวต
    depth        = จำนวนโหวต
    consistency  = |ผลรวมของเครื่องหมาย| / depth
    ผ่านเกณฑ์เมื่อ depth >= 1 และ consistency > 0.5
    ซื้อตัวที่สัญญาณติดลบมากที่สุด ขายตัวที่สัญญาณเป็นบวกมากที่สุด
sigma = consistency x รากที่สองของ depth มาจากโพสต์ "The Wisdom of Very Small Crowds" ของ Robot Wealth
ไม่ได้อยู่ในโค้ดของคอร์ส

ส่วนท้ายมีอีกสองอย่างที่ไม่ได้อยู่ในโค้ดของคอร์ส:
    - สัญญาณที่ถ่วงด้วย consistency (เฉลี่ย x consistency) ซีรีส์ของ Robot Wealth บอกว่าใช้ consistency ถ่วงน้ำหนัก
      แต่ไม่ได้ให้สูตร การคูณตรงๆ ในที่นี้เป็นตัวอย่างของผู้เขียนสคริปต์
    - มุมมองแบบ regression จากตอนที่ 5 ของซีรีส์: z ของคู่ (a, b) = alpha_a - alpha_b แล้วแก้หา alpha ของทุกตัว
      พร้อมกันด้วย least squares โดยบังคับให้ alpha รวมกันเป็นศูนย์ ไม่มี regularisation

รัน:  python3 tools/idea_triangulate_toy.py
"""
import math

import numpy as np

ASSETS = ["P", "Q", "R", "S"]

# สถานการณ์ที่ 1: P ถูกดันขึ้นตัวเดียว
CASE_1 = {("P", "Q"): 2.1, ("P", "R"): 1.8, ("P", "S"): 2.4,
          ("Q", "R"): -0.3, ("Q", "S"): 0.2, ("R", "S"): 0.5}

# สถานการณ์ที่ 2: มีแค่สองคู่ (แบบพอร์ตเล็ก) ตัวที่อยู่ในคู่เดียวมี depth 1
CASE_2 = {("P", "Q"): 2.1, ("R", "S"): 0.5}


def votes(pairs):
    v = {a: [] for a in ASSETS}
    for (a, b), z in pairs.items():
        v[a].append((f"{a}−{b}", +z))
        v[b].append((f"{a}−{b}", -z))
    return v


def summarise(title, pairs, cons_min=0.5, min_depth=1):
    print(f"\n{title}")
    print("  คู่และ z-score ของ spread:", "  ".join(f"{a}−{b} {z:+.1f}" for (a, b), z in pairs.items()))
    table = {}
    for a, lst in votes(pairs).items():
        if not lst:
            continue
        vals = [x for _, x in lst]
        depth = len(vals)
        agg = sum(vals) / depth
        cons = abs(sum(math.copysign(1, x) for x in vals)) / depth
        sigma = cons * math.sqrt(depth)
        ok = depth >= min_depth and cons > cons_min
        table[a] = (agg, depth, cons, sigma, ok)
        detail = "  ".join(f"{name}: {x:+.1f}" for name, x in lst)
        print(f"  {a}  โหวต [{detail}]  เฉลี่ย {agg:+.2f}  depth {depth}  consistency {cons:.2f}"
              f"  sigma {sigma:.2f}  {'ผ่านเกณฑ์' if ok else 'ไม่ผ่านเกณฑ์'}")
    ok = {a: t[0] for a, t in table.items() if t[4]}
    if ok:
        long_, short_ = min(ok, key=ok.get), max(ok, key=ok.get)
        if ok[long_] < 0 < ok[short_]:
            print(f"  ตามกติกาของคอร์ส: ซื้อ {long_} ({ok[long_]:+.2f}) ขาย {short_} ({ok[short_]:+.2f}) อย่างละครึ่งพอร์ต")
        else:
            print("  ตามกติกาของคอร์ส: ไม่มีสองฝั่งที่เครื่องหมายตรงข้ามกัน ถือเงินสด")


def weighted_and_regression(pairs):
    print("\nสัญญาณสามแบบของสถานการณ์ที่ 1")
    v = votes(pairs)
    n = len(ASSETS)
    rows, rhs = [], []
    for (a, b), z in pairs.items():
        r = [0.0] * n
        r[ASSETS.index(a)], r[ASSETS.index(b)] = 1.0, -1.0
        rows.append(r)
        rhs.append(z)
    rows.append([1.0] * n)      # บังคับให้ alpha รวมกันเป็นศูนย์
    rhs.append(0.0)
    alpha = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)[0]
    print("  ตัว   เฉลี่ยโหวต   เฉลี่ย x consistency   alpha จาก least squares")
    for i, a in enumerate(ASSETS):
        vals = [x for _, x in v[a]]
        agg = sum(vals) / len(vals)
        cons = abs(sum(math.copysign(1, x) for x in vals)) / len(vals)
        print(f"  {a}     {agg:+.2f}        {agg * cons:+.2f}                  {alpha[i]:+.3f}")
    print("  z ของแต่ละคู่ เทียบกับค่าที่ alpha สร้างกลับได้ (alpha_a - alpha_b)")
    for (a, b), z in pairs.items():
        fit = alpha[ASSETS.index(a)] - alpha[ASSETS.index(b)]
        print(f"  {a}−{b}  z จริง {z:+.2f}   สร้างกลับ {fit:+.3f}   ส่วนที่เหลือ {z - fit:+.3f}")


def chance_table():
    print("\nโอกาสที่โหวตจะเป็นเอกฉันท์โดยบังเอิญ ถ้าแต่ละโหวตเป็นเหรียญสุ่มที่ไม่ขึ้นต่อกัน")
    print("  depth   โอกาสเอกฉันท์   sigma สูงสุด (= รากที่สองของ depth)")
    for d in (1, 2, 3, 4, 6, 9):
        print(f"  {d:5d}   1 ใน {2 ** (d - 1):<8d}   {math.sqrt(d):.2f}")


if __name__ == "__main__":
    summarise("สถานการณ์ที่ 1: สี่ตัว หกคู่ และ P ถูกดันขึ้นตัวเดียว", CASE_1)
    summarise("สถานการณ์ที่ 2: สี่ตัว แต่จับเป็นสองคู่แบบ pairs trading", CASE_2)
    weighted_and_regression(CASE_1)
    chance_table()
