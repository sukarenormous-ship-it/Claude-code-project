#!/usr/bin/env python3
"""ดูของชิ้นหนึ่งให้ครบก่อนแก้ ในคำสั่งเดียว: ตัวโค้ด · ใครเรียก (พร้อมบรรทัดที่เรียก) · มันใช้อะไร · เทสต์ไหนเดินถึง

    python3 <skill>/scripts/look.py matchLevels                  # ชื่อ (ชื่อซ้ำหลายที่จะแสดงทุกที่)
    python3 .../look.py lib/levels.ts::matchLevels               # เจาะจงไฟล์
    python3 .../look.py lib/levels.ts:104                        # ตัวที่ครอบบรรทัดนี้
    python3 .../look.py lib/levels.ts                            # ทั้งไฟล์: มีอะไรบ้าง ใครใช้
    python3 .../look.py GridPanel matchLevels --path             # A ไปถึง B ทางไหน

แนวคิด "คำสั่งเดียวได้ครบ" จาก codegraph_explore (github.com/colbymchenry/codegraph, MIT) — เขียนใหม่บนกราฟของ skill นี้
"""

import argparse
import difflib
import json
import os
import re
import signal
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402

MAX_MATCHES = 5


class Looker:
    def __init__(self, an):
        self.an, self.g, self.nodes = an, an.g, an.nodes
        self.src = {}
        self.uses_of, self.used_by = {}, {}
        for e in self.g.edges:
            if e["kind"] == "uses" and not e.get("missing"):
                self.uses_of.setdefault(e["src"], []).append(e)
                self.used_by.setdefault(e["dst"], []).append(e)

    def lines(self, rel):
        if rel not in self.src:
            try:
                with open(os.path.join(self.g.repo, rel), encoding="utf-8", errors="replace") as fh:
                    self.src[rel] = fh.read().splitlines()
            except OSError:
                self.src[rel] = []
        return self.src[rel]

    def text(self, rel, line, width=110):
        got = self.lines(rel)[line - 1:line]
        return got[0].strip()[:width] if got else ""

    # ── หา ──
    def find(self, query):
        """คำค้น → [node id] เรียงของโค้ดจริงก่อนเทสต์"""
        rel_of = lambda p: os.path.relpath(os.path.abspath(p), self.g.repo)  # noqa: E731
        if "::" in query:
            path, name = query.split("::", 1)
            for nid in (f"sym:{path}::{name}", f"sym:{rel_of(path)}::{name}"):
                if nid in self.nodes:
                    return [nid]
            query = name
        m = re.match(r"^(.+?):(\d+)(?:-(\d+))?$", query)
        path, rng = (m.group(1), [(int(m.group(2)), int(m.group(3) or m.group(2)))]) if m else (query, [])
        for rel in (path, rel_of(path)):
            if f"mod:{rel}" in self.nodes:
                return sorted(self.an.symbols_at(rel, rng)) if rng else [f"mod:{rel}"]
        hits = [nid for nid, n in self.nodes.items() if nid.startswith("sym:")
                and (n.get("name") == query or ac.qual_of(nid) == query)]
        return sorted(hits, key=lambda h: (bool(ec.TEST_FILE.search(ac.file_of(h))), h))

    def suggest(self, query):
        names = {ac.qual_of(n) for n in self.nodes if n.startswith("sym:")} | \
                {n["file"] for nid, n in self.nodes.items() if nid.startswith("mod:")}
        return difflib.get_close_matches(query.split("::")[-1], sorted(names), 5, 0.6)

    # ── เก็บข้อมูลของหนึ่งตัว ──
    def about(self, nid):
        if nid.startswith("mod:"):
            return self._about_file(nid)
        n = self.nodes[nid]
        inside = {nid} | {m for m, x in self.nodes.items() if x.get("cls") == nid}
        callers = [self._ref(e["src"], e["src"], e["line"]) for d in sorted(inside)
                   for e in self.used_by.get(d, ()) if e["src"] not in inside]
        callers.sort(key=lambda c: (c["file"], c["line"]))
        uses = {}
        for d in sorted(inside):
            for e in self.uses_of.get(d, ()):
                if e["dst"] not in inside and e["dst"] in self.nodes:
                    uses.setdefault(e["dst"], self.nodes[e["dst"]].get("line", 1))
        is_test = lambda r: bool(ec.TEST_FILE.search(r["file"]))  # noqa: E731
        return {"id": nid, "file": n["file"], "line": n["line"], "end": n.get("end", n["line"]), "kind": n["kind"],
                "exported": bool(n.get("exported") or n.get("public")),
                "callers": [c for c in callers if not is_test(c)], "test_calls": [c for c in callers if is_test(c)],
                "maybe": self._same_method_name(n, callers) if n["kind"] == "method" else [],
                "uses": [self._ref(d, None, ln) for d, ln in uses.items()],
                "tests": self.tests(inside), "twins": sorted(self.an.twins.get(nid, [])),
                "in_strings": n.get("name") in self.g.strings}

    def _ref(self, nid, owner, line):
        rel = ac.file_of(nid)
        return {"file": rel, "line": line, "name": ac.qual_of(nid) or "โค้ดระดับไฟล์",
                "code": self.text(rel, line) if owner else ""}

    def tests(self, seeds):
        """ไฟล์เทสต์ที่เดินถึง ใกล้สุดก่อน"""
        out = []
        for t in self.an._code_impact(seeds)["tests"]:
            if ac.file_of(t) not in out:
                out.append(ac.file_of(t))
        return out

    def _same_method_name(self, n, known):
        """ตัวตรวจไม่รู้ชนิดของตัวแปร: obj.name ที่อื่นอาจเรียกเมธอดนี้ — บอกไว้ให้ดูเอง"""
        seen = {(c["file"], c["line"]) for c in known}
        rx = re.compile(rf"(?<!self)(?<!cls)\.{re.escape(n['name'])}\b")
        out = []
        for nid, m in self.nodes.items():
            if nid.startswith("mod:") and m.get("lang") == n.get("lang"):
                for i, line in enumerate(self.lines(m["file"]), 1):
                    if rx.search(line) and (m["file"], i) not in seen:
                        out.append({"file": m["file"], "line": i, "name": "?", "code": line.strip()[:110]})
        return out

    def _about_file(self, nid):
        rel = ac.file_of(nid)
        syms, users = [], {}
        for sid, n in sorted(self.nodes.items(), key=lambda kv: kv[1].get("line", 0)):
            if sid.startswith("sym:") and n["file"] == rel and not n.get("cls"):
                ext = sorted({ac.file_of(e["src"]) for e in self.used_by.get(sid, ()) if ac.file_of(e["src"]) != rel})
                syms.append({"name": ac.qual_of(sid), "line": n["line"], "end": n.get("end", n["line"]),
                             "kind": n["kind"], "used_in": ext})
        for e in self.g.edges:
            if e["kind"] in ("imports", "loads") and e["dst"] == nid:
                users.setdefault(ac.file_of(e["src"]), e["line"])
        return {"id": nid, "file": rel, "kind": "module", "symbols": syms, "imported_by": sorted(users),
                "tests": self.tests(self.an.symbols_at(rel, []))}

    # ── ทางจาก A ไป B ──
    def path(self, a, b):
        """ทางเรียกที่สั้นที่สุด [(node, บรรทัดที่เรียกตัวถัดไป)] — None = ไปไม่ถึง"""
        prev, queue = {x: None for x in a}, list(a)
        while queue:
            x = queue.pop(0)
            if x in b:
                out = []
                while x:
                    out.append(x)
                    x = prev[x]
                return out[::-1]
            for y in sorted(self.an.adj.get(x, ())):
                if y not in prev:
                    prev[y] = x
                    queue.append(y)
        return None


def show_refs(title, refs, limit):
    if refs:
        print(f"{title} ({len(refs)})")
        for r in refs[:limit]:
            print(f"  {r['file']}:{r['line']}  {r['name']}" + (f"  ▸ {r['code']}" if r["code"] else ""))
        if len(refs) > limit:
            print(f"  … อีก {len(refs) - limit} ที่ (--limit {len(refs)} ดูทั้งหมด)")


def show_tests(tests, limit):
    print(f"เทสต์ที่เดินถึง ({len(tests)}) ใกล้สุดก่อน: {', '.join(tests[:limit])}"
          + (f" … (+{len(tests) - limit})" if len(tests) > limit else "") if tests
          else "⚠️ ไม่มีเทสต์ไหนเดินถึง")


def show(lk, d, max_lines, limit):
    if d["kind"] == "module":
        print(f"\n── {d['file']}")
        for s in d["symbols"]:
            print(f"  {s['line']}-{s['end']}  {s['name']} ({s['kind']})"
                  + (f"  ← {', '.join(s['used_in'][:4])}" + (f" (+{len(s['used_in']) - 4})" if len(s["used_in"]) > 4 else "")
                     if s["used_in"] else "  · ใช้เฉพาะในไฟล์"))
        print(f"import โดย ({len(d['imported_by'])}): {', '.join(d['imported_by'][:limit]) or '—'}")
        return show_tests(d["tests"], limit)
    print(f"\n── {d['file']}:{d['line']}-{d['end']}  {ac.qual_of(d['id'])} ({d['kind']}{' · export' if d['exported'] else ''})")
    body = lk.lines(d["file"])[d["line"] - 1:d["end"]]
    for i, line in enumerate(body[:max_lines], d["line"]):
        print(f"{i}\t{line}")
    if len(body) > max_lines:
        print(f"… อีก {len(body) - max_lines} บรรทัด (--lines {len(body)} ดูทั้งหมด)")
    show_refs("ผู้เรียก — เปลี่ยนพารามิเตอร์หรือค่าที่คืน ต้องแก้ที่นี่ด้วย", d["callers"], limit)
    show_refs("เทสต์ที่เรียกตรง", d["test_calls"], max(3, limit // 2))
    show_refs("ชื่อเมธอดเดียวกันที่อื่น — ตัวตรวจไม่รู้ชนิดตัวแปร ดูเองว่าใช่ตัวนี้ไหม", d["maybe"], limit // 2)
    if not d["callers"] and not d["maybe"]:
        print("ผู้เรียก: ไม่พบในโค้ดจริง" + (" — แต่ชื่อนี้โผล่เป็นสตริง อาจถูกเรียกแบบ dynamic" if d["in_strings"] else ""))
    show_refs("ใช้ของพวกนี้", d["uses"], limit)
    show_tests(d["tests"], limit)
    if d["twins"]:
        print("⚠️ มีสำเนาเหมือนกันที่ — แก้แล้วต้องแก้ด้วย: " + ", ".join(ac.short(t) for t in d["twins"]))


def main(argv=None):
    ap = argparse.ArgumentParser(description="ตัวโค้ด + ผู้เรียก + สิ่งที่ใช้ + เทสต์ ของชื่อหรือไฟล์ที่กำลังจะแก้")
    ap.add_argument("query", nargs="+", help="ชื่อ · ไฟล์::ชื่อ · ไฟล์:บรรทัด · ไฟล์")
    ap.add_argument("--path", action="store_true", help="ทางเรียกจากตัวแรกไปตัวที่สอง")
    ap.add_argument("--lines", type=int, default=80, help="บรรทัดโค้ดสูงสุดต่อตัว (80)")
    ap.add_argument("--limit", type=int, default=12, help="รายการสูงสุดต่อหัวข้อ (12)")
    ap.add_argument("--config")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    cfg = ec.load_code_config(a.config)
    lk = Looker(ac.CodeAnalyzer(ec.build(cfg), cfg, history=lambda rel: None))
    found, bad = {}, 0
    for q in a.query:
        found[q] = lk.find(q)
        if not found[q]:
            bad = 1
            near = lk.suggest(q)
            print(f"ไม่พบ “{q}” ในกราฟ" + (f" — ใกล้เคียง: {', '.join(near)}" if near else "")
                  + " · อาจอยู่ในภาษาที่ไม่รองรับหรือถูก .gitignore ให้ใช้ grep แทน")
    if a.path:
        if len(a.query) != 2:
            ap.error("--path ต้องมีสองชื่อ")
        if bad:
            return 1
        x, y = (found[q] for q in a.query)
        for p, q, names in ((x, y, a.query), (y, x, a.query[::-1])):
            way = lk.path(p, set(q))
            print(f"{names[0]} → {names[1]}: " + (" → ".join(ac.short(s) for s in way) if way else "ไม่มีทางในกราฟ"))
        return 0
    data = {q: [lk.about(n) for n in hits] for q, hits in found.items()}
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
    for q, items in data.items():
        for d in items[:MAX_MATCHES]:
            show(lk, d, a.lines, a.limit)
        if len(items) > MAX_MATCHES:
            print(f"\nชื่อ “{q}” มี {len(items)} ที่ แสดง {MAX_MATCHES} · ที่เหลือ: "
                  + ", ".join(ac.short(d["id"]) for d in items[MAX_MATCHES:MAX_MATCHES + 15]) + " — ระบุ ไฟล์::ชื่อ")
    return bad


if __name__ == "__main__":
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # … | head ปิดท่อก่อน ไม่ใช่ข้อผิดพลาด
    sys.exit(main())
