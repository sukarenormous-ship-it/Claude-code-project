#!/usr/bin/env python3
"""หลังแก้โค้ด: มีปัญหาอะไรเพิ่งเกิด และบรรทัดไหนที่แก้แล้วไม่มีเทสต์คุม

    python3 <skill>/scripts/check_change.py             # งานที่ยังไม่ commit · ถ้า commit หมดแล้วเทียบ branch หลัก
    python3 .../check_change.py main                    # เทียบ commit/branch ที่ระบุ
    python3 .../check_change.py --no-tests              # เฉพาะกราฟ ไม่รันเทสต์ (เร็ว)
    python3 .../check_change.py --budget 120 --max 200  # ให้เวลา/จำนวนบั๊กมากขึ้น

1. ปัญหาที่เพิ่งเกิด (seam.py): import พัง/วน โค้ดที่ไม่มีใครเรียก route ที่ไม่มี ฯลฯ — เฉพาะที่ไม่มีใน BASE
2. ใส่บั๊กเล็ก ๆ ในบรรทัดที่แก้ บนสำเนาชั่วคราว แล้วรันเทสต์ที่กราฟบอกว่าเดินถึง (mutate.py)
รหัสออก 1 เมื่อมีปัญหาระดับ error ที่เพิ่งเกิด · รายละเอียดและวิธีคัดกรอง: references/checks-change.md
"""

import argparse
import os
import signal
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402
import mutate  # noqa: E402
import seam  # noqa: E402
from analyze import ICON, RANK, apply_ignores  # noqa: E402


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def default_base(repo):
    """(commit, คำอธิบาย): มีงานค้าง → HEAD · ไม่มี → จุดที่แยกจาก branch หลัก"""
    if git(repo, "status", "--porcelain"):
        return "HEAD", "งานที่ยังไม่ commit"
    head = git(repo, "rev-parse", "HEAD")
    names = [git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD"), "origin/main", "origin/master", "main", "master"]
    for name in filter(None, names):
        mb = git(repo, "merge-base", "HEAD", name)
        if mb and mb != head:
            return mb, f"ตั้งแต่แยกจาก {name}"
    if git(repo, "rev-parse", "--verify", "-q", "HEAD~1"):
        return "HEAD~1", "commit ล่าสุด"
    raise SystemExit("หาจุดเทียบไม่ได้ — ระบุ commit หรือ branch เอง")


def plan(repo, base, cfg, an):
    """บั๊กที่จะลองใส่ พร้อมเทสต์ของแต่ละจุด · และจุดที่ไม่มีเทสต์เดินถึงเลย"""
    changes = ac.diff_ranges(repo, base, [os.path.relpath(r, repo) for r in cfg["_roots"]])
    known = an.known_files()
    items, untested, tests_of = [], {}, {}
    for rel, ranges in sorted(changes.items()):
        if rel not in known or seam.is_test(rel) or not rel.endswith((".py", *mutate.JS)):
            continue
        with open(os.path.join(repo, rel), encoding="utf-8", newline="") as fh:
            src = fh.read()
        lines = {x for a, b in ranges for x in range(a, b + 1)} if ranges else None
        try:
            found = mutate.mutants_of(rel, src, lines)
        except SyntaxError:
            continue
        for m in found:
            seeds = frozenset(an.symbols_at(rel, [(m["line"], m["line"])]))
            if seeds not in tests_of:
                files = []
                for t in an._code_impact(seeds)["tests"]:
                    if ac.file_of(t) not in files:
                        files.append(ac.file_of(t))
                tests_of[seeds] = files
            sym = next((ac.qual_of(s) for s in sorted(seeds) if s.startswith("sym:")), "") or "โค้ดระดับไฟล์"
            m.update(file=rel, symbol=sym, tests=tests_of[seeds])
            if m["tests"]:
                items.append(m)
            else:
                u = untested.setdefault((rel, sym), {"file": rel, "symbol": sym, "line": m["line"], "points": 0})
                u["points"] += 1
                u["line"] = min(u["line"], m["line"])
    return items, list(untested.values())


def show_problems(found, show_all):
    shown = [f for f in found if f["severity"] != "info" or show_all]
    # S4 ซ้ำกับส่วนที่สอง ซึ่งบอกละเอียดกว่า
    shown = [f for f in shown if f["check"] != "S4"]
    print(f"\n1) ปัญหาที่เพิ่งเกิด ({len(shown)})" + ("" if shown else " — ไม่พบ ✓"))
    for f in sorted(shown, key=lambda f: (RANK[f["severity"]], f["check"], f["key"])):
        print(f"  {ICON[f['severity']]} {f['file']}:{f['line']}  {f['message']}")
    hidden = sum(f["severity"] == "info" for f in found)
    if hidden and not show_all:
        print(f"  ℹ️ อีก {hidden} ข้อเป็นข้อมูลประกอบ (จุดที่ของใหม่แตะของเดิม ฯลฯ) — --all เพื่อดู")


def show_tests(repo, res, untested, limit):
    print("\n2) บรรทัดที่แก้ เทสต์คุมไหม")
    for u in untested[:limit]:
        print(f"  ⚠️ {u['file']}:{u['line']}  {u['symbol']} — ไม่มีเทสต์ไหนเดินถึง")
    ran = res["killed"] + len(res["survived"])
    if ran:
        print(f"  ใส่บั๊ก {ran} จุดใน {res['seconds']} วิ: เทสต์จับได้ {res['killed']} · ไม่รู้ตัว {len(res['survived'])}")
    elif res["total"] == 0 and not untested:
        print("  ไม่มีโค้ดที่ลองใส่บั๊กได้ในส่วนที่แก้")
    cache = {}

    def code(rel, line):
        if rel not in cache:
            with open(os.path.join(repo, rel), encoding="utf-8", errors="replace") as fh:
                cache[rel] = fh.read().splitlines()
        return cache[rel][line - 1].strip()[:100]

    groups = {}  # ฟังก์ชัน → บรรทัด → บั๊กที่รอด
    for s in res["survived"]:
        if s["strong"]:
            groups.setdefault((s["file"], s["symbol"]), {}).setdefault(s["line"], []).append(s["what"])
    shown = 0
    for (rel, sym), by_line in sorted(groups.items(), key=lambda kv: -sum(map(len, kv[1].values()))):
        n, tried = sum(map(len, by_line.values())), res["tried"][f"{rel}::{sym}"]
        print(f"  ⚠️ {rel}  {sym} — ใส่บั๊ก {tried} จุด เทสต์ไม่รู้ตัว {n}"
              + (" (เทสต์เดินผ่านแต่ไม่ได้ตรวจผลของส่วนนี้เลย)" if n == tried > 2 else ""))
        for line, whats in sorted(by_line.items()):
            if shown < limit:
                print(f"       {line}: {' · '.join(dict.fromkeys(whats))}  ▸ {code(rel, line)}")
            shown += 1
    if shown > limit:
        print(f"  … อีก {shown - limit} บรรทัด (--limit {shown})")
    weak = [s for s in res["survived"] if not s["strong"]]
    if weak:
        print(f"  ℹ️ ค่าตรงขอบพอดี (< กับ <=) ไม่มีเทสต์คุม {len(weak)} จุด: "
              + ", ".join(f"{s['file']}:{s['line']}" for s in weak[:6]) + (" …" if len(weak) > 6 else ""))
    if res["not_run"] or res["total"] > res["chosen"]:
        print(f"  ยังไม่ได้ลอง {res['not_run'] + res['total'] - res['chosen']} จาก {res['total']} จุด (ครบเวลาหรือจำนวน — เพิ่มด้วย --budget/--max)")
    for t, names in res["partly_red"].items():
        print(f"  ❗ {t} มี {len(names)} ข้อที่ล้มอยู่ก่อน (ใช้ข้อที่เหลือตัดสิน): {', '.join(n[:70] for n in names[:3])}")
    if res["red_tests"]:
        print(f"  ❗ เทสต์ที่ไม่ผ่านตั้งแต่ก่อนใส่บั๊ก จึงไม่ได้ใช้ตัดสิน: {', '.join(res['red_tests'][:6])}"
              " (ล้มจริง หรือพึ่งไฟล์ที่ git ไม่ได้ติดตาม)")
    if res["unknown_tests"]:
        print(f"  ❗ ไม่รู้วิธีรันหรือหมดเวลาก่อน: {', '.join(res['unknown_tests'][:6])}")
    if res["no_green_test"]:
        print(f"  ❗ {res['no_green_test']} จุดไม่มีเทสต์ที่ใช้ตัดสินได้เลย")


def main(argv=None):
    ap = argparse.ArgumentParser(description="ตรวจงานที่เพิ่งแก้: ปัญหาใหม่ + บรรทัดที่เทสต์ไม่คุม")
    ap.add_argument("base", nargs="?")
    ap.add_argument("--no-tests", action="store_true", help="ไม่รันเทสต์")
    ap.add_argument("--budget", type=float, default=45, help="วินาทีสูงสุดของส่วนที่รันเทสต์ (45)")
    ap.add_argument("--max", type=int, default=80, help="จำนวนบั๊กสูงสุด (80)")
    ap.add_argument("--jobs", type=int, help="จำนวนที่รันพร้อมกัน (ไม่เกิน 4 ตัวเป็นค่าเริ่ม)")
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    repo = os.path.realpath(ec.git_toplevel(os.getcwd()))
    base, why = (a.base, "") if a.base else default_base(repo)
    found, cfg, st, an = seam.run(repo, base)
    found, skipped, _ = apply_ignores(found, cfg)
    print(f"graph-review check-change — ใหม่ {sum(s == 'new' for s in st.values())} ไฟล์ · "
          f"แก้ {sum(s == 'changed' for s in st.values())} ไฟล์ เทียบ {base[:12]}" + (f" ({why})" if why else ""))
    show_problems(found, a.all)
    items, untested = plan(repo, base, cfg, an)
    res = {"total": len(items), "chosen": 0, "killed": 0, "survived": [], "not_run": 0, "no_green_test": 0,
           "red_tests": [], "unknown_tests": [], "seconds": 0, "tried": {}, "partly_red": {}}
    if a.no_tests:
        print(f"\n2) ข้ามการรันเทสต์ (--no-tests) · มี {len(items)} จุดที่ลองได้")
    else:
        res = mutate.run(repo, ec.tracked_files(repo), items, a.jobs, a.budget, a.max)
        show_tests(repo, res, untested, a.limit)
    ac.write_json(a.json, {"base": base, "findings": found, "skipped": skipped, "untested": untested, "mutation": res})
    return 1 if any(f["severity"] == "error" for f in found) else 0


if __name__ == "__main__":
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # … | head ปิดท่อก่อน ไม่ใช่ข้อผิดพลาด
    sys.exit(main())
