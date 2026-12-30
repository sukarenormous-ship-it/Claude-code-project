"""Tests for the code checks — the mock repo in fixtures/code has a fault planted for every check

    python3 -m unittest discover -s <skill>/tests
"""

import ast
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "code")

# Fake file edit times (instead of git) — make_data.py edited after data.json → data.json stale (reported at the
# root cause with downstream report.py and page data.html) · static.json hand-edited after page static.html → page stale
CLOCK = {
    "scripts/make_data.py": 200, "out/data.json": 100,
    "scripts/report.py": 50, "out/report.json": 150,
    "pages/data.html": 90,
    "out/static.json": 120, "pages/static.html": 110,
}

EXPECTED = {
    "C1|pkg/core.py,pkg/helpers.py": "warn",
    "C1|pkg/lazy_a.py,pkg/lazy_b.py": "info",
    "C2|pkg/core.py::dead_alone": "warn",
    "C2|pkg/core.py::dead_head": "warn",
    "C2|pkg/core.py::dead_tail": "warn",
    "C2|pkg/core.py::by_name": "info",
    "C2|pkg/core.py::Widget.forgotten": "info",
    "C2|pkg/core.py::tested_only": "info",
    "C2|web/lib.js::Lib.secret": "warn",
    "C2|web/lib.js::Lib.unusedApi": "info",
    "C3|pkg/core.py::tangled": "warn",
    "C4|pkg/core.py::twin_a,pkg/helpers.py::twin_b": "warn",
    "C5|helper": "warn",
    "C6|web/index.html|web/app.js::App.early|web/later.js::Later.compute": "error",
    "C6|web/app.js::App.start|Lib.missing": "error",
    "P1|scripts/loop_a.py,scripts/loop_b.py": "error",
    "P2|scripts/make_data.py|raw/input.csv": "warn",
    "P3|out/data.json": "warn",
    "P3|pages/static.html|out/static.json": "warn",
    "P4|out/report.json": "info",
}


def load_fixture():
    cfg = ec.load_code_config(os.path.join(FIXTURE, "graph-review.json"))
    graph = ec.build(cfg)
    return cfg, graph, ac.CodeAnalyzer(graph, cfg, history=CLOCK.get)


class PlantedFaults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg, cls.graph, cls.an = load_fixture()
        cls.findings = cls.an.run()
        cls.got = {f["key"]: f["severity"] for f in cls.findings}

    def test_exact_findings(self):
        missing = {k: v for k, v in EXPECTED.items() if k not in self.got}
        extra = {k: v for k, v in self.got.items() if k not in EXPECTED}
        wrong = {k: (self.got[k], v) for k, v in EXPECTED.items() if k in self.got and self.got[k] != v}
        self.assertEqual((missing, extra, wrong), ({}, {}, {}),
                         "missing / extra / wrong severity (got, expected)")

    def test_no_false_dead_code(self):
        dead = {k.split("|")[1] for k in self.got if k.startswith("C2|")}
        for alive in ("pkg/core.py::used", "pkg/core.py::twin_a", "pkg/helpers.py::twin_b",
                      "pkg/core.py::Widget.render", "pkg/core.py::Widget.__init__", "pkg/lazy_b.py::back",
                      "web/lib.js::Lib.square", "web/lib.js::Lib.init", "web/later.js::Later.compute",
                      "web/lib.js::helper", "web/app.js::App.start"):
            self.assertNotIn(alive, dead)

    def test_name_in_string_is_not_a_call(self):
        callers = self.an.radj.get("sym:web/lib.js::Lib.secret", set())
        self.assertEqual(callers, set(), "the name secret() in a string in app.js must not count as a call")

    def test_run_order(self):
        self.assertIsNone(self.an.run_order(), "the loop_a ⇄ loop_b cycle means there must be no run order")
        order = self.an._order_even_with_cycles()
        self.assertLess(order.index("scripts/make_data.py"), order.index("scripts/report.py"))

    def test_self_update_is_not_a_cycle(self):
        """A script that reads its own previous output (e.g. --check) then overwrites it = in-place update, not a cycle"""
        g = ec.CodeGraph(self.cfg)
        g.node("mod:s.py", kind="module", lang="py", file="s.py", line=1)
        g.node("file:o.json", kind="file", file="o.json", glob=False)
        g.edge("mod:s.py", "file:o.json", "writes", line=9)
        g.edge("file:o.json", "mod:s.py", "reads", line=5)
        an = ac.CodeAnalyzer(g, self.cfg, history={"s.py": 1, "o.json": 2}.get)
        self.assertEqual(an.updates, {"s.py": ["o.json"]})
        self.assertEqual(an.script_graph, {"s.py": set()})
        self.assertEqual([f["key"] for f in an.run({"P1", "P3"})], [])


class Staleness(unittest.TestCase):
    """P3: reported at the root cause · verification stamps · content comparison ignoring comments"""

    def run_p3(self, verified=None, blobs=None):
        cfg = ec.load_code_config(os.path.join(FIXTURE, "graph-review.json"))
        cfg["pipeline"] = dict(cfg["pipeline"], verified=verified or [])
        an = ac.CodeAnalyzer(ec.build(cfg), cfg, history=ac.TimeHistory(CLOCK.get, blobs or {}))
        return {f["key"]: f for f in an.run({"P3"})}

    def test_root_cause_carries_downstream(self):
        got = self.run_p3()
        root = got["P3|out/data.json"]["evidence"]
        self.assertEqual(root["downstream"], ["scripts/report.py"])
        self.assertEqual(root["outputs"], ["out/report.json"])
        self.assertEqual(root["pages"], ["pages/data.html"])
        self.assertNotIn("P3|out/report.json", got, "downstream is folded into the root cause, not split into separate findings")

    def test_stamp_with_matching_blob_clears(self):
        stamp = [{"output": "out/data.json", "input": "scripts/make_data.py", "blob": "b1", "reason": "--check passed"}]
        got = self.run_p3(stamp, {"scripts/make_data.py": "b1"})
        self.assertNotIn("P3|out/data.json", got)
        self.assertNotIn("P3|verified|out/data.json|scripts/make_data.py", got)

    def test_stamp_expires_when_input_changes_again(self):
        stamp = [{"output": "out/data.json", "input": "scripts/make_data.py", "blob": "b1", "reason": "--check passed"}]
        got = self.run_p3(stamp, {"scripts/make_data.py": "b2"})
        self.assertIn("earlier input version", got["P3|out/data.json"]["message"])
        self.assertEqual(got["P3|verified|out/data.json|scripts/make_data.py"]["severity"], "info")

    def test_normalize_ignores_comments_and_docstrings(self):
        a = b'def f(x):\n    """doc"""\n    return x + 1  # c\n'
        b = b'# header\ndef f(x):\n    return x + 1\n'
        c = b'def f(x):\n    return x + 2\n'
        self.assertEqual(ac.normalize("a.py", a), ac.normalize("a.py", b))
        self.assertNotEqual(ac.normalize("a.py", b), ac.normalize("a.py", c))
        self.assertNotEqual(ac.normalize("a.json", b"{}"), ac.normalize("a.json", b"{ }"))

    def test_git_history_compares_content(self):
        with tempfile.TemporaryDirectory() as repo:
            def git(*args):
                subprocess.run(["git", "-C", repo, "-c", "user.name=t", "-c", "user.email=t@t", *args],
                               check=True, capture_output=True)

            def write(rel, text):
                with open(os.path.join(repo, rel), "w") as fh:
                    fh.write(text)

            git("init", "-q")
            write("gen.py", "def main():\n    return 1\n")
            write("out.json", "1")
            git("add", ".")
            git("commit", "-q", "-m", "a")
            os.utime(os.path.join(repo, "gen.py"), (2e9, 2e9))  # make the file definitely newer than the commit
            write("gen.py", "# comment-only edit\ndef main():\n    return 1\n")
            os.utime(os.path.join(repo, "gen.py"), (2e9, 2e9))
            self.assertFalse(ac.GitHistory(repo).changed_since("gen.py", "out.json"))
            write("gen.py", "def main():\n    return 2\n")
            os.utime(os.path.join(repo, "gen.py"), (2e9, 2e9))
            h = ac.GitHistory(repo)
            self.assertTrue(h.changed_since("gen.py", "out.json"))
            self.assertTrue(h.blob("gen.py"))


class Impact(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg, cls.graph, cls.an = load_fixture()

    def node_line(self, sid):
        n = self.graph.nodes[sid]
        return n["line"], n["end"]

    def test_function_change_reaches_twin_callers_and_tests(self):
        a, b = self.node_line("sym:pkg/helpers.py::twin_b")
        (it,) = self.an.impact({"pkg/helpers.py": [(a + 2, a + 3)]})
        self.assertEqual(it["symbols"], ["sym:pkg/helpers.py::twin_b"])
        self.assertIn("sym:pkg/core.py::twin_a", it["twins"])
        self.assertIn("sym:pkg/core.py::used", it["callers"])
        self.assertIn("mod:pkg/core.py", it["entry"])

    def test_tests_that_reach_changed_code(self):
        a, _ = self.node_line("sym:pkg/core.py::tested_only")
        (it,) = self.an.impact({"pkg/core.py": [(a, a)]})
        self.assertIn("sym:tests/test_pkg.py::CoreTest.test_tested_only", it["tests"])

    def test_script_change_flows_to_files_and_pages(self):
        (it,) = self.an.impact({"scripts/make_data.py": []})
        self.assertEqual(it["outputs"], ["out/data.json", "out/report.json"])
        self.assertEqual(it["downstream"], ["scripts/report.py"])
        self.assertEqual(it["pages"], ["pages/data.html"])

    def test_js_change_reaches_page(self):
        a, _ = self.node_line("sym:web/lib.js::Lib.square")
        (it,) = self.an.impact({"web/lib.js": [(a, a)]})
        self.assertIn("sym:web/lib.js::Lib.init", it["callers"])
        self.assertIn("sym:web/app.js::App.start", it["transitive"])
        self.assertIn("mod:web/index.html", it["entry"])


class Python(unittest.TestCase):
    def fn(self, src):
        return ast.parse(src).body[0]

    def test_cyclomatic(self):
        self.assertEqual(ec.cyclomatic(self.fn("def f():\n    return 1")), 1)
        src = "def f(x):\n    if x and y:\n        return 1\n    for i in x:\n        pass\n    return [a for a in x if a]"
        # 1 + if + and + for + comprehension(1) + condition in the comprehension(1)
        self.assertEqual(ec.cyclomatic(self.fn(src)), 6)

    def test_nested_function_counted_separately(self):
        src = "def f(x):\n    def g(y):\n        if y:\n            return 1\n    return g"
        self.assertEqual(ec.cyclomatic(self.fn(src)), 1)

    def test_fingerprint_ignores_names_and_docstring(self):
        a = self.fn("def a(xs):\n    '''doc'''\n    t = 0\n    for x in xs:\n        t += x\n    return t")
        b = self.fn("def b(items):\n    acc = 0\n    for i in items:\n        acc += i\n    return acc")
        c = self.fn("def c(items):\n    acc = 0\n    for i in items:\n        acc -= i\n    return acc")
        self.assertEqual(ec.fingerprint(a)[0], ec.fingerprint(b)[0])
        self.assertNotEqual(ec.fingerprint(b)[0], ec.fingerprint(c)[0])

    def test_fold_paths(self):
        px = ec.PythonExtractor.__new__(ec.PythonExtractor)
        env = {"__file__": "/r/tools/x.py"}
        root = px._fold(ast.parse("os.path.dirname(os.path.dirname(os.path.abspath(__file__)))").body[0].value, env)
        self.assertEqual(root, "/r")
        env["ROOT"] = root
        out = px._fold(ast.parse('os.path.join(ROOT, "docs", "a.json")').body[0].value, env)
        self.assertEqual(out, "/r/docs/a.json")
        self.assertEqual(px._fold(ast.parse('os.environ.get("DATA", "x")').body[0].value, env), ("env", "DATA"))
        self.assertIsNone(px._fold(ast.parse("os.path.join(ROOT, name)").body[0].value, env))


class JavaScript(unittest.TestCase):
    def test_blank_strings_comments_regex(self):
        src = 'a("x(y)"); // c()\nb(/re(g)/); /* d() */ e(`t ${f(1)} u`)'
        code, strings = ec.js_blank(src)
        self.assertEqual(len(code), len(src))
        for gone in ("x(y)", "c()", "re(g)", "d()", " u"):
            self.assertNotIn(gone, code)
        for kept in ("a(", "b(", "e(", "f(1)"):
            self.assertIn(kept, code)
        self.assertIn("x(y)", strings)

    def test_division_is_not_regex(self):
        code, _ = ec.js_blank("x = a / b; y = c / d;")
        self.assertIn("b;", code)

    def test_stmt_end(self):
        code = "const a = {\n  b: 1,\n}\nconst c = 2;"
        end = ec.js_stmt_end(code, len("const a ="))
        self.assertEqual(code[:end].rstrip(), "const a = {\n  b: 1,\n}")

    def test_exports(self):
        _, graph, _ = load_fixture()
        lib = graph.nodes["sym:web/lib.js::Lib.unusedApi"]
        self.assertTrue(lib.get("exported"))
        self.assertNotIn("sym:web/lib.js::Lib.VERSION", graph.nodes, "VERSION: '1.0' is a value, not a function")
        self.assertEqual(graph.js_order["web/index.html"],
                         ["mod:web/lib.js", "mod:web/app.js", "mod:web/later.js"])


class PathlibSysPath(unittest.TestCase):
    """Tests that extend sys.path via pathlib must count as reaching the module they import (seen in a real repo written this way throughout)"""

    def test_test_reaches_module(self):
        import tempfile
        for expr in ("Path(__file__).resolve().parent.parent/'pub'", "Path(__file__).resolve().parents[1] / 'pub'"):
            with tempfile.TemporaryDirectory() as tmp:
                for rel, text in {"pub/tool.py": "def f():\n    return 1\n",
                                  "tests/test_tool.py": "import sys, unittest\nfrom pathlib import Path\n"
                                                        f"sys.path.insert(0, str({expr}))\nimport tool as T\n\n\n"
                                                        "class A(unittest.TestCase):\n    def test_f(self):\n        T.f()\n"}.items():
                    os.makedirs(os.path.join(tmp, os.path.dirname(rel)), exist_ok=True)
                    with open(os.path.join(tmp, rel), "w", encoding="utf-8") as fh:
                        fh.write(text)
                cfg = ec.load_code_config(roots=[tmp])
                cfg["_repo"] = tmp
                an = ac.CodeAnalyzer(ec.build(cfg), cfg, history=lambda rel: None)
                self.assertTrue(an.impact({"pub/tool.py": [(1, 2)]})[0]["tests"], expr)


class Diff(unittest.TestCase):
    def test_parse_diff(self):
        text = ("diff --git a/x.py b/x.py\n--- a/x.py\n+++ b/x.py\n@@ -3,0 +4,2 @@\n+a\n+b\n"
                "@@ -10 +12 @@\n-c\n+d\n--- a/gone.py\n+++ /dev/null\n@@ -1,2 +0,0 @@\n")
        self.assertEqual(ac.parse_diff(text), {"x.py": [(4, 5), (12, 12)]})

    def test_parse_changed(self):
        got = ac.parse_changed(["/r/a.py:3-9", "/r/b.py"], "/r")
        self.assertEqual(got, {"a.py": [(3, 9)], "b.py": []})


if __name__ == "__main__":
    unittest.main()
