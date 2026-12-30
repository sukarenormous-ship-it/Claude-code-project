"""Tests for name resolution — cases that once gave false warnings on real repos (click, requests, zustand)"""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402


def scan(files, html=()):
    with tempfile.TemporaryDirectory() as tmp:
        tmp = os.path.realpath(tmp)
        subprocess.run(["git", "init", "-q", tmp], check=True)
        for rel, text in files.items():
            os.makedirs(os.path.dirname(os.path.join(tmp, rel)), exist_ok=True)
            with open(os.path.join(tmp, rel), "w", encoding="utf-8") as fh:
                fh.write(text)
        cfg = ec.load_code_config(roots=[tmp], html=[os.path.join(tmp, h) for h in html])
        cfg["_repo"] = tmp
        an = ac.CodeAnalyzer(ec.build(cfg), cfg, history=lambda rel: None)
        found = {f["key"]: f["severity"] for f in an.run() if f["check"] in ("C2", "C6")}
        return an, found


UTIL = "def foo(x):\n    return x\n\n\ndef dead(x):\n    return x\n"
TEST = "def test_a():\n    assert "


class PythonNames(unittest.TestCase):
    def used(self, files, sid):
        an, found = scan(files)
        self.assertTrue(an.radj.get(sid), f"must see that {sid} is used")
        return found

    def test_src_layout(self):
        found = self.used({"src/pk/__init__.py": "", "src/pk/util.py": UTIL,
                           "tests/test_a.py": "from pk.util import foo\n" + TEST + "foo(1)\n"}, "sym:src/pk/util.py::foo")
        self.assertEqual(found["C2|src/pk/util.py::dead"], "warn", "genuinely dead code must still be reported")

    def test_reexport(self):
        for init, use in (("from .util import foo", "import pk\n" + TEST + "pk.foo(1)\n"),
                          ("from .util import foo as bar", "from pk import bar\n" + TEST + "bar(1)\n"),
                          ("from .util import *", "from pk import foo\n" + TEST + "foo(1)\n"),
                          ("from . import util", "import pk\n" + TEST + "pk.util.foo(1)\n"),
                          ("", "import pk.util\n" + TEST + "pk.util.foo(1)\n")):
            with self.subTest(init=init):
                self.used({"src/pk/__init__.py": init + "\n", "src/pk/util.py": UTIL, "tests/test_a.py": use},
                          "sym:src/pk/util.py::foo")

    def test_import_inside_a_function_wins(self):
        """A wrapper that imports its own name inside itself · two functions importing the same name from different files"""
        an, _ = scan({"pk/__init__.py": "", "pk/a.py": UTIL, "pk/b.py": UTIL,
                      "pk/api.py": "def foo(x):\n    from .a import foo\n    return foo(x)\n\n\n"
                                   "def other(x):\n    from .b import foo\n    return foo(x)\n"})
        self.assertEqual(an.radj["sym:pk/a.py::foo"], {"sym:pk/api.py::foo"})
        self.assertEqual(an.radj["sym:pk/b.py::foo"], {"sym:pk/api.py::other"})

    def test_public_api_is_not_dead(self):
        for files in ({"pk/__init__.py": "from .util import foo as foo\n", "pk/util.py": UTIL},
                      {"pk/util.py": '__all__ = ["foo"]\n' + UTIL}):
            _, found = scan(files)
            self.assertEqual({k for k in found if k.startswith("C2")}, {"C2|pk/util.py::dead"})

    def test_reexport_loop_ends(self):
        scan({"pk/__init__.py": "from .a import x\n", "pk/a.py": "from .b import x\n",
              "pk/b.py": "from .a import x\nfrom . import *\nprint(x)\n"})

    def test_same_package_name_uses_nearest(self):
        an, _ = scan({"one/src/pk/__init__.py": "", "one/src/pk/u.py": UTIL, "one/tests/test_a.py":
                      "from pk.u import foo\n" + TEST + "foo(1)\n",
                      "two/src/pk/__init__.py": "", "two/src/pk/u.py": UTIL, "two/tests/test_b.py":
                      "from pk.u import foo\n" + TEST + "foo(1)\n"})
        for p in ("one", "two"):
            self.assertEqual({ac.file_of(c).split("/")[0] for c in an.radj[f"sym:{p}/src/pk/u.py::foo"]}, {p})


class TypeScriptNames(unittest.TestCase):
    def test_alias_with_suffix(self):
        """"lib/*": ["./src/*.ts"] — * in the middle of the target, and the longer alias must win"""
        an, found = scan({
            "tsconfig.json": '{"compilerOptions":{"paths":{"lib":["./src/index.ts"],"lib/*":["./src/*.ts"],'
                             '"lib/deep/*":["./other/*.ts"]}}}',
            "src/index.ts": "export const a = 1\n", "src/extra.ts": "export function extra() { return 1 }\n",
            "other/x.ts": "export function x() { return 1 }\n",
            "tests/a.test.ts": 'import { a } from "lib"\nimport { extra } from "lib/extra"\n'
                               'import { x } from "lib/deep/x"\nimport { no } from "lib/ghost"\na; extra(); x(); no\n'})
        self.assertEqual({k for k in found if k.startswith("C6")}, {"C6|tests/a.test.ts|lib/ghost"})
        self.assertTrue(an.radj.get("sym:other/x.ts::x"))

    def test_arrow_functions_are_functions(self):
        body = {"async_tight": "async(a: string) => a", "nested": "(a = f(), b: (x: number) => number) => a",
                "plain": "(a: number) => a", "lone": "async a => a"}
        src = "function f() { return 1 }\nexport const z = f()\n" + "".join(f"const {k} = {v}\n" for k, v in body.items())
        _, found = scan({"a.ts": src, "b.test.ts": 'import { z } from "./a"\nz\n'})
        for k in body:
            self.assertEqual(found.get(f"C2|a.ts::{k}"), "warn", k)

    def test_html_root_path(self):
        _, found = scan({"demo/index.html": '<script type="module" src="/src/main.jsx"></script>',
                         "demo/src/main.jsx": 'import { a } from "./a.jsx"\na()\n',
                         "demo/src/a.jsx": "export function a() { return 1 }\n"}, html=["demo/index.html"])
        self.assertEqual({k for k in found if k.startswith("C6")}, set())


if __name__ == "__main__":
    unittest.main()
