#!/usr/bin/env python3
"""ตรวจหนังสือด้วยกราฟ — อ้างอิงลอย · หน้าที่ไปไม่ถึง · ศัพท์ก่อนนิยาม · นิยามซ้ำ ฯลฯ

    python3 .claude/skills/graph-review/scripts/analyze.py                 # รายงานทั้งคลัง
    python3 .../analyze.py --changed docs/theory-part2.html               # แก้หน้านี้ กระทบหน้าไหน
    python3 .../analyze.py --where "Sharpe ratio"                         # ศัพท์นี้นิยาม/ใช้ที่ไหน
    python3 .../analyze.py --json findings.json --graph graph.json        # ส่งออกให้ Claude คัดกรอง

ออกด้วยรหัส 1 ถ้ามีผลระดับ error ที่ไม่ได้ยกเว้น (ใช้ใน pre-commit/CI ได้)
รายละเอียดแต่ละการตรวจ: references/checks-book.md
"""

import argparse
import fnmatch
import json
import os
import signal
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import extract_book as eb  # noqa: E402
import graphcore as gc  # noqa: E402

CHECKS = {
    "B1": "อ้างอิงลอย",
    "B2": "หน้าที่เดินลิงก์จากหน้าแรกไปไม่ถึง",
    "B3": "ใช้ศัพท์ก่อนบทที่นิยาม",
    "B4": "ศัพท์นิยามซ้ำหลายบท",
    "B5": "ศัพท์ในกล่องไม่ปรากฏในเนื้อบท",
    "B6": "ลำดับอ่านเดินต่อไม่ได้",
    "B7": "บทที่ไม่มีกล่องศัพท์",
}
ICON = {"error": "❌", "warn": "⚠️", "info": "ℹ️"}
RANK = {"error": 0, "warn": 1, "info": 2}


def stem_of(nid):
    return nid.split(":", 1)[1]


class Analyzer:
    def __init__(self, graph):
        self.g = graph
        self.pages = graph.pages
        self.findings = []
        self.by_kind = {}
        for e in graph.edges:
            self.by_kind.setdefault(e["kind"], []).append(e)

    def add(self, check, severity, key, stem, line, message, **evidence):
        page = self.pages.get(stem)
        self.findings.append({
            "check": check, "severity": severity, "key": key,
            "file": page.rel if page else stem, "line": line,
            "message": message, "evidence": evidence,
        })

    def label(self, stem):
        p = self.pages[stem]
        return f"{stem} (บทที่ {p.order + 1})" if p.order is not None else stem

    # ── B1 ──
    def b1_dangling(self):
        grouped = {}
        for e in self.by_kind.get("links_to", []) + self.by_kind.get("refers_to", []):
            src = stem_of(e["src"])
            if e["dst"].startswith("missing:"):
                target = e.get("text") or stem_of(e["dst"])
                if e["kind"] == "refers_to":
                    msg = f"อ้างถึง <code>{target}</code> แต่ไม่มีไฟล์นี้ และไม่อยู่ในรายชื่อเล่มภายนอก (external ใน config)"
                else:
                    msg = f'ลิงก์ไป "{target}" ซึ่งไม่มีไฟล์อยู่จริง'
                key, sev = f"B1|{src}|{target}", "error"
            elif e.get("anchor_ok") is False:
                target = f'{stem_of(e["dst"])}#{e["anchor"]}'
                msg = f'ลิงก์ไป {target} แต่หน้านั้นไม่มี id="{e["anchor"]}"'
                key, sev = f"B1|{src}|{target}", "warn"
            else:
                continue
            g = grouped.setdefault(key, {"sev": sev, "src": src, "msg": msg, "lines": []})
            g["lines"].append(e["line"])
        for key, g in grouped.items():
            extra = f" (พบ {len(g['lines'])} จุด)" if len(g["lines"]) > 1 else ""
            self.add("B1", g["sev"], key, g["src"], g["lines"][0], g["msg"] + extra, lines=g["lines"])

    # ── B2 ──
    def b2_unreachable(self):
        adj = {"page:" + s: [] for s in self.pages}
        for e in self.by_kind.get("links_to", []):
            if e["dst"].startswith("page:") and e["dst"] != e["src"]:
                adj[e["src"]].append(e["dst"])
        roots = ["page:" + r.removesuffix(".html") for r in self.g.cfg["roots"]]
        missing = [stem_of(r) for r in roots if r not in adj]
        if missing:
            raise SystemExit(f"config: roots มี {', '.join(missing)} ซึ่งไม่มีอยู่ใน docs")
        lost = set(adj) - gc.reachable(adj, roots)
        roots_txt = ", ".join(self.g.cfg["roots"])
        by_book = {}
        for stem, opened in self._lost_entrances(adj, lost):
            book = self.pages[stem].book
            if book and not opened:
                by_book.setdefault(book, []).append(stem)  # บทเดี่ยวของเล่มเดียวกัน — รวมเป็นผลเดียว
                continue
            msg = f"ไม่มีเส้นทางลิงก์จาก {roots_txt} มาถึงหน้านี้"
            if opened:
                preview = ", ".join(opened[:6]) + (" …" if len(opened) > 6 else "")
                msg += f" — ลิงก์มาหน้านี้หน้าเดียวจะเปิดทางไปอีก {len(opened)} หน้า: {preview}"
            self.add("B2", "warn", f"B2|{stem}", stem, 1, msg, opens=opened)
        for book, stems in by_book.items():
            stems.sort(key=lambda s: self.pages[s].order)
            total = len(next(b for b in self.g.books if b["id"] == book)["order"])
            msg = (f"[{book}] {len(stems)} จาก {total} บทไม่มีเส้นทางลิงก์จาก {roots_txt} "
                   f"และไม่ลิงก์ถึงกันเอง: {', '.join(stems)} — ควรมีหน้าสารบัญของเล่มที่หน้าแรกลิงก์ไป")
            self.add("B2", "warn", f"B2|book:{book}", stems[0], 1, msg, pages=stems)

    @staticmethod
    def _lost_entrances(adj, lost):
        """ทางเข้าของหน้าที่หลง: SCC ที่ไม่มีหน้าหลงอื่นลิงก์เข้ามา — ลิงก์หน้าเดียวก็เปิดทั้งกลุ่ม
        คืน (หน้าทางเข้า, [หน้าที่จะเปิดตามไปด้วย])"""
        sub = {u: [v for v in adj[u] if v in lost] for u in lost}
        comps = gc.strongly_connected_components(sub)
        comp_of = {n: i for i, c in enumerate(comps) for n in c}
        has_in = {comp_of[v] for u in sub for v in sub[u] if comp_of[u] != comp_of[v]}
        for i, comp in enumerate(comps):
            if i in has_in:
                continue
            entry = sorted(comp, key=lambda n: eb.natural_key(stem_of(n)))[0]
            opened = sorted((stem_of(n) for n in gc.reachable(sub, [entry]) if n != entry), key=eb.natural_key)
            yield stem_of(entry), opened

    # ── B3 ──
    def b3_forward_use(self):
        for book in self.g.books:
            members = set(book["order"])
            preview = set(book.get("preview", []))  # บทนำ/แผนที่ที่ตั้งใจเล่าล่วงหน้าทั้งเล่ม
            first_def = {}
            for tid, t in self.g.terms.items():
                orders = [self.pages[s].order for s, *_ in t["defined_at"] if s in members]
                if orders:
                    first_def[tid] = min(orders)
            for e in self.by_kind.get("mentions", []):
                src = stem_of(e["src"])
                tid = e["dst"]
                if src not in members or src in preview or tid not in first_def:
                    continue
                k = first_def[tid]
                j = self.pages[src].order
                if j >= k:
                    continue
                term = self.g.terms[tid]
                def_stem = book["order"][k]
                said = " / ".join(f'"{a}"' for a in e["as"])
                msg = (f'[{book["id"]}] ใช้ {said} ({e["count"]} ครั้ง) แต่ศัพท์นี้นิยามใน '
                       f'{self.label(def_stem)} — หน้านี้คือ {self.label(src)}')
                # ครั้งแรกที่ผู้อ่านเจอคำนี้มีคำชี้ไปข้างหน้า ("จะกางเต็มใน Part III") = ตั้งใจอ้างล่วงหน้า → info
                sev = "info" if e.get("first_pointed") else "warn"
                if sev == "info":
                    msg += " · ครั้งแรกที่ใช้มีคำชี้ไปบทหลังอยู่ใกล้ ๆ"
                self.add("B3", sev, f"B3|{src}|{term['label']}", src, e["line"], msg,
                         term=term["label"], defined_in=def_stem, lines=e["lines"])

    # ── B4 ──
    def b4_duplicate_definition(self):
        for tid, t in self.g.terms.items():
            stems = []
            for s, *_ in t["defined_at"]:
                if s not in stems:
                    stems.append(s)
            if len(stems) < 2:
                continue
            books = {self.pages[s].book for s in stems}
            sev = "warn" if len(books) == 1 else "info"
            where = ", ".join(f"{s}:{ln}" for s, ln, _ in t["defined_at"])
            scope = "ในเล่มเดียวกัน" if sev == "warn" else "ข้ามเล่ม"
            msg = f'"{t["label"]}" นิยามซ้ำ{scope} {len(stems)} ที่: {where} (ชื่อเรียกที่ใช้รวม: {", ".join(t["aliases"])})'
            s0, l0, _ = t["defined_at"][0]
            self.add("B4", sev, f"B4|{t['label']}", s0, l0, msg, pages=stems, aliases=t["aliases"])

    # ── B5 ──
    def b5_glossary_not_in_body(self):
        mentioned = {(stem_of(e["src"]), e["dst"]) for e in self.by_kind.get("mentions", [])}
        for tid, t in self.g.terms.items():
            if not t["matchable"]:
                continue  # ชื่อสั้นเกินจะจับอย่างเชื่อถือได้ — ตัดสินไม่ได้
            for s, line, tier in t["defined_at"]:
                if tier == "reference":
                    continue  # รายการ ⚪ "คำอื่นไว้เปิดอ้างอิง" ไม่ได้สัญญาว่าจะสอนในบท
                if (s, tid) not in mentioned:
                    msg = f'"{t["label"]}" อยู่ในกล่องศัพท์ แต่ไม่พบคำนี้ในเนื้อบท (ค้นด้วย: {", ".join(t["matchable"])})'
                    self.add("B5", "info", f"B5|{s}|{t['label']}", s, line, msg)

    # ── B6 ──
    def b6_reading_order(self):
        linked = {(stem_of(e["src"]), stem_of(e["dst"])) for e in self.by_kind.get("links_to", [])
                  if e["dst"].startswith("page:")}
        for book in self.g.books:
            order = book["order"]
            gaps = [(a, b) for a, b in zip(order, order[1:]) if (a, b) not in linked]
            if gaps and len(gaps) == len(order) - 1:
                msg = (f"[{book['id']}] ทั้งเล่มไม่มีลิงก์จากบทไปบทถัดไปเลย ({len(gaps)} คู่) — "
                       f"ผู้อ่านจบบทแล้วต้องกลับไปหาบทต่อไปเอง")
                self.add("B6", "warn", f"B6|book:{book['id']}", order[0], 1, msg, pairs=gaps)
                gaps = []
            for a, b in gaps:
                msg = f"[{book['id']}] {self.label(a)} ไม่มีลิงก์ไปบทถัดไปในลำดับอ่าน คือ {self.label(b)}"
                self.add("B6", "warn", f"B6|{a}|{b}", a, 1, msg)
            for s in book["not_in_toc"]:
                msg = f"[{book['id']}] บทนี้ไม่อยู่ในสารบัญ {book['order_from']} — ต่อท้ายลำดับอ่านให้ชั่วคราว"
                self.add("B6", "info", f"B6|toc|{s}", s, 1, msg)

    # ── B7 ──
    def b7_no_glossary(self):
        for s in self.g.no_glossary:
            msg = f"[{self.pages[s].book}] ไม่มีกล่อง \"{self.g.cfg['glossary']['box_title']}\" — B3–B5 ตรวจบทนี้ไม่ได้"
            self.add("B7", "info", f"B7|{s}", s, 1, msg)

    def run(self, only=None):
        steps = [("B1", self.b1_dangling), ("B2", self.b2_unreachable), ("B3", self.b3_forward_use),
                 ("B4", self.b4_duplicate_definition), ("B5", self.b5_glossary_not_in_body),
                 ("B6", self.b6_reading_order), ("B7", self.b7_no_glossary)]
        for code, fn in steps:
            if not only or code in only:
                fn()
        self.findings.sort(key=lambda f: (f["check"], RANK[f["severity"]], eb.natural_key(f["file"]), f["line"]))
        return self.findings

    # ── B8 ──
    def impact(self, changed):
        """แก้หน้าเหล่านี้แล้ว ต้องกลับไปตรวจหน้าไหน — แยกสองแบบ

        refers: หน้าที่ลิงก์หรือ <code> อ้างถึงหน้านี้ตรง ๆ  {stem: [บรรทัด]}
        terms:  หน้าที่ใช้ศัพท์ที่หน้านี้นิยาม  {stem: [ชื่อศัพท์]} เรียงจากใช้หลายศัพท์ที่สุด
        """
        out = {}
        for path in changed:
            stem = os.path.basename(path).removesuffix(".html")
            if stem not in self.pages:
                raise SystemExit(f"--changed: ไม่พบ {path} ใน {os.path.relpath(self.g.cfg['_docs'])}")
            refers = {}
            for e in self.by_kind.get("links_to", []) + self.by_kind.get("refers_to", []):
                if e["dst"] == "page:" + stem and e["src"] != "page:" + stem:
                    refers.setdefault(stem_of(e["src"]), []).append(e["line"])
            defined_here = {tid for tid, t in self.g.terms.items() if any(s == stem for s, *_ in t["defined_at"])}
            terms = {}
            for e in self.by_kind.get("mentions", []):
                src = stem_of(e["src"])
                if e["dst"] in defined_here and src != stem:
                    terms.setdefault(src, []).append(self.g.terms[e["dst"]]["label"])
            order = sorted(terms, key=lambda s: (-len(terms[s]), eb.natural_key(s)))
            out[stem] = {"refers": {s: refers[s] for s in sorted(refers, key=eb.natural_key)},
                         "terms": {s: sorted(terms[s]) for s in order}}
        return out


# ───────────────────────── ข้อยกเว้นและรายงาน ─────────────────────────

def apply_ignores(findings, cfg, ran=None):
    """แยกผลที่ตรงข้อยกเว้นออก · ข้อยกเว้นที่ไม่ตรงผลใด (stale) นับเฉพาะของการตรวจที่รันจริง (ran)"""
    rules = cfg.get("ignore", [])
    used = [0] * len(rules)
    kept, skipped = [], []
    for f in findings:
        hit = None
        for i, r in enumerate(rules):
            if fnmatch.fnmatchcase(f["key"], r["key"]):
                hit = i
                break
        if hit is None:
            kept.append(f)
        else:
            used[hit] += 1
            f["ignored_because"] = rules[hit].get("reason", "")
            skipped.append(f)
    stale = [r for r, n in zip(rules, used) if n == 0 and (ran is None or r["key"].split("|")[0] in ran)]
    return kept, skipped, stale


def where(graph, query):
    q = eb.norm(query, ci=True)
    hits = [tid for tid, t in graph.terms.items()
            if any(eb.norm(a, ci=True) == q for a in t["aliases"]) or q in eb.norm(t["label"], ci=True)]
    if not hits:
        print(f'ไม่พบศัพท์ "{query}" ในกล่องศัพท์ใด')
        return
    for tid in hits:
        t = graph.terms[tid]
        print(f'■ {t["label"]}  ชื่อเรียก: {", ".join(t["aliases"])}  ค้นด้วย: {", ".join(t["matchable"]) or "—"}')
        for s, ln, tier in t["defined_at"]:
            p = graph.pages[s]
            print(f"  นิยาม  {p.rel}:{ln}  [{p.book} บทที่ {p.order + 1}]" + ("  (ชั้นไว้เปิดอ้างอิง)" if tier == "reference" else ""))
        rows = [e for e in graph.edges if e["kind"] == "mentions" and e["dst"] == tid]
        rows.sort(key=lambda e: (graph.pages[stem_of(e["src"])].book or "~",
                                 graph.pages[stem_of(e["src"])].order or 0))
        for e in rows:
            p = graph.pages[stem_of(e["src"])]
            pos = f"[{p.book} บทที่ {p.order + 1}]" if p.book else ""
            lines = ", ".join(map(str, e["lines"][:8])) + (" …" if e["count"] > 8 else "")
            print(f"  ใช้    {p.rel}  ×{e['count']} บรรทัด {lines}  {pos}  เป็น {' / '.join(e['as'])}")


def print_report(graph, findings, skipped, stale, show_all, show_keys):
    n_terms = len(graph.terms)
    print(f"graph-review — {os.path.relpath(graph.cfg['_docs'])} · {len(graph.pages)} หน้า · "
          f"{len(graph.books)} เล่ม · {n_terms} ศัพท์ · {len(graph.edges)} เส้น")
    count = {s: sum(1 for f in findings if f["severity"] == s) for s in RANK}
    print(f"สรุป: ❌ {count['error']} · ⚠️ {count['warn']} · ℹ️ {count['info']}"
          + (f" · ข้ามตามข้อยกเว้น {len(skipped)}" if skipped else ""))
    groups = {}
    for f in findings:
        groups.setdefault((f["check"], f["severity"]), []).append(f)
    for (check, sev), items in sorted(groups.items(), key=lambda kv: (RANK[kv[0][1]], kv[0][0])):
        print(f"\n{ICON[sev]} {check} {CHECKS[check]} ({len(items)})")
        if sev == "info" and not show_all:
            print("   ใส่ --all เพื่อดูรายการ")
            continue
        for f in items:
            print(f"  {f['file']}:{f['line']}  {f['message']}")
            if show_keys:
                print(f"      key: {f['key']}")
    for r in stale:
        print(f"\nℹ️ ข้อยกเว้นที่ไม่ตรงกับผลใดแล้ว (ลบออกจาก config ได้): {r['key']}\n   เหตุผลเดิม: {r.get('reason', '')}")
    if not findings:
        print("\nผ่านทุกการตรวจ ✓")


def print_impact(impact, show_all):
    for stem, rows in impact.items():
        refers, terms = rows["refers"], rows["terms"]
        total = len(set(refers) | set(terms))
        print(f"\n🔁 B8 แก้ {stem} แล้วควรกลับไปตรวจ {total} หน้า")
        print(f"  อ้างถึงหน้านี้ตรง ๆ ({len(refers)}) — ถ้าเปลี่ยนชื่อ/ย้ายหัวข้อ ต้องแก้หน้าเหล่านี้")
        for s, lines in refers.items():
            print(f"    {s}  บรรทัด {', '.join(map(str, lines[:6]))}")
        print(f"  ใช้ศัพท์ที่หน้านี้นิยาม ({len(terms)}) — ถ้าเปลี่ยนความหมาย ต้องอ่านหน้าเหล่านี้ซ้ำ")
        shown = list(terms.items()) if show_all else list(terms.items())[:12]
        for s, labels in shown:
            more = f" +{len(labels) - 4}" if len(labels) > 4 else ""
            print(f"    {s}  ({len(labels)} ศัพท์: {', '.join(labels[:4])}{more})")
        if len(shown) < len(terms):
            print(f"    … อีก {len(terms) - len(shown)} หน้า (ใส่ --all เพื่อดูทั้งหมด)")


def main(argv=None):
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # ต่อท่อเข้า head ได้โดยไม่มี traceback
    ap = argparse.ArgumentParser(description="ตรวจหนังสือ HTML ด้วยทฤษฎีกราฟ")
    ap.add_argument("--config", help="ค่าเริ่มต้น: tools/graph-review.json (ไล่หาขึ้นจากโฟลเดอร์ปัจจุบัน)")
    ap.add_argument("--only", help="เฉพาะการตรวจ เช่น B1,B3")
    ap.add_argument("--all", action="store_true", help="แสดงรายการระดับ info ด้วย")
    ap.add_argument("--keys", action="store_true", help="แสดง key ของแต่ละผล (ใช้เขียนข้อยกเว้น)")
    ap.add_argument("--changed", nargs="+", metavar="FILE", help="B8: แก้ไฟล์เหล่านี้ กระทบหน้าไหน")
    ap.add_argument("--where", metavar="TERM", help="ศัพท์นี้นิยามและถูกใช้ที่ไหนบ้าง")
    ap.add_argument("--json", metavar="PATH", help="เขียนผลทั้งหมดเป็น JSON")
    ap.add_argument("--graph", metavar="PATH", help="เขียนกราฟเป็น JSON")
    args = ap.parse_args(argv)

    cfg = eb.load_config(args.config)
    graph = eb.build(cfg)
    if args.graph:
        with open(args.graph, "w", encoding="utf-8") as fh:
            json.dump(graph.to_json(), fh, ensure_ascii=False, indent=1)
    if args.where:
        where(graph, args.where)
        return 0

    an = Analyzer(graph)
    only = set(args.only.upper().split(",")) if args.only else None
    findings, skipped, stale = apply_ignores(an.run(only), cfg, ran=only)
    impact = an.impact(args.changed) if args.changed else {}

    if args.changed:
        print_impact(impact, args.all)
    else:
        print_report(graph, findings, skipped, stale, args.all, args.keys)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"findings": findings, "ignored": skipped, "stale_ignores": stale,
                       "impact": impact}, fh, ensure_ascii=False, indent=1)
    return 1 if any(f["severity"] == "error" for f in findings) and not args.changed else 0


if __name__ == "__main__":
    sys.exit(main())
