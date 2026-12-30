#!/usr/bin/env python3
"""ตรวจโค้ดและสายผลิตไฟล์ด้วยกราฟ — import วน · โค้ดที่ไม่มีใครเรียก · ความซับซ้อน · โค้ดซ้ำ ·
JS เรียกของที่ยังไม่โหลด · ไฟล์ผลลัพธ์ที่เก่ากว่าต้นทาง · แก้ตรงนี้กระทบอะไร

    python3 <skill>/scripts/analyze_code.py                    # รายงานตาม config
    python3 .../analyze_code.py --changed tools/nq_figures.py:120-180               # แก้ช่วงนี้กระทบอะไร
    python3 .../analyze_code.py --diff main                                         # เทียบกับ branch
    python3 .../analyze_code.py --order                                             # ลำดับรันสคริปต์
    python3 .../analyze_code.py --root src --html index.html                        # repo อื่น ไม่ต้องมี config

ออกด้วยรหัส 1 ถ้ามีผลระดับ error ที่ไม่ได้ยกเว้น
รายละเอียดแต่ละการตรวจ: references/checks-code.md
"""

import argparse
import ast
import fnmatch
import glob
import json
import os
import re
import signal
import signal
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import extract_code as ec  # noqa: E402
import graphcore as gc  # noqa: E402
from analyze import ICON, RANK, apply_ignores  # noqa: E402

CHECKS = {
    "C1": "import วนกัน",
    "C2": "โค้ดที่ไม่มีใครเรียก",
    "C3": "ฟังก์ชันซับซ้อนเกิน",
    "C4": "ฟังก์ชันซ้ำกัน (ต่างกันแค่ชื่อตัวแปร)",
    "C5": "ชื่อ global ชนกันข้ามไฟล์ (JS)",
    "C6": "JS เรียกของที่ไม่มี หรือยังไม่ได้โหลด",
    "P1": "สายผลิตไฟล์วนกัน",
    "P2": "อินพุตที่ไม่มีไฟล์และไม่มีสคริปต์ไหนผลิต",
    "P3": "ผลลัพธ์เก่ากว่าต้นทาง",
    "P4": "ไฟล์ข้อมูลที่ผลิตแล้วไม่มีใครใช้",
}
REACH_KINDS = ("uses", "member", "imports", "loads")


def file_of(nid):
    return nid.split(":", 1)[1].split("::", 1)[0]


def qual_of(nid):
    return nid.split("::", 1)[1] if "::" in nid else ""


def short(nid):
    if nid.startswith("sym:"):
        return f"{file_of(nid)}::{qual_of(nid)}"
    return nid.split(":", 1)[1]


# ───────────────────────── เวลาของไฟล์ ─────────────────────────

def normalize(rel, data):
    """เนื้อหาที่ใช้เทียบว่า "เปลี่ยนจริง" — Python เทียบ AST ที่ตัด docstring (comment/การจัดบรรทัดไม่นับ)"""
    if rel.endswith(".py"):
        try:
            tree = ast.parse(data)
        except (SyntaxError, ValueError):
            return data
        for n in ast.walk(tree):
            body = getattr(n, "body", None)
            if isinstance(n, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and body \
                    and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
                    and isinstance(body[0].value.value, str):
                n.body = body[1:] or [ast.Pass()]
        return ast.dump(tree)
    return data


class TimeHistory:
    """ประวัติไฟล์จากเวลาอย่างเดียว (ใช้เมื่อไม่ใช่ git repo และในเทสต์)
    times: rel → เวลา หรือ None · blobs: rel → hash ของเนื้อหาปัจจุบัน (สำหรับตรายืนยัน)"""

    def __init__(self, times, blobs=None):
        self.times = times
        self.blobs = blobs or {}

    def time(self, rel):
        return self.times(rel)

    def blob(self, rel):
        return self.blobs.get(rel)

    def changed_since(self, inp, out):
        """inp เปลี่ยนหลังจาก out ถูกผลิตครั้งล่าสุดไหม"""
        ti, to = self.time(inp), self.time(out)
        return ti is not None and to is not None and ti > to


class GitHistory(TimeHistory):
    """เวลา = commit ล่าสุดที่แตะไฟล์ (แก้ค้างไม่ commit ใช้ mtime)
    "เปลี่ยน" = เนื้อหาตอนนี้ต่างจากตอน commit ล่าสุดของผลลัพธ์ — Python เทียบ AST จึงไม่นับการแก้ comment"""

    def __init__(self, repo):
        super().__init__(self._time)
        self.repo = repo
        self.cache = {}
        self.top = ec.git_toplevel(repo)
        out = self._git("status", "--porcelain", "-uall")
        # porcelain ให้ path เทียบรากของ git เสมอ → แปลงให้เทียบ repo ของ config
        self.dirty = None if out is None else {
            os.path.relpath(os.path.join(self.top, line[3:].split(" -> ")[-1].strip('"')), repo)
            for line in out.decode().splitlines()}

    def _git(self, *args):
        try:
            r = subprocess.run(["git", "-C", self.repo, *args], capture_output=True)
        except OSError:
            return None
        return r.stdout if r.returncode == 0 else None

    def _time(self, rel):
        if rel not in self.cache:
            full = os.path.join(self.repo, rel)
            t = None
            if os.path.exists(full):
                out = None if self.dirty is None or rel in self.dirty else self._git("log", "-1", "--format=%ct", "--", rel)
                t = float(out) if out and out.strip() else os.path.getmtime(full)
            self.cache[rel] = t
        return self.cache[rel]

    def blob(self, rel):
        out = self._git("hash-object", "--", rel)
        return out.decode().strip() if out else None

    def changed_since(self, inp, out):
        if not super().changed_since(inp, out):
            return False
        if self.dirty is None or out in self.dirty:
            return True  # ไม่มีภาพของอินพุตตอนผลิตผลลัพธ์ให้เทียบ — เชื่อเวลา
        commit = self._git("log", "-1", "--format=%H", "--", out)
        if not commit:
            return True
        then = self._git("show", f"{commit.decode().strip()}:{os.path.relpath(os.path.join(self.repo, inp), self.top)}")
        try:
            with open(os.path.join(self.repo, inp), "rb") as fh:
                now = fh.read()
        except OSError:
            return True
        return then is None or normalize(inp, then) != normalize(inp, now)


def invert(mapping):
    """{สคริปต์: {ไฟล์…}} → {ไฟล์: {สคริปต์…}}"""
    out = {}
    for k, vals in mapping.items():
        for v in vals:
            out.setdefault(v, set()).add(k)
    return out


def fmt_time(t):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(t)) if t else "—"


# ───────────────────────── ตัวตรวจ ─────────────────────────

class CodeAnalyzer:
    def __init__(self, graph, cfg, history=None):
        self.g = graph
        self.cfg = cfg
        self.nodes = graph.nodes
        self.findings = []
        if history is not None and not hasattr(history, "changed_since"):
            history = TimeHistory(history)  # ส่งแค่ฟังก์ชันเวลามาก็ได้
        self.history = history or GitHistory(graph.repo)
        self.adj = {}
        self.radj = {}
        for e in graph.edges:
            if e["kind"] in REACH_KINDS:
                self.adj.setdefault(e["src"], set()).add(e["dst"])
                self.radj.setdefault(e["dst"], set()).add(e["src"])
        self.twins = {}
        for sids in graph.fingerprints.values():
            for sid in sids:
                self.twins[sid] = [o for o in sids if o != sid]
        self._pipeline()

    def add(self, check, severity, key, nid_or_file, line, message, **evidence):
        f = file_of(nid_or_file) if ":" in nid_or_file else nid_or_file
        self.findings.append({"check": check, "severity": severity, "key": key, "file": f,
                              "line": line, "message": message, "evidence": evidence})

    # ── C1 ──
    def c1_import_cycles(self):
        imp = {}
        lazy = {}
        for e in self.g.edges:
            if e["kind"] == "imports" and e["src"] != e["dst"] and not e.get("type_only") \
                    and not e["dst"].startswith("missing:"):
                imp.setdefault(e["src"], set()).add(e["dst"])
                lazy[(e["src"], e["dst"])] = lazy.get((e["src"], e["dst"]), True) and e.get("lazy", False)
        for comp in gc.cycles(imp):
            mods = sorted(comp)
            inner = [(a, b) for a in comp for b in imp.get(a, ()) if b in comp]
            all_lazy = all(lazy[p] for p in inner)
            chain = " → ".join(short(m) for m in mods) + f" → {short(mods[0])}"
            self.add("C1", "info" if all_lazy else "warn", "C1|" + ",".join(short(m) for m in mods), mods[0], 1,
                     f"import วนกัน: {chain}" + (" (ทุกเส้นเป็น import ในฟังก์ชัน — ทำงานได้แต่ผูกกันแน่น)"
                                                 if all_lazy else " — ลำดับ import ผิดเมื่อไรจะได้ ImportError/ค่า None"),
                     modules=mods)

    # ── C2 ──
    def roots(self):
        """จุดเริ่มที่รันได้เองโดยไม่ต้องมีใครเรียก"""
        out = {}
        entry = self.cfg.get("entrypoints", [])
        for nid, n in self.nodes.items():
            if n["kind"] == "module":
                out[nid] = "โค้ดระดับไฟล์"
            elif n.get("is_test"):
                out[nid] = "เทสต์"
            elif n["kind"] == "class" and ec.TEST_FILE.search(n.get("file", "")):
                out[nid] = "คลาสเทสต์"
            elif n.get("decorated"):
                out[nid] = "มี decorator (อาจถูกลงทะเบียนไว้เรียก)"
            elif n["kind"] == "value" and not n.get("esm"):
                out[nid] = "รันตอนโหลด"
            elif n.get("public"):
                out[nid] = "ส่งออกผ่าน __init__.py หรือ __all__"
            elif n.get("lang") == "py" and n["kind"] == "function" and n["name"] in ("__getattr__", "__dir__"):
                out[nid] = "Python เรียกเอง (PEP 562)"
            elif any(fnmatch.fnmatchcase(short(nid), pat) for pat in entry):
                out[nid] = "entrypoints ใน config"
            elif n.get("esm") and n.get("exported") and self._entry_file(n["file"]):
                out[nid] = "export ของไฟล์ entry (framework/เครื่องมือเรียกเอง)"
        for nid, n in self.nodes.items():
            if n.get("lang") == "js" and n["kind"] == "module" and nid.startswith("sym:"):
                out[nid] = "โมดูล IIFE รันตอนโหลด"
        return out

    def _entry_file(self, rel):
        node = self.nodes.get(f"mod:{rel}", {})
        return node.get("entry") or node.get("is_test") \
            or any(fnmatch.fnmatchcase(rel, pat) for pat in self.cfg.get("entry_files", []))

    def _unused_files(self):
        """ES module ที่ไม่มีไฟล์ไหน import/โหลด และไม่ใช่ entry หรือเทสต์ → ทั้งไฟล์ไม่ได้ใช้"""
        imported = {e["dst"] for e in self.g.edges if e["kind"] in ("imports", "loads", "uses")
                    and file_of(e["src"]) != file_of(e["dst"])}
        out = set()
        for nid, n in self.nodes.items():
            if n["kind"] != "module" or not n.get("esm") or nid in imported or self._entry_file(n["file"]) \
                    or n.get("script"):
                continue
            if any(file_of(t) == n["file"] for t in imported if t.startswith("sym:")):
                continue
            out.add(n["file"])
        return out

    def c2_dead_code(self):
        roots = self.roots()
        unused = self._unused_files()
        for rel in sorted(unused):
            self.add("C2", "warn", f"C2|{rel}", rel, 1,
                     f"{rel} ไม่มีไฟล์ไหน import และไม่ใช่ entry ที่ framework เรียกเอง — ทั้งไฟล์อาจไม่ได้ใช้ "
                     "(ถ้าถูกเรียกจากที่ตัวตรวจไม่เห็น ให้เพิ่มใน code.entry_files)")
            roots.pop(f"mod:{rel}", None)
        alive = gc.reachable(self.adj, roots)
        self._c2_test_only(roots, alive)
        dead = {nid for nid, n in self.nodes.items()
                if nid.startswith("sym:") and nid not in alive
                and (n["kind"] in ("function", "class", "method") or (n.get("esm") and n.get("exported")
                                                                       and n["kind"] == "value"))}
        for nid in sorted(dead, key=lambda x: (self.nodes[x]["file"], self.nodes[x]["line"])):
            n = self.nodes[nid]
            if n.get("cls") in dead or n["file"] in unused:
                continue  # รายงานที่ตัวคลาส/ตัวไฟล์แล้ว
            callers = sorted(c for c in self.radj.get(nid, ()) if c != nid and not c.startswith("missing:"))
            sev, msg = self._c2_verdict(nid, n, callers, dead)
            self.add("C2", sev, f"C2|{short(nid)}", nid, n["line"], msg, callers=callers,
                     lines=f"{n['line']}-{n.get('end', n['line'])}")

    def _c2_test_only(self, roots, alive):
        """ฟังก์ชันที่มีแต่เทสต์เรียก: เดินจาก roots ที่ไม่ใช่เทสต์แล้วไม่ถึง แต่เดินจากเทสต์ถึง"""
        prod = [r for r in roots if not ec.TEST_FILE.search(self.nodes[r].get("file", ""))
                and not self.nodes[r].get("is_test")]
        alive_prod = gc.reachable(self.adj, prod)
        for nid in sorted(alive - alive_prod):
            n = self.nodes.get(nid, {})
            if nid.startswith("sym:") and n["kind"] in ("function", "class") \
                    and not ec.TEST_FILE.search(n.get("file", "")):
                self.add("C2", "info", f"C2|{short(nid)}", nid, n["line"],
                         f"{qual_of(nid)} มีแต่เทสต์ที่เรียก โค้ดจริงไม่ได้ใช้ — ยังจำเป็นไหม หรือเตรียมไว้ใช้ภายหลัง")

    def _c2_verdict(self, nid, n, callers, dead):
        name = qual_of(nid)
        if n.get("esm") and n.get("exported") and not callers:
            if n.get("name") in self.g.strings or n["kind"] == "value":
                return "info", f"{name} export ออกไปแต่ไม่มีไฟล์ไหน import" + \
                    (" — ชื่อโผล่เป็นสตริง อาจถูกเรียกแบบ dynamic" if n.get("name") in self.g.strings else "")
            return "warn", f"{name} export ออกไปแต่ไม่มีไฟล์ไหน import และในไฟล์เองก็ไม่ได้ใช้"
        if n.get("exported") and not n.get("esm"):
            return "info", f"{name} export ออกไปแต่ไม่มีไฟล์หรือหน้าไหนเรียก (API ที่ไม่ได้ใช้)"
        if callers:
            msg = f"{name} ถูกเรียกจาก {', '.join(qual_of(c) or short(c) for c in callers[:4])} เท่านั้น ซึ่งก็ไม่มีใครเรียก"
        else:
            msg = f"{name} ไม่มีที่ไหนเรียกเลย"
        if n["kind"] == "class":
            msg += f" (ทั้งคลาส {sum(1 for m in dead if self.nodes[m].get('cls') == nid)} เมธอด)"
        if n.get("name") in self.g.strings:
            return "info", msg + " — แต่ชื่อนี้โผล่เป็นสตริง อาจถูกเรียกผ่าน getattr/ตาราง dispatch"
        if n["kind"] == "method":
            return "info", msg + " (เมธอด: อาจถูกเรียกผ่านออบเจกต์ที่ตัวตรวจตามไม่ถึง)"
        return "warn", msg

    # ── C3 ──
    def c3_complexity(self):
        for sid, value, line in self.g.complexity:
            th = self.cfg["complexity_js"] if self.nodes.get(sid, {}).get("esm") else self.cfg["complexity"]
            if value >= th["warn"]:
                sev = "warn"
            elif value >= th["info"]:
                sev = "info"
            else:
                continue
            self.add("C3", sev, f"C3|{short(sid)}", sid, line, f"{qual_of(sid)} ซับซ้อน {value}", value=value)

    # ── C4 ──
    def c4_duplicates(self):
        for fp, sids in self.g.fingerprints.items():
            if len(sids) < 2:
                continue
            sids = sorted(sids)
            where = ", ".join(f"{short(s)}:{self.nodes[s]['line']}" for s in sids)
            self.add("C4", "warn", "C4|" + ",".join(short(s) for s in sids), sids[0], self.nodes[sids[0]]["line"],
                     f"ตัวฟังก์ชันเหมือนกันทุกบรรทัด ต่างกันแค่ชื่อตัวแปร: {where} — แก้บั๊กที่หนึ่งแล้วอีกที่จะยังพัง",
                     symbols=sids)

    # ── C5 ──
    def c5_js_collisions(self):
        names = {}
        for nid, n in self.nodes.items():
            if n.get("lang") == "js" and nid.startswith("sym:") and not n.get("cls") and not n.get("esm"):
                names.setdefault(n["name"], []).append(nid)  # ES module มี scope ของตัวเอง ชื่อซ้ำข้ามไฟล์ไม่ชนกัน
        pages = self.g.js_order
        for name, sids in names.items():
            files = sorted({self.nodes[s]["file"] for s in sids})
            if len(files) < 2:
                continue
            together = [p for p, order in pages.items()
                        if sum(1 for f in files if f"mod:{f}" in order) > 1]
            if pages and not together:
                continue  # ไม่เคยถูกโหลดพร้อมกันในหน้าเดียว
            self.add("C5", "warn", f"C5|{name}", sids[0], self.nodes[sids[0]]["line"],
                     f"ชื่อ global {name} ประกาศใน {', '.join(files)} — ไฟล์ที่โหลดทีหลังทับของก่อนหน้าเงียบ ๆ"
                     + (f" (โหลดพร้อมกันใน {', '.join(together)})" if together else ""), files=files)

    # ── C6 ──
    def c6_js_resolution(self):
        for e in self.g.edges:
            if e.get("esm") and e.get("missing"):
                self._c6_esm(e)
                continue
            if e["kind"] == "uses" and e.get("missing"):
                target = e["dst"].split(":", 1)[1]
                self.add("C6", "error", f"C6|{short(e['src'])}|{target}", e["src"], e["line"],
                         f"{qual_of(e['src']) or 'โค้ดระดับไฟล์'} เรียก {target} แต่โมดูล "
                         f"{target.split('.')[0]} ไม่ได้ export {target.split('.', 1)[1]} → TypeError ตอนรัน")
            if e["kind"] == "loads" and e["dst"].startswith("missing:"):
                self.add("C6", "error", f"C6|{short(e['src'])}|{e['dst'][8:]}", e["src"], e["line"],
                         f"<script src> ชี้ไป {e['dst'][8:]} ซึ่งไม่มีไฟล์ (หรืออยู่นอก roots ใน config)")
        for page, order in self.g.js_order.items():
            self._c6_load_order(page, {m: i for i, m in enumerate(order)})

    def _c6_esm(self, e):
        target = e["dst"].split(":", 1)[1]
        if e["kind"] == "imports":
            self.add("C6", "error", f"C6|{short(e['src'])}|{target}", e["src"], e["line"],
                     f"import ชี้ไป {target} ซึ่งไม่มีไฟล์ (หรือ alias ใน tsconfig ไม่ตรง) → โหลดโมดูลไม่ได้")
            return
        path, name = target.rsplit("#", 1)
        who = qual_of(e["src"]) or file_of(e["src"])
        self.add("C6", "error", f"C6|{short(e['src'])}|{target}", e["src"], e["line"],
                 f"{who} import {name} จาก {path} แต่ไฟล์นั้นไม่ได้ export {name} → ได้ undefined/SyntaxError ตอนรัน")

    def _cross_file_js_uses(self):
        """เส้น uses ของ JS ที่ข้ามไฟล์: (เส้น, ไฟล์ต้นทาง, ไฟล์ปลายทาง) — ES module โหลด import เอง ไม่ขึ้นกับหน้า"""
        for e in self.g.edges:
            if e["kind"] != "uses" or e.get("missing") or not e["dst"].startswith("sym:"):
                continue
            a, b = f"mod:{file_of(e['src'])}", f"mod:{file_of(e['dst'])}"
            if a != b and self.nodes.get(a, {}).get("lang") == "js" and not self.nodes[a].get("esm"):
                yield e, a, b

    def _c6_load_order(self, page, index):
        """ในหน้าหนึ่ง: ใช้ของจากไฟล์ที่หน้าไม่ได้โหลด หรือใช้ตอนโหลดทั้งที่ไฟล์นั้นมาทีหลัง"""
        for e, a, b in self._cross_file_js_uses():
            if a not in index:
                continue
            who = qual_of(e["src"]) or "โค้ดระดับไฟล์"
            key = f"C6|{page}|{short(e['src'])}|{short(e['dst'])}"
            if b not in index:
                self.add("C6", "error" if e.get("load") else "warn", key, e["src"], e["line"],
                         f"{who} ใช้ {qual_of(e['dst'])} จาก {file_of(e['dst'])} แต่หน้า {page} ไม่ได้โหลดไฟล์นั้น")
            elif e.get("load") and index[b] > index[a]:
                self.add("C6", "error", key, e["src"], e["line"],
                         f"{who} ใช้ {qual_of(e['dst'])} ตั้งแต่ตอนโหลด แต่ {file_of(e['dst'])} ถูกโหลดทีหลัง "
                         f"{file_of(e['src'])} ในหน้า {page} → ReferenceError")

    # ── สายผลิตไฟล์ ──
    def _expand(self, rel, is_glob):
        if is_glob or any(c in rel for c in "*?["):
            return sorted(os.path.relpath(p, self.g.repo)
                          for p in glob.glob(os.path.join(self.g.repo, rel)))
        return [rel]

    def _pipeline(self):
        """สคริปต์ ↔ ไฟล์จริง (ขยาย glob แล้ว) · อ่าน+เขียนไฟล์เดียวกัน = อัปเดตในที่ ไม่นับเป็นวงจร"""
        writes, reads, pattern = self._collect_io()
        self.updates = {s: sorted(set(writes.get(s, {})) & set(reads.get(s, {}))) for s in writes}
        for s, upd in self.updates.items():
            for f in upd:
                del reads[s][f]
        self.writes, self.reads, self.read_patterns = writes, reads, pattern
        self.producers = invert(writes)
        self.consumers = invert(reads)
        self.feeds = {}
        for src, pages in self.cfg["pipeline"].get("feeds", {}).items():
            for f in self._expand(src, False):
                for p in pages:
                    self.feeds.setdefault(f, []).extend(self._expand(p, False))
        self.script_graph = {s: set() for s in sorted(set(writes) | set(reads))}  # เรียงไว้ ลำดับรันจึงคงที่
        for s, files in writes.items():
            for f in files:
                self.script_graph[s] |= self.consumers.get(f, set()) - {s}

    def _collect_io(self):
        """อ่าน/เขียนจากกราฟ + ที่ประกาศใน config → (writes, reads, pattern) โดย writes/reads = {สคริปต์: {ไฟล์: บรรทัด}}"""
        writes, reads, pattern = {}, {}, {}
        self.external_inputs = {}

        def add_reads(script, pat, files, line):
            pattern[(script, pat)] = files
            for f in files:
                reads.setdefault(script, {}).setdefault(f, line)

        for e in self.g.edges:
            script = file_of(e["src"] if e["kind"] == "writes" else e["dst"])
            if e["kind"] not in ("writes", "reads") or ec.TEST_FILE.search(script):
                continue  # เทสต์อ่าน fixture — ไม่ใช่สายผลิตไฟล์
            other = self.nodes[e["dst"] if e["kind"] == "writes" else e["src"]]
            if other["kind"] == "external":
                if e["kind"] == "reads":
                    self.external_inputs.setdefault(script, set()).add(other["name"])
            elif e["kind"] == "writes":
                for f in self._expand(other["file"], other.get("glob")):
                    writes.setdefault(script, {}).setdefault(f, e["line"])
            else:
                add_reads(script, other["file"], self._expand(other["file"], other.get("glob")), e["line"])
        for d in self.cfg["pipeline"].get("declare", []):
            for w in d.get("writes", []):
                for f in self._expand(w, False):
                    writes.setdefault(d["script"], {}).setdefault(f, 0)
            for r in d.get("reads", []):
                add_reads(d["script"], r, self._expand(r, False), 0)
        return writes, reads, pattern

    def known_files(self):
        """ไฟล์ที่อยู่ในกราฟ: ไฟล์โค้ด + ไฟล์ในสายผลิต + หน้าที่รับตัวเลข"""
        out = {n["file"] for nid, n in self.nodes.items() if nid.startswith("mod:")}
        out |= set(self.writes) | set(self.reads) | set(self.producers) | set(self.consumers) | set(self.feeds)
        return out | {p for pages in self.feeds.values() for p in pages}

    def _sorted_scripts(self):
        """ปลายทางเรียงเป็น list — graphcore ตัดสินลำดับตามที่พบ ถ้าส่ง set ไปผลจะเปลี่ยนตาม hash seed"""
        return {k: sorted(v) for k, v in self.script_graph.items()}

    def run_order(self):
        try:
            return gc.topological_order(self._sorted_scripts())
        except gc.CycleError:
            return None

    def _order_even_with_cycles(self):
        """ลำดับต้นน้ำ→ปลายน้ำ แม้มีวง: ยุบแต่ละวง (SCC) เป็นก้อนเดียวแล้วเรียงก้อน"""
        comps = gc.strongly_connected_components(self._sorted_scripts())
        comp_of = {n: i for i, c in enumerate(comps) for n in c}
        dag = {i: set() for i in range(len(comps))}
        for a, outs in self.script_graph.items():
            for b in outs:
                if comp_of[a] != comp_of[b]:
                    dag[comp_of[a]].add(comp_of[b])
        return [n for i in gc.topological_order(dag) for n in sorted(comps[i])]

    def p1_cycles(self):
        for comp in gc.cycles(self._sorted_scripts()):
            comp = set(comp)
            scripts = sorted(comp)
            via = sorted({f for s in comp for f in self.writes.get(s, {}) if self.consumers.get(f, set()) & comp})
            self.add("P1", "error", "P1|" + ",".join(scripts), scripts[0], 1,
                     f"สคริปต์ผลิตไฟล์ให้กันเป็นวง: {' ⇄ '.join(scripts)} ผ่าน {', '.join(via)} "
                     "— ไม่มีลำดับรันที่ได้ผลนิ่ง", files=via)

    def p2_missing_inputs(self):
        for (script, pat), files in sorted(self.read_patterns.items()):
            existing = [f for f in files if os.path.exists(os.path.join(self.g.repo, f))]
            produced = [f for f in files if f in self.producers]
            if existing or produced:
                continue
            line = self.reads.get(script, {}).get(pat, 0) or next(
                (e["line"] for e in self.g.edges if e["kind"] == "reads" and file_of(e["dst"]) == script
                 and self.nodes[e["src"]].get("file") == pat), 1)
            self.add("P2", "warn", f"P2|{script}|{pat}", script, line,
                     f"{script} อ่าน {pat} แต่ไม่มีไฟล์นี้ และไม่มีสคริปต์ไหนในกราฟผลิต")

    def p3_stale(self):
        """ผลลัพธ์ที่อินพุต (รวมตัวสคริปต์) เปลี่ยนหลังผลิต — รายงานที่ต้นเหตุ พร้อมปลายน้ำที่ต้องทำตาม"""
        h = self.history
        stamps = self.cfg["pipeline"].get("verified", [])
        used = set()
        stale = set()
        for s in self._order_even_with_cycles():
            inputs = [s] + sorted(self.reads.get(s, {}))
            for out in sorted(self.writes.get(s, {})):
                if h.time(out) is None:
                    continue
                newer = []
                for i in inputs:
                    if not h.changed_since(i, out):
                        continue
                    k = self._stamp_for(stamps, out, i)
                    if k is None:
                        newer.append(i)
                    else:
                        used.add(k)
                if newer:
                    stale.add(out)
                    stale.update(self._p3_report(s, out, newer, stamps))
        self._p3_feeds(stale)
        for k, st in enumerate(stamps):
            if k not in used:
                self.add("P3", "info", f"P3|verified|{st['output']}|{st['input']}", st["output"], 1,
                         f"ตรายืนยันใน pipeline.verified ของ {st['output']} ← {st['input']} ไม่ได้ใช้แล้ว "
                         "(อินพุตเปลี่ยนอีก หรือผลลัพธ์ถูกผลิตใหม่) — ลบออกจาก config ได้")

    def _stamp_for(self, stamps, out, inp):
        """ตรายืนยันว่า "อินพุตเวอร์ชันนี้ (blob) ให้ผลเดิม" — ใช้ได้เฉพาะเมื่อ blob ยังตรงกับไฟล์ตอนนี้"""
        for k, st in enumerate(stamps):
            if st["output"] == out and st["input"] == inp and st.get("blob") and st["blob"] == self.history.blob(inp):
                return k
        return None

    def _p3_report(self, script, out, newer, stamps):
        h = self.history
        what = ", ".join(f"{i} ({fmt_time(h.time(i))})" for i in newer)
        msg = f"{out} ({fmt_time(h.time(out))}) ผลิตก่อนที่ {what} จะเปลี่ยน — รัน {script} ใหม่"
        if self._has_check(script):
            msg += f" หรือ {script} --check ถ้าผลเหมือนเดิมให้บันทึกตราด้วย --stamp {out}"
        if any(st["output"] == out and st["input"] in newer for st in stamps):
            msg += " (ตราใน pipeline.verified เป็นของอินพุตเวอร์ชันก่อน)"
        down = self._file_impact(out)
        if down["downstream"]:
            msg += f" · แล้วรันต่อ: {', '.join(down['downstream'])}"
        if down["pages"]:
            pages = down["pages"]
            msg += f" · หน้าที่ใช้ตัวเลขชุดนี้ {len(pages)} หน้า: {', '.join(pages[:4])}" + (" …" if len(pages) > 4 else "")
        self.add("P3", "warn", f"P3|{out}", out, 1, msg, script=script, newer=newer, **down)
        return down["outputs"]  # ปลายน้ำทั้งหมดค้างตาม — หน้าที่รับตัวเลขจากพวกนี้ไม่ต้องรายงานซ้ำ

    def _p3_feeds(self, stale):
        """หน้าที่ข้อมูลต้นทางเปลี่ยนหลังหน้าแก้ครั้งล่าสุด (ถ้าต้นทางค้างหรืออยู่ปลายน้ำของของที่ค้าง รายงานรวมไว้ที่ต้นเหตุแล้ว)"""
        h = self.history
        for src, pages in sorted(self.feeds.items()):
            if src in stale:
                continue
            for p in pages:
                if h.time(p) is not None and h.changed_since(src, p):
                    self.add("P3", "warn", f"P3|{p}|{src}", p, 1,
                             f"หน้า {p} ({fmt_time(h.time(p))}) แก้ล่าสุดก่อนที่ตัวเลขต้นทาง {src} "
                             f"({fmt_time(h.time(src))}) จะเปลี่ยน — ตัวเลขในหน้าอาจยังเป็นชุดเก่า", source=src)

    def _has_check(self, script):
        try:
            with open(os.path.join(self.g.repo, script), encoding="utf-8") as fh:
                return '"--check"' in fh.read()
        except OSError:
            return False

    def p4_orphans(self):
        exts = tuple(self.cfg["pipeline"].get("data_ext", [".json", ".csv", ".parquet", ".pkl", ".npz"]))
        for s, files in sorted(self.writes.items()):
            for f in sorted(files):
                if not f.endswith(exts) or self.consumers.get(f) or f in self.feeds:
                    continue
                self.add("P4", "info", f"P4|{f}", f, 1,
                         f"{f} (ผลิตโดย {s}) ไม่มีสคริปต์ไหนอ่าน และไม่ได้ผูกกับหน้าใดใน pipeline.feeds "
                         "— ถ้ามีหน้าที่ใช้ตัวเลขชุดนี้ ให้เพิ่มใน feeds เพื่อให้ P3 ตรวจความสดได้")

    def run(self, only=None):
        for name in ("c1_import_cycles", "c2_dead_code", "c3_complexity", "c4_duplicates", "c5_js_collisions",
                     "c6_js_resolution", "p1_cycles", "p2_missing_inputs", "p3_stale", "p4_orphans"):
            if only and name.split("_")[0].upper() not in only:
                continue
            getattr(self, name)()
        self.findings.sort(key=lambda f: (RANK[f["severity"]], f["check"], f["file"], f["line"]))
        return self.findings

    # ── ผลกระทบ ──
    def symbols_at(self, rel, ranges):
        """สัญลักษณ์ที่คาบช่วงบรรทัด — ไม่ให้ช่วงมา = ทั้งไฟล์ · คืนตัวที่ลึกสุด (เมธอดก่อนคลาส)"""
        hits = set()
        for nid, n in self.nodes.items():
            if n.get("file") != rel or not nid.startswith("sym:"):
                continue
            if not ranges or any(a <= n.get("end", n["line"]) and n["line"] <= b for a, b in ranges):
                hits.add(nid)
        if ranges:
            inner = {h for h in hits if not any(o != h and o.startswith(h + ".") for o in hits)}
            touched_module = any(not any(self.nodes[h]["line"] <= a and b <= self.nodes[h].get("end", 0)
                                         for h in hits) for a, b in ranges)
            hits = inner | ({f"mod:{rel}"} if touched_module else set())
        else:
            hits.add(f"mod:{rel}")
        return {h for h in hits if h in self.nodes}

    def impact(self, changes):
        """changes: {ไฟล์: [(a, b)] หรือ []} → ผลกระทบทั้งทางโค้ดและทางไฟล์"""
        report = []
        for rel, ranges in changes.items():
            seeds = self.symbols_at(rel, ranges)
            item = {"file": rel, "ranges": ranges, "symbols": sorted(seeds),
                    "twins": sorted({t for sd in seeds for t in self.twins.get(sd, [])})}
            item.update(self._code_impact(seeds))
            item.update(self._file_impact(rel))
            report.append(item)
        return report

    def _code_impact(self, seeds):
        """ย้อนเส้นการใช้แบบ BFS — ระยะ 1 = ผู้เรียกตรง · ย้อนผ่าน คลาส→เมธอด ด้วย เพราะใครสร้างออบเจกต์
        ของคลาสก็อาจเรียกเมธอดนั้น (ตัวตรวจไม่รู้ชนิดของตัวแปร)"""
        out = {"callers": [], "transitive": [], "tests": [], "entry": []}
        dist = {s: 0 for s in seeds}
        frontier = sorted(seeds)
        while frontier:
            nxt = []
            for x in frontier:
                for c in sorted(self.radj.get(x, ())):
                    if c not in dist and not c.startswith("missing:"):
                        dist[c] = dist[x] + 1
                        nxt.append(c)
            frontier = nxt
        for nid, d in sorted(dist.items(), key=lambda kv: (kv[1], kv[0])):
            n = self.nodes.get(nid, {})
            if d == 0 or n.get("kind") == "class" or (ec.TEST_FILE.search(n.get("file", "")) and not n.get("is_test")):
                continue  # คลาสเป็นแค่ทางผ่าน · ตัวช่วยในไฟล์เทสต์มีเทสต์ที่เรียกมันอยู่ในรายการแล้ว
            bucket = "tests" if n.get("is_test") else "entry" if n.get("kind") == "module" \
                else "callers" if d == 1 else "transitive"
            out[bucket].append(nid)
        return out

    def _file_impact(self, rel):
        """ทางไฟล์: สคริปต์นี้ผลิตอะไร → สคริปต์ไหนอ่านต่อ → หน้าไหนรับตัวเลข (BFS ตามสายผลิต)"""
        out = {"outputs": [], "downstream": [], "pages": []}
        files = set(self.writes.get(rel, {}))
        if rel in self.consumers or rel in self.feeds:
            files.add(rel)  # แก้ไฟล์ข้อมูลเอง
        seen_s, queue = {rel}, sorted(files)
        while queue:
            f = queue.pop(0)
            for s in sorted(self.consumers.get(f, set()) - seen_s):
                seen_s.add(s)
                out["downstream"].append(s)
                new = set(self.writes.get(s, {})) - files
                files |= new
                queue.extend(sorted(new))
            out["pages"] += [p for p in self.feeds.get(f, []) if p not in out["pages"]]
        out["outputs"] = sorted(files - {rel})
        return out


# ───────────────────────── git diff → ช่วงบรรทัด ─────────────────────────

HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")


def diff_ranges(repo, base, paths):
    """ช่วงบรรทัด (ฝั่งใหม่) ที่แก้เทียบ base — รวมการแก้ที่ยังไม่ commit · path เทียบรากของ git"""
    out = subprocess.run(["git", "-C", repo, "diff", "-U0", base, "--"] + paths,
                         capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(out.stderr.strip() or f"git diff {base} ล้มเหลว")
    top = ec.git_toplevel(repo)
    changes = {os.path.relpath(os.path.join(top, f), repo): r for f, r in parse_diff(out.stdout).items()}
    # ไฟล์ใหม่ที่ยังไม่ git add ไม่อยู่ใน git diff — นับเป็นแก้ทั้งไฟล์
    new = subprocess.run(["git", "-C", repo, "ls-files", "--others", "--exclude-standard", "--"] + paths,
                         capture_output=True, text=True).stdout.split()
    for f in new:
        changes.setdefault(os.path.relpath(os.path.join(repo, f), repo), [])
    return changes


def parse_diff(text):
    changes, cur = {}, None
    for line in text.splitlines():
        if line.startswith("+++ "):
            cur = None if line.endswith("/dev/null") else line[6:]
            if cur:
                changes.setdefault(cur, [])
        elif cur and (m := HUNK.match(line)):
            start, count = int(m.group(1)), int(m.group(2) or 1)
            changes[cur].append((start, start + max(count, 1) - 1))
    return changes


def parse_changed(items, repo):
    changes = {}
    for it in items:
        m = re.match(r"^(.*?)(?::(\d+)(?:-(\d+))?)?$", it)
        path, a, b = m.group(1), m.group(2), m.group(3)
        rel = os.path.relpath(os.path.abspath(path), repo)
        rng = changes.setdefault(rel, [])
        if a:
            rng.append((int(a), int(b or a)))
    return changes


# ───────────────────────── แสดงผล ─────────────────────────

def print_report(an, findings, skipped, stale, show_all, show_keys):
    g = an.g
    kinds = {}
    for n in g.nodes.values():
        kinds[n["kind"]] = kinds.get(n["kind"], 0) + 1
    langs = {}
    for nid, n in g.nodes.items():
        if nid.startswith("mod:") and n.get("lang") in ("py", "js", "ts"):
            langs[n["lang"]] = langs.get(n["lang"], 0) + 1
    print(f"graph-review code — {', '.join(f'{v} ไฟล์ {k}' for k, v in sorted(langs.items()))} · "
          f"{kinds.get('function', 0) + kinds.get('method', 0)} ฟังก์ชัน/เมธอด · {kinds.get('class', 0)} คลาส · "
          f"{len(an.script_graph)} สคริปต์ในสายผลิตไฟล์ · {len(g.edges)} เส้น")
    if g.parse_errors:
        print("อ่านไม่ได้ (ข้ามไป): " + "; ".join(g.parse_errors))
    count = {s: sum(1 for f in findings if f["severity"] == s) for s in RANK}
    print(f"สรุป: ❌ {count['error']} · ⚠️ {count['warn']} · ℹ️ {count['info']}"
          + (f" · ข้ามตามข้อยกเว้น {len(skipped)}" if skipped else ""))
    groups = {}
    for f in findings:
        groups.setdefault((f["check"], f["severity"]), []).append(f)
    for (check, sev), items in sorted(groups.items(), key=lambda kv: (RANK[kv[0][1]], kv[0][0])):
        print(f"\n{ICON[sev]} {check} {CHECKS[check]} ({len(items)})")
        if check == "C3":
            th, tj = an.cfg["complexity"], an.cfg["complexity_js"]
            print(f"   ค่า = cyclomatic complexity (จำนวนทางแยกอิสระ = จำนวนเทสต์ขั้นต่ำที่ครอบทุกทาง) · "
                  f"Python ℹ️ ≥ {th['info']} ⚠️ ≥ {th['warn']} · JS/TS ℹ️ ≥ {tj['info']} ⚠️ ≥ {tj['warn']} "
                  "(นับ && || ?? ternary ด้วย)")
        if sev == "info" and not show_all:
            print("   ใส่ --all เพื่อดูรายการ")
            continue
        for f in items:
            print(f"  {f['file']}:{f['line']}  {f['message']}")
            if show_keys:
                print(f"      key: {f['key']}")
    for r in stale:
        print(f"\nℹ️ ข้อยกเว้นที่ไม่ตรงกับผลใดแล้ว: {r['key']}\n   เหตุผลเดิม: {r.get('reason', '')}\n"
              "   → ถ้าเหตุผลนั้นหมดไปแล้ว ลบออกจาก config · ถ้าเป็นข้อยกเว้นแบบ \"ต้องเหมือนกัน\" แปลว่าสองที่เริ่มต่างกัน ให้ตรวจ")
    if not findings:
        print("\nผ่านทุกการตรวจ ✓")


def print_impact(an, report):
    def lst(ids, limit=12):
        names = [short(i) if i.startswith("sym:") else file_of(i) for i in ids]
        return ", ".join(names[:limit]) + (f" … (+{len(names) - limit})" if len(names) > limit else "")

    for it in report:
        rng = ", ".join(f"{a}-{b}" if a != b else str(a) for a, b in it["ranges"]) or "ทั้งไฟล์"
        print(f"\n🔁 แก้ {it['file']} ({rng})")
        changed = [s for s in it["symbols"] if s.startswith("sym:")]
        print(f"  สิ่งที่แก้: {lst(changed) if changed else 'โค้ดระดับไฟล์'}")
        if it["callers"]:
            print(f"  ผู้เรียกตรง ({len(it['callers'])}) — ถ้าเปลี่ยนพารามิเตอร์/ค่าที่คืน ต้องแก้ที่นี่: {lst(it['callers'])}")
        if it["transitive"]:
            print(f"  กระทบต่อเนื่อง ({len(it['transitive'])}): {lst(it['transitive'])}")
        if it["entry"]:
            print(f"  ไฟล์ที่ใช้ตอนรัน/โหลด: {lst(it['entry'])}")
        if it["tests"]:
            print(f"  เทสต์ที่ควรรัน ({len(it['tests'])}): {lst(it['tests'])}")
        elif changed:
            print("  ⚠️ ไม่มีเทสต์ไหนเดินถึงโค้ดที่แก้")
        if it["twins"]:
            print(f"  ⚠️ มีสำเนาเดียวกันที่ (C4) — แก้บั๊กแล้วต้องแก้ที่นี่ด้วย: {lst(it['twins'])}")
        if it["outputs"]:
            print(f"  ไฟล์ที่ต้องผลิตใหม่: {', '.join(it['outputs'])}")
        if it["downstream"]:
            print(f"  สคริปต์ปลายน้ำที่ต้องรันต่อ: {', '.join(it['downstream'])}")
        if it["pages"]:
            print(f"  หน้าที่ใช้ตัวเลขชุดนี้ (ตรวจตัวเลขในหน้า): {', '.join(it['pages'])}")
        if not any(it[k] for k in ("callers", "transitive", "tests", "entry", "outputs", "downstream", "pages",
                                   "twins")):
            print("  ไม่พบอะไรในกราฟที่ขึ้นกับส่วนนี้")


def write_json(path, data):
    if path:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)


def print_order(an):
    order = an.run_order()
    if order is None:
        print("สายผลิตไฟล์มีวงจร — ดู P1")
        return 1
    print("ลำดับรันสคริปต์ (ต้นน้ำก่อน):")
    for i, s in enumerate(order, 1):
        ins = [f"{pat} ({len(files)} ไฟล์)" if len(files) > 1 else pat
               for (sc, pat), files in sorted(an.read_patterns.items())
               if sc == s and not set(files) <= set(an.updates.get(s, []))]
        ins += sorted(an.external_inputs.get(s, ()))
        outs = sorted(an.writes.get(s, {}))
        outs = outs[:4] + [f"… (+{len(outs) - 4})"] if len(outs) > 5 else outs
        outs = [f"{o} (อ่านของเดิมก่อนเขียนทับ)" if o in an.updates.get(s, []) else o for o in outs]
        print(f"  {i}. {s}\n       อ่าน  {', '.join(ins) or '—'}\n       เขียน {', '.join(outs) or '—'}")
    return 0


def print_stamp(an, out):
    """ตรายืนยันสำหรับวางใน code.pipeline.verified — ใช้หลังพิสูจน์แล้วว่าการแก้ไม่เปลี่ยนผล
    (เช่น --check ผ่าน หรือ refactor ที่พิสูจน์ได้) · ตราผูกกับ blob ของอินพุต แก้อีกครั้งตราหมดอายุเอง"""
    scripts = sorted(an.producers.get(out, ()))
    if not scripts:
        print(f"ไม่มีสคริปต์ไหนในกราฟผลิต {out}")
        return 1
    rows = [{"output": out, "input": i, "blob": an.history.blob(i), "reason": "<ยืนยันด้วยวิธีไหน เช่น --check ผ่าน>"}
            for s in scripts for i in [s] + sorted(an.reads.get(s, {})) if an.history.changed_since(i, out)]
    if not rows:
        print(f"{out} ไม่ได้ค้าง — ไม่ต้องมีตรา")
        return 0
    print("เพิ่มใน code.pipeline.verified ของ config (แก้ reason ให้บอกวิธียืนยัน):")
    for r in rows:
        print("  " + json.dumps(r, ensure_ascii=False) + ",")
    return 0


def main(argv=None):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL) if hasattr(signal, "SIGPIPE") else None
    ap = argparse.ArgumentParser(description="ตรวจโค้ดและสายผลิตไฟล์ด้วยกราฟ")
    ap.add_argument("--config")
    ap.add_argument("--root", nargs="+", help="อ่านโฟลเดอร์/ไฟล์เหล่านี้แทน config")
    ap.add_argument("--html", nargs="+", help="หน้า HTML ที่โหลด JS (คู่กับ --root)")
    ap.add_argument("--only", help="เช่น C2,P3")
    ap.add_argument("--all", action="store_true", help="แสดงรายการระดับ info ด้วย")
    ap.add_argument("--keys", action="store_true", help="แสดง key สำหรับใส่ใน ignore")
    ap.add_argument("--changed", nargs="+", metavar="FILE[:A-B]", help="แก้ไฟล์/ช่วงบรรทัดนี้ กระทบอะไร")
    ap.add_argument("--diff", metavar="BASE", help="ใช้ git diff BASE เป็นรายการที่แก้")
    ap.add_argument("--order", action="store_true", help="ลำดับรันสคริปต์ในสายผลิตไฟล์")
    ap.add_argument("--stamp", metavar="OUTPUT", help="พิมพ์ตรายืนยันของไฟล์ผลลัพธ์นี้ (หลังยืนยันว่าผลไม่เปลี่ยน)")
    ap.add_argument("--json", help="เขียน findings เป็น JSON")
    ap.add_argument("--graph", help="เขียนกราฟเป็น JSON")
    args = ap.parse_args(argv)

    cfg = ec.load_code_config(args.config, args.root, args.html)
    graph = ec.build(cfg)
    an = CodeAnalyzer(graph, cfg)
    if args.graph:
        write_json(args.graph, graph.to_json())
    if args.order:
        return print_order(an)
    if args.stamp:
        return print_stamp(an, os.path.relpath(os.path.abspath(args.stamp), graph.repo))
    if args.changed or args.diff:
        changes = {}
        if args.diff:
            diff = diff_ranges(graph.repo, args.diff, [os.path.relpath(r, graph.repo) for r in cfg["_roots"]])
            known = an.known_files()
            changes = {f: r for f, r in diff.items() if f in known}
            other = sorted(set(diff) - set(changes))
            if other:
                print(f"ข้าม {len(other)} ไฟล์ที่ไม่ใช่โค้ดและไม่อยู่ในสายผลิตไฟล์: {', '.join(other[:8])}"
                      + (" …" if len(other) > 8 else ""))
        changes.update(parse_changed(args.changed or [], graph.repo))
        report = an.impact(changes)
        write_json(args.json, report)
        print_impact(an, report)
        return 0

    only = set(args.only.upper().split(",")) if args.only else None
    findings, skipped, stale = apply_ignores(an.run(only), cfg, ran=only)
    write_json(args.json, {"findings": findings, "skipped": skipped})
    print_report(an, findings, skipped, stale, args.all, args.keys)
    return 1 if any(f["severity"] == "error" for f in findings) else 0


if __name__ == "__main__":
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # … | head ปิดท่อก่อน ไม่ใช่ข้อผิดพลาด
    sys.exit(main())
