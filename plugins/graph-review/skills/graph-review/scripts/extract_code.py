#!/usr/bin/env python3
"""Build the code graph: modules · functions/classes · imports · name references · files scripts read/write

    python3 extract_code.py [--config tools/graph-review.json] [--root DIR ...] [--out graph.json]

Python is read with ast (structurally exact) · JS with a light lexer (top-level functions
that are page globals) — no code is ever run

Nodes
  mod:<path>                  module/code file (the file's top-level code = this node)
  sym:<path>::<qualname>      function, class or method (Class.method)
  file:<path>                 data file a script reads/writes (repo-relative path)
  ext:<name>                  something external, e.g. a data folder from an environment variable
Edges
  imports   module → module (lazy=True when the import is inside a function)
  uses      user → function/class referenced by name (called, passed as a callback, or just mentioned)
  member    class → methods that can be called (dunder, names referenced as .attr, overrides of external classes)
  writes    script → file it opens for writing · reads file → script that opens it for reading
  loads     HTML page → JS files in <script src> order
"""

import argparse
import ast
import copy
import glob
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import extract_book as eb  # noqa: E402  (shares find_config)
import extract_esm  # noqa: E402
from jslex import (IDENT, JS_DECL, JS_FN_VALUE, JS_IDENT, JS_IIFE, JS_KEYWORDS, JS_MEMBER,  # noqa: E402,F401
                   TEST_FILE, js_blank, js_close, js_depths, js_locals, js_stmt_end)

DEFAULT_EXCLUDE = ["__pycache__", "node_modules", ".git", "venv", ".venv", "fixtures", "dist", "build", ".next",
                   "coverage", "vendor", "site-packages"]
CODE_EXT = (".py", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".mts", ".cts")


# ───────────────────────── config ─────────────────────────

def git_toplevel(path):
    import subprocess
    try:
        out = subprocess.run(["git", "-C", path, "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, check=True).stdout.strip()
        return out or path
    except (OSError, subprocess.CalledProcessError):
        return path


def _auto_html(repo):
    """HTML pages in the repo that load the repo's own JS (<script src="…"> that is not a URL)"""
    out = []
    for rel in tracked_files(repo) or []:
        if not rel.endswith(".html"):
            continue
        path = os.path.join(repo, rel)
        try:
            if os.path.getsize(path) > 2_000_000:
                continue
            with open(path, encoding="utf-8", errors="replace") as fh:
                if re.search(r'<script\b[^>]*\bsrc="(?![a-z]+:|//)', fh.read()):
                    out.append(path)
        except OSError:
            pass
    return out


def load_code_config(path=None, roots=None, html=None):
    """The config's "code" section — config is optional: pass --root, or use the whole git repo (git-tracked files)"""
    cpath = None if roots else eb.find_config(path, required=bool(path))
    cfg = None
    if cpath:
        with open(cpath, encoding="utf-8") as fh:
            cfg = json.load(fh).get("code")
        if not cfg and path:
            raise SystemExit(f"{os.path.relpath(cpath)} has no \"code\" section — pass --root instead")
    if cfg:
        base = os.path.dirname(cpath)
        cfg["_path"] = cpath
    else:
        base = os.getcwd()
        repo = git_toplevel(base)
        cfg = {"roots": roots or [repo], "_auto": not roots}
        cfg["html_entries"] = html if html is not None else ([] if roots else _auto_html(repo))
    cfg["_roots"] = [os.path.normpath(os.path.join(base, r)) for r in cfg["roots"]]
    cfg["_repo"] = os.path.normpath(os.path.join(base, cfg["repo_root"])) if cfg.get("repo_root") \
        else git_toplevel(base)
    cfg["_html"] = [os.path.normpath(os.path.join(base, h)) for h in cfg.get("html_entries", [])]
    cfg.setdefault("exclude", DEFAULT_EXCLUDE)
    cfg.setdefault("complexity", {"info": 11, "warn": 21})  # radon's grade C and D thresholds
    # JS/TS also counts && || ?? and ternaries (like ESLint) — conditional JSX rendering makes values much higher than Python
    cfg.setdefault("complexity_js", {"info": 21, "warn": 41})
    cfg.setdefault("duplicate_min_nodes", 40)
    cfg.setdefault("pipeline", {})
    cfg.setdefault("ignore", [])
    return cfg


def tracked_files(repo):
    """Git-tracked files + new files not in .gitignore (repo-relative paths) · not a git repo → None"""
    import subprocess
    try:
        r = subprocess.run(["git", "-C", repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                           capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return [p for p in r.stdout.decode("utf-8", "replace").split("\0") if p]


def source_files(cfg):
    """Code files under roots · in a git repo only files git sees (respects .gitignore → skips node_modules, build)"""
    tracked = tracked_files(cfg["_repo"])
    if tracked is not None:
        universe = [os.path.normpath(os.path.join(cfg["_repo"], p)) for p in tracked]
    else:
        universe = []
        for root in cfg["_roots"]:
            universe += [root] if os.path.isfile(root) else glob.glob(os.path.join(root, "**", "*"), recursive=True)
    out = []
    for p in universe:
        if not p.endswith(CODE_EXT) or p.endswith(".d.ts") or not os.path.isfile(p):
            continue
        if not any(p == r or p.startswith(r.rstrip(os.sep) + os.sep) for r in cfg["_roots"]):
            continue
        parts = set(os.path.relpath(p, cfg["_repo"]).split(os.sep))
        if parts & set(cfg["exclude"]):
            continue
        out.append(os.path.normpath(p))
    return sorted(set(out))


# ───────────────────────── graph ─────────────────────────

class CodeGraph:
    def __init__(self, cfg):
        self.cfg = cfg
        self.repo = cfg["_repo"]
        self.nodes = {}   # id → dict
        self.edges = []
        self.weak_attrs = set()    # names referenced as .attr somewhere
        self.strings = set()       # every string literal (getattr/dispatch by name)
        self.complexity = []       # (sym_id, value, line)
        self.fingerprints = {}     # function body hash → [sym_id]
        self.js_order = {}         # html page → [mod_id in load order]
        self.parse_errors = []

    def rel(self, path):
        return os.path.relpath(path, self.repo)

    def node(self, nid, **attrs):
        n = self.nodes.setdefault(nid, {"id": nid})
        n.update(attrs)
        return n

    def edge(self, src, dst, kind, **attrs):
        e = {"src": src, "dst": dst, "kind": kind}
        e.update(attrs)
        self.edges.append(e)

    def to_json(self):
        return {"meta": {"repo": self.repo, "roots": [self.rel(r) for r in self.cfg["_roots"]],
                         "js_order": self.js_order, "parse_errors": self.parse_errors},
                "nodes": list(self.nodes.values()), "edges": self.edges,
                "complexity": [{"sym": s, "value": v, "line": ln} for s, v, ln in self.complexity]}


# ───────────────────────── Python ─────────────────────────

DECISION = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.IfExp, ast.ExceptHandler, ast.Assert)


def cyclomatic(fn):
    """McCabe: 1 + branch points (equals E − N + 2 of the control-flow graph); nested functions not counted"""
    count = 1
    stack = list(ast.iter_child_nodes(fn))
    while stack:
        n = stack.pop()
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            continue
        if isinstance(n, DECISION):
            count += 1
        elif isinstance(n, ast.BoolOp):
            count += len(n.values) - 1
        elif isinstance(n, ast.comprehension):
            count += 1 + len(n.ifs)
        elif isinstance(n, ast.match_case):
            count += 1
        stack.extend(ast.iter_child_nodes(n))
    return count


class _Alpha(ast.NodeTransformer):
    """Rename variables/arguments to v0, v1 … in order of appearance — copied code with only names changed gets the same hash"""

    def __init__(self):
        self.names = {}

    def _n(self, name):
        return self.names.setdefault(name, f"v{len(self.names)}")

    def visit_Name(self, node):
        node.id = self._n(node.id)
        return node

    def visit_arg(self, node):
        node.arg = self._n(node.arg)
        node.annotation = None
        return node


def local_names(fn):
    """Names bound inside a function (parameters, assigned variables, inner def/class) — per Python's rule,
    a name assigned anywhere in a function is local to the whole function unless declared global.
    Includes nested functions' names (slight over-approximation: a name bound in a nested function shadows the module's throughout).
    Excludes in-function imports — those names already resolve through the module's alias table"""
    out, glob = set(), set()
    for n in ast.walk(fn):
        if isinstance(n, ast.arg):
            out.add(n.arg)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            out.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n is not fn:
            out.add(n.name)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            out.add(n.name)
        elif isinstance(n, ast.Global):
            glob.update(n.names)
    return out - glob


def fingerprint(fn):
    body = fn.body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]  # skip the docstring
    mod = ast.Module(body=[copy.deepcopy(s) for s in body], type_ignores=[])
    args = copy.deepcopy(fn.args)
    alpha = _Alpha()
    alpha.visit(args)
    alpha.visit(mod)
    size = sum(1 for _ in ast.walk(mod))
    dump = ast.dump(args) + ast.dump(mod, include_attributes=False)
    return hashlib.sha1(dump.encode()).hexdigest()[:16], size


class PyModule:
    def __init__(self, path, graph):
        self.path = path
        self.g = graph
        self.mid = "mod:" + graph.rel(path)
        with open(path, encoding="utf-8") as fh:
            self.src = fh.read()
        self.tree = ast.parse(self.src, filename=path)
        self.defs = {}      # top-level name → sym id
        self.classes = {}   # class name → {"sid", "methods": {name: sid}, "bases": [ast]}
        self.aliases = {}   # name in module → ("mod", module) | ("from", module, name) | ("ext", name)
        self.dotted = {}    # "a.b.c" imported without as → module
        self.star = []      # from x import * → module
        self.inner = {}     # id(import node) → {name: same shape as aliases}, for in-function imports
        self.env = {"__file__": path}  # foldable module-level constants (paths)
        self.sys_path = []             # folders added by sys.path.insert/append
        self.is_test = bool(TEST_FILE.search(graph.rel(path)))
        self.is_init = os.path.basename(path) == "__init__.py"


class PythonExtractor:
    def __init__(self, graph, files):
        self.g = graph
        self.mods = {}
        for p in files:
            try:
                self.mods[p] = PyModule(p, graph)
            except SyntaxError as exc:
                graph.parse_errors.append(f"{graph.rel(p)}:{exc.lineno} {exc.msg}")
        self.src_dirs = self._import_roots()
        self.scope = {}

    def _import_roots(self):
        """Folder holding the outermost package (e.g. src/ in a src layout) — importable from here once installed"""
        out = {os.path.join(r, "src") for r in self.g.cfg["_roots"] + [self.g.repo]}
        for p in self.mods:
            d = os.path.dirname(p)
            if os.path.basename(p) == "__init__.py" and os.path.join(os.path.dirname(d), "__init__.py") not in self.mods:
                out.add(os.path.dirname(d))
        return sorted(out)

    def _near(self, path):
        """src_dirs sorted nearest to path first — in a repo with several same-named packages, the one in the same project wins"""
        return sorted(self.src_dirs, key=lambda d: (-len(os.path.commonpath([d, path])), d))

    def run(self):
        for m in self.mods.values():
            self.declare(m)
        for m in self.mods.values():
            self.fold_constants(m)
            self.resolve_imports(m)
        for m in self.mods.values():
            self.public_names(m)
            self.references(m)
            self.io(m)
        for m in self.mods.values():
            self.members(m)

    # ── declarations ──
    def declare(self, m):
        g = self.g
        g.node(m.mid, kind="module", lang="py", file=g.rel(m.path), line=1, is_test=m.is_test)
        for st in m.tree.body:
            if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
                sid = f"sym:{g.rel(m.path)}::{st.name}"
                m.defs[st.name] = sid
                self._fn_node(m, sid, st, kind="function")
            elif isinstance(st, ast.ClassDef):
                sid = f"sym:{g.rel(m.path)}::{st.name}"
                m.defs[st.name] = sid
                g.node(sid, kind="class", lang="py", file=g.rel(m.path), line=st.lineno,
                       end=st.end_lineno, name=st.name, decorated=bool(st.decorator_list))
                info = {"sid": sid, "methods": {}, "bases": st.bases}
                for sub in st.body:
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        msid = f"{sid}.{sub.name}"
                        info["methods"][sub.name] = msid
                        self._fn_node(m, msid, sub, kind="method", cls=sid)
                m.classes[st.name] = info
        for n in ast.walk(m.tree):
            if isinstance(n, ast.Attribute):
                g.weak_attrs.add(n.attr)
            elif isinstance(n, ast.Constant) and isinstance(n.value, str) and len(n.value) < 80:
                g.strings.add(n.value)

    def _fn_node(self, m, sid, fn, kind, cls=None):
        g = self.g
        g.node(sid, kind=kind, lang="py", file=g.rel(m.path), line=fn.lineno, end=fn.end_lineno,
               name=fn.name, decorated=bool(fn.decorator_list), cls=cls,
               is_test=m.is_test and (fn.name.startswith("test") or fn.name in ("setUp", "tearDown",
                                                                                   "setUpClass", "tearDownClass")))
        stack = [(fn, sid)]
        while stack:  # nested functions' complexity is computed separately but reported under the outer function's name
            f, label = stack.pop()
            g.complexity.append((label, cyclomatic(f), f.lineno))
            for n in ast.walk(f):
                if n is not f and isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    stack.append((n, f"{label}.<{n.name}>"))
        fp, size = fingerprint(fn)
        if size >= self.g.cfg["duplicate_min_nodes"]:
            g.fingerprints.setdefault(fp, []).append(sid)

    # ── import ──
    def _find_module(self, m, dotted, level=0):
        parts = dotted.split(".") if dotted else []
        if level:
            base = os.path.dirname(m.path)
            for _ in range(level - 1):
                base = os.path.dirname(base)
            bases = [base]
        else:
            bases = [os.path.dirname(m.path)] + m.sys_path + self.g.cfg["_roots"] + [self.g.repo] + self._near(m.path)
        for b in bases:
            if os.path.isfile(b):
                b = os.path.dirname(b)
            cand = os.path.join(b, *parts)
            for p in (cand + ".py", os.path.join(cand, "__init__.py")):
                p = os.path.normpath(p)
                if p in self.mods:
                    return self.mods[p]
        return None

    def resolve_imports(self, m):
        g = self.g
        lazy_nodes = set()
        for fn in ast.walk(m.tree):
            if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                lazy_nodes.update(id(n) for n in ast.walk(fn) if isinstance(n, (ast.Import, ast.ImportFrom)))
        for n in ast.walk(m.tree):
            lazy = id(n) in lazy_nodes
            if isinstance(n, ast.Import):
                for a in n.names:
                    tgt = self._find_module(m, a.name)
                    local = a.asname or a.name.split(".")[0]
                    if tgt:
                        g.edge(m.mid, tgt.mid, "imports", line=n.lineno, lazy=lazy)
                        if a.asname or "." not in a.name:
                            m.inner.setdefault(id(n), {})[local] = m.aliases[local] = ("mod", tgt)
                        else:  # import a.b.c binds the name a — followed via the full text a.b.c.f
                            m.dotted[a.name] = tgt
                            top = self._find_module(m, local)
                            m.aliases.setdefault(local, ("mod", top) if top else ("ext", a.name))
                    else:
                        m.aliases.setdefault(local, ("ext", a.name))
            elif isinstance(n, ast.ImportFrom):
                tgt = self._find_module(m, n.module or "", n.level)
                for a in n.names:
                    local = a.asname or a.name
                    if a.name == "*" and tgt:
                        g.edge(m.mid, tgt.mid, "imports", line=n.lineno, lazy=lazy)
                        m.star.append(tgt)
                        continue
                    if tgt is None:
                        m.aliases.setdefault(local, ("ext", f"{n.module}.{a.name}"))
                        continue
                    sub = self._find_module(tgt, a.name, 1) if tgt.is_init else None
                    if sub and a.name not in tgt.defs:
                        g.edge(m.mid, sub.mid, "imports", line=n.lineno, lazy=lazy)
                        m.inner.setdefault(id(n), {})[local] = m.aliases[local] = ("mod", sub)
                    else:
                        g.edge(m.mid, tgt.mid, "imports", line=n.lineno, lazy=lazy)
                        m.inner.setdefault(id(n), {})[local] = m.aliases[local] = ("from", tgt, a.name)

    # ── resolving names ──
    def lookup(self, m, name, seen=()):
        """Module-level name → ("sym", sid, declaring module) | ("mod", module) | None — follows re-exports through __init__.py/import *"""
        if (m.path, name) in seen:
            return None
        seen = (*seen, (m.path, name))
        if name in m.defs:
            return "sym", m.defs[name], m
        a = m.aliases.get(name)
        if a and a[0] == "mod":
            return a
        if a and a[0] == "from":
            return self.lookup(a[1], a[2], seen)
        for s in m.star:
            hit = self.lookup(s, name, seen)
            if hit:
                return hit
        sub = self._find_module(m, name, 1) if m.is_init and not a else None
        return ("mod", sub) if sub else None

    def _resolve(self, m, n):
        """Name or a.b.c → same result shape as lookup"""
        if isinstance(n, ast.Name):
            a = self.scope.get(n.id)  # an import in this function shadows file-level names (including the function's own name)
            if a:
                return a if a[0] == "mod" else self.lookup(a[1], a[2])
            return self.lookup(m, n.id)
        if not isinstance(n, ast.Attribute):
            return None
        if m.dotted and ast.unparse(n) in m.dotted:
            return "mod", m.dotted[ast.unparse(n)]
        base = self._resolve(m, n.value)
        if base and base[0] == "mod":
            return self.lookup(base[1], n.attr)
        if base and base[0] == "sym":
            home, sid = base[2], base[1]
            cls = sid.split("::")[1]
            method = self._method(home, cls, n.attr) if cls in home.classes else None
            return ("sym", method, home) if method else None
        return None

    def public_names(self, m):
        """Meant for outside users: re-exported through __init__.py or listed in __all__ — not dead code even if nothing in the repo calls it"""
        names = {k for k, a in m.aliases.items() if a[0] == "from"} if m.is_init else set()
        if m.is_init:
            names |= {k for s in m.star for k in s.defs if not k.startswith("_")}
        for st in m.tree.body:
            tgt = st.targets[0] if isinstance(st, ast.Assign) else getattr(st, "target", None)
            if isinstance(st, (ast.Assign, ast.AugAssign, ast.AnnAssign)) and isinstance(tgt, ast.Name) \
                    and tgt.id == "__all__" and st.value is not None:
                names |= {c.value for c in ast.walk(st.value) if isinstance(c, ast.Constant) and isinstance(c.value, str)}
        for name in names:
            hit = self.lookup(m, name)
            if hit and hit[0] == "sym":
                self.g.nodes[hit[1]]["public"] = True

    # ── name references ──
    def _owner_spans(self, m):
        """Line range → owner (function/method/class), to know whose body each reference is in"""
        spans = []
        for st in m.tree.body:
            if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
                spans.append((st, m.defs[st.name], None))
            elif isinstance(st, ast.ClassDef):
                info = m.classes[st.name]
                for sub in st.body:
                    if isinstance(sub, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        spans.append((sub, info["methods"][sub.name], st.name))
                    else:
                        spans.append((sub, info["sid"], st.name))
                for b in st.bases + st.decorator_list:
                    spans.append((b, m.mid, None))
            else:
                spans.append((st, m.mid, None))
        return spans

    def references(self, m):
        g = self.g
        for root, owner, cls in self._owner_spans(m):
            seen, self.scope = set(), {}
            if isinstance(root, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for d in root.decorator_list:  # decorators run at import time → counted as a use by the module
                    for tid in self._targets(m, d, None):
                        g.edge(m.mid, tid, "uses", line=d.lineno)
            local = local_names(root) if isinstance(root, (ast.FunctionDef, ast.AsyncFunctionDef)) else set()
            if isinstance(root, (ast.FunctionDef, ast.AsyncFunctionDef)):
                self.scope = {k: v for n in ast.walk(root) for k, v in m.inner.get(id(n), {}).items()}
            for n in ast.walk(root):
                if isinstance(n, ast.Name) and n.id in local:
                    continue  # a name bound in the function = a local variable, not the same-named module-level thing
                for tid in self._targets(m, n, cls):
                    if tid and tid != owner and (tid, n.lineno) not in seen:
                        seen.add((tid, n.lineno))
                        g.edge(owner, tid, "uses", line=n.lineno)

    def _targets(self, m, n, cls):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in ("self", "cls") \
                and cls and cls in m.classes:
            sid = self._method(m, cls, n.attr)
            if sid:
                yield sid
        elif isinstance(n, (ast.Name, ast.Attribute)) and isinstance(n.ctx, ast.Load):
            hit = self._resolve(m, n)
            if hit and hit[0] == "sym":
                yield hit[1]

    def _method(self, m, cls, name, depth=0):
        info = m.classes.get(cls)
        if not info or depth > 5:
            return None
        if name in info["methods"]:
            return info["methods"][name]
        for b in info["bases"]:
            if isinstance(b, ast.Name) and b.id in m.classes:
                found = self._method(m, b.id, name, depth + 1)
                if found:
                    return found
        return None

    def members(self, m):
        """Class → methods callable without a direct name reference: dunder, names referenced as .attr,
        names that appear as strings, and every method of a class inheriting from something external (the framework calls overrides itself)"""
        for name, info in m.classes.items():
            external_base = any(not (isinstance(b, ast.Name) and b.id in m.classes) for b in info["bases"])
            for mname, msid in info["methods"].items():
                reason = None
                if mname.startswith("__") and mname.endswith("__"):
                    reason = "dunder"
                elif external_base:
                    reason = "override"
                elif mname in self.g.weak_attrs or mname in self.g.strings:
                    reason = "attr"
                if reason:
                    self.g.edge(info["sid"], msid, "member", reason=reason)

    # ── files read/written ──
    PATH_FUNCS = {"os.path.dirname", "os.path.abspath", "os.path.realpath", "os.path.normpath"}

    def _fold(self, node, env):
        """Fold a path expression into a string: os.path.join/dirname/abspath, constants, already-folded names
        os.environ.get(...) → ('env', name) · cannot fold → None"""
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        if isinstance(node, ast.Name):
            return env.get(node.id)
        if isinstance(node, ast.IfExp):
            a, b = self._fold(node.body, env), self._fold(node.orelse, env)
            return a if a == b else None
        # pathlib: p.parent · p.parents[1] · p / "x"
        if isinstance(node, ast.Attribute) and node.attr == "parent":
            v = self._fold(node.value, env)
            return os.path.dirname(v) if isinstance(v, str) else None
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Attribute) and node.value.attr == "parents" \
                and isinstance(node.slice, ast.Constant) and isinstance(node.slice.value, int) and node.slice.value >= 0:
            v = self._fold(node.value.value, env)
            for _ in range(node.slice.value + 1):
                v = os.path.dirname(v) if isinstance(v, str) else None
            return v
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            a, b = self._fold(node.left, env), self._fold(node.right, env)
            return os.path.join(a, b) if isinstance(a, str) and isinstance(b, str) else None
        return self._fold_call(node, env) if isinstance(node, ast.Call) else None

    def _fold_call(self, node, env):
        fname = ast.unparse(node.func)
        if fname in ("Path", "pathlib.Path", "str") and len(node.args) == 1:
            return self._fold(node.args[0], env)
        if isinstance(node.func, ast.Attribute) and node.func.attr in ("resolve", "absolute") and not node.args:
            return self._fold(node.func.value, env)
        if fname in ("os.environ.get", "os.getenv") and node.args:
            key = self._fold(node.args[0], env)
            return ("env", key) if isinstance(key, str) else None
        args = [self._fold(a, env) for a in node.args]
        external = next((a for a in args if isinstance(a, tuple)), None)
        if external or None in args:
            return external  # a path that depends on an environment variable = outside the repo · cannot fold = None
        if fname == "os.path.join" and args:
            return os.path.join(*args)
        if fname in self.PATH_FUNCS and len(args) == 1:
            return getattr(os.path, fname.split(".")[-1])(args[0])
        return None

    def fold_constants(self, m):
        for st in m.tree.body:
            if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
                v = self._fold(st.value, m.env)
                if v is not None:
                    m.env[st.targets[0].id] = v
            elif isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) \
                    and ast.unparse(st.value.func) in ("sys.path.insert", "sys.path.append") and st.value.args:
                v = self._fold(st.value.args[-1], m.env)
                if isinstance(v, str):
                    m.sys_path.append(os.path.normpath(v))

    def _scopes(self, m):
        """(scope, foldable constants) — file level first, then each function that has its own path variables"""
        yield m.tree, dict(m.env)
        for fn in ast.walk(m.tree):
            if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
                env = dict(m.env)
                for st in ast.walk(fn):
                    if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
                        v = self._fold(st.value, env)
                        if v is not None:
                            env[st.targets[0].id] = v
                yield fn, env

    def io(self, m):
        """open(path, mode) and glob.glob(pattern) with a foldable path → writes/reads edges"""
        seen = set()
        for scope, env in self._scopes(m):
            for n in ast.walk(scope):
                if isinstance(n, ast.Call) and n.args and id(n) not in seen and self._io_edge(m, n, env):
                    seen.add(id(n))

    def _io_edge(self, m, call, env):
        fname = ast.unparse(call.func)
        if fname not in ("open", "glob.glob", "io.open"):
            return False
        path = self._fold(call.args[0], env)
        if path is None:
            return False
        mode = "r"
        if fname != "glob.glob":
            given = call.args[1] if len(call.args) > 1 else next(
                (kw.value for kw in call.keywords if kw.arg == "mode"), None)
            mode = (self._fold(given, env) if given is not None else None) or "r"
        fid = self._file_node(path, glob_pattern=(fname == "glob.glob"))
        if any(c in str(mode) for c in "wax"):
            self.g.edge(m.mid, fid, "writes", line=call.lineno)
        else:
            self.g.edge(fid, m.mid, "reads", line=call.lineno)
        return True

    def _file_node(self, path, glob_pattern=False):
        g = self.g
        if isinstance(path, tuple):
            nid = f"ext:env:{path[1]}"
            g.node(nid, kind="external", name=f"${path[1]}")
            return nid
        full = os.path.normpath(path)
        rel = g.rel(full)
        if rel.startswith(".."):
            nid = f"ext:{rel}"
            g.node(nid, kind="external", name=rel)
            return nid
        nid = f"file:{rel}"
        g.node(nid, kind="file", file=rel, glob=glob_pattern)
        return nid


# ───────────────────────── JavaScript (light) ─────────────────────────
#
# Not a full parser: strips comments/strings first, then reads structure by counting braces
# Knows the two patterns that multi-file <script> sites really use:
#   top-level decls  function f(){} · const X = … · class C {}      → page globals
#   IIFE module      const App = (() => { function a(){} …; return { a, b: c }; })()
#                    inner functions are invisible from outside, except those returned (App.a)

class JSFile:
    def __init__(self, path, graph):
        self.path = path
        self.rel = graph.rel(path)
        self.mid = "mod:" + self.rel
        with open(path, encoding="utf-8") as fh:
            self.src = fh.read()
        self.code, self.strings = js_blank(self.src)
        self.depth = js_depths(self.code)
        self.spans = []      # (start, end, sid)
        self.load_time = {}  # sid → True if its code runs when the file loads (IIFE module, constant)
        self.decl_pos = set()
        self.export_spans = []  # spans of a module's return {…} (not counted as uses)

    def line(self, pos):
        return self.src.count("\n", 0, pos) + 1


class JSExtractor:
    def __init__(self, graph, files):
        self.g = graph
        self.files = []
        for p in files:
            self.files.append(JSFile(p, graph))
        self.globals = {}  # name → [sid] (in several files = collision)
        self.modules = {}  # IIFE module name → {"sid", "inner": {name: sid}, "exports": {name: sid|None}, "file"}

    def run(self):
        for f in self.files:
            self.declare(f)
        for f in self.files:
            self.refs(f)
            self.g.strings.update(x for x in f.strings if len(x) < 80)
        for html in self.g.cfg["_html"]:
            self.html(html)

    def _sym(self, f, sid, name, kind, start, end, **extra):
        self.g.node(sid, kind=kind, lang="js", file=f.rel, line=f.line(start), end=f.line(max(start, end - 1)),
                    name=name, decorated=False, is_test=False, **extra)
        f.spans.append((start, end, sid))

    def declare(self, f):
        g = self.g
        g.node(f.mid, kind="module", lang="js", file=f.rel, line=1, is_test=False)
        code = f.code
        for m in JS_DECL.finditer(code):
            if f.depth[m.start()] != 0:
                continue
            name = m.group(1) or m.group(2) or m.group(3)
            f.decl_pos.add(m.start(m.lastindex))
            sid = f"sym:{f.rel}::{name}"
            self.globals.setdefault(name, []).append(sid)
            if m.group(1) or m.group(2):
                end = js_close(code, code.find("{", m.end()))
                self._sym(f, sid, name, "function" if m.group(1) else "class", m.start(), end)
                continue
            end = js_stmt_end(code, m.end())
            after = code[m.end():end]
            iife = JS_IIFE.match(after)
            if iife:
                self._sym(f, sid, name, "module", m.start(), end)
                f.load_time[sid] = True
                body = m.end() + iife.end() - 1
                self.inner(f, name, sid, body, js_close(code, body))
            elif JS_FN_VALUE.match(after):
                self._sym(f, sid, name, "function", m.start(), end)
            else:
                self._sym(f, sid, name, "value", m.start(), end)
                f.load_time[sid] = True

    def inner(self, f, gname, gsid, body_start, body_end):
        """Inside an IIFE module: functions/values declared at its first level, and the names it returns"""
        code = f.code
        lvl = f.depth[body_start] + 1
        info = {"sid": gsid, "inner": {}, "exports": {}, "file": f}
        self.modules[gname] = info
        for m in JS_DECL.finditer(code, body_start, body_end):
            if f.depth[m.start()] != lvl:
                continue
            name = m.group(1) or m.group(2) or m.group(3)
            f.decl_pos.add(m.start(m.lastindex))
            sid = f"{gsid}.{name}"
            info["inner"][name] = sid
            if m.group(1) or m.group(2):
                end = js_close(code, code.find("{", m.end()))
                self._sym(f, sid, name, "function" if m.group(1) else "class", m.start(), end, cls=gsid)
            else:
                end = js_stmt_end(code, m.end())
                is_fn = bool(JS_FN_VALUE.match(code[m.end():end]))
                self._sym(f, sid, name, "function" if is_fn else "value", m.start(), end, cls=gsid)
                if not is_fn:
                    f.load_time[sid] = True
        for m in re.finditer(r"\breturn\s*\{", code[body_start:body_end]):
            pos = body_start + m.end() - 1
            if f.depth[pos] != lvl:
                continue
            close = js_close(code, pos)
            f.export_spans.append((pos, close))
            self.exports(f, info, pos + 1, close - 1)

    def exports(self, f, info, a, b):
        code = f.code
        parts, start, d = [], a, 0
        for j in range(a, b):
            if code[j] in "{[(":
                d += 1
            elif code[j] in "}])":
                d -= 1
            elif code[j] == "," and d == 0:
                parts.append((start, j))
                start = j + 1
        parts.append((start, b))
        for s, e in parts:
            text = code[s:e]
            m = re.match(rf"\s*({IDENT})\s*(?::\s*({IDENT})\s*)?$", text)
            if m:
                target = info["inner"].get(m.group(2) or m.group(1))
                if target is None and (m.group(2) or m.group(1)) in self.globals:
                    target = self.globals[m.group(2) or m.group(1)][0]
                info["exports"][m.group(1)] = target
                if target in self.g.nodes:
                    self.g.nodes[target]["exported"] = True
                continue
            m = re.match(rf"\s*(?:async\s+)?({IDENT})\s*(\(|:)", text)
            if not m:
                continue
            if m.group(2) == ":" and not JS_FN_VALUE.match(text[m.end():]):
                info["exports"][m.group(1)] = None  # plain value, e.g. VERSION: '1.0'
                continue
            # method written right in the export: name() {…} or name: function…/=>
            sid = f"{info['sid']}.{m.group(1)}"
            self._sym(f, sid, m.group(1), "function", s + m.start(1), e, cls=info["sid"], exported=True)
            info["exports"][m.group(1)] = sid

    def owner(self, f, pos):
        best = None
        for s, e, sid in f.spans:
            if s <= pos < e and (best is None or e - s < best[1] - best[0]):
                best = (s, e, sid)
        return best[2] if best else f.mid

    def module_of(self, f, pos):
        for name, info in self.modules.items():
            if info["file"] is f:
                s = next(sp for sp in f.spans if sp[2] == info["sid"])
                if s[0] <= pos < s[1]:
                    return info
        return None

    def refs(self, f):
        seen = set()

        def add(owner, tid, pos, **extra):
            key = (owner, tid, f.line(pos))
            if tid and tid != owner and key not in seen:
                seen.add(key)
                self.g.edge(owner, tid, "uses", line=key[2], load=f.load_time.get(owner, owner == f.mid), **extra)

        member_pos = self._member_refs(f, add)
        self._ident_refs(f, add, member_pos)

    def _member_refs(self, f, add):
        """Mod.name — points at what the module exports · not exported = missing edge (C6) · returns the positions already consumed"""
        used = set()
        for m in JS_MEMBER.finditer(f.code):
            obj, attr = m.group(1), m.group(2)
            info = self.modules.get(obj)
            if not info or (self.module_of(f, m.start()) is info and obj in info["inner"]):
                continue
            owner = self.owner(f, m.start())
            used.add(m.start())
            if attr in info["exports"]:
                add(owner, info["exports"][attr], m.start(2))
            elif not re.match(r"\s*=(?!=)", f.code[m.end():m.end() + 3]):
                self.g.edge(owner, f"missing:{obj}.{attr}", "uses", line=f.line(m.start(2)), missing=True,
                            load=f.load_time.get(owner, owner == f.mid))
        return used

    def _ident_refs(self, f, add, member_pos):
        """Bare names: the same IIFE module's inner names first, then globals — skips same-named local variables"""
        locals_of = {}
        for m in JS_IDENT.finditer(f.code):
            name, pos = m.group(1), m.start()
            if name in JS_KEYWORDS or pos in f.decl_pos or pos in member_pos or self._not_a_use(f, m):
                continue
            owner = self.owner(f, pos)
            if self._shadowed(f, owner, name, locals_of):
                continue
            mod = self.module_of(f, pos)
            if mod and name in mod["inner"]:
                add(owner, mod["inner"][name], pos)
            else:
                for tid in self.globals.get(name, []):
                    add(owner, tid, pos)

    @staticmethod
    def _not_a_use(f, m):
        if any(s <= m.start() < e for s, e in f.export_spans):
            return True  # a name in the module's return {…} = an export declaration, not a use
        return bool(re.match(r"\s*:(?!:)", f.code[m.end():m.end() + 3]) and f.depth[m.start()] > 0
                    and re.search(r"[{,]\s*$", f.code[max(0, m.start() - 200):m.start()]))  # key in { name: … }

    def _shadowed(self, f, owner, name, cache):
        node = self.g.nodes.get(owner, {})
        if node.get("kind") != "function":
            return False
        if owner not in cache:
            s, e = next((a, b) for a, b, sid in f.spans if sid == owner)
            cache[owner] = js_locals(f.code, s, e, node["name"])
        return name in cache[owner]

    def _script_path(self, html, src):
        """src="/x.js" is relative to the web root: walk from the page's folder up to the repo root (vite, public/)"""
        here = os.path.dirname(html)
        if not src.startswith("/"):
            return os.path.normpath(os.path.join(here, src))
        d = here
        while True:
            for base in (d, os.path.join(d, "public")):
                p = os.path.normpath(base + src)
                if os.path.isfile(p):
                    return p
            if d == self.g.repo or os.path.dirname(d) == d:
                return os.path.normpath(here + src)
            d = os.path.dirname(d)

    def html(self, html):
        """<script src> order, and the names that inline handlers / in-page <script> call"""
        g = self.g
        if not os.path.exists(html):
            return
        with open(html, encoding="utf-8") as fh:
            src = fh.read()
        hid = f"mod:{g.rel(html)}"
        g.node(hid, kind="module", lang="html", file=g.rel(html), line=1, is_test=False)
        order = []
        for m in re.finditer(r'<script\b[^>]*\bsrc="([^"]+)"', src):
            if re.match(r"^[a-z]+:|^//", m.group(1)):
                continue
            path = self._script_path(html, m.group(1).split("?")[0])
            mid = f"mod:{g.rel(path)}"
            order.append(mid)
            g.edge(hid, mid if mid in g.nodes else f"missing:{g.rel(path)}", "loads",
                   line=src.count("\n", 0, m.start()) + 1)
        self.g.js_order[g.rel(html)] = order
        chunks = re.findall(r'\bon[a-z]+="([^"]*)"', src)
        chunks += re.findall(r"<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script>", src, re.S)
        code = js_blank("\n".join(chunks))[0]
        for m in JS_MEMBER.finditer(code):
            info = self.modules.get(m.group(1))
            if info and info["exports"].get(m.group(2)):
                g.edge(hid, info["exports"][m.group(2)], "uses", line=1)
        for name in set(JS_IDENT.findall(code)):
            for tid in self.globals.get(name, []):
                g.edge(hid, tid, "uses", line=1)


# ───────────────────────── assemble ─────────────────────────

def build(cfg):
    g = CodeGraph(cfg)
    files = source_files(cfg)
    PythonExtractor(g, [f for f in files if f.endswith(".py")]).run()
    js = [f for f in files if f.endswith(CODE_EXT) and not f.endswith(".py")]
    esm = [f for f in js if extract_esm.is_esm(f)]
    extract_esm.ESMExtractor(g, esm).run()   # before JSExtractor: HTML pages that load <script type=module> must see these nodes
    JSExtractor(g, [f for f in js if f not in esm]).run()
    return g


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the code graph as graph.json")
    ap.add_argument("--config")
    ap.add_argument("--root", nargs="+", help="folders/files to read (no config needed)")
    ap.add_argument("--html", nargs="+", help="HTML pages that load the JS files (use with --root)")
    ap.add_argument("--out", default="-")
    args = ap.parse_args(argv)
    g = build(load_code_config(args.config, args.root, args.html))
    data = json.dumps(g.to_json(), ensure_ascii=False, indent=1)
    if args.out == "-":
        print(data)
    else:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(data)
        print(f"wrote {args.out}: {len(g.nodes)} nodes · {len(g.edges)} edges", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
