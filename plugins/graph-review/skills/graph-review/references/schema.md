# File formats

Contents: config — `graph-review.json` · graph.json — `extract_book.py --out` or `analyze.py --graph` · findings.json — `analyze.py --json` · config `code` section — used by `analyze_code.py` · graph.json for code — `analyze_code.py --graph` or `extract_code.py --out`

## config — `graph-review.json`

Scripts find it themselves, from the current folder up to the git root (never leaving the repo), in this order:
`graph-review.json` → `.graph-review.json` → `.claude/graph-review.json` → `tools/graph-review.json` · or pass `--config`
Code checks need no config · book checks need one

All paths are relative to the folder holding the config file. Every key starting with `_` is a comment; scripts do not read it.

| Key | Meaning |
|---|---|
| `docs_dir` | Book folder |
| `extra_dirs` | Other folders `<code>stem</code>` may point into, e.g. the root holding `payoff-builder.html` |
| `roots` | Start pages for B2 |
| `books[]` | `id`, `title`, `chapters` (stem regex), `order_from` (TOC page whose link order is the reading order) or `order` (list of stems), `preview` (chapters B3 does not check) |
| `external[]` | `pattern` (stem regex) and `note`, for volumes outside the repo |
| `glossary.box_title` | Title of the glossary box |
| `chapter_like` | Stem regex treated as a chapter name; decides which `<code>` is a chapter reference |
| `mentions` | `min_latin`, `min_thai`, `exclude_tags`, `exclude_box_titles` (starts-with), `exclude_classes`, `exclude_regex`, `forward_pointer` (regex), `pointer_window` |
| `ignore_terms[]` | `term` and `reason` — names not used to match term usage |
| `ignore[]` | `key` (supports glob `*`) and `reason` — findings to ignore |

## graph.json — `extract_book.py --out` or `analyze.py --graph`

```json
{
  "meta": {"config": "...", "docs": "docs", "books": [{"id", "title", "order": [stem], "not_in_toc", "order_from", "preview"}],
           "no_glossary": [stem]},
  "nodes": [
    {"id": "page:nq-part1", "kind": "page", "file": "docs/nq-part1.html", "book": "nq", "order": 1},
    {"id": "term:EMA", "kind": "term", "label": "...", "aliases": [], "matchable": [],
     "defined_at": [{"page": "nq-part3", "line": 274, "tier": "core|reference"}]},
    {"id": "ext:vp-part1", "kind": "external"}, {"id": "missing:x.html", "kind": "missing"}
  ],
  "edges": [
    {"src": "page:a", "dst": "page:b", "kind": "links_to", "line": 12, "anchor": "sec", "anchor_ok": true},
    {"src": "page:a", "dst": "ext:vp-part1", "kind": "refers_to", "line": 40, "text": "vp-part1"},
    {"src": "page:a", "dst": "term:EMA", "kind": "defines", "line": 274, "tier": "core"},
    {"src": "page:a", "dst": "term:EMA", "kind": "mentions", "line": 31, "lines": [31, 64], "count": 2,
     "as": ["EMA"], "pointed": 0, "first_pointed": false}
  ]
}
```

## findings.json — `analyze.py --json`

```json
{
  "findings": [{"check": "B3", "severity": "error|warn|info", "key": "B3|nq-part0|...",
                "file": "docs/nq-part0.html", "line": 31, "message": "...", "evidence": {}}],
  "ignored": [{"...": "a finding that matches ignore", "ignored_because": "reason"}],
  "stale_ignores": [{"key": "...", "reason": "..."}],
  "impact": {"<edited stem>": {"<affected stem>": ["reason", "..."]}}
}
```

**Key format** (for writing `ignore`):

| Check | Key format |
|---|---|
| B1 | `B1\|<source>\|<target[#anchor]>` |
| B2 | `B2\|<stem>` or `B2\|book:<id>` |
| B3 | `B3\|<using chapter>\|<term name>` |
| B4 | `B4\|<term name>` |
| B5 | `B5\|<chapter>\|<term name>` |
| B6 | `B6\|<chapter>\|<next chapter>` or `B6\|book:<id>` or `B6\|toc\|<chapter>` |
| B7 | `B7\|<chapter>` |

---

## config `code` section — used by `analyze_code.py`

| Key | Meaning |
|---|---|
| `roots` | Code folders/files to read (`.py .js .mjs .cjs .jsx .ts .tsx .mts .cts` · not `.d.ts`) · omitted = whole repo · in a git repo only files git knows (respects `.gitignore`) |
| `repo_root` | Root for relative paths · omitted = git root containing the config |
| `exclude` | Folder names to skip (defaults include `fixtures`, `node_modules`, `__pycache__`, `dist`, `build`, `.next`, `coverage`, `vendor`) |
| `html_entries` | Pages that load JS with `<script src>` — give C5/C6 the load order and C2 the inline handlers · omitted = auto-find `.html` pages whose `<script src>` points at files in the repo |
| `entry_files` | Globs of ES module files called from outside the graph (added to the auto-detected ones) — every export counts as used, and the file is not reported as imported by nothing |
| `entrypoints` | Globs of `file::name` treated as roots (called from outside the graph) |
| `complexity` | `{"info": 11, "warn": 21}` — Python |
| `complexity_js` | `{"info": 21, "warn": 41}` — ES module / TypeScript (also counts `&&` `\|\|` `??` ternary) |
| `duplicate_min_nodes` | Minimum AST size for C4 (default 40) |
| `pipeline.feeds` | `{"numbers file": ["page (glob ok)"]}` — pages that print numbers from that file |
| `pipeline.declare[]` | `{"script", "writes": [glob], "reads": [glob]}` — reads/writes whose paths are computed at runtime |
| `pipeline.verified[]` | `{"output", "input", "blob", "reason"}` — P3 verification stamp: this input version (blob from `git hash-object`) gives the same output · create with `--stamp` · expires by itself when the input changes |
| `pipeline.data_ext` | Extensions P4 counts as data files |
| `ignore[]` | `key` (glob ok) + `reason` — separate from the book's `ignore` |

`--root DIR … [--html PAGE …]` can replace the config entirely (no feeds/ignore)
No config and no `--root` = check the whole repo with defaults

## graph.json for code — `analyze_code.py --graph` or `extract_code.py --out`

```json
{
  "meta": {"repo": "/abs/path", "roots": ["tools"], "js_order": {"index.html": ["mod:js/a.js"]},
           "parse_errors": ["x.py:12 invalid syntax"]},
  "nodes": [
    {"id": "mod:tools/a.py", "kind": "module", "lang": "py|js|ts|html", "file": "tools/a.py", "is_test": false, "esm": false, "entry": false},
    {"id": "sym:tools/a.py::C.run", "kind": "function|method|class|module|value", "lang": "py",
     "file": "tools/a.py", "line": 10, "end": 30, "name": "run", "cls": "sym:tools/a.py::C",
     "decorated": false, "is_test": false, "exported": false},
    {"id": "file:docs/x.json", "kind": "file", "file": "docs/x.json", "glob": false},
    {"id": "ext:env:NQ_DATA_DIR", "kind": "external", "name": "$NQ_DATA_DIR"}
  ],
  "edges": [
    {"src": "mod:a", "dst": "mod:b", "kind": "imports", "line": 3, "lazy": false},
    {"src": "sym:a::f", "dst": "sym:b::g", "kind": "uses", "line": 12, "load": false},
    {"src": "sym:a::f", "dst": "missing:Mod.x", "kind": "uses", "line": 12, "missing": true},
    {"src": "sym:a::C", "dst": "sym:a::C.run", "kind": "member", "reason": "dunder|override|attr"},
    {"src": "mod:a", "dst": "file:docs/x.json", "kind": "writes", "line": 40},
    {"src": "file:docs/x.json", "dst": "mod:b", "kind": "reads", "line": 8},
    {"src": "mod:index.html", "dst": "mod:js/a.js", "kind": "loads", "line": 63}
  ],
  "complexity": [{"sym": "sym:a::f", "value": 7, "line": 10}]
}
```

Kind `module` with an id starting with `sym:` is a JS IIFE module (`const App = (() => {…})()`)

`--json` for the report = `{"findings": [...], "skipped": [...]}` (same finding format as the book's)
`--json` with `--changed`/`--diff` = a list of `{file, ranges, symbols, callers, transitive, tests, entry, twins, outputs, downstream, pages}`

**Key format for code:**

| Check | Key format |
|---|---|
| C1 | `C1\|<file>,<file>…` (alphabetical) |
| C2 · C3 | `C2\|<file>::<name>` e.g. `C3\|tools/nq_qa.py::main` |
| C4 | `C4\|<file>::<name>,<file>::<name>…` |
| C5 | `C5\|<global name>` |
| C6 | `C6\|<file>::<caller>\|<Mod.x>` or `C6\|<page>\|<using symbol>\|<used symbol>` |
| P1 | `P1\|<script>,<script>…` |
| P2 | `P2\|<script>\|<path or glob>` |
| P3 | `P3\|<output file>` · `P3\|<page>\|<numbers file>` · `P3\|verified\|<output>\|<input>` (unused stamp) |
| P4 | `P4\|<file>` |
