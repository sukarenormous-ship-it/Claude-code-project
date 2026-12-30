"""Tests for look.py and check_change.py — a temporary git repo with both Python and JS"""

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import check_change as cc  # noqa: E402
import look  # noqa: E402
import mutate  # noqa: E402

BASE = {
    "fees.py": "def fee(n):\n    return n * 2\n",
    "test_fees.py": "import unittest\nfrom fees import fee\n\n\nclass T(unittest.TestCase):\n    def test_fee(self):\n"
                    "        self.assertEqual(fee(3), 6)\n\n    def test_broken_before(self):\n        self.fail('เดิม')\n",
    "shop.py": "from fees import fee\n\n\ndef total(n):\n    return fee(n) + 1\n",
}
CHANGED = {
    # covered: ordinary customers skip the condition · not covered: the vip=True case, both the condition and the return value
    "fees.py": "def fee(n, vip=False):\n    if vip and n > 10:\n        return 0\n    return n * 2\n",
    "shop.py": "from fees import fee\n\n\ndef total(n):\n    return fee(n) + 2\n",
}


def write(repo, files):
    for rel, text in files.items():
        os.makedirs(os.path.dirname(os.path.join(repo, rel)), exist_ok=True)
        with open(os.path.join(repo, rel), "w", encoding="utf-8") as fh:
            fh.write(text)


def snapshot(repo):
    out = {}
    for f in os.listdir(repo):
        if f.endswith((".py", ".js")):
            with open(os.path.join(repo, f), encoding="utf-8") as fh:
                out[f] = fh.read()
    return out


class Repo(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = os.path.realpath(tmp.name)
        write(self.repo, BASE)
        self.git("init", "-q", "-b", "main")
        self.commit()
        cwd = os.getcwd()
        os.chdir(self.repo)
        self.addCleanup(os.chdir, cwd)

    def git(self, *a):
        subprocess.run(["git", "-C", self.repo, "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True,
                       capture_output=True)

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "x")

    def call(self, main, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(list(argv))
        return code, out.getvalue()


class CheckChange(Repo):
    def check(self, *argv):
        path = os.path.join(self.repo, ".git", "out.json")
        code, text = self.call(cc.main, "--json", path, *argv)
        with open(path, encoding="utf-8") as fh:
            return code, text, json.load(fh)

    def test_finds_the_unprotected_line_only(self):
        write(self.repo, CHANGED)
        before = snapshot(self.repo)
        code, text, data = self.check()
        lines = {(s["file"], s["line"]) for s in data["mutation"]["survived"]}
        self.assertEqual(lines, {("fees.py", 2), ("fees.py", 3)}, text)
        self.assertEqual(data["mutation"]["killed"], 1, "with the condition negated, fee(3) must be wrong")
        self.assertEqual([(u["file"], u["symbol"]) for u in data["untested"]], [("shop.py", "total")])
        self.assertEqual(list(data["mutation"]["partly_red"]), ["test_fees.py"], "an already-failing test must not make the whole file unusable")
        self.assertEqual(snapshot(self.repo), before, "must not touch the real files")
        self.assertEqual(code, 0)

    def test_new_broken_import_is_an_error(self):
        write(self.repo, {"a.js": 'import { gone } from "./b.js"\ngone()\n', "b.js": "export const b = 1\n"})
        code, text, _ = self.check("--no-tests")
        self.assertEqual(code, 1, text)
        self.assertIn("a.js:1", text)

    def test_old_problem_is_not_new(self):
        """An HTML page loads a file built later: already warned about before, so it must not show as newly introduced"""
        write(self.repo, {"site/index.html": '<script src="built.js"></script><script src="own.js"></script>',
                          "site/own.js": "var x = 1;\n", ".gitignore": "site/built.js\n"})
        self.commit()
        write(self.repo, CHANGED)
        code, text, _ = self.check("--no-tests")
        self.assertEqual(code, 0, text)
        self.assertIn("(0) — none found", text)

    def test_base_is_chosen(self):
        self.git("checkout", "-qb", "work")
        write(self.repo, CHANGED)
        self.assertEqual(cc.default_base(self.repo)[0], "HEAD")
        self.commit()
        main = subprocess.run(["git", "-C", self.repo, "rev-parse", "main"], capture_output=True, text=True).stdout.strip()
        self.assertEqual(cc.default_base(self.repo)[0], main, "all committed → the fork point from the main branch")

    def test_tests_in_subfolder_and_package(self):
        """A plain tests/ and a tests/ package both run from the repo root"""
        test = BASE["test_fees.py"].replace("    def test_broken_before(self):\n        self.fail('เดิม')\n", "")
        os.remove("test_fees.py")
        for extra in ({}, {"tests/__init__.py": ""}):
            with self.subTest(package=bool(extra)):
                write(self.repo, {**BASE, "tests/test_fees.py": test, **extra})
                os.remove("test_fees.py")
                self.commit()
                write(self.repo, CHANGED)
                _, text, data = self.check()
                self.assertEqual((data["mutation"]["killed"], data["mutation"]["red_tests"]), (1, []), text)

    def test_src_layout_uses_the_copy(self):
        """Code in src/ must load from the copy even when an installed one has the same name (pointing at the real one)"""
        test = "import unittest\nfrom pk.fees import fee\n\n\nclass T(unittest.TestCase):\n    def test_fee(self):\n        self.assertEqual(fee(3), 6)\n"
        write(self.repo, {"src/pk/__init__.py": "", "src/pk/fees.py": BASE["fees.py"], "tests/test_pk.py": test})
        self.commit()
        write(self.repo, {"src/pk/fees.py": "def fee(n):\n    return 2 * n\n"})
        old = os.environ.get("PYTHONPATH")
        os.environ["PYTHONPATH"] = os.path.join(self.repo, "src")
        self.addCleanup(lambda: os.environ.pop("PYTHONPATH") if old is None else os.environ.update(PYTHONPATH=old))
        _, text, data = self.check()
        self.assertEqual((data["mutation"]["killed"], data["mutation"]["survived"]), (2, []), text)

    def test_file_the_tests_never_run(self):
        """The test imports lazily but never calls it: the graph says it is reached, but the file is never loaded"""
        write(self.repo, {"late.py": "def late(n):\n    return n + 1\n",
                          "test_late.py": "import unittest\n\n\ndef helper():\n    from late import late\n    return late(1)\n\n\n"
                                          "class T(unittest.TestCase):\n    def test_a(self):\n        self.assertTrue(helper)\n"})
        _, text, data = self.check()
        self.assertEqual((list(data["mutation"]["not_loaded"]), data["mutation"]["survived"]), (["late.py"], []), text)
        self.assertIn("no test runs this file", text)

    def test_helper_started_by_a_test_does_not_eat_the_budget(self):
        """A helper in tests/ that waits on stdin hangs when run alone; it must not count as a test"""
        write(self.repo, {"m.js": "export const f = (a) => a\n",
                          "tests/client.js": 'import { f } from "../m.js"\nimport { readFileSync } from "node:fs"\n'
                                             'f(readFileSync(0, "utf8"))\n',
                          "tests/test_run.py": "import subprocess\nsubprocess.run(['node', 'tests/client.js'], input=b'1')\n"})
        runner = mutate.Runner(self.repo, ["m.js", "tests/client.js", "tests/test_run.py", "tests/own.js"])
        self.assertIsNone(runner.kind("tests/client.js"))
        write(self.repo, {"tests/own.js": 'import "../m.js"\n'})
        self.assertEqual(runner.kind("tests/own.js"), "node")

    def test_slow_test_is_left_out(self):
        write(self.repo, {**CHANGED, "test_slow.py": "import time, unittest\nfrom fees import fee\n\n\nclass T(unittest.TestCase):\n"
                                                     "    def test_a(self):\n        time.sleep(30)\n        fee(1)\n"})
        _, text, data = self.check("--budget", "6")
        self.assertEqual(data["mutation"]["unknown_tests"], ["test_slow.py"], text)
        self.assertEqual({s["line"] for s in data["mutation"]["survived"]}, {2, 3}, text)

    def test_endless_loop_is_caught(self):
        write(self.repo, {"fees.py": "def fee(n):\n    i = 0\n    while i < n:\n        i += 1\n    return n * 2\n"})
        self.addCleanup(setattr, mutate, "MIN_TIMEOUT", mutate.MIN_TIMEOUT)
        mutate.MIN_TIMEOUT = 1
        self.addCleanup(setattr, mutate, "mutants_of", mutate.mutants_of)
        mutate.mutants_of = lambda rel, src, lines: [{"line": 3, "what": "loop", "strong": True,
                                                      "src": src.replace("i < n", "True")}] if rel == "fees.py" else []
        _, text, data = self.check()
        self.assertEqual((data["mutation"]["killed"], data["mutation"]["survived"]), (1, []), text)

    def test_deleted_and_test_files_are_not_mutated(self):
        os.remove("shop.py")
        write(self.repo, {"test_fees.py": BASE["test_fees.py"].replace("fee(3), 6", "fee(4), 8")})
        code, text, data = self.check()
        self.assertEqual((code, data["mutation"]["total"], data["untested"]), (0, 0, []), text)
        self.assertIn("changed files 1", text)

    def test_budget_is_respected(self):
        write(self.repo, CHANGED)
        _, text, data = self.check("--budget", "0")
        self.assertEqual(data["mutation"]["survived"], [], "what was not run must not be claimed as survived")


class Mutants(unittest.TestCase):
    def changes(self, rel, src, lines=None):
        return {(m["line"], m["what"]) for m in mutate.mutants_of(rel, src, lines)}

    def test_python(self):
        src = "def f(a: int | None, ไทย):\n    if a in (1, 2) and ไทย <= 3:\n        return (a\n                + 1)\n    return 'x' + a\n"
        self.assertEqual(self.changes("m.py", src),
                         {(2, "negate condition"), (2, "and → or"), (2, "in → not in"), (2, "<= → <"), (3, "return value → None"),
                          (3, "+ → -"), (5, "return value → None")})
        self.assertEqual({ln for ln, _ in self.changes("m.py", src, {5})}, {5})

    def test_js_leaves_strings_types_and_comments(self):
        src = ('type A = { a: string } | (B && C)\nconst s = "a && b" // x && y\nconst t = "n" + n\n'
               "if (a && !b) go()\nconst f = (x: number) => x * 2\n")
        self.assertEqual(self.changes("m.ts", src), {(4, "&& → ||"), (4, "negate condition"), (5, "* → /")})

    @staticmethod
    def order(points, alive=()):
        """points: [(file, function, line, strong)] → the order Picker picks, when every bug in the functions in alive survives"""
        picker, out = mutate.Picker([dict(zip(("file", "symbol", "line", "strong"), p)) for p in points]), []
        while (it := picker.next()) is not None:
            picker.report(it, it["symbol"] in alive)
            out.append((it["symbol"], it["line"]))
        return out

    def test_long_function_does_not_take_all(self):
        got = self.order([("a.py", "long", i, True) for i in range(9)] + [("a.py", "edge", 50, False), ("a.py", "short", 60, True)])
        self.assertEqual({s for s, _ in got[:2]}, {"long", "short"})
        self.assertEqual(got[-1][0], "edge", "the < boundary goes last")
        self.assertEqual(len(set(got)), 11, "every point, no duplicates")

    def test_digs_where_a_fault_survived_then_moves_on(self):
        got = self.order([("a.py", f, base + i, True) for f, base in (("bad", 0), ("good", 100), ("fine", 200)) for i in range(6)], {"bad"})
        self.assertEqual([s for s, _ in got[:3]], ["bad"] * 3)
        self.assertNotIn("bad", [s for s, _ in got[3:10]], "3 survived = no test covers the whole function; go elsewhere first")

    def test_screens_get_a_quarter(self):
        got = self.order([("a.py", "calc", i, True) for i in range(12)] + [("b.tsx", f"ui{i}", i, True) for i in range(12)])
        self.assertEqual([s[:2] for s, _ in got[:8]].count("ui"), 2)
        self.assertEqual(len(got), 24)

    def test_every_js_condition_is_closed(self):
        got = [m for m in mutate.js_mutants("if (f(a, (b))) go()\n", None) if m["what"] == "negate condition"]
        self.assertEqual(got[0]["src"], "if (!(f(a, (b)))) go()\n")


@unittest.skipUnless(shutil.which("node"), "no node")
class NodeTests(Repo):
    def test_js(self):
        write(self.repo, {"package.json": '{"type":"module"}', "m.js": "export const f = (a) => a + 1\n",
                          "m.test.js": 'import { f } from "./m.js"\nimport assert from "node:assert"\nimport test from "node:test"\n'
                                       'test("f", () => assert.equal(f(1), 2))\n'})
        self.commit()
        write(self.repo, {"m.js": "export const f = (a, b) => a + 1 + (b && 2 || 0)\n"})
        _, text = self.call(cc.main)
        self.assertRegex(text, r"caught by tests 3 · undetected 1\n  ⚠️ m.js  f .*\n       1: \+ → -")

    def test_runner_in_a_sub_package_and_its_cache(self):
        """monorepo: vitest lives in a sub-package · the cache it writes must not land in the real node_modules"""
        stub = ('#!/usr/bin/env node\nconst fs=require("fs"),cp=require("child_process");fs.mkdirSync("node_modules/.vite");'
                'const f=process.argv.slice(2).filter(x=>x.endsWith(".js"));'
                'process.exit(cp.spawnSync("node",["--input-type=module","-e",f.map(x=>`import "./${x}"`).join("\\n")]).status)\n')
        write(self.repo, {".gitignore": "node_modules\n", "ui/package.json": '{"type":"module","devDependencies":{"vitest":"1"}}',
                          "ui/m.js": "export const f = (a) => a\n",
                          "ui/m.test.js": 'import { f } from "./m.js"\nif (f(1) !== 2 && f(1) !== 1) throw Error("x") // "vitest"\n',
                          "ui/node_modules/.bin/vitest": stub})
        os.chmod("ui/node_modules/.bin/vitest", 0o755)
        self.commit()
        write(self.repo, {"ui/m.js": "export const f = (a) => a + 1\n"})
        _, text = self.call(cc.main)
        self.assertIn("caught by tests 1 · undetected 0", text)
        self.assertEqual(os.listdir("ui/node_modules"), [".bin"])


class Look(Repo):
    def test_everything_in_one_call(self):
        code, text = self.call(look.main, "fee")
        self.assertEqual(code, 0)
        for part in ("fees.py:1-2", "2\t    return n * 2", "shop.py:5  total  ▸ return fee(n) + 1", "test_fees.py:7"):
            self.assertIn(part, text)

    def test_queries(self):
        for q in ("fees.py::fee", "fees.py:2"):
            self.assertIn("── fees.py:1-2  fee", self.call(look.main, q)[1])
        self.assertIn("1-2  fee (function)  ← shop.py, test_fees.py", self.call(look.main, "fees.py")[1])

    def test_path_and_unknown(self):
        self.assertIn("total → fee: shop.py::total → fees.py::fee", self.call(look.main, "total", "fee", "--path")[1])
        code, text = self.call(look.main, "totl")
        self.assertEqual(code, 1)
        self.assertIn("similar: total", text)

    def test_methods_of_unknown_type_are_shown(self):
        write(self.repo, {"k.py": "class K:\n    def save(self):\n        return 1\n\n\ndef use(x):\n    x.save()\n"})
        self.assertRegex(self.call(look.main, "K.save")[1], r"check whether it is this one \(1\)\n  k.py:7")


if __name__ == "__main__":
    unittest.main()
