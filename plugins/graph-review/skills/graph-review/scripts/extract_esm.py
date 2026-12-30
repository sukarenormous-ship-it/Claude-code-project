#!/usr/bin/env python3
"""ES modules / TypeScript / CommonJS → กราฟ (ต่อจาก extract_code.py)

ไฟล์ที่ใช้ import/export (หรือ require) ผูกกันด้วยชื่อที่ import อย่างชัดเจน ไม่ใช่ชื่อ global
จึงแยกตัวอ่านออกจาก JSExtractor (ซึ่งอ่านสคริปต์ธรรมดาที่โหลดด้วย <script src>)

สิ่งที่อ่าน (ไม่ parse เต็ม — ใช้ตัวตัดคำของ extract_code แล้วจับรูปแบบที่ระดับบนสุดของไฟล์):
- import ทุกรูป: default · { a, b as c } · * as ns · type-only · side effect · import() · require()
- export ทุกรูป: export function/class/const/type/interface/enum · export default · export { a as b }
  · export { x } from · export * from (ไล่ตามสาย re-export จนถึงตัวจริง)
- path: relative, tsconfig/jsconfig "paths" + "baseUrl", เติมนามสกุลและ index.* เอง, .js → .ts
- การใช้: ชื่อที่ import หรือชื่อระดับบนสุดของไฟล์ที่ถูกอ้างในฟังก์ชันไหน (ข้ามตัวแปรท้องถิ่นชื่อชนกัน)
  · ns.x ของ import * as ns · <Component> ใน JSX
- complexity แบบนับคำ (if/for/while/case/catch/&&/||/??/ternary) ของฟังก์ชันระดับบนสุด
"""

import json
import os
import re

from jslex import (IDENT, JS_FN_VALUE, JS_KEYWORDS, TEST_FILE, js_blank, js_close, js_depths,
                   js_scoped_locals, js_stmt_end)

ESM_EXT = (".ts", ".tsx", ".mts", ".cts", ".jsx", ".cjs", ".mjs")
RESOLVE_EXT = (".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs", ".json")
JSX_EXT = (".tsx", ".jsx")

MODULE_SYNTAX = re.compile(r"(?m)^\s*(?:import\s*[\w*{'\"]|export\s|module\.exports\b|exports\.\w)|\brequire\s*\(")

FROM_TAIL = r"""\s*from\s*(?=['"])"""
IMPORT_STMT = re.compile(rf"(?<![\w$.])import\s+(type\s+)?([^;'\"`]*?){FROM_TAIL}")
IMPORT_BARE = re.compile(r"""(?<![\w$.])import\s*(?=['"])""")
IMPORT_DYN = re.compile(r"""(?<![\w$.])import\s*\(\s*(?=['"`])""")
REQUIRE = re.compile(r"""(?<![\w$.])require\s*\(\s*(?=['"`])""")
REQUIRE_BIND = re.compile(rf"(?:const|let|var)\s+({IDENT}|\{{[^}}]*\}})\s*=\s*(?:require|await\s+import)\s*\(\s*$")
EXPORT_FROM = re.compile(rf"(?<![\w$.])export\s+(type\s+)?(\*\s*(?:as\s+({IDENT})\s*)?|\{{[^}}]*\}}){FROM_TAIL}")
EXPORT_LIST = re.compile(rf"(?<![\w$.])export\s+(?:type\s+)?\{{([^}}]*)\}}(?!{FROM_TAIL})")
EXPORT_DEFAULT = re.compile(r"(?<![\w$.])export\s+default\s+")
CJS_EXPORTS_OBJ = re.compile(r"(?<![\w$.])module\.exports\s*=\s*")
CJS_EXPORTS_PROP = re.compile(rf"(?<![\w$.])(?:module\.)?exports\.({IDENT})\s*=(?!=)")

DECL = re.compile(
    rf"(?<![\w$.])(?P<export>export\s+(?:default\s+)?)?(?:declare\s+)?(?:"
    rf"(?:async\s+)?function\s*\*?\s*(?P<fn>{IDENT})?\s*(?:<[^<>()]*>)?\s*\("
    rf"|(?:abstract\s+)?class\s+(?P<cls>{IDENT})"
    rf"|(?:const|let|var)\s+(?P<var>{IDENT})\s*(?:!?\s*:\s*(?:[^=;]|=>)+?)?\s*=(?![=>])"
    rf"|(?P<tkind>interface|type|(?:const\s+)?enum)\s+(?P<type>{IDENT})"
    rf")")

DECISIONS = re.compile(r"(?<![\w$.])(?:if|for|while|case|catch)\b|&&|\|\||\?\?(?!=)|\?(?![.?:)\],=])(?=\s)")


# ไฟล์ที่ framework/เครื่องมือเรียกเอง (ไม่มีใคร import) — export ของไฟล์พวกนี้ถือว่าถูกใช้
ENTRY_FILE = re.compile(
    r"(^|/)(src/)?app/(.*/)?(page|layout|template|loading|error|global-error|not-found|default|route|icon|apple-icon"
    r"|opengraph-image|twitter-image|sitemap|robots|manifest)\.[cm]?[jt]sx?$"   # Next.js app router
    r"|(^|/)(src/)?pages/.*\.[cm]?[jt]sx?$"                                      # Next.js pages router
    r"|(^|/)(src/)?(middleware|instrumentation)\.[cm]?[jt]s$"
    r"|(^|/)[^/]+\.config\.[cm]?[jt]s$"                                         # vite/next/vitest/… config
    r"|^(scripts|bin)/[^/]+\.[cm]?[jt]sx?$"
    r"|^(src/)?(main|index|server|cli)\.[cm]?[jt]sx?$")
PATH_LIKE = re.compile(r"""["'`]?(\.{0,2}/?[\w@.-]+(?:/[\w@.-]+)*\.[cm]?[jt]sx?)\b""")


def entry_files(repo, known):
    """ไฟล์ entry จากแบบแผน + ที่ package.json (main/module/bin/exports/scripts) และ config ต่าง ๆ ชี้ไป
    known: path จริงของไฟล์โค้ดทั้งหมด → คืน set ของ path จริง"""
    out = {p for p in known if ENTRY_FILE.search(os.path.relpath(p, repo))}
    texts = []
    for name in ("package.json", "wrangler.toml", "wrangler.json", "wrangler.jsonc", "vercel.json", "netlify.toml"):
        path = os.path.join(repo, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8", errors="replace") as fh:
                texts.append((repo, fh.read()))
    for p in out.copy():
        if re.search(r"\.config\.[cm]?[jt]s$", p):
            with open(p, encoding="utf-8", errors="replace") as fh:
                texts.append((os.path.dirname(p), fh.read()))
    for base, text in texts:
        for m in PATH_LIKE.finditer(text):
            cand = os.path.normpath(os.path.join(base, m.group(1)))
            if cand in known:
                out.add(cand)
    return out


def _strip_jsonc(text):
    code, _ = js_blank(text, keep_strings=True)
    return re.sub(r",(\s*[}\]])", r"\1", code)


class Resolver:
    """specifier → ไฟล์จริงใน repo (None = แพ็กเกจภายนอก, "missing:…" = path ที่ชี้ไปไฟล์ที่ไม่มี)"""

    def __init__(self, repo, known):
        self.repo = repo
        self.known = known  # path จริงทั้งหมดที่อ่าน
        self.aliases = []   # (ก่อน *, หลัง *, [ปลายทางที่ยังมี *], มี * ไหม) — ตัวที่เจาะจงกว่ามาก่อน
        self.base_url = None
        for name in ("tsconfig.json", "jsconfig.json"):
            path = os.path.join(repo, name)
            if not os.path.exists(path):
                continue
            try:
                with open(path, encoding="utf-8") as fh:
                    opts = json.loads(_strip_jsonc(fh.read())).get("compilerOptions", {})
            except (OSError, ValueError):
                continue
            base = os.path.join(repo, opts.get("baseUrl", "."))
            self.base_url = base if "baseUrl" in opts else None
            for pat, targets in (opts.get("paths") or {}).items():
                pre, star, post = pat.partition("*")
                self.aliases.append((pre, post, [os.path.join(base, t) for t in targets], bool(star)))
            self.aliases.sort(key=lambda a: (a[3], -len(a[0])))  # กติกา TS: ตรงตัวก่อน แล้ว prefix ยาวสุด
            break

    def _try(self, path):
        cands = [path]
        root, ext = os.path.splitext(path)
        if ext in (".js", ".jsx", ".mjs", ".cjs"):
            cands += [root + e for e in (".ts", ".tsx", ".mts", ".cts")]
        cands += [path + e for e in RESOLVE_EXT] + [os.path.join(path, "index" + e) for e in RESOLVE_EXT]
        for c in cands:
            c = os.path.normpath(c)
            if c in self.known or (os.path.isfile(c) and c.endswith(".json")):
                return c
        return None

    def resolve(self, from_file, spec):
        spec = spec.split("?")[0]  # ./x.svg?url ของ vite
        if spec.startswith("."):
            raw = os.path.normpath(os.path.join(os.path.dirname(from_file), spec))
            if os.path.isfile(raw) and not raw.endswith(RESOLVE_EXT):
                return None  # .css/.svg/รูป — ไม่ใช่โค้ด
            hit = self._try(os.path.join(os.path.dirname(from_file), spec))
            return hit or "missing:" + os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(from_file), spec)),
                                                       self.repo)
        for prefix, suffix, targets, star in self.aliases:
            if spec == prefix if not star else (len(spec) >= len(prefix) + len(suffix) and spec.startswith(prefix)
                                                and spec.endswith(suffix)):
                rest = spec[len(prefix):len(spec) - len(suffix)] if star else ""
                for t in targets:
                    path = t.replace("*", rest, 1)  # * อยู่กลางปลายทางได้: "./src/*.ts"
                    if os.path.isfile(path) and not path.endswith(RESOLVE_EXT):
                        return None
                    hit = self._try(path)
                    if hit:
                        return hit
                return "missing:" + spec
        if self.base_url:
            hit = self._try(os.path.join(self.base_url, spec))
            if hit:
                return hit
        return None  # แพ็กเกจจาก node_modules หรือ built-in


class ESMFile:
    def __init__(self, path, graph):
        self.path = path
        self.rel = graph.rel(path)
        self.mid = "mod:" + self.rel
        with open(path, encoding="utf-8") as fh:
            self.src = fh.read()
        self.code, self.strings = js_blank(self.src, jsx=path.endswith(JSX_EXT))
        self.depth = js_depths(self.code)
        self.spans = []        # (start, end, sid)
        self.top = {}          # ชื่อระดับบนสุด → sid
        self.exports = {}      # ชื่อที่ export → ("sym", sid) | ("local", ชื่อ) | ("from", ไฟล์|None, ชื่อ)
        self.star = []         # export * from → ไฟล์
        self.bindings = {}     # ชื่อท้องถิ่น → ("named", ไฟล์, ชื่อ) | ("ns", ไฟล์)
        self.skip = []         # ช่วงที่ไม่ใช่การใช้ (ประโยค import/export {…})
        self.decl_pos = set()
        self.lang = "ts" if path.endswith((".ts", ".tsx", ".mts", ".cts")) else "js"

    def line(self, pos):
        return self.src.count("\n", 0, pos) + 1

    def spec_at(self, pos):
        """อ่าน string literal ที่เริ่มที่ pos จากต้นฉบับ (ในโค้ดที่ตัดแล้วเนื้อสตริงเป็นช่องว่าง)"""
        q = self.src[pos]
        end = self.src.find(q, pos + 1)
        return self.src[pos + 1:end], end + 1


def is_esm(path):
    if path.endswith(ESM_EXT):
        return True
    try:
        with open(path, encoding="utf-8") as fh:
            code, _ = js_blank(fh.read())
    except (OSError, UnicodeDecodeError):
        return False
    depth = js_depths(code)
    return any(depth[m.start()] == 0 for m in MODULE_SYNTAX.finditer(code))  # ไม่นับ if (typeof module …) { … }


class ESMExtractor:
    def __init__(self, graph, files):
        self.g = graph
        self.files = [ESMFile(p, graph) for p in files]
        self.by_path = {f.path: f for f in self.files}
        self.resolver = Resolver(graph.repo, set(self.by_path))

    def run(self):
        entries = entry_files(self.g.repo, set(self.by_path))
        for f in self.files:
            self.g.node(f.mid, kind="module", lang=f.lang, file=f.rel, line=1, esm=True,
                        is_test=bool(TEST_FILE.search(f.rel)), entry=f.path in entries)
            self.declare(f)
            self.imports(f)
            self.export_lists(f)
        for f in self.files:
            # ไม่มี export เลย (หรือมี #!) = สคริปต์ที่รันด้วย node/tsx โดยตรง ไม่ใช่ไลบรารีที่รอให้ใคร import
            self.g.nodes[f.mid]["script"] = not (f.exports or f.star) or f.src.startswith("#!")
        for f in self.files:
            self.refs(f)
            self.complexity(f)
            self.g.strings.update(x for x in f.strings if len(x) < 80)

    # ── ประกาศระดับบนสุด ──
    def _sym(self, f, name, kind, start, end, exported=False):
        sid = f"sym:{f.rel}::{name}"
        self.g.node(sid, kind=kind, lang=f.lang, file=f.rel, line=f.line(start), end=f.line(max(start, end - 1)),
                    name=name, decorated=False, is_test=False, esm=True, exported=exported)
        f.spans.append((start, end, sid))
        f.top[name] = sid
        if exported:
            f.exports[name] = ("sym", sid)
        return sid

    def _fn_end(self, code, start):
        """ท้ายตัวฟังก์ชัน: ข้ามพารามิเตอร์และชนิดที่คืน (อาจเป็น { … } ของ TS) แล้วปิดปีกกาตัว body
        ไม่มี body (overload/declare) → ท้ายประโยค"""
        i = js_close(code, code.find("(", start))
        while i < len(code):
            c = code[i]
            if c == ";":
                return i + 1
            if c == "{":
                before = code[:i].rstrip()[-1:]
                if before in (":", "|", "&", "<", ",", "("):
                    i = js_close(code, i)  # ชนิดแบบ object
                    continue
                return js_close(code, i)
            if c in "([":
                i = js_close(code, i)
                continue
            i += 1
        return len(code)

    def declare(self, f):
        for m in DECL.finditer(f.code):
            if f.depth[m.start()] == 0:
                self._declare_one(f, m)
        self._export_default(f)
        self._cjs_exports(f)

    def _decl_span(self, code, m):
        """(ชื่อ, ชนิด, ท้าย) ของ function/class/type ที่ DECL จับได้"""
        if m.group("tkind"):
            brace = code.find("{", m.end())
            whole = m.group("tkind") != "type" and brace >= 0
            return m.group("type"), "type", js_close(code, brace) if whole else js_stmt_end(code, m.end())
        if m.group("cls"):
            return m.group("cls"), "class", js_close(code, code.find("{", m.end()))
        return m.group("fn") or "default", "function", self._fn_end(code, m.start())

    def _declare_one(self, f, m):
        code = f.code
        exported = bool(m.group("export"))
        default = exported and "default" in m.group("export")
        if m.group("var"):  # const a = 1, b = () => … — หลายตัวในประโยคเดียว
            for name, a, b, value_at in _declarators(code, m.start("var"), js_stmt_end(code, m.end())):
                kind = "function" if JS_FN_VALUE.match(code[value_at:b]) else "value"
                f.decl_pos.add(a)
                self._sym(f, name, kind, a if name != m.group("var") else m.start(), b, exported=exported)
                if default:
                    f.exports["default"] = ("sym", f.top[name])
            return
        name, kind, end = self._decl_span(code, m)
        group = next((g for g in ("fn", "cls", "type") if m.group(g)), None)
        f.decl_pos.add(m.start(group) if group else m.start())
        self._sym(f, name, kind, m.start(), end, exported=exported)
        if default:
            f.exports["default"] = ("sym", f.top[name])

    def _export_default(self, f):
        """export default X (ชื่อ) หรือ export default <นิพจน์> ที่ไม่ใช่ function/class"""
        code = f.code
        for m in EXPORT_DEFAULT.finditer(code):
            if f.depth[m.start()] != 0 or "default" in f.exports:
                continue
            end = js_stmt_end(code, m.end())
            ident = re.fullmatch(rf"\s*({IDENT})\s*;?\s*", code[m.end():end])
            if ident and ident.group(1) not in JS_KEYWORDS:
                f.exports["default"] = ("local", ident.group(1))
                f.skip.append((m.start(), end))
            else:  # export default { … } / export default memo(…)
                self._sym(f, "default", "value", m.start(), end, exported=True)

    def _cjs_exports(self, f):
        code = f.code
        for m in CJS_EXPORTS_PROP.finditer(code):
            if f.depth[m.start()] != 0:
                continue
            name = m.group(1)
            end = js_stmt_end(code, m.end())
            target = re.fullmatch(rf"\s*({IDENT})\s*;?\s*", code[m.end():end])
            if target and target.group(1) in f.top:
                f.exports[name] = ("local", target.group(1))
                f.skip.append((m.start(), end))
            else:
                kind = "function" if JS_FN_VALUE.match(code[m.end():end]) else "value"
                self._sym(f, name, kind, m.start(), end, exported=True)
        for m in CJS_EXPORTS_OBJ.finditer(code):
            if f.depth[m.start()] != 0:
                continue
            rest = code[m.end():]
            if rest.lstrip().startswith("{"):
                brace = m.end() + len(rest) - len(rest.lstrip())
                close = js_close(code, brace)
                f.skip.append((m.start(), close))
                for part in _split_top(code, brace + 1, close - 1):
                    km = re.match(rf"\s*({IDENT})\s*(?::\s*({IDENT})\s*)?$", code[part[0]:part[1]])
                    if km:
                        f.exports[km.group(1)] = ("local", km.group(2) or km.group(1))
            else:
                ident = re.match(rf"\s*({IDENT})\s*;?", rest)
                if ident:
                    f.exports["default"] = ("local", ident.group(1))
                    f.skip.append((m.start(), m.end() + ident.end()))

    # ── import ──
    def _edge_import(self, f, target, line, lazy=False, type_only=False):
        if target is None:
            return
        if target.startswith("missing:"):
            self.g.edge(f.mid, target, "imports", line=line, lazy=lazy, missing=True, esm=True)
            return
        tid = "mod:" + self.g.rel(target)
        if target.endswith(".json") and tid not in self.g.nodes:
            self.g.node(tid, kind="module", lang="json", file=self.g.rel(target), line=1, is_test=False)
        self.g.edge(f.mid, tid, "imports", line=line, lazy=lazy or type_only, type_only=type_only, esm=True)

    def _bind_clause(self, f, clause, target, type_only):
        clause = clause.strip()
        m = re.match(rf"({IDENT})\s*(?:,|$)", clause)
        if m and m.group(1) != "type":
            f.bindings[m.group(1)] = ("named", target, "default", type_only)
            clause = clause[m.end():].strip()
        ns = re.search(rf"\*\s*as\s+({IDENT})", clause)
        if ns:
            f.bindings[ns.group(1)] = ("ns", target, None, type_only)
        named = re.search(r"\{([^}]*)\}", clause)
        if named:
            for part in named.group(1).split(","):
                pm = re.match(rf"\s*(type\s+)?({IDENT})(?:\s+as\s+({IDENT}))?\s*$", part)
                if pm:
                    f.bindings[pm.group(3) or pm.group(2)] = ("named", target, pm.group(2),
                                                             type_only or bool(pm.group(1)))

    def imports(self, f):
        code = f.code
        for m in IMPORT_STMT.finditer(code):
            if f.depth[m.start()] != 0:
                continue
            spec, end = f.spec_at(m.end())
            target = self.resolver.resolve(f.path, spec)
            self._edge_import(f, target, f.line(m.start()), type_only=bool(m.group(1)))
            f.skip.append((m.start(), end))
            if target and not target.startswith("missing:"):
                self._bind_clause(f, m.group(2), target, bool(m.group(1)))
        for m in IMPORT_BARE.finditer(code):
            if f.depth[m.start()] == 0:
                spec, end = f.spec_at(m.end())
                self._edge_import(f, self.resolver.resolve(f.path, spec), f.line(m.start()))
        for rx, kind in ((IMPORT_DYN, "dyn"), (REQUIRE, "require")):
            for m in rx.finditer(code):
                if f.src[m.end()] == "`":
                    continue  # path ประกอบตอนรัน
                spec, end = f.spec_at(m.end())
                target = self.resolver.resolve(f.path, spec)
                lazy = kind == "dyn" or f.depth[m.start()] != 0
                self._edge_import(f, target, f.line(m.start()), lazy=lazy)
                if target and not target.startswith("missing:"):
                    bind = REQUIRE_BIND.search(code[max(0, m.start() - 200):m.end()])
                    if bind:
                        names = bind.group(1)
                        if names.startswith("{"):
                            for part in names.strip("{}").split(","):
                                pm = re.match(rf"\s*({IDENT})(?:\s*:\s*({IDENT}))?\s*$", part)
                                if pm:
                                    f.bindings[pm.group(2) or pm.group(1)] = ("named", target, pm.group(1), False)
                        else:
                            f.bindings[names] = ("ns", target, None, False)
                        f.decl_pos.update(mm.start() + max(0, m.start() - 200) for mm in
                                          re.finditer(IDENT, code[max(0, m.start() - 200):m.start()]))

    def export_lists(self, f):
        code = f.code
        for m in EXPORT_FROM.finditer(code):
            if f.depth[m.start()] != 0:
                continue
            spec, end = f.spec_at(m.end())
            target = self.resolver.resolve(f.path, spec)
            self._edge_import(f, target, f.line(m.start()), type_only=bool(m.group(1)))
            f.skip.append((m.start(), end))
            real = target if target and not target.startswith("missing:") else None
            what = m.group(2).strip()
            if what.startswith("*"):
                if m.group(3):
                    f.exports[m.group(3)] = ("ns", real)
                elif real:
                    f.star.append(real)
                continue
            for part in what.strip("{}").split(","):
                pm = re.match(rf"\s*(?:type\s+)?({IDENT})(?:\s+as\s+({IDENT}))?\s*$", part)
                if pm:
                    f.exports[pm.group(2) or pm.group(1)] = ("from", real, pm.group(1))
        for m in EXPORT_LIST.finditer(code):
            if f.depth[m.start()] != 0:
                continue
            f.skip.append((m.start(), m.end()))
            for part in m.group(1).split(","):
                pm = re.match(rf"\s*(?:type\s+)?({IDENT})(?:\s+as\s+({IDENT}))?\s*$", part)
                if pm:
                    f.exports[pm.group(2) or pm.group(1)] = ("local", pm.group(1))

    # ── หาตัวจริงของชื่อที่ export ──
    def lookup(self, path, name, seen=None):
        """sid ของ name ที่ไฟล์ path export (ไล่ตาม re-export) · None = ไม่ได้ export · "" = ตามต่อไม่ได้"""
        seen = seen or set()
        if (path, name) in seen:
            return ""
        seen.add((path, name))
        f = self.by_path.get(path)
        if f is None:
            return ""  # .json หรือไฟล์นอก roots
        ent = f.exports.get(name)
        if ent:
            if ent[0] == "sym":
                return ent[1]
            if ent[0] == "local":
                if ent[1] in f.top:
                    self._mark_exported(f.top[ent[1]])
                    return f.top[ent[1]]
                b = f.bindings.get(ent[1])
                if b and b[0] == "named":
                    return self.lookup(b[1], b[2], seen)
                return ""
            if ent[0] == "from":
                return self.lookup(ent[1], ent[2], seen) if ent[1] else ""
            return ""  # export * as ns
        for star in f.star:
            hit = self.lookup(star, name, seen)
            if hit is not None:
                return hit
        return None

    def _mark_exported(self, sid):
        self.g.nodes[sid]["exported"] = True

    # ── การใช้ ──
    def owner(self, f, pos):
        for s, e, sid in f.spans:
            if s <= pos < e:
                return sid
        return f.mid

    def refs(self, f):
        for local in list(f.exports.values()):
            if local[0] == "local" and local[1] in f.top:
                self._mark_exported(f.top[local[1]])
        resolved = self._named_imports(f)
        seen, locals_of = set(), {}
        code = f.code
        for m in re.finditer(rf"(?<![\w$])({IDENT})", code):
            pos = m.start()
            if not self._is_use(f, m):
                continue
            target = self._target(f, m, resolved)
            if not target:
                continue
            owner = self.owner(f, pos)
            key = (owner, target, f.line(pos))
            if target == owner or key in seen or self._shadowed(f, owner, m.group(1), pos, locals_of):
                continue
            seen.add(key)
            self.g.edge(owner, target, "uses", line=key[2], load=owner == f.mid)

    def _named_imports(self, f):
        """ชื่อที่ import → sid ตัวจริง · import ชื่อที่ปลายทางไม่ได้ export → เส้น missing (ผิดตอนรัน)"""
        g = self.g
        resolved = {}
        for name, b in f.bindings.items():
            if b[0] != "named":
                continue
            sid = self.lookup(b[1], b[2])
            if sid is None and b[1] in self.by_path and not b[3]:
                line = next((f.line(s) for s, e in f.skip if re.search(rf"\b{re.escape(name)}\b", f.code[s:e])), 1)
                g.edge(f.mid, f"missing:{g.rel(b[1])}#{b[2]}", "uses", line=line, missing=True, esm=True)
            resolved[name] = sid or None
        return resolved

    def _is_use(self, f, m):
        name, pos, code = m.group(1), m.start(), f.code
        if name in JS_KEYWORDS or pos in f.decl_pos:
            return False
        if pos > 0 and code[pos - 1] == "." and code[pos - 2:pos] != "..":
            return False  # obj.name (แต่ ...name คือการใช้)
        return not any(s <= pos < e for s, e in f.skip) and not self._is_key(f, m)

    def _target(self, f, m, resolved):
        """ชื่อนี้ชี้ไปโหนดไหน: ชื่อที่ import · ns.x ของ import * as ns · ชื่อระดับบนของไฟล์เอง"""
        name = m.group(1)
        b = f.bindings.get(name)
        if not b:
            return f.top.get(name)
        if b[0] != "ns":
            return resolved.get(name)
        member = re.match(rf"\s*\??\.\s*({IDENT})", f.code[m.end():])
        if not member or b[1] not in self.by_path:
            return "mod:" + self.g.rel(b[1])
        target = self.lookup(b[1], member.group(1))
        if target is None and not b[3]:
            self.g.edge(self.owner(f, m.start()), f"missing:{self.g.rel(b[1])}#{member.group(1)}", "uses",
                        line=f.line(m.start()), missing=True, esm=True)
        return target

    @staticmethod
    def _is_key(f, m):
        """key ใน { name: … } (ไม่ใช่ shorthand) — ไม่ใช่การใช้ชื่อนั้น"""
        after = f.code[m.end():m.end() + 3]
        if not re.match(r"\s*:(?!:)", after) or f.depth[m.start()] == 0:
            return False
        before = f.code[max(0, m.start() - 200):m.start()].rstrip()
        return before.endswith(("{", ","))

    def _shadowed(self, f, owner, name, pos, cache):
        node = self.g.nodes.get(owner, {})
        if node.get("kind") not in ("function", "class", "value"):
            return False
        if owner not in cache:
            s, e = next((a, b) for a, b, sid in f.spans if sid == owner)
            scopes = {}
            for n, a, b in js_scoped_locals(f.code, s, e, node["name"]):
                scopes.setdefault(n, []).append((a, b))
            cache[owner] = scopes
        return any(a <= pos < b for a, b in cache[owner].get(name, ()))

    # ── complexity ──
    def complexity(self, f):
        for s, e, sid in f.spans:
            n = self.g.nodes[sid]
            if n["kind"] != "function":
                continue
            value = 1 + len(DECISIONS.findall(f.code[s:e]))
            self.g.complexity.append((sid, value, n["line"]))


def _declarators(code, start, end):
    """const a = 1, b = () => … → [(ชื่อ, ต้น, ท้าย, ตำแหน่งค่า)] แยกด้วย , ที่ระดับบนสุดของประโยค"""
    head = re.compile(rf"\s*({IDENT})\s*(?:!?\s*:\s*(?:[^=;]|=>)+?)?\s*=(?![=>])")
    segs = []
    for a, b in _split_top(code, start, end):
        # , ใน Record<string, string> ไม่ได้แยกตัวแปร: ต่อเข้ากับก้อนก่อนจนกว่าจะเจอ "ชื่อ =" ตัวใหม่
        if segs and (not head.match(code[segs[-1][0]:segs[-1][1]]) or not head.match(code[a:b])):
            segs[-1] = (segs[-1][0], b)
        else:
            segs.append((a, b))
    out = []
    for a, b in segs:
        m = head.match(code[a:b])
        if m:
            out.append((m.group(1), a + m.start(1), b, a + m.end()))
    return out


def _split_top(code, a, b):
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
    return parts
