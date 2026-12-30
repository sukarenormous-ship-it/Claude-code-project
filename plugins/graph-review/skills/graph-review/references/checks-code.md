# Code and file-production pipeline checks — graph definitions, detection and blind spots

Contents: C1 circular import · C2 code nothing calls · C3 function too complex · C4 duplicate functions · C5 global name collision across files (JS) · C6 JS calls something missing or not yet loaded · P1 file-production pipeline cycle · P2 input with no file and nothing producing it · P3 output older than its source · P4 data file produced but never used · Impact · ES module / TypeScript

## Summary of all checks

| Code | Checks | Severity |
|---|---|---|
| C1 | circular import (SCC) | warn · every edge is an import inside a function → info |
| C2 | code unreachable from the roots (main, tests, file-level code, HTML pages, framework entry files) · ES module no one imports (whole file) · export no one imports | warn · method/name in a string/value export/called only by tests → info |
| C3 | cyclomatic complexity | Python info ≥ 11 · warn ≥ 21 · JS/TS info ≥ 21 · warn ≥ 41 |
| C4 | duplicate functions differing only in variable names (hash of the renamed AST) | warn |
| C5 | JS global names colliding across files loaded on the same page (plain scripts, not ES modules) | warn |
| C6 | JS calls `Mod.x` that is not exported · uses something from a file loaded later or not loaded · ES module imports a name the target does not export, or a missing file | error · warn |
| P1 | scripts produce files for each other in a cycle | error |
| P2 | script reads a file that does not exist and nothing produces | warn |
| P3 | output file/page produced before its script or source data really changed (git · Python compares the AST, so comments don't count) — reported at the root cause with its downstream | warn |
| P4 | data file produced, read by nothing and not tied to feeds | info |

`analyze_code.py` builds a two-layer graph from the code in the config's `code.roots`

**Code layer** — nodes are files (`mod:`) and functions/classes/methods (`sym:<file>::<name>`); 4 edge kinds:

| Edge | Meaning |
|---|---|
| `imports` | file → file within the repo · `lazy` = the import is inside a function |
| `uses` | a name reference: called, passed as a callback, put in a dispatch table · `load` = happens while the JS file loads |
| `member` | class → method that can be called without its name appearing directly (see C2) |
| `loads` | HTML page → JS files in `<script src>` order |

**File layer** — a script `writes` files · a file `reads` → script · plus `pipeline.feeds` (numbers file → pages that print those numbers) and `pipeline.declare` from config

Python is read with `ast` (syntax-accurate) · JS/TS with a lightweight tokenizer (`jslex.py`): strip comments/strings/regexes, then count braces
No code is ever run

JS comes in two kinds, because the naming rules differ:
- **Plain scripts** (`<script src>` · IIFE modules `const Mod = (() => {…; return {…}})()`) — every file shares one global scope; load order comes from the HTML page
- **ES module / TypeScript / CommonJS** (`.ts .tsx .mts .cts .jsx .mjs .cjs`, or `.js` with a top-level `import`/`export`/`module.exports`) — names are scoped to the file and cross files only via import → see "ES module" at the end of this file

---

## C1 circular import

**Graph:** `imports` edges · **Detect:** SCC (Tarjan) with more than 1 file
**Severity:** warn · if every edge in the cycle is an import inside a function (lazy) → info, since it works but the two files stay tightly coupled
**Blind spots:** `importlib.import_module("x")` and imports whose path is computed at runtime cannot be traced

## C2 code nothing calls

**Graph:** reachability (BFS) from the **roots** along `uses`/`member`/`imports`/`loads` edges
A function that cannot be reached = can never run

Roots (things that run on their own, with no caller):
- file-level code of every file, including `if __name__ == "__main__":`
- tests (`test*` in `test_*.py` files) and classes in test files
- functions with a decorator — may be registered to be called
- JS: IIFE modules and constants (run at load) · names an HTML page calls in `onclick` or an in-page `<script>`
- Python: names `__init__.py` re-exports (`from .x import f`, `import *`) or listed in `__all__` — an API called from outside the repo · module-level `__getattr__`/`__dir__`
- `code.entrypoints` in config (globs of `file::name`)

Python names are followed to their real declaration, through `__init__.py`, `import *`, `import a.b` then `a.b.f`, and packages under `src/`
An import inside a function shadows the file-level name, so a wrapper like `def f(): from ._impl import f` resolves to the right one
(when a package name repeats within one repo, the one nearest the importing file is used)

A class → method `member` edge exists when any of these holds, because the checker does not know variable types (`obj.render()`: obj's class is unknown):
- it is a dunder
- the class inherits from something outside the repo (the framework calls the override itself)
- the method name is referenced as `.attr` somewhere
- the method name appears as a string

| Found | Severity |
|---|---|
| function/class nothing calls, or called only by dead code (dead group) | warn |
| method nothing calls | info — may be called through an object that cannot be traced |
| name appears as a string (`getattr`/dispatch table) | info |
| JS: exported from a module but no file or page uses it | info — a public API, possibly kept on purpose |
| called only by tests, not by production code | info — the BFS is repeated without the test roots |

Functions inside an IIFE module that are not exported are truly invisible from outside the module, so warn findings for this case are the most accurate

**Local variables with a clashing name** — not counted as a use:
- Python: a name assigned anywhere in a function is local to the whole function (language rule), e.g. a nested function named `build` is not the module's `build`
- JS: parameters, `const`/`let`/`var` and nested functions within the same function

**Blind spots:**
- `globals()[name]`, `eval`, calls via `__getattr__`
- names assembled at runtime
- frameworks that register by means other than a decorator → add to `entrypoints`

## C3 function too complex

**Definition:** McCabe cyclomatic complexity = number of independent paths in the control-flow graph (E − N + 2)
= 1 + branch points: `if`, `for`, `while`, `except`, `assert`, each `and`/`or`, each comprehension level and each `if` in it, `match case`, the expression `x if c else y`

In practice: the minimum number of tests that cover every branch
Nested functions are counted on their own (`f.<g>`), not added to the outer function

**Severity:** uses radon's grade boundaries — ℹ️ ≥ 11 (grade C) · ⚠️ ≥ 21 (grade D and up) · adjustable in `code.complexity`
**When triaging:**
- a function that is a genuine state machine (lexer, parser) → `ignore` with a reason is fine
- a function doing several things in sequence → suggest splitting it into steps

**JS/TS (ES module):** counts the tokens `if for while case catch && || ??` and `? :` in top-level function bodies (ESLint-style)
A React component that renders conditionally (`{x && <A/>}`) scores far higher than Python code of the same length,
so a separate threshold applies: `code.complexity_js` = ℹ️ ≥ 21 · ⚠️ ≥ 41 · functions nested in a component are not split out (counted in the component)
**Plain JS scripts:** not measured yet

## C4 duplicate functions

**Detect:** parse the function body to an AST and rename variables and parameters to v0, v1 … in order of appearance (alpha-renaming)
Strip docstrings and type annotations, then hash the result · equal hashes = identical structure on every line
Only functions whose AST has at least `duplicate_min_nodes` nodes (default 40) count, to drop short getters

**Severity:** warn — a bug fixed in one stays broken in the other · `--changed` also warns about the copies
**Blind spots:**
- "almost" identical (one line differs) is not caught
- different called-function names count as different structure
- Python only

**When triaging:** scripts in `tools/` are meant to run standalone; copying across files may be a deliberate choice
- if so → `ignore` with a reason
- if the duplicate is within one file → almost always a real problem

## C5 global name collision across files (JS)

JS files loaded with a plain `<script>` share one global scope: when `function x` is declared in two files, the one loaded later silently overwrites the first
A duplicate `const`/`let` raises a SyntaxError at load
**Severity:** warn · reports only pairs loaded together on one page (if config has `html_entries`)

## C6 JS calls something missing or not yet loaded

| Found | Severity |
|---|---|
| `Mod.name` but the IIFE module `Mod` does not `return {name}` → TypeError at runtime | error |
| `<script src>` points to a missing file | error |
| at file load (file-level code, or inside the IIFE body) uses something from a file the page loads **later** → ReferenceError | error |
| uses something from a file the page does not load at all | error if used at load · warn if inside a function (breaks when called) |

Load order comes from `code.html_entries`
Cross-file use inside a function is fine even if that file loads later, because by the time the function is called every file has loaded

**Blind spots:**
- `window.x = …`
- modules that build their object one property at a time (`Mod.x = function…`)

## P1 file-production pipeline cycle

**Graph:** script A → script B when A writes a file B reads · **Detect:** SCC → error, because no run order gives a stable result
A script that reads its own output file then overwrites it (e.g. `--check` comparing with the existing one) is an "in-place update", not a cycle
`--order` prints the run order from a topological sort (Kahn)

## P2 input with no file and nothing producing it

A script `open()`s for reading a file that does not exist, and no script in the graph writes it → warn
A glob that matches nothing counts too
Paths from environment variables (`os.environ.get`) are outside the repo (`$NAME`) and are not checked

## P3 output older than its source

**Question:** did the script's inputs (including the script itself) "really change" after the output was last produced?

**Step 1 — time** (if not newer, stop: not stale)
- last commit touching the file (`git log -1`)
- uncommitted edits → mtime
- not a git repo → mtime only

**Step 2 — content** (git repos only, and the output has no uncommitted edits)
- take the input version at the output's last commit (`git show <commit>:<input>`) and compare it with the file now
- `.py` compares the AST with docstrings stripped → edits to comments · docstrings · line layout do not count as a change
- other files compare bytes directly
- the output has uncommitted edits, or no commit is found → trust the time alone

| Found | Severity | key |
|---|---|---|
| output produced before its script or inputs changed → must rerun | warn | `P3\|<output>` |
| a page in `pipeline.feeds` last edited before its source numbers file changed | warn | `P3\|<page>\|<numbers file>` |
| a stamp in `pipeline.verified` no longer used → can be removed | info | `P3\|verified\|<output>\|<input>` |

**Reported at the root cause:** scripts are walked in topological order (cycles are collapsed to SCCs first)
- the first stale output gets one warn whose message includes the downstream: scripts to run next and pages using those numbers
- downstream outputs, and pages fed by a stale output, are not reported again (fix the root cause, run in order, and the whole chain clears)
- the finding has fields `script`, `newer`, `downstream`, `outputs`, `pages` for further use in `--json`

If the script has `--check`, the message suggests using it to check first

### Verification stamps — edits proven not to change the result

A refactor that changes real code but not the result (e.g. merging duplicate functions) stays stale in P3 until the script is rerun
If it cannot be run right away (the data is outside the repo) but can be verified another way:

1. Verify first: `--check` passes, or prove the result is equal (compare ASTs, run on test data)
2. `analyze_code.py --stamp <output>` prints the rows for `code.pipeline.verified`
3. Edit `reason` to say how it was verified and what was not verified, then paste into config

A stamp is bound to the input's blob (`git hash-object`):
- the input is edited again → blob mismatch → the stamp expires and P3 returns, with the note "the stamp in pipeline.verified is for an earlier input version"
- the script is run and the new output committed → the stamp is unused → info to remove it

Never use a stamp in place of verification: if it is not proven, leave P3 standing or run the script

**Blind spots:**
- data outside the repo (`$NQ_DATA_DIR`) has no time to compare — P3 does not notice raw data changing
- if the output has uncommitted edits, only time is used (a comment edit in the script during that window also counts as newer)
- the AST comparison cannot tell whether a real code change alters the result — only that code changed

## P4 data file produced but never used

A `.json/.csv/.parquet/.pkl/.npz` file that a script writes, but no script reads and that is not in `pipeline.feeds` → info
Usually means feeds was not set up (so P3 cannot check the page's freshness)

## Impact — `--changed file[:a-b]` / `--diff BASE`

- **Code layer:** reverse BFS from the functions overlapping the changed line ranges
  - distance 1 = direct callers (if parameters or the return value change, update these)
  - farther = transitive impact
  - test nodes reached = tests to run
  - no test reaches it → warning
  - also goes back through class→method edges, since whoever creates an object of the class may call that method
- **Copies (C4)** of a changed function trigger a warning to change them too
- **File layer:** changed script → files to produce again → downstream scripts → pages that receive the numbers (BFS along writes/reads/feeds edges)
- `--diff BASE` reads line ranges from `git diff -U0 BASE`
  - includes uncommitted edits and new files not yet `git add`ed (counted as whole file)
  - skips files that are not code and not in the pipeline

---

## ES module / TypeScript

**Edges built:**
- `import {a as b} from "./x"` · `import d from` · `import * as ns from` · `import "./side-effect"` · `import("./lazy")` · `require("./x")` → an `imports` edge file → file, and the bound name points to the target's real symbol
- `export * from` · `export {a as b} from` (barrel) — followed through to the file with the real declaration
- `ns.x` of `import * as ns` points to that file's `x`
- `import type` / `import {type X}` → `lazy` edge (erased at compile time), not counted in C1
- `export default function F` gives a symbol named `F` · `export default <expression>` gives a symbol named `default`
- `const a = 1, b = () => …` declaring several in one statement becomes several symbols (commas in `Record<K, V>` don't count)
- `module.exports = {a, b}` · `exports.x = …` are CommonJS exports

**Resolving import paths:**
- relative (`./x`, `../y`) · `paths` + `baseUrl` in `tsconfig.json`/`jsconfig.json` (reads JSONC: comments and trailing , allowed · `*` may sit mid-path · the more specific alias wins)
- `<script src="/x.js">` in HTML is searched from the page's folder up to the repo root, including `public/`
- tries extensions `.ts .tsx .js .jsx .mjs .cjs .mts .cts .json` and the folder's `index.*` · `./x.js` that is really `x.ts` is found too
- package names (`react`, `next/link`) = outside the repo, not checked
- files that exist but are not code (`.css .svg .png` …, vite's `?url`) are skipped, not counted as missing

**Roots (entry files):** every export of these files is treated as used
- Next.js: `app/**/{page,layout,route,loading,error,not-found,template,default,…}.tsx` · `pages/**` · `middleware` · `instrumentation`
- `*.config.{js,ts,mjs}` · `scripts/*` · `bin/*` · `main`/`index`/`server`/`cli` at the root or in `src/`
- paths referenced by `package.json` (`main`, `module`, `bin`, `exports`, `scripts`) and other config files (`wrangler.toml`, `vite.config` …)
- tests: `*.test.*` · `*.spec.*` · files in `tests/`, `test/`, `__tests__/`, `e2e/`
- files with no export at all, or starting with `#!` = self-running scripts
- add your own: `code.entry_files` (path globs)

| Found | Check | Severity |
|---|---|---|
| module file no one imports and that is not an entry | C2 `C2\|<file>` | warn |
| exported function/class no file imports and its own file does not use | C2 | warn · if it is a value (const object) or the name appears as a string → info |
| import `{x}` but the target does not export `x` (after following barrels) | C6 `C6\|<file>\|<target>#x` | error |
| import of a missing file, or a tsconfig alias that does not match | C6 `C6\|<file>\|<path>` | error |
| import of a file that is on disk but not read (an `exclude` folder such as `tests/fixtures`, or outside the roots) | — (no edge, not a fault) | — |
| files import each other in a cycle (`import type` not counted) | C1 | warn |

**Local variables:** parameters (including destructuring) apply to the whole function · `const`/`let`/`var` and nested functions apply only to the `{ }` block that declares them
So a `const fmt` in an `if` block does not shadow a file-level `fmt` used outside the block

**JSX/TS the tokenizer must handle with care (each has a test):** `</div>` and `<X/>` are not regexes · `don't` in JSX text is not a string ·
`x!/2` (non-null then divide) is not a regex · an object return type `(): {a: number} => …` is not a function body ·
a regex that ends a line with no `;` (`const re = /…/`) ends its statement (a `/` at a line end continues it only when it divides) ·
`class extends Base {…}` is a class with no name, not a class called `extends`

**A module kept in a variable:** `const m = await import("./x")` (also the later ones of one statement,
`const m = await import(…), n = await import(…)`) and `import * as m` — `m.f()` uses `f`, and so does
`const {f, g: h} = m` wherever it stands. Without this a test file written that way did not count as reaching `f`.

**Blind spots:**
- re-export through a variable (`export const api = {a, b}` then calling `api.a`) — `api` counts as used, `a` is not followed
- imports whose path is computed at runtime (`import(\`./${name}\`)`) · bundler aliases not in tsconfig (webpack/vite `resolve.alias`)
- no type knowledge: `obj.method()` could belong to any class — so class methods are info
- C4 (duplicate code) is not done for JS/TS yet
