"""Plants small bugs one at a time in the lines just changed and checks whether the tests notice (mutation testing of the changed part only)

Works only on a copy in a temp folder, never the working tree · the graph says which tests reach each point, so only those run
A bug that "survives" (every test file that reaches it still passes) = no test covers that behaviour · used by check_change.py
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

from jslex import TEST_FILE, js_blank

JS = (".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".mts", ".cts")


# ───────────────────────── make bugs ─────────────────────────
# Returns [{"line", "what", "strong", "src"}] · strong=False is the < ↔ <= boundary, which rarely matters for floats

def _mutant(line, what, src, strong=True):
    return {"line": line, "what": what, "src": src, "strong": strong}


def _in(lines, a, b=None):
    return lines is None or any(x in lines for x in range(a, (b or a) + 1))


PY_CMP = {ast.Lt: ("<", "<=", False), ast.LtE: ("<=", "<", False), ast.Gt: (">", ">=", False), ast.GtE: (">=", ">", False),
          ast.Eq: ("==", "!=", True), ast.NotEq: ("!=", "==", True), ast.In: ("in", "not in", True),
          ast.NotIn: ("not in", "in", True), ast.Is: ("is", "is not", True), ast.IsNot: ("is not", "is", True)}
PY_BIN = {ast.Add: ("+", "-"), ast.Sub: ("-", "+"), ast.Mult: ("*", "/"), ast.Div: ("/", "*")}


def python_mutants(src, lines):
    """lines: set of changed lines, or None = whole file"""
    raw = src.encode("utf-8")
    starts = [0]
    for ln in raw.splitlines(keepends=True):
        starts.append(starts[-1] + len(ln))

    def span(n):
        return starts[n.lineno - 1] + n.col_offset, starts[n.end_lineno - 1] + n.end_col_offset

    def swap(a, b, new):
        return (raw[:a] + new.encode("utf-8") + raw[b:]).decode("utf-8")

    def between(left, right, old, new):
        """Swap the operator between two expressions (parentheses or a line break may sit between)"""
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
            add(n.test, "negate condition", swap(a, b, f"(not ({raw[a:b].decode('utf-8')}))"))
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
                add(n, "return value → None", swap(a, b, "None"))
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
                        continue  # string concatenation, not addition
                    if jsx and _jsx_text(code, a):
                        continue
                    out.append(_mutant(i, f"{m.group()} → {new}", src[:a] + new + src[b:], strong))
            for m in JS_IF.finditer(text):
                a = pos + m.end() - 1
                b = _close(code, a)
                if b:
                    out.append(_mutant(i, "negate condition", src[:a] + "(!" + src[a:b] + ")" + src[b:]))
        pos += len(text) + 1
    return out


def _jsx_text(code, i):
    """Is this position on-screen text (<b>Margin Call / Stop Out</b>) — scanning back meets a tag end or } before any code punctuation"""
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


# ───────────────────────── run tests ─────────────────────────

class Runner:
    """Knows what runs each test file · returns commands to run from the copy's root"""

    def __init__(self, repo, files=()):
        self.repo = repo
        self.py_roots = _python_roots(files)
        self.files, self.started = files, None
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
        """pytest · unittest · node · vitest · jest · None (unknown)"""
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
        for k, mark in (("vitest", r"""["']vitest["']"""), ("jest", r"""["']@jest/globals["']""")):
            if re.search(mark, src) or k in self.deps:
                return k if self._bin(rel, k) else None
        for k in ("vitest", "jest"):  # monorepo: the runner lives in a sub-package
            if self._bin(rel, k):
                return k
        if not rel.endswith((".mjs", ".cjs", ".js")) or self._started_by_a_test(rel):
            return None
        return "node"  # self-asserting script

    def _started_by_a_test(self, rel):
        """A helper another test starts via subprocess (it waits on stdin) is not a test — run alone it hangs"""
        if self.started is None:
            self.started = {}
            for f in self.files:
                if TEST_FILE.search(f):
                    try:
                        with open(os.path.join(self.repo, f), encoding="utf-8", errors="replace") as fh:
                            text = fh.read()
                    except OSError:
                        continue
                    for m in re.finditer(r"""["'`](?:[^"'`\n]*/)?([\w.-]+\.[cm]?js)["'`]""", text):
                        self.started.setdefault(m.group(1), set()).add(f)
        return bool(self.started.get(os.path.basename(rel), set()) - {rel})

    def _bin(self, rel, name):
        """Nearest folder above the test file with vitest/jest installed → (folder,) or None"""
        d = os.path.dirname(rel)
        while True:
            if os.path.exists(os.path.join(self.repo, d, "node_modules", ".bin", name)):
                return (d,)
            if not d:
                return None
            d = os.path.dirname(d)

    def commands(self, rels, every=False):
        """Groups test files by runner → [(argv, env, folder to run in)] · every=True does not stop at the first failure"""
        groups = {}
        for rel in rels:
            k = self.kind(rel)
            where = os.path.dirname(rel) if k == "unittest" else self._bin(rel, k)[0] if k in ("vitest", "jest") else ""
            groups.setdefault((k, where), []).append(rel)
        out = []
        for (k, folder), files in groups.items():
            env, cwd = {}, ""
            if k == "unittest":
                package = os.path.exists(os.path.join(self.repo, folder, "__init__.py"))
                names = [f[:-3].replace("/", ".") if package else os.path.basename(f)[:-3] for f in files]
                argv = [self.python, "-m", "unittest", *([] if every else ["-f"]), *names]
                env["PYTHONPATH"] = os.pathsep.join([".", folder or ".", *self.py_roots])
            elif k == "pytest":
                argv = [self.python, "-m", "pytest", "-q", *([] if every else ["-x"]), "-p", "no:cacheprovider", *files]
                # code must come from the copy, not a locally pip-installed (-e) one
                env["PYTHONPATH"] = os.pathsep.join([".", *self.py_roots])
            elif k == "node":
                argv = ["node", "--test", *files]
            elif k in ("vitest", "jest"):
                cwd = folder
                names = [os.path.relpath(f, folder or ".") for f in files]
                argv = [os.path.join("node_modules", ".bin", k)]
                argv += ["run", "--coverage.enabled=false"] if k == "vitest" else ["--coverage=false", "--runTestsByPath"]
                argv += [] if every else ["--bail=1"]
                argv += names
            else:
                continue
            out.append((argv, env, cwd))
        return out


def _python_roots(files):
    """Folders holding the outermost packages (src/ etc.), shallowest first"""
    inits = {os.path.dirname(f) for f in files if f.endswith("/__init__.py")}
    roots = {os.path.dirname(d) for d in inits if os.path.dirname(d) not in inits}
    return sorted((r for r in roots if r and not re.search(r"(^|/)(tests?|fixtures|examples?|docs)(/|$)", r)),
                  key=lambda r: (r.count("/"), r))


FAILED = re.compile(r"^(?:(?:FAIL|ERROR): (.+)|(?:FAILED|ERROR) (\S+::\S+).*|\s*✖ (.+?)(?: \([\d.]+m?s\))?|\s*not ok \d+ - (.+)"
                    r"|\s*FAIL\s+(\S+ > .+)|\s+● (.+ › .+))$", re.M)


def run_cmd(argv, env, cwd, timeout, log=None, sub=""):
    """True = passed · False = failed or timed out (kills the whole process group) · log = file capturing output, to read failing test names"""
    tmp = cwd + "-tmp"  # the tests' temp files stay inside the lab, removed with it at the end
    os.makedirs(tmp, exist_ok=True)
    full = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", CI="1", TMPDIR=tmp, NO_COLOR="1", **env)
    full.pop("FORCE_COLOR", None)
    if env.get("PYTHONPATH"):
        paths = [os.path.join(cwd, p) for p in env["PYTHONPATH"].split(os.pathsep)]
        full["PYTHONPATH"] = os.pathsep.join(paths + ([os.environ["PYTHONPATH"]] if os.environ.get("PYTHONPATH") else []))
    try:
        p = subprocess.Popen(argv, cwd=os.path.join(cwd, sub), env=full, stdin=subprocess.DEVNULL, stdout=log or subprocess.DEVNULL,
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
        if os.path.isdir(nm):  # real packages are shared one by one · the folder itself belongs to the copy, so vitest/babel caches stay out of the real one
            mine = os.path.join(dst, dirpath, "node_modules")
            os.makedirs(mine, exist_ok=True)
            for name in os.listdir(nm):
                if name not in (".vite", ".vite-temp", ".vitest", ".vitest-cache", ".cache"):
                    os.symlink(os.path.join(nm, name), os.path.join(mine, name))


class Lab:
    """Several copies of the repo, so tests can run in parallel"""

    def __init__(self, repo, files, workers, budget):
        self.repo, self.files = repo, files
        self.workers = workers
        self.deadline = time.monotonic() + budget
        self.runner = Runner(repo, files)
        self.tmp = tempfile.mkdtemp(prefix="graph-review-")
        self.local = threading.local()
        self.lock = threading.Lock()
        self.count = 0
        self.took = {}
        self.red = {}   # test files already failing → names of the failing tests (the file's other tests still count)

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

    def passes(self, tests, edit=None, limit=None):
        """Every test file still passes (already-failing file = no additional failures)"""
        limit = limit or max(MIN_TIMEOUT, 5 * sum(self.took.get(t, 2) for t in tests))

        def check(d):
            clean = [t for t in tests if t not in self.red]
            return all(run_cmd(argv, env, d, limit, sub=sub) for argv, env, sub in self.runner.commands(clean)) and \
                all((now := self._failures(d, t, limit)) is not None and now <= self.red[t] for t in tests if t in self.red)
        return self._with(edit, check)

    def _failures(self, d, test, limit=60):
        """Names of the failing tests in a test file · None = failed with unreadable names, or hung"""
        names = set()
        for argv, env, sub in self.runner.commands([test], every=True):
            with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace", dir=self.tmp) as log:
                ok = run_cmd(argv, env, d, limit, log, sub)
                log.seek(0)
                got = {next(filter(None, m)).strip() for m in FAILED.findall(log.read())}
            if not ok and not got:
                return None
            names |= got
        return names

    def _with(self, edit, check):
        """Applies edit=(file, content) in the copy, runs check, then restores the original"""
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
        """Tests already passing on the copy: True usable · False already failing · None unknown how to run, or too slow for the time available"""
        slow = max(1, min(20, self.left() / 3))

        def one(t):
            if self.runner.kind(t) is None or self.left() <= 0:
                return t, None
            a = time.monotonic()
            ok = self.passes([t], limit=slow)
            self.took[t] = time.monotonic() - a
            if not ok and self.took[t] >= slow:
                return t, None
            if not ok:
                names = self._with(None, lambda d: self._failures(d, t, slow))
                if names and not {n for n in names if t.split("/")[-1] in n and "::" not in n}:
                    self.red[t], ok = names, True
            return t, ok
        with ThreadPoolExecutor(self.workers) as ex:
            return dict(ex.map(one, tests))


MIN_TIMEOUT = 10  # seconds — a bug causing an endless loop counts as caught by tests
NEAR = 3  # the first round runs the nearest tests; most bugs are caught here


def spread(items):
    """Round-robin over functions so a long one cannot use up the time · one point per line first, then second points on the same line · < vs <= last"""
    seen, tiers = set(), {}
    for it in sorted(items, key=lambda x: (x["file"], x["line"])):
        key = (it["file"], it["line"])
        tier = (not it["strong"], key in seen)
        if it["strong"]:
            seen.add(key)
        tiers.setdefault(tier, {}).setdefault((it["file"], it["symbol"]), []).append(it)
    out = []
    for _, groups in sorted(tiers.items(), key=lambda kv: kv[0]):
        order = [g[::2] + g[1::2] for g in groups.values()]  # interleave so picks spread over the whole function
        while any(order):
            out += [g.pop(0) for g in order if g]
    return out


class Picker:
    """Picks the next point to try, since a big change cannot be fully tried in the time available

    calculation code : screens (.tsx/.jsx) = 3 : 1
    calculation code — a function where a bug already survived is tried further first, because gaps cluster
    screens — cycle through every function, since usually the whole function is untested and digging deeper gives the same answer
    Measured on 2 changes with fully known answers (339 and 305 points): trying 80 points found 18 calculation lines no test covers, vs 13 for plain round-robin
    """
    ENOUGH = 3  # this many tried and all survived = no test covers the whole function; look elsewhere first

    def __init__(self, items):
        screen = [it["file"].endswith((".tsx", ".jsx")) for it in items]
        self.calc = spread([it for it, s in zip(items, screen) if not s])
        self.screen = spread([it for it, s in zip(items, screen) if s])
        self.turn, self.stat, self.hit = 0, {}, set()

    def next(self):
        self.turn += 1
        if self.screen and (self.turn % 4 == 0 or not self.calc):
            return self.screen.pop(0)
        if not self.calc:
            return None
        return self.calc.pop(max(range(len(self.calc)), key=lambda k: (self._score(self.calc[k]), -k)))

    def _score(self, it):
        alive, tried = self.stat.get((it["file"], it["symbol"]), (0, 0))
        return round((alive + 0.3) / (tried + 1) - (3 if tried >= self.ENOUGH and alive == tried else 0)
                     - (0.6 if (it["file"], it["line"]) in self.hit else 0) - (0 if it["strong"] else 1), 6)

    def report(self, it, survived):
        key = (it["file"], it["symbol"])
        alive, tried = self.stat.get(key, (0, 0))
        self.stat[key] = (alive + survived, tried + 1)
        if survived:
            self.hit.add((it["file"], it["line"]))


def run(repo, files, items, workers=None, budget=60, cap=400):
    """items: [{"file","line","what","src","strong","symbol","tests":[test files, nearest first]}]
    Tries in Picker order until cap is reached or time runs out · returns a summary of survived/killed/not_run + the tests and files that could not be used to judge"""
    workers = workers or max(1, min(4, (os.cpu_count() or 2)))
    out = {"total": len(items), "killed": 0, "survived": [], "not_run": 0, "no_green_test": 0,
           "red_tests": [], "unknown_tests": [], "seconds": 0, "tried": {}, "partly_red": {}, "not_loaded": {}}
    if not items or budget <= 0:
        return dict(out, not_run=len(items))
    began = time.monotonic()
    with Lab(repo, files, workers, budget) as lab:
        need = sorted({t for it in items for t in it["tests"]})
        base = lab.baseline(need)
        out["red_tests"] = [t for t in need if base[t] is False]
        out["partly_red"] = {t: sorted(n) for t, n in sorted(lab.red.items())}
        out["unknown_tests"] = [t for t in need if base[t] is None]
        green = {}  # file → all usable tests of that file
        for it in items:
            green.setdefault(it["file"], {}).update((t, 1) for t in it["tests"] if base[t])
        locks, loads = {f: threading.Lock() for f in green}, {}

        def survives(tests, edit):
            return all(lab.passes(part, edit) for part in (tests[:NEAR], tests[NEAR:]) if part)

        def loaded(rel):
            """Breaking the whole file while tests still pass = the tests never load this file; every bug would "survive" meaninglessly"""
            with locks[rel]:
                if rel not in loads:
                    loads[rel] = not survives(list(green[rel]), (rel, ")]} graph-review\n"))
                return loads[rel]

        def one(it):
            tests = [t for t in it["tests"] if base[t]]
            if not tests:
                return "no_green_test"
            if not loaded(it["file"]):
                return "not_loaded"
            return "survived" if survives(tests, (it["file"], it["src"])) else "killed"

        picker, lock, verdicts, runs = Picker(items), threading.Lock(), [], [0]

        def work():
            while lab.left() > 0:
                with lock:
                    it = picker.next() if runs[0] < cap else None
                if it is None:
                    return
                verdict = one(it)
                with lock:
                    verdicts.append((it, verdict))
                    if verdict in ("killed", "survived"):
                        runs[0] += 1
                        picker.report(it, verdict == "survived")

        with ThreadPoolExecutor(workers) as ex:
            for f in [ex.submit(work) for _ in range(workers)]:
                f.result()
    for it, verdict in sorted(verdicts, key=lambda v: (v[0]["file"], v[0]["line"], v[0]["what"])):
        if verdict in ("killed", "survived"):
            where = f"{it['file']}::{it['symbol']}"
            out["tried"][where] = out["tried"].get(where, 0) + 1
        if verdict == "survived":
            out["survived"].append({k: v for k, v in it.items() if k != "src"})
        elif verdict == "not_loaded":
            out["not_loaded"].setdefault(it["file"], []).append(it["line"])
        else:
            out[verdict] += 1
    done = {id(it) for it, _ in verdicts}
    out["not_run"] = sum(id(it) not in done and it["file"] not in out["not_loaded"] for it in items)
    out["seconds"] = round(time.monotonic() - began, 1)
    return out
