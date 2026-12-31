#!/usr/bin/env python3
"""Check code and the file-production pipeline with a graph — circular imports · code nothing calls · complexity ·
duplicate code · JS calling things not yet loaded · outputs older than their sources · what a change affects

    python3 <skill>/scripts/analyze_code.py                    # report per config
    python3 .../analyze_code.py --changed tools/nq_figures.py:120-180               # what editing this range affects
    python3 .../analyze_code.py --diff main                                         # compare with a branch
    python3 .../analyze_code.py --order                                             # script run order
    python3 .../analyze_code.py --root src --html index.html                        # another repo, no config needed

Exits with code 1 if any error-level finding is not ignored.
Details of each check: references/checks-code.md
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
    "C1": "circular import",
    "C2": "code nothing calls",
    "C3": "function too complex",
    "C4": "duplicate functions (differ only in variable names)",
    "C5": "global name collision across files (JS)",
    "C6": "JS calls something missing or not yet loaded",
    "P1": "file-production pipeline cycle",
    "P2": "input with no file and no script producing it",
    "P3": "output older than its source",
    "P4": "data file produced but never used",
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


# ───────────────────────── file times ─────────────────────────

def normalize(rel, data):
    """Content used to decide "really changed" — Python compares the AST with docstrings stripped (comments/line layout ignored)"""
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
    """File history from times alone (used outside a git repo and in tests)
    times: rel → time or None · blobs: rel → hash of current content (for verification stamps)"""

    def __init__(self, times, blobs=None):
        self.times = times
        self.blobs = blobs or {}

    def time(self, rel):
        return self.times(rel)

    def blob(self, rel):
        return self.blobs.get(rel)

    def changed_since(self, inp, out):
        """Did inp change after out was last produced?"""
        ti, to = self.time(inp), self.time(out)
        return ti is not None and to is not None and ti > to


class GitHistory(TimeHistory):
    """Time = last commit touching the file (uncommitted edits use mtime)
    "Changed" = content now differs from that at the output's last commit — Python compares the AST, so comment edits are ignored"""

    def __init__(self, repo):
        super().__init__(self._time)
        self.repo = repo
        self.cache = {}
        self.top = ec.git_toplevel(repo)
        out = self._git("status", "--porcelain", "-uall")
        # porcelain paths are always relative to the git root → make them relative to the config's repo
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
            return True  # no snapshot of the input from when the output was produced — trust the times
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
    """{script: {files…}} → {file: {scripts…}}"""
    out = {}
    for k, vals in mapping.items():
        for v in vals:
            out.setdefault(v, set()).add(k)
    return out


def fmt_time(t):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(t)) if t else "—"


# ───────────────────────── checks ─────────────────────────

class CodeAnalyzer:
    def __init__(self, graph, cfg, history=None):
        self.g = graph
        self.cfg = cfg
        self.nodes = graph.nodes
        self.findings = []
        if history is not None and not hasattr(history, "changed_since"):
            history = TimeHistory(history)  # a bare time function is accepted too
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
                     f"circular import: {chain}" + (" (every edge is an import inside a function — works, but tightly coupled)"
                                                 if all_lazy else " — a wrong import order gives ImportError/None values"),
                     modules=mods)

    # ── C2 ──
    def roots(self):
        """Starting points that run on their own, with no caller"""
        out = {}
        entry = self.cfg.get("entrypoints", [])
        for nid, n in self.nodes.items():
            if n["kind"] == "module":
                out[nid] = "file-level code"
            elif n.get("is_test"):
                out[nid] = "test"
            elif n["kind"] == "class" and ec.TEST_FILE.search(n.get("file", "")):
                out[nid] = "test class"
            elif n.get("decorated"):
                out[nid] = "has a decorator (may be registered to be called)"
            elif n["kind"] == "value" and not n.get("esm"):
                out[nid] = "runs at load"
            elif n.get("public"):
                out[nid] = "exported via __init__.py or __all__"
            elif n.get("lang") == "py" and n["kind"] == "function" and n["name"] in ("__getattr__", "__dir__"):
                out[nid] = "called by Python itself (PEP 562)"
            elif any(fnmatch.fnmatchcase(short(nid), pat) for pat in entry):
                out[nid] = "entrypoints in config"
            elif n.get("esm") and n.get("exported") and self._entry_file(n["file"]):
                out[nid] = "export of an entry file (called by the framework/tooling)"
        for nid, n in self.nodes.items():
            if n.get("lang") == "js" and n["kind"] == "module" and nid.startswith("sym:"):
                out[nid] = "IIFE module, runs at load"
        return out

    def _entry_file(self, rel):
        node = self.nodes.get(f"mod:{rel}", {})
        return node.get("entry") or node.get("is_test") \
            or any(fnmatch.fnmatchcase(rel, pat) for pat in self.cfg.get("entry_files", []))

    def _unused_files(self):
        """ES modules that no file imports/loads and that are not an entry or test → the whole file is unused"""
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
                     f"{rel} is imported by no file and is not an entry the framework calls — the whole file may be unused "
                     "(if it is called from somewhere the checker cannot see, add it to code.entry_files)")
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
                continue  # already reported at the class/file
            callers = sorted(c for c in self.radj.get(nid, ()) if c != nid and not c.startswith("missing:"))
            sev, msg = self._c2_verdict(nid, n, callers, dead)
            self.add("C2", sev, f"C2|{short(nid)}", nid, n["line"], msg, callers=callers,
                     lines=f"{n['line']}-{n.get('end', n['line'])}")

    def _c2_test_only(self, roots, alive):
        """Functions only tests call: unreachable from non-test roots, reachable from tests"""
        prod = [r for r in roots if not ec.TEST_FILE.search(self.nodes[r].get("file", ""))
                and not self.nodes[r].get("is_test")]
        alive_prod = gc.reachable(self.adj, prod)
        for nid in sorted(alive - alive_prod):
            n = self.nodes.get(nid, {})
            if nid.startswith("sym:") and n["kind"] in ("function", "class") \
                    and not ec.TEST_FILE.search(n.get("file", "")):
                self.add("C2", "info", f"C2|{short(nid)}", nid, n["line"],
                         f"{qual_of(nid)} is called only by tests, not by production code — still needed, or kept for later?")

    def _c2_verdict(self, nid, n, callers, dead):
        name = qual_of(nid)
        if n.get("esm") and n.get("exported") and not callers:
            if n.get("name") in self.g.strings or n["kind"] == "value":
                return "info", f"{name} is exported but no file imports it" + \
                    (" — the name appears as a string, it may be called dynamically" if n.get("name") in self.g.strings else "")
            return "warn", f"{name} is exported but no file imports it and its own file does not use it"
        if n.get("exported") and not n.get("esm"):
            return "info", f"{name} is exported but no file or page calls it (unused API)"
        if callers:
            msg = f"{name} is called only from {', '.join(qual_of(c) or short(c) for c in callers[:4])}, which nothing calls either"
        else:
            msg = f"{name} is not called anywhere"
        if n["kind"] == "class":
            msg += f" (whole class, {sum(1 for m in dead if self.nodes[m].get('cls') == nid)} methods)"
        if n.get("name") in self.g.strings:
            return "info", msg + " — but the name appears as a string, it may be called via getattr/a dispatch table"
        if n["kind"] == "method":
            return "info", msg + " (method: may be called through an object the checker cannot trace)"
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
            self.add("C3", sev, f"C3|{short(sid)}", sid, line, f"{qual_of(sid)} complexity {value}", value=value)

    # ── C4 ──
    def c4_duplicates(self):
        for fp, sids in self.g.fingerprints.items():
            if len(sids) < 2:
                continue
            sids = sorted(sids)
            where = ", ".join(f"{short(s)}:{self.nodes[s]['line']}" for s in sids)
            self.add("C4", "warn", "C4|" + ",".join(short(s) for s in sids), sids[0], self.nodes[sids[0]]["line"],
                     f"function bodies identical line for line, differing only in variable names: {where} — a bug fixed in one stays broken in the other",
                     symbols=sids)

    # ── C5 ──
    def c5_js_collisions(self):
        names = {}
        for nid, n in self.nodes.items():
            if n.get("lang") == "js" and nid.startswith("sym:") and not n.get("cls") and not n.get("esm"):
                names.setdefault(n["name"], []).append(nid)  # an ES module has its own scope; a name repeated across files does not collide
        pages = self.g.js_order
        for name, sids in names.items():
            files = sorted({self.nodes[s]["file"] for s in sids})
            if len(files) < 2:
                continue
            together = [p for p, order in pages.items()
                        if sum(1 for f in files if f"mod:{f}" in order) > 1]
            if pages and not together:
                continue  # never loaded together on one page
            self.add("C5", "warn", f"C5|{name}", sids[0], self.nodes[sids[0]]["line"],
                     f"global name {name} is declared in {', '.join(files)} — the file loaded later silently overwrites the earlier one"
                     + (f" (loaded together in {', '.join(together)})" if together else ""), files=files)

    # ── C6 ──
    def c6_js_resolution(self):
        for e in self.g.edges:
            if e.get("esm") and e.get("missing"):
                self._c6_esm(e)
                continue
            if e["kind"] == "uses" and e.get("missing"):
                target = e["dst"].split(":", 1)[1]
                self.add("C6", "error", f"C6|{short(e['src'])}|{target}", e["src"], e["line"],
                         f"{qual_of(e['src']) or 'file-level code'} calls {target} but module "
                         f"{target.split('.')[0]} does not export {target.split('.', 1)[1]} → TypeError at runtime")
            if e["kind"] == "loads" and e["dst"].startswith("missing:"):
                self.add("C6", "error", f"C6|{short(e['src'])}|{e['dst'][8:]}", e["src"], e["line"],
                         f"<script src> points to {e['dst'][8:]}, which does not exist (or is outside the config roots)")
        for page, order in self.g.js_order.items():
            self._c6_load_order(page, {m: i for i, m in enumerate(order)})

    def _c6_esm(self, e):
        target = e["dst"].split(":", 1)[1]
        if e["kind"] == "imports":
            self.add("C6", "error", f"C6|{short(e['src'])}|{target}", e["src"], e["line"],
                     f"import points to {target}, which does not exist (or a tsconfig alias does not match) → the module cannot load")
            return
        path, name = target.rsplit("#", 1)
        who = qual_of(e["src"]) or file_of(e["src"])
        self.add("C6", "error", f"C6|{short(e['src'])}|{target}", e["src"], e["line"],
                 f"{who} imports {name} from {path} but that file does not export {name} → undefined/SyntaxError at runtime")

    def _cross_file_js_uses(self):
        """Cross-file JS uses edges: (edge, source file, target file) — ES modules load their own imports, independent of the page"""
        for e in self.g.edges:
            if e["kind"] != "uses" or e.get("missing") or not e["dst"].startswith("sym:"):
                continue
            a, b = f"mod:{file_of(e['src'])}", f"mod:{file_of(e['dst'])}"
            if a != b and self.nodes.get(a, {}).get("lang") == "js" and not self.nodes[a].get("esm"):
                yield e, a, b

    def _c6_load_order(self, page, index):
        """Within one page: uses something from a file the page does not load, or uses it at load time though that file comes later"""
        for e, a, b in self._cross_file_js_uses():
            if a not in index:
                continue
            who = qual_of(e["src"]) or "file-level code"
            key = f"C6|{page}|{short(e['src'])}|{short(e['dst'])}"
            if b not in index:
                self.add("C6", "error" if e.get("load") else "warn", key, e["src"], e["line"],
                         f"{who} uses {qual_of(e['dst'])} from {file_of(e['dst'])} but page {page} does not load that file")
            elif e.get("load") and index[b] > index[a]:
                self.add("C6", "error", key, e["src"], e["line"],
                         f"{who} uses {qual_of(e['dst'])} at load time, but {file_of(e['dst'])} is loaded after "
                         f"{file_of(e['src'])} on page {page} → ReferenceError")

    # ── file-production pipeline ──
    def _expand(self, rel, is_glob):
        if is_glob or any(c in rel for c in "*?["):
            return sorted(os.path.relpath(p, self.g.repo)
                          for p in glob.glob(os.path.join(self.g.repo, rel)))
        return [rel]

    def _pipeline(self):
        """Scripts ↔ real files (globs expanded) · reading+writing the same file = in-place update, not a cycle"""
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
        self.script_graph = {s: set() for s in sorted(set(writes) | set(reads))}  # sorted, so the run order is stable
        for s, files in writes.items():
            for f in files:
                self.script_graph[s] |= self.consumers.get(f, set()) - {s}

    def _collect_io(self):
        """Reads/writes from the graph + those declared in config → (writes, reads, pattern), where writes/reads = {script: {file: line}}"""
        writes, reads, pattern = {}, {}, {}
        self.external_inputs = {}

        def add_reads(script, pat, files, line):
            pattern[(script, pat)] = files
            for f in files:
                reads.setdefault(script, {}).setdefault(f, line)

        for e in self.g.edges:
            script = file_of(e["src"] if e["kind"] == "writes" else e["dst"])
            if e["kind"] not in ("writes", "reads") or ec.TEST_FILE.search(script):
                continue  # tests read fixtures — not the file-production pipeline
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
        """Files in the graph: code files + pipeline files + pages that receive numbers"""
        out = {n["file"] for nid, n in self.nodes.items() if nid.startswith("mod:")}
        out |= set(self.writes) | set(self.reads) | set(self.producers) | set(self.consumers) | set(self.feeds)
        return out | {p for pages in self.feeds.values() for p in pages}

    def _sorted_scripts(self):
        """Targets sorted into lists — graphcore orders by encounter; passing sets would make results vary with the hash seed"""
        return {k: sorted(v) for k, v in self.script_graph.items()}

    def run_order(self):
        try:
            return gc.topological_order(self._sorted_scripts())
        except gc.CycleError:
            return None

    def _order_even_with_cycles(self):
        """Upstream→downstream order even with cycles: collapse each cycle (SCC) into one unit, then order the units"""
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
                     f"scripts produce files for each other in a cycle: {' ⇄ '.join(scripts)} via {', '.join(via)} "
                     "— no run order gives a stable result", files=via)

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
                     f"{script} reads {pat} but the file does not exist and no script in the graph produces it")

    def p3_stale(self):
        """Outputs whose inputs (script included) changed after production — reported at the root cause, with the downstream that must follow"""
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
                         f"the pipeline.verified stamp for {st['output']} ← {st['input']} is no longer used "
                         "(the input changed again, or the output was produced again) — it can be removed from config")

    def _stamp_for(self, stamps, out, inp):
        """A stamp saying "this input version (blob) gives the same result" — valid only while the blob still matches the current file"""
        for k, st in enumerate(stamps):
            if st["output"] == out and st["input"] == inp and st.get("blob") and st["blob"] == self.history.blob(inp):
                return k
        return None

    def _p3_report(self, script, out, newer, stamps):
        h = self.history
        what = ", ".join(f"{i} ({fmt_time(h.time(i))})" for i in newer)
        msg = f"{out} ({fmt_time(h.time(out))}) was produced before {what} changed — rerun {script}"
        if self._has_check(script):
            msg += f" or {script} --check; if the result is unchanged, record a stamp with --stamp {out}"
        if any(st["output"] == out and st["input"] in newer for st in stamps):
            msg += " (the stamp in pipeline.verified is for an earlier input version)"
        down = self._file_impact(out)
        if down["downstream"]:
            msg += f" · then run: {', '.join(down['downstream'])}"
        if down["pages"]:
            pages = down["pages"]
            msg += f" · pages using these numbers ({len(pages)}): {', '.join(pages[:4])}" + (" …" if len(pages) > 4 else "")
        self.add("P3", "warn", f"P3|{out}", out, 1, msg, script=script, newer=newer, **down)
        return down["outputs"]  # everything downstream is stale too — pages fed by these need no separate report

    def _p3_feeds(self, stale):
        """Pages whose source data changed after the page's last edit (a source that is stale, or downstream of something stale, is already covered at the root cause)"""
        h = self.history
        for src, pages in sorted(self.feeds.items()):
            if src in stale:
                continue
            for p in pages:
                if h.time(p) is not None and h.changed_since(src, p):
                    self.add("P3", "warn", f"P3|{p}|{src}", p, 1,
                             f"page {p} ({fmt_time(h.time(p))}) was last edited before its source numbers {src} "
                             f"({fmt_time(h.time(src))}) changed — the numbers on the page may be outdated", source=src)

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
                         f"{f} (produced by {s}) is read by no script and is tied to no page in pipeline.feeds "
                         "— if a page uses these numbers, add it to feeds so P3 can check freshness")

    def run(self, only=None):
        for name in ("c1_import_cycles", "c2_dead_code", "c3_complexity", "c4_duplicates", "c5_js_collisions",
                     "c6_js_resolution", "p1_cycles", "p2_missing_inputs", "p3_stale", "p4_orphans"):
            if only and name.split("_")[0].upper() not in only:
                continue
            getattr(self, name)()
        self.findings.sort(key=lambda f: (RANK[f["severity"]], f["check"], f["file"], f["line"]))
        return self.findings

    # ── impact ──
    def symbols_at(self, rel, ranges):
        """Symbols overlapping the line ranges — no ranges = whole file · returns the innermost (method before class)"""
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
        """changes: {file: [(a, b)] or []} → impact on both the code side and the file side"""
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
        """Reverse BFS along use edges — distance 1 = direct callers · also goes back through class→method, since whoever
        creates an object of the class may call that method (the checker does not know variable types)"""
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
                continue  # a class is only a pass-through · helpers in test files already have their calling tests listed
            bucket = "tests" if n.get("is_test") else "entry" if n.get("kind") == "module" \
                else "callers" if d == 1 else "transitive"
            out[bucket].append(nid)
        return out

    def _file_impact(self, rel):
        """File side: what this script produces → which scripts read it next → which pages receive the numbers (BFS along the pipeline)"""
        out = {"outputs": [], "downstream": [], "pages": []}
        files = set(self.writes.get(rel, {}))
        if rel in self.consumers or rel in self.feeds:
            files.add(rel)  # the data file itself was edited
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


# ───────────────────────── git diff → line ranges ─────────────────────────

HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")


def diff_ranges(repo, base, paths):
    """Line ranges (new side) changed versus base — includes uncommitted edits · paths relative to the git root"""
    out = subprocess.run(["git", "-C", repo, "diff", "-U0", base, "--"] + paths,
                         capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(out.stderr.strip() or f"git diff {base} failed")
    top = ec.git_toplevel(repo)
    changes = {os.path.relpath(os.path.join(top, f), repo): r for f, r in parse_diff(out.stdout).items()}
    # new files not yet git-added are absent from git diff — count them as whole-file changes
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


# ───────────────────────── output ─────────────────────────

def print_report(an, findings, skipped, stale, show_all, show_keys):
    g = an.g
    kinds = {}
    for n in g.nodes.values():
        kinds[n["kind"]] = kinds.get(n["kind"], 0) + 1
    langs = {}
    for nid, n in g.nodes.items():
        if nid.startswith("mod:") and n.get("lang") in ("py", "js", "ts"):
            langs[n["lang"]] = langs.get(n["lang"], 0) + 1
    print(f"graph-review code — {', '.join(f'{v} {k} files' for k, v in sorted(langs.items()))} · "
          f"{kinds.get('function', 0) + kinds.get('method', 0)} functions/methods · {kinds.get('class', 0)} classes · "
          f"{len(an.script_graph)} scripts in the file-production pipeline · {len(g.edges)} edges")
    if g.parse_errors:
        print("Unreadable (skipped): " + "; ".join(g.parse_errors))
    count = {s: sum(1 for f in findings if f["severity"] == s) for s in RANK}
    print(f"Summary: ❌ {count['error']} · ⚠️ {count['warn']} · ℹ️ {count['info']}"
          + (f" · skipped by ignore rules {len(skipped)}" if skipped else ""))
    groups = {}
    for f in findings:
        groups.setdefault((f["check"], f["severity"]), []).append(f)
    for (check, sev), items in sorted(groups.items(), key=lambda kv: (RANK[kv[0][1]], kv[0][0])):
        print(f"\n{ICON[sev]} {check} {CHECKS[check]} ({len(items)})")
        if check == "C3":
            th, tj = an.cfg["complexity"], an.cfg["complexity_js"]
            print(f"   value = cyclomatic complexity (independent paths = minimum tests to cover every path) · "
                  f"Python ℹ️ ≥ {th['info']} ⚠️ ≥ {th['warn']} · JS/TS ℹ️ ≥ {tj['info']} ⚠️ ≥ {tj['warn']} "
                  "(&& || ?? and ternaries count too)")
        if sev == "info" and not show_all:
            print("   pass --all to list them")
            continue
        for f in items:
            print(f"  {f['file']}:{f['line']}  {f['message']}")
            if show_keys:
                print(f"      key: {f['key']}")
    for r in stale:
        print(f"\nℹ️ ignore rule that no longer matches any finding: {r['key']}\n   original reason: {r.get('reason', '')}\n"
              "   → if that reason no longer applies, remove it from config · if it is a \"must stay identical\" ignore, the two places have started to differ — check them")
    if not findings:
        print("\nAll checks passed ✓")


def print_impact(an, report):
    def lst(ids, limit=12):
        names = [short(i) if i.startswith("sym:") else file_of(i) for i in ids]
        return ", ".join(names[:limit]) + (f" … (+{len(names) - limit})" if len(names) > limit else "")

    for it in report:
        rng = ", ".join(f"{a}-{b}" if a != b else str(a) for a, b in it["ranges"]) or "whole file"
        print(f"\n🔁 editing {it['file']} ({rng})")
        changed = [s for s in it["symbols"] if s.startswith("sym:")]
        print(f"  changed: {lst(changed) if changed else 'file-level code'}")
        if it["callers"]:
            print(f"  direct callers ({len(it['callers'])}) — if parameters/return value change, update these: {lst(it['callers'])}")
        if it["transitive"]:
            print(f"  transitive impact ({len(it['transitive'])}): {lst(it['transitive'])}")
        if it["entry"]:
            print(f"  files that use it when run/loaded: {lst(it['entry'])}")
        if it["tests"]:
            print(f"  tests to run ({len(it['tests'])}): {lst(it['tests'])}")
        elif changed:
            print("  ⚠️ no test reaches the changed code")
        if it["twins"]:
            print(f"  ⚠️ identical copies (C4) — a bug fix must be applied here too: {lst(it['twins'])}")
        if it["outputs"]:
            print(f"  files to produce again: {', '.join(it['outputs'])}")
        if it["downstream"]:
            print(f"  downstream scripts to run next: {', '.join(it['downstream'])}")
        if it["pages"]:
            print(f"  pages using these numbers (check the numbers on the page): {', '.join(it['pages'])}")
        if not any(it[k] for k in ("callers", "transitive", "tests", "entry", "outputs", "downstream", "pages",
                                   "twins")):
            print("  nothing in the graph depends on this part")


def write_json(path, data):
    if path:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)


def print_order(an):
    order = an.run_order()
    if order is None:
        print("The file-production pipeline has a cycle — see P1")
        return 1
    print("Script run order (upstream first):")
    for i, s in enumerate(order, 1):
        ins = [f"{pat} ({len(files)} files)" if len(files) > 1 else pat
               for (sc, pat), files in sorted(an.read_patterns.items())
               if sc == s and not set(files) <= set(an.updates.get(s, []))]
        ins += sorted(an.external_inputs.get(s, ()))
        outs = sorted(an.writes.get(s, {}))
        outs = outs[:4] + [f"… (+{len(outs) - 4})"] if len(outs) > 5 else outs
        outs = [f"{o} (reads the existing file before overwriting)" if o in an.updates.get(s, []) else o for o in outs]
        print(f"  {i}. {s}\n       reads  {', '.join(ins) or '—'}\n       writes {', '.join(outs) or '—'}")
    return 0


def print_stamp(an, out):
    """Verification stamp to paste into code.pipeline.verified — use after proving the change does not alter the result
    (e.g. --check passes, or a provable refactor) · the stamp is bound to the input's blob; another edit expires it"""
    scripts = sorted(an.producers.get(out, ()))
    if not scripts:
        print(f"No script in the graph produces {out}")
        return 1
    rows = [{"output": out, "input": i, "blob": an.history.blob(i), "reason": "<how it was verified, e.g. --check passed>"}
            for s in scripts for i in [s] + sorted(an.reads.get(s, {})) if an.history.changed_since(i, out)]
    if not rows:
        print(f"{out} is not stale — no stamp needed")
        return 0
    print("Add to code.pipeline.verified in config (edit reason to say how it was verified):")
    for r in rows:
        print("  " + json.dumps(r, ensure_ascii=False) + ",")
    return 0


def main(argv=None):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL) if hasattr(signal, "SIGPIPE") else None
    ap = argparse.ArgumentParser(description="Check code and the file-production pipeline with a graph")
    ap.add_argument("--config")
    ap.add_argument("--root", nargs="+", help="read these folders/files instead of config")
    ap.add_argument("--html", nargs="+", help="HTML pages that load JS (used with --root)")
    ap.add_argument("--only", help="e.g. C2,P3")
    ap.add_argument("--all", action="store_true", help="also list info-level findings")
    ap.add_argument("--keys", action="store_true", help="show keys for use in ignore")
    ap.add_argument("--changed", nargs="+", metavar="FILE[:A-B]", help="what editing this file/line range affects")
    ap.add_argument("--diff", metavar="BASE", help="use git diff BASE as the list of changes")
    ap.add_argument("--order", action="store_true", help="script run order in the file-production pipeline")
    ap.add_argument("--stamp", metavar="OUTPUT", help="print the verification stamp for this output file (after verifying the result is unchanged)")
    ap.add_argument("--json", help="write findings as JSON")
    ap.add_argument("--graph", help="write the graph as JSON")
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
                print(f"Skipped {len(other)} files that are not code and not in the file-production pipeline: {', '.join(other[:8])}"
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
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # … | head closing the pipe early is not an error
    sys.exit(main())
