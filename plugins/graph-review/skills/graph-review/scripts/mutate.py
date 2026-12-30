"""ใส่บั๊กเล็ก ๆ ทีละจุดในบรรทัดที่เพิ่งแก้ แล้วดูว่าเทสต์รู้ตัวไหม (mutation testing เฉพาะส่วนที่แก้)

ทำบนสำเนาในโฟลเดอร์ชั่วคราวเท่านั้น ไม่แตะ working tree · กราฟบอกว่าเทสต์ไหนเดินถึงจุดนั้น จึงรันเฉพาะเทสต์เหล่านั้น
บั๊กที่ "รอด" (เทสต์ทุกไฟล์ที่เดินถึงยังผ่าน) = พฤติกรรมตรงนั้นไม่มีเทสต์คุม · ใช้โดย check_change.py
"""

import ast
import importlib.util
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from jslex import js_blank

JS = (".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".mts", ".cts")


# ───────────────────────── สร้างบั๊ก ─────────────────────────
# คืน [{"line", "what", "strong", "src"}] · strong=False คือขอบเขต < ↔ <= ซึ่งมักไม่สำคัญกับเลขทศนิยม

def _mutant(line, what, src, strong=True):
    return {"line": line, "what": what, "src": src, "strong": strong}


def _in(lines, a, b=None):
    return lines is None or any(x in lines for x in range(a, (b or a) + 1))


PY_CMP = {ast.Lt: ("<", "<=", False), ast.LtE: ("<=", "<", False), ast.Gt: (">", ">=", False), ast.GtE: (">=", ">", False),
          ast.Eq: ("==", "!=", True), ast.NotEq: ("!=", "==", True), ast.In: ("in", "not in", True),
          ast.NotIn: ("not in", "in", True), ast.Is: ("is", "is not", True), ast.IsNot: ("is not", "is", True)}
PY_BIN = {ast.Add: ("+", "-"), ast.Sub: ("-", "+"), ast.Mult: ("*", "/"), ast.Div: ("/", "*")}


def python_mutants(src, lines):
    """lines: set ของบรรทัดที่แก้ หรือ None = ทั้งไฟล์"""
    raw = src.encode("utf-8")
    starts = [0]
    for ln in raw.splitlines(keepends=True):
        starts.append(starts[-1] + len(ln))

    def span(n):
        return starts[n.lineno - 1] + n.col_offset, starts[n.end_lineno - 1] + n.end_col_offset

    def swap(a, b, new):
        return (raw[:a] + new.encode("utf-8") + raw[b:]).decode("utf-8")

    def between(left, right, old, new):
        """เปลี่ยนตัวดำเนินการที่อยู่ระหว่างสองนิพจน์ (อาจมีวงเล็บหรือขึ้นบรรทัดคั่น)"""
        a, b = span(left)[1], span(right)[0]
        gap = raw[a:b].decode("utf-8")
        m = re.search(r"(?<![\w<>=!*/])" + re.escape(old).replace(r"\ ", r"\s+") + r"(?![\w=*/])", re.sub(r"#[^\n]*", lambda c: " " * len(c.group()), gap))
        return swap(a, b, gap[:m.start()] + new + gap[m.end():]) if m else None

    out = []

    def add(n, what, text, strong=True):
        if text and text != src:
            out.append(_mutant(n.lineno, what, text, strong))

    skip = set()
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.If) and isinstance(n.test, ast.Compare) and ast.unparse(n.test).startswith("__name__"):
            skip.update(id(x) for x in ast.walk(n))
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            skip.update(id(x) for d in (n.returns, *[a.annotation for a in ast.walk(n.args) if isinstance(a, ast.arg)]) if d
                        for x in ast.walk(d))
        if id(n) in skip or not _in(lines, getattr(n, "lineno", -1)):
            continue
        if isinstance(n, (ast.If, ast.While, ast.IfExp)) and not isinstance(n.test, ast.Constant):
            a, b = span(n.test)
            add(n.test, "กลับเงื่อนไข", swap(a, b, f"(not ({raw[a:b].decode('utf-8')}))"))
        elif isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in PY_CMP:
            old, new, strong = PY_CMP[type(n.ops[0])]
            add(n, f"{old} → {new}", between(n.left, n.comparators[0], old, new), strong)
        elif isinstance(n, ast.BoolOp):
            old, new = ("and", "or") if isinstance(n.op, ast.And) else ("or", "and")
            add(n, f"{old} → {new}", between(n.values[0], n.values[1], old, new))
        elif isinstance(n, ast.BinOp) and type(n.op) in PY_BIN and not any(
                isinstance(x, ast.JoinedStr) or isinstance(x, ast.Constant) and isinstance(x.value, str)
                for x in (n.left, n.right)):
            old, new = PY_BIN[type(n.op)]
            add(n, f"{old} → {new}", between(n.left, n.right, old, new))
        elif isinstance(n, ast.Return) and n.value is not None \
                and not (isinstance(n.value, ast.Constant) and n.value.value is None):
            a, b = span(n.value)
            if isinstance(n.value, ast.Constant) and isinstance(n.value.value, bool):
                add(n, f"return {n.value.value} → {not n.value.value}", swap(a, b, str(not n.value.value)))
            else:
                add(n, "return ค่า → None", swap(a, b, "None"))
    return [m for m in out if _parses(m["src"])]


def _parses(src):
    try:
        ast.parse(src)
        return True
    except SyntaxError:
        return False


JS_OPS = [(r"===", "!==", True), (r"!==", "===", True), (r"&&(?!=)", "||", True), (r"\|\|(?!=)", "&&", True),
          (r"(?<![<=>!])<=", "<", False), (r"(?<![<=>!-])>=", ">", False), (r"(?<= )<(?= )", "<=", False),
          (r"(?<= )>(?= )", ">=", False), (r"(?<=[\w)\]] )\+(?= )", "-", True), (r"(?<=[\w)\]] )-(?= )", "+", True),
          (r"(?<=[\w)\]] )\*(?= )", "/", True), (r"(?<=[\w)\]] )/(?= )", "*", True),
          (r"\bMath\.min\b", "Math.max", True), (r"\bMath\.max\b", "Math.min", True),
          (r"\breturn true\b", "return false", True), (r"\breturn false\b", "return true", True)]
JS_IF = re.compile(r"(?<![\w$.])(?:if|while)\s*\(")
JS_NO_RUN = re.compile(r"^\s*(?:export\s+)?(?:type|interface|import|declare)\b")


def js_mutants(src, lines, jsx=False):
    code = js_blank(src, jsx=jsx)[0]
    strings_kept = src
    out, pos = [], 0
    for i, text in enumerate(code.split("\n"), 1):
        if _in(lines, i) and not JS_NO_RUN.match(text):
            for rx, new, strong in JS_OPS:
                for m in re.finditer(rx, text):
                    a, b = pos + m.start(), pos + m.end()
                    if new in ("-", "+") and re.search(r"[\"'`]\s*$", strings_kept[max(0, a - 3):a]) \
                            or new == "-" and re.match(r"\s*[\"'`]", strings_kept[b:b + 3]):
                        continue  # ต่อสตริง ไม่ใช่บวกเลข
                    if jsx and _jsx_text(code, a):
                        continue
                    out.append(_mutant(i, f"{m.group()} → {new}", src[:a] + new + src[b:], strong))
            for m in JS_IF.finditer(text):
                a = pos + m.end() - 1
                b = _close(code, a)
                if b:
                    out.append(_mutant(i, "กลับเงื่อนไข", src[:a] + "(!" + src[a:b] + ")" + src[b:]))
        pos += len(text) + 1
    return out


def _jsx_text(code, i):
    """ตำแหน่งนี้เป็นข้อความบนหน้าจอไหม (<b>Margin Call / Stop Out</b>) — ย้อนไปเจอท้ายแท็กหรือ } ก่อนเครื่องหมายของโค้ด"""
    for j in range(i - 1, -1, -1):
        c = code[j]
        if c == ">":
            return code[j - 1:j] not in ("=", " ")
        if c == "}":
            return True
        if c in "{([;=?:&|,<":
            return False
    return False


def _close(code, i):
    d = 0
    for j in range(i, len(code)):
        d += (code[j] in "([{") - (code[j] in ")]}")
        if d == 0:
            return j + 1
    return None


def mutants_of(rel, src, lines):
    if rel.endswith(".py"):
        return python_mutants(src, lines)
    return js_mutants(src, lines, jsx=rel.endswith("x"))


# ───────────────────────── รันเทสต์ ─────────────────────────

class Runner:
    """รู้ว่าไฟล์เทสต์แต่ละไฟล์รันด้วยอะไร · คืนคำสั่งที่รันจากรากของสำเนา"""

    def __init__(self, repo):
        self.repo = repo
        venv = next((p for v in (".venv", "venv") if os.path.exists(p := os.path.join(repo, v, "bin", "python"))), None)
        self.python = venv or sys.executable
        try:
            with open(os.path.join(repo, "package.json"), encoding="utf-8") as fh:
                pkg = json.load(fh)
            self.deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
        except (OSError, ValueError):
            self.deps = {}
        self.has_pytest = None

    def kind(self, rel):
        """pytest · unittest · node · vitest · jest · None (ไม่รู้จัก)"""
        try:
            with open(os.path.join(self.repo, rel), encoding="utf-8", errors="replace") as fh:
                src = fh.read()
        except OSError:
            return None
        if rel.endswith(".py"):
            if re.search(r"^\s*(?:import|from)\s+pytest\b|^(?:async\s+)?def test", src, re.M) or "TestCase" not in src:
                if self.has_pytest is None:
                    self.has_pytest = subprocess.run([self.python, "-c", "import pytest"], capture_output=True).returncode == 0 \
                        if self.python != sys.executable else importlib.util.find_spec("pytest") is not None
                return "pytest" if self.has_pytest else None
            return "unittest"
        if re.search(r"""["']node:test["']""", src):
            return "node"
        if re.search(r"""["']vitest["']""", src) or "vitest" in self.deps:
            return "vitest"
        if "jest" in self.deps or re.search(r"""["']@jest/globals["']""", src):
            return "jest"
        return "node" if rel.endswith((".mjs", ".cjs", ".js")) else None  # สคริปต์ที่ assert เอง

    def commands(self, rels, every=False):
        """จัดกลุ่มไฟล์เทสต์ตามตัวรัน → [(argv, env)] · every=True ไม่หยุดที่ข้อแรกที่ล้ม"""
        groups = {}
        for rel in rels:
            k = self.kind(rel)
            groups.setdefault((k, os.path.dirname(rel) if k == "unittest" else ""), []).append(rel)
        out = []
        for (k, folder), files in groups.items():
            env = {}
            if k == "unittest":
                package = os.path.exists(os.path.join(self.repo, folder, "__init__.py"))
                names = [f[:-3].replace("/", ".") if package else os.path.basename(f)[:-3] for f in files]
                argv = [self.python, "-m", "unittest", *([] if every else ["-f"]), *names]
                env["PYTHONPATH"] = os.pathsep.join([".", folder or "."])
            elif k == "pytest":
                argv = [self.python, "-m", "pytest", "-q", *([] if every else ["-x"]), "-p", "no:cacheprovider", *files]
            elif k == "node":
                argv = ["node", "--test", *files]
            elif k == "vitest":
                argv = ["npx", "--no-install", "vitest", "run", *files]
            elif k == "jest":
                argv = ["npx", "--no-install", "jest", *files]
            else:
                continue
            out.append((argv, env))
        return out


FAILED = re.compile(r"^(?:(?:FAIL|ERROR): (.+)|(?:FAILED|ERROR) (\S+::\S+).*|\s*✖ (.+?)(?: \([\d.]+m?s\))?|\s*not ok \d+ - (.+))$", re.M)


def run_cmd(argv, env, cwd, timeout, log=None):
    """True = ผ่าน · False = ไม่ผ่านหรือเกินเวลา (ฆ่าทั้งกลุ่มโปรเซส) · log = ไฟล์เก็บผล ไว้อ่านชื่อข้อที่ล้ม"""
    tmp = cwd + "-tmp"  # ไฟล์ชั่วคราวของเทสต์อยู่ในห้องทดลอง ลบพร้อมกันตอนจบ
    os.makedirs(tmp, exist_ok=True)
    full = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", CI="1", TMPDIR=tmp, **env)
    if env.get("PYTHONPATH"):
        paths = [os.path.join(cwd, p) for p in env["PYTHONPATH"].split(os.pathsep)]
        full["PYTHONPATH"] = os.pathsep.join(paths + ([os.environ["PYTHONPATH"]] if os.environ.get("PYTHONPATH") else []))
    try:
        p = subprocess.Popen(argv, cwd=cwd, env=full, stdin=subprocess.DEVNULL, stdout=log or subprocess.DEVNULL,
                             stderr=subprocess.STDOUT if log else subprocess.DEVNULL, start_new_session=True)
    except OSError:
        return False
    try:
        return p.wait(timeout) == 0
    except subprocess.TimeoutExpired:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except OSError:
            pass
        p.wait()
        return False


def copy_repo(repo, files, dst):
    for rel in files:
        a, b = os.path.join(repo, rel), os.path.join(dst, rel)
        if os.path.isfile(a) or os.path.islink(a):
            os.makedirs(os.path.dirname(b), exist_ok=True)
            shutil.copy2(a, b, follow_symlinks=False)
    for dirpath in {""} | {os.path.dirname(f) for f in files if f.endswith("package.json")}:
        nm = os.path.join(repo, dirpath, "node_modules")
        if os.path.isdir(nm):  # ติดตั้งไว้ในของจริง ใช้ร่วมกันแบบ symlink
            os.symlink(nm, os.path.join(dst, dirpath, "node_modules"))


class Lab:
    """สำเนาของ repo หลายชุด รันเทสต์ขนานกันได้"""

    def __init__(self, repo, files, workers, budget):
        self.repo, self.files = repo, files
        self.workers = workers
        self.deadline = time.monotonic() + budget
        self.runner = Runner(repo)
        self.tmp = tempfile.mkdtemp(prefix="graph-review-")
        self.local = threading.local()
        self.lock = threading.Lock()
        self.count = 0
        self.took = {}
        self.red = {}   # ไฟล์เทสต์ที่ล้มอยู่ก่อน → ชื่อข้อที่ล้ม (ข้ออื่นในไฟล์ยังใช้ตัดสินได้)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def left(self):
        return self.deadline - time.monotonic()

    def copy(self):
        if not hasattr(self.local, "dir"):
            with self.lock:
                self.count += 1
                self.local.dir = os.path.join(self.tmp, str(self.count))
            os.makedirs(self.local.dir)
            copy_repo(self.repo, self.files, self.local.dir)
        return self.local.dir

    def passes(self, tests, edit=None):
        """เทสต์ทุกไฟล์ยังผ่าน (ไฟล์ที่ล้มอยู่ก่อน = ไม่มีข้อที่ล้มเพิ่ม)"""
        def check(d):
            limit = max(MIN_TIMEOUT, 5 * sum(self.took.get(t, 2) for t in tests))
            clean = [t for t in tests if t not in self.red]
            return all(run_cmd(argv, env, d, limit) for argv, env in self.runner.commands(clean)) and \
                all((now := self._failures(d, t, limit)) is not None and now <= self.red[t] for t in tests if t in self.red)
        return self._with(edit, check)

    def _failures(self, d, test, limit=60):
        """ชื่อข้อที่ล้มในไฟล์เทสต์ · None = ล้มแบบอ่านชื่อไม่ได้หรือค้าง"""
        names = set()
        for argv, env in self.runner.commands([test], every=True):
            with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace", dir=self.tmp) as log:
                ok = run_cmd(argv, env, d, limit, log)
                log.seek(0)
                got = {next(filter(None, m)).strip() for m in FAILED.findall(log.read())}
            if not ok and not got:
                return None
            names |= got
        return names

    def _with(self, edit, check):
        """ใส่ edit=(ไฟล์, เนื้อหา) ในสำเนา รัน check แล้วคืนของเดิม"""
        d = self.copy()
        if edit:
            path = os.path.join(d, edit[0])
            with open(path, "rb") as fh:
                old = fh.read()
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(edit[1])
        try:
            return check(d)
        finally:
            if edit:
                with open(path, "wb") as fh:
                    fh.write(old)

    def baseline(self, tests):
        """เทสต์ที่ผ่านอยู่แล้วบนสำเนา — ตัวที่ไม่ผ่านตั้งแต่ต้นใช้ตัดสินอะไรไม่ได้"""
        def one(t):
            if self.runner.kind(t) is None or self.left() <= 0:
                return t, None
            a = time.monotonic()
            ok = self.passes([t])
            self.took[t] = time.monotonic() - a
            if not ok:
                names = self._with(None, lambda d: self._failures(d, t))
                if names and not {n for n in names if t.split("/")[-1] in n and "::" not in n}:
                    self.red[t], ok = names, True
            return t, ok
        with ThreadPoolExecutor(self.workers) as ex:
            return dict(ex.map(one, tests))


MIN_TIMEOUT = 10  # วินาที — บั๊กที่ทำให้วนไม่จบนับว่าเทสต์จับได้
NEAR = 3  # รอบแรกรันเทสต์ที่ใกล้สุดก่อน ส่วนใหญ่จับได้ตั้งแต่รอบนี้


def spread(items, cap):
    """เลือก cap ตัวแบบกระจาย: ตัวแรง (strong) ก่อน วนทีละฟังก์ชัน ไม่ให้ฟังก์ชันยาวกินโควตาหมด"""
    out = []
    for strong in (True, False):
        groups = {}
        for it in items:
            if it["strong"] is strong:
                groups.setdefault((it["file"], it["symbol"]), []).append(it)
        for g in groups.values():  # เก็บหัว-ท้ายสลับกัน จะได้กระจายทั้งฟังก์ชันเมื่อโควตาไม่พอ
            g.sort(key=lambda x: x["line"])
            g[:] = g[::2] + g[1::2]
        while any(groups.values()):
            for g in groups.values():
                if g:
                    out.append(g.pop(0))
    return out[:cap]


def run(repo, files, items, workers=None, budget=60, cap=80):
    """items: [{"file","line","what","src","strong","symbol","tests":[ไฟล์เทสต์ ใกล้สุดก่อน]}]
    คืนสรุป: survived/killed/skipped + เทสต์ที่ใช้ไม่ได้"""
    workers = workers or max(1, min(4, (os.cpu_count() or 2)))
    chosen = spread(items, cap)
    out = {"total": len(items), "chosen": len(chosen), "killed": 0, "survived": [], "not_run": 0, "no_green_test": 0,
           "red_tests": [], "unknown_tests": [], "seconds": 0, "tried": {}, "partly_red": {}}
    if not chosen:
        return out
    began = time.monotonic()
    with Lab(repo, files, workers, budget) as lab:
        need = sorted({t for it in chosen for t in it["tests"]})
        base = lab.baseline(need)
        out["red_tests"] = [t for t in need if base[t] is False]
        out["partly_red"] = {t: sorted(n) for t, n in sorted(lab.red.items())}
        out["unknown_tests"] = [t for t in need if base[t] is None]

        def one(it):
            tests = [t for t in it["tests"] if base[t]]
            if not tests:
                return "no_green_test"
            if lab.left() <= 0:
                return "not_run"
            edit = (it["file"], it["src"])
            for part in (tests[:NEAR], tests[NEAR:]):
                if part and not lab.passes(part, edit):
                    return "killed"
            return "survived"

        with ThreadPoolExecutor(workers) as ex:
            for it, verdict in zip(chosen, ex.map(one, chosen)):
                if verdict in ("killed", "survived"):
                    where = f"{it['file']}::{it['symbol']}"
                    out["tried"][where] = out["tried"].get(where, 0) + 1
                if verdict == "survived":
                    out["survived"].append({k: v for k, v in it.items() if k != "src"})
                else:
                    out[verdict] += 1
    out["seconds"] = round(time.monotonic() - began, 1)
    return out
