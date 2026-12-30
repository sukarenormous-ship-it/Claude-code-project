"""เทสต์ look.py และ check_change.py — repo git ชั่วคราวที่มีทั้ง Python และ JS"""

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
    # คุมแล้ว: ลูกค้าทั่วไปไม่เข้าเงื่อนไข · ไม่คุม: กรณี vip=True ทั้งเงื่อนไขและค่าที่คืน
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
        self.assertEqual(data["mutation"]["killed"], 1, "กลับเงื่อนไขแล้ว fee(3) ต้องผิด")
        self.assertEqual([(u["file"], u["symbol"]) for u in data["untested"]], [("shop.py", "total")])
        self.assertEqual(list(data["mutation"]["partly_red"]), ["test_fees.py"], "ข้อที่ล้มอยู่ก่อนไม่ทำให้ทั้งไฟล์ใช้ไม่ได้")
        self.assertEqual(snapshot(self.repo), before, "ห้ามแตะไฟล์จริง")
        self.assertEqual(code, 0)

    def test_new_broken_import_is_an_error(self):
        write(self.repo, {"a.js": 'import { gone } from "./b.js"\ngone()\n', "b.js": "export const b = 1\n"})
        code, text, _ = self.check("--no-tests")
        self.assertEqual(code, 1, text)
        self.assertIn("a.js:1", text)

    def test_base_is_chosen(self):
        self.git("checkout", "-qb", "work")
        write(self.repo, CHANGED)
        self.assertEqual(cc.default_base(self.repo)[0], "HEAD")
        self.commit()
        main = subprocess.run(["git", "-C", self.repo, "rev-parse", "main"], capture_output=True, text=True).stdout.strip()
        self.assertEqual(cc.default_base(self.repo)[0], main, "commit หมดแล้ว → จุดที่แยกจาก branch หลัก")

    def test_tests_in_subfolder_and_package(self):
        """tests/ ธรรมดา และ tests/ ที่เป็น package รันจากรากของ repo ได้ทั้งคู่"""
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

    def test_endless_loop_is_caught(self):
        write(self.repo, {"fees.py": "def fee(n):\n    i = 0\n    while i < n:\n        i += 1\n    return n * 2\n"})
        self.addCleanup(setattr, mutate, "MIN_TIMEOUT", mutate.MIN_TIMEOUT)
        mutate.MIN_TIMEOUT = 1
        self.addCleanup(setattr, mutate, "mutants_of", mutate.mutants_of)
        mutate.mutants_of = lambda rel, src, lines: [{"line": 3, "what": "วน", "strong": True,
                                                      "src": src.replace("i < n", "True")}] if rel == "fees.py" else []
        _, text, data = self.check()
        self.assertEqual((data["mutation"]["killed"], data["mutation"]["survived"]), (1, []), text)

    def test_deleted_and_test_files_are_not_mutated(self):
        os.remove("shop.py")
        write(self.repo, {"test_fees.py": BASE["test_fees.py"].replace("fee(3), 6", "fee(4), 8")})
        code, text, data = self.check()
        self.assertEqual((code, data["mutation"]["total"], data["untested"]), (0, 0, []), text)
        self.assertIn("แก้ 1 ไฟล์", text)

    def test_budget_is_respected(self):
        write(self.repo, CHANGED)
        _, text, data = self.check("--budget", "0")
        self.assertEqual(data["mutation"]["survived"], [], "ไม่ได้รันต้องไม่อ้างว่ารอด")


class Mutants(unittest.TestCase):
    def changes(self, rel, src, lines=None):
        return {(m["line"], m["what"]) for m in mutate.mutants_of(rel, src, lines)}

    def test_python(self):
        src = "def f(a: int | None, ไทย):\n    if a in (1, 2) and ไทย <= 3:\n        return (a\n                + 1)\n    return 'x' + a\n"
        self.assertEqual(self.changes("m.py", src),
                         {(2, "กลับเงื่อนไข"), (2, "and → or"), (2, "in → not in"), (2, "<= → <"), (3, "return ค่า → None"),
                          (3, "+ → -"), (5, "return ค่า → None")})
        self.assertEqual({ln for ln, _ in self.changes("m.py", src, {5})}, {5})

    def test_js_leaves_strings_types_and_comments(self):
        src = ('type A = { a: string } | (B && C)\nconst s = "a && b" // x && y\nconst t = "n" + n\n'
               "if (a && !b) go()\nconst f = (x: number) => x * 2\n")
        self.assertEqual(self.changes("m.ts", src), {(4, "&& → ||"), (4, "กลับเงื่อนไข"), (5, "* → /")})

    def test_spread_is_fair(self):
        """โควตาไม่พอ: ทุกฟังก์ชันได้ลองก่อน และขอบเขต < ไว้ทีหลัง"""
        items = [{"file": "a", "symbol": s, "line": i, "strong": strong}
                 for s, n, strong in (("long", 9, True), ("short", 1, True), ("edge", 5, False)) for i in range(n)]
        got = mutate.spread(items, 11)
        self.assertEqual({x["symbol"] for x in got[:2]}, {"long", "short"})
        self.assertEqual([x["symbol"] for x in got].count("edge"), 1)
        self.assertEqual(got[-1]["symbol"], "edge")

    def test_jsx_text_is_not_code(self):
        src = "const a = x / 2\nreturn <b>{a > 1 && b} Margin Call / Stop Out <i>buy / sell</i> {n / 2}</b>\n"
        self.assertEqual({w for ln, w in self.changes("m.tsx", src) if "/" in w}, {"/ → *"})
        self.assertEqual(sum(m["what"] == "/ → *" for m in mutate.mutants_of("m.tsx", src, None)), 2)

    def test_every_js_condition_is_closed(self):
        got = [m for m in mutate.js_mutants("if (f(a, (b))) go()\n", None) if m["what"] == "กลับเงื่อนไข"]
        self.assertEqual(got[0]["src"], "if (!(f(a, (b)))) go()\n")


@unittest.skipUnless(shutil.which("node"), "ไม่มี node")
class NodeTests(Repo):
    def test_js(self):
        write(self.repo, {"package.json": '{"type":"module"}', "m.js": "export const f = (a) => a + 1\n",
                          "m.test.js": 'import { f } from "./m.js"\nimport assert from "node:assert"\nimport test from "node:test"\n'
                                       'test("f", () => assert.equal(f(1), 2))\n'})
        self.commit()
        write(self.repo, {"m.js": "export const f = (a, b) => a + 1 + (b && 2 || 0)\n"})
        _, text = self.call(cc.main)
        self.assertRegex(text, r"เทสต์จับได้ 3 · ไม่รู้ตัว 1\n  ⚠️ m.js  f .*\n       1: \+ → -")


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
        self.assertIn("ใกล้เคียง: total", text)

    def test_methods_of_unknown_type_are_shown(self):
        write(self.repo, {"k.py": "class K:\n    def save(self):\n        return 1\n\n\ndef use(x):\n    x.save()\n"})
        self.assertRegex(self.call(look.main, "K.save")[1], r"ดูเองว่าใช่ตัวนี้ไหม \(1\)\n  k.py:7")


if __name__ == "__main__":
    unittest.main()
