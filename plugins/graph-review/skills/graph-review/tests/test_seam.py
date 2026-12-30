"""Tests for seam.py — builds a mock git repo at two points in time, then plants one wrong seam of each kind"""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))

import seam  # noqa: E402

BEFORE = {
    "package.json": "{}",
    "app/page.tsx": 'import { keep } from "../lib/store"\nexport default function Page() { return <b className="card">{keep()}</b> }\n',
    "app/old.css": ".card{color:red}.row{display:flex}",
    "app/api/old/route.ts": "export async function GET() { return Response.json({}) }\n",
    "lib/store.ts": 'const KEY = "app-main"\nexport const keep = () => localStorage.getItem(KEY)\n',
    "lib/plain.ts": "export function plain(a: number) { return a + 1 }\n",
    "lib/user.ts": 'import { plain } from "./plain"\nexport function user() { return plain(1) }\n',
    "tests/plain.test.ts": 'import { plain } from "../lib/plain"\nplain(1)\n',
}
AFTER = {
    "app/page.tsx": 'import { keep } from "../lib/store"\nimport { Lab } from "./lab"\nexport default function Page() { return <b className="card">{keep()}<Lab /></b> }\n',
    "app/lab.tsx": 'import { plain } from "../lib/plain"\n// localStorage.getItem("in-a-comment")\nexport function Lab() {\n  localStorage.setItem("app-main", "x")\n'
                   '  localStorage.setItem("lab-only", "y")\n  fetch("/api/old"); fetch("/api/ghost")\n  const r: any = 0; r.json()\n  return <i>{plain(1)} data.json</i>\n}\n',
    "app/lab.css": ".lab .card{color:blue}\n.card b{color:green}\n@media(max-width:9px){.lab{margin:0}}",
    "app/api/lonely/route.ts": "export async function GET() { return Response.json({}) }\n",
    "lib/plain.ts": "export function plain(a: number) { return a + 2 }\n",
    "lib/user.ts": 'import { plain } from "./plain"\nexport function user() { return plain(1) }\nexport function added() { return plain(2) }\n',
    "pub/reader.py": 'def write():\n    open("bars.json", "w").write("{}")\n',
    "lib/knot.py": "def knot(a):\n" + "".join(f"    if a == {i}:\n        return {i}\n" for i in range(25)),
    "app/follow.ts": 'export const name = "bars.json"\n',
}


def write(root, files):
    for rel, text in files.items():
        os.makedirs(os.path.join(root, os.path.dirname(rel)), exist_ok=True)
        with open(os.path.join(root, rel), "w", encoding="utf-8") as fh:
            fh.write(text)


class Seam(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        root = os.path.realpath(cls.tmp.name)
        run = lambda *a: subprocess.run(["git", "-C", root, "-c", "user.name=t", "-c", "user.email=t@t",  # noqa: E731
                                         "-c", "commit.gpgsign=false", *a], check=True, capture_output=True)
        write(root, BEFORE)
        run("init", "-q")
        run("add", "-A")
        run("commit", "-qm", "before")
        write(root, AFTER)  # not committed yet: must count as new code too
        found, _, cls.status, _ = seam.run(root, "HEAD")
        cls.got = {f["key"]: f["severity"] for f in found}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_edges_across(self):
        self.assertIn("S2|app/page.tsx|app/lab.tsx", self.got)
        self.assertIn("S2|app/lab.tsx|lib/plain.ts", self.got)
        self.assertNotIn("S2|app/page.tsx|lib/store.ts", self.got, "existing-to-existing is not a seam")
        self.assertIn("S2|lib/user.ts|lib/plain.ts|new", self.got, "a new function in an existing file is new code too")

    def test_complexity_is_only_info(self):
        self.assertEqual(self.got["S1|C3|lib/knot.py::knot"], "info")

    def test_shared_names(self):
        s3 = {k: v for k, v in self.got.items() if k.startswith("S3|")}
        self.assertEqual(s3, {"S3|localStorage|app-main": "info", "S3|localStorage|lab-only": "info",
                              "S3|api|/api/old": "info",
                              "S3|api|/api/ghost": "error", "S3|api|/api/lonely": "warn", "S3|file|bars.json": "info"})

    def test_untested(self):
        self.assertIn("S4|app/api/lonely/route.ts::GET", self.got)
        self.assertNotIn("S4|lib/plain.ts::plain", self.got, "a test already reaches it")

    def test_css(self):
        self.assertEqual({k for k in self.got if k.startswith("S5|")}, {"S5|app/lab.css|.card b"})

    def test_new_findings_only(self):
        self.assertTrue(any(k.startswith("S1|C6|") or k.startswith("S1|C2|") for k in self.got), self.got)
        self.assertFalse(any("lib/store.ts" in k for k in self.got if k.startswith("S1|")))


if __name__ == "__main__":
    unittest.main()
