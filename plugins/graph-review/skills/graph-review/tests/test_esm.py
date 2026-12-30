"""ES modules / TypeScript tests — the mock project in fixtures/esm has one planted fault of each kind

    python3 -m unittest discover -s <skill>/tests
"""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402
import extract_esm as em  # noqa: E402
import graphcore as gc  # noqa: E402
from jslex import js_blank, js_depths, js_scoped_locals, js_stmt_end  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "esm")

EXPECTED = {
    "C1|lib/a.ts,lib/b.ts": "warn",                  # circular value import
    "C2|lib/math.ts::unusedExport": "warn",          # export nothing imports
    "C2|lib/math.ts::ONE": "warn",                   # used only in a dead function
    "C2|lib/orphan.ts": "warn",                      # nothing imports the whole file
    "C2|lib/lazy.ts::lazyThing": "info",             # only a test (await import) calls it
    "C2|lib/math.ts::testOnly": "info",
    "C6|lib/broken.ts|lib/math.ts#nope": "error",    # imports a name the target does not export
    "C6|lib/broken.ts|lib/ghost": "error",           # imports a file that does not exist
}


def load():
    cfg = ec.load_code_config(os.path.join(FIXTURE, "graph-review.json"))
    graph = ec.build(cfg)
    return cfg, graph, ac.CodeAnalyzer(graph, cfg, history=lambda rel: None)


class PlantedFaults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cfg, cls.g, cls.an = load()
        cls.found = {f["key"]: f["severity"] for f in cls.an.run() if f["check"] != "C3"}

    def test_exactly_the_planted_faults(self):
        self.assertEqual(self.found, EXPECTED)

    def test_alive(self):
        """Things really used via paths the checker must follow; they must not be reported"""
        roots = self.an.roots()
        alive = gc.reachable(self.an.adj, roots)
        for sid in ("app/page.tsx::Page",           # a Next.js page's export default function
                    "app/page.tsx::fmt",            # same name in an inner block does not shadow the outer one
                    "components/button.tsx::Button",  # used as <Button/> in JSX
                    "lib/sub.ts::sub",              # via export { sub as minus } in a barrel
                    "lib/sub.ts::after",            # used from tools/cli.cjs (bin in package.json)
                    "lib/math.ts::labels",          # Record<string, string> is not split into two variables
                    "lib/math.ts::add",             # via export * from
                    "lib/b.ts::useA",               # via import * as B → B.useA()
                    "lib/d.ts::dValue"):            # path alias @/lib/d
            self.assertIn(f"sym:{sid}", alive, sid)

    def test_type_only_cycle_ignored(self):
        self.assertFalse(any("lib/c.ts" in k for k in self.found))

    def test_legacy_script_is_not_a_module(self):
        """if (typeof module …) { module.exports = … } in a plain script does not make it a module"""
        self.assertFalse(em.is_esm(os.path.join(FIXTURE, "legacy.js")))
        self.assertTrue(em.is_esm(os.path.join(FIXTURE, "tools", "cli.cjs")))

    def test_asset_import_is_not_missing(self):
        self.assertFalse(any("styles.css" in k for k in self.found))

    def test_impact_reaches_tests_and_pages(self):
        rep = self.an.impact({"lib/math.ts": [(2, 2)]})[0]
        self.assertEqual(rep["symbols"], ["sym:lib/math.ts::add"])
        self.assertIn("sym:app/page.tsx::Page", rep["callers"])
        self.assertIn("mod:tests/math.test.ts", rep["tests"])


class Lexer(unittest.TestCase):
    def depth_at(self, src, needle, jsx=False):
        code, _ = js_blank(src, jsx=jsx)
        return js_depths(code)[src.index(needle)]

    def test_jsx_closing_tag_and_self_closing(self):
        src = "function A(){return <div><b>x</b><i/></div>}\nexport function B(){}"
        self.assertEqual(self.depth_at(src, "export function B", jsx=True), 0)
        src = "function A(){return <X onClick={()=>{f()}}/>}\nexport function B(){}"
        self.assertEqual(self.depth_at(src, "export function B", jsx=True), 0)

    def test_jsx_apostrophe_is_text(self):
        src = "function A(){return <p>don't {x}</p>}\nexport function B(){}"
        self.assertEqual(self.depth_at(src, "export function B", jsx=True), 0)

    def test_ts_non_null_division(self):
        src = "function A(){const r = xs.at(-1)!/xs[0]; if(r){}}\nexport function B(){}"
        self.assertEqual(self.depth_at(src, "export function B"), 0)

    def test_regex_still_blanked(self):
        code, _ = js_blank("const r = !/a{/.test(s); function B(){}")
        self.assertNotIn("{/", code)

    def test_regex_at_the_end_of_a_line_ends_the_statement(self):
        """const name=/…/ with no ; — the closing / is not a division carried on to the next line"""
        src = "const name=/^[A-Z]+-(\\d{1,2})$/\nexport function f(){ return 1 }\n"
        code, _ = js_blank(src)
        self.assertEqual(js_stmt_end(code, 0), src.index("\n"))
        src = "const ok=!/a/\nfunction g(){}\n"
        code, _ = js_blank(src)
        self.assertEqual(js_stmt_end(code, 0), src.index("\n"))
        # a division at the end of a line still carries on
        src = "const x=a/\n b\nconst y=1\n"
        code, _ = js_blank(src)
        self.assertEqual(js_stmt_end(code, 0), src.index("\nconst y"))
        src = "const x=(a+b)/ /c/.source.length /\n 2\nconst y=1\n"
        code, _ = js_blank(src)
        self.assertEqual(js_stmt_end(code, 0), src.index("\nconst y"))

    def test_class_without_a_name_is_not_called_extends(self):
        from jslex import JS_DECL
        self.assertIsNone(JS_DECL.search("x = class extends Base { m(){} }"))
        self.assertEqual(JS_DECL.search("class Extends2 extends Base {}").group(2), "Extends2")
        self.assertEqual(em.DECL.search("export class extendsWell {}").group("cls"), "extendsWell")

    def test_scoped_locals(self):
        src = "function H(){ if(a){ const fmt = 1 } return fmt(2) }"
        code, _ = js_blank(src)
        scopes = [(a, b) for n, a, b in js_scoped_locals(code, 0, len(code), "H") if n == "fmt"]
        use = src.rindex("fmt(")
        self.assertTrue(scopes)
        self.assertFalse(any(a <= use < b for a, b in scopes))


class Resolve(unittest.TestCase):
    def test_alias_extension_and_index(self):
        files = {os.path.join(FIXTURE, p) for p in ("lib/index.ts", "lib/math.ts", "app/page.tsx")}
        r = em.Resolver(FIXTURE, files)
        page = os.path.join(FIXTURE, "app/page.tsx")
        self.assertEqual(r.resolve(page, "@/lib"), os.path.join(FIXTURE, "lib/index.ts"))
        self.assertEqual(r.resolve(page, "../lib/math.js"), os.path.join(FIXTURE, "lib/math.ts"))  # .js → .ts
        self.assertIsNone(r.resolve(page, "react"))
        self.assertIsNone(r.resolve(page, "./styles.css"))
        self.assertTrue(r.resolve(page, "./nothing").startswith("missing:"))

    def test_a_file_on_disk_that_was_not_read_is_not_missing(self):
        """An import into a folder left out of the graph (fixtures, dist, …) still loads: no edge, no fault"""
        files = {os.path.join(FIXTURE, p) for p in ("lib/index.ts", "app/page.tsx")}   # lib/math.ts was not read
        r = em.Resolver(FIXTURE, files)
        page = os.path.join(FIXTURE, "app/page.tsx")
        self.assertIsNone(r.resolve(page, "../lib/math"))
        self.assertIsNone(r.resolve(page, "@/lib/math"))
        self.assertTrue(r.resolve(page, "../lib/ghost").startswith("missing:"))


class ZeroConfig(unittest.TestCase):
    def test_whole_repo_without_config_respects_gitignore(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "src"))
            os.makedirs(os.path.join(d, "node_modules", "pkg"))
            with open(os.path.join(d, "src", "main.ts"), "w") as fh:
                fh.write('import { a } from "./a"\nconsole.log(a())\n')
            with open(os.path.join(d, "src", "a.ts"), "w") as fh:
                fh.write("export function a() { return 1 }\nexport function b() { return 2 }\n")
            with open(os.path.join(d, "node_modules", "pkg", "index.js"), "w") as fh:
                fh.write("export function huge() {}\n")
            with open(os.path.join(d, ".gitignore"), "w") as fh:
                fh.write("node_modules/\n")
            subprocess.run(["git", "init", "-q", d], check=True)
            here = os.getcwd()
            os.chdir(d)
            try:
                cfg = ec.load_code_config()
                g = ec.build(cfg)
                keys = {f["key"] for f in ac.CodeAnalyzer(g, cfg, history=lambda rel: None).run()}
            finally:
                os.chdir(here)
            self.assertEqual(sorted(n["file"] for n in g.nodes.values() if n["kind"] == "module"),
                             ["src/a.ts", "src/main.ts"])
            self.assertIn("C2|src/a.ts::b", keys)
            self.assertNotIn("C2|src/a.ts::a", keys)

    def test_three_wrong_results_seen_on_a_real_repo(self):
        """A regex constant above a function, an anonymous class, an import into tests/fixtures"""
        files = {
            "q.ts": ("const field=(x:unknown)=>x==null?0:1\n"
                     "const name=/^[A-Z]+-(\\d{1,2})([A-Z]{3})$/\n"
                     "/** What a row is */\n"
                     "export function readRow(r:Record<string,unknown>){\n"
                     " const m=String(r.code).match(name)\n"
                     " return {m,low:field(r.low)}\n"
                     "}\n"),
            "scripts/later.mjs": ('import {readRow} from "../q.ts"\n'
                          "const Real=Date\n"
                          "globalThis.Date=class extends Real{\n"
                          " static now(){return Real.now()}\n"
                          "}\n"
                          "export const use=()=>readRow({})\n"),
            "tests/fixtures/before.mjs": "export const old=1\n",
            "tests/a.test.mjs": ('import {use} from "../scripts/later.mjs"\n'
                                 "const before=(await import('./fixtures/before.mjs')).old\n"
                                 "use(before)\n"),
        }
        with tempfile.TemporaryDirectory() as d:
            for rel, text in files.items():
                os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
                with open(os.path.join(d, rel), "w") as fh:
                    fh.write(text)
            subprocess.run(["git", "init", "-q", d], check=True)
            here = os.getcwd()
            os.chdir(d)
            try:
                cfg = ec.load_code_config()
                g = ec.build(cfg)
                found = {f["key"]: f["severity"] for f in ac.CodeAnalyzer(g, cfg, history=lambda rel: None).run()}
            finally:
                os.chdir(here)
            # the regex constant is one line; the call inside readRow belongs to readRow
            self.assertEqual((g.nodes["sym:q.ts::name"]["line"], g.nodes["sym:q.ts::name"]["end"]), (2, 2))
            users = {e["src"] for e in g.edges if e["dst"] == "sym:q.ts::field"}
            self.assertEqual(users, {"sym:q.ts::readRow"})
            self.assertFalse([k for k in found if k.startswith("C2")], found)
            # `class extends Real` has no name: it is not a class called "extends"
            self.assertFalse([k for k in g.nodes if k.endswith("::extends")])
            self.assertFalse([k for k in found if "extends" in k])
            # the file is there, in a folder the graph leaves out: the import is not broken
            self.assertFalse([k for k in found if k.startswith("C6")], found)

    def test_a_module_kept_in_a_variable_then_taken_apart(self):
        """const m = await import(…), n = await import(…) · const {f} = m — the test still reaches f"""
        files = {
            "lib/store.ts": ("export function storable() { return 1 }\n"
                             "export function other() { return 2 }\n"
                             "export function third() { return 3 }\n"),
            "lib/b.ts": "export function viaSecond() { return 1 }\nexport function unused() { return 2 }\n",
            "tests/a.test.mjs": ('const first=await import("../lib/store.ts"),second=await import("../lib/b.ts")\n'
                                 "const {other}=first\n"
                                 'test("x",()=>{\n'
                                 " const {storable:keep}=first\n"
                                 " keep();other();second.viaSecond()\n"
                                 "})\n"),
        }
        with tempfile.TemporaryDirectory() as d:
            for rel, text in files.items():
                os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
                with open(os.path.join(d, rel), "w") as fh:
                    fh.write(text)
            subprocess.run(["git", "init", "-q", d], check=True)
            here = os.getcwd()
            os.chdir(d)
            try:
                cfg = ec.load_code_config()
                g = ec.build(cfg)
                an = ac.CodeAnalyzer(g, cfg, history=lambda rel: None)
                found = {f["key"]: f["severity"] for f in an.run()}
                reach = {line: an.impact({"lib/store.ts": [(line, line)]})[0]["tests"] for line in (1, 2, 3)}
                second = an.impact({"lib/b.ts": [(1, 1)]})[0]["tests"]
            finally:
                os.chdir(here)
            used = {e["dst"] for e in g.edges if e["src"] == "mod:tests/a.test.mjs" and e["kind"] == "uses"}
            self.assertLessEqual({"sym:lib/store.ts::storable", "sym:lib/store.ts::other", "sym:lib/b.ts::viaSecond"}, used)
            self.assertNotIn("sym:lib/store.ts::third", used)
            # taken apart at the top of the file: used as soon as the file loads
            self.assertTrue(next(e for e in g.edges if e["dst"] == "sym:lib/store.ts::other")["load"])
            self.assertNotIn("sym:lib/b.ts::unused", used)
            self.assertEqual(reach[1], ["mod:tests/a.test.mjs"])
            self.assertEqual(reach[2], ["mod:tests/a.test.mjs"])
            self.assertEqual(reach[3], [])
            self.assertEqual(second, ["mod:tests/a.test.mjs"])
            self.assertFalse([k for k in found if k.startswith("C6")], found)


if __name__ == "__main__":
    unittest.main()
