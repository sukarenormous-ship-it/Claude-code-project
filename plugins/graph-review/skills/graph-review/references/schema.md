# รูปแบบไฟล์

สารบัญ: config — `graph-review.json` · graph.json — `extract_book.py --out` หรือ `analyze.py --graph` · findings.json — `analyze.py --json` · config ส่วน `code` — ใช้โดย `analyze_code.py` · graph.json ของโค้ด — `analyze_code.py --graph` หรือ `extract_code.py --out`

## config — `graph-review.json`

สคริปต์หาเองจากโฟลเดอร์ปัจจุบันขึ้นไปถึงราก git (ไม่ข้ามออกนอก repo) ตามลำดับ:
`graph-review.json` → `.graph-review.json` → `.claude/graph-review.json` → `tools/graph-review.json` · หรือส่ง `--config`
ตรวจโค้ดไม่ต้องมี config · ตรวจหนังสือต้องมี

path ทั้งหมดนับจากโฟลเดอร์ที่ไฟล์ config อยู่ ทุกคีย์ที่ขึ้นต้นด้วย `_` เป็นคำอธิบาย สคริปต์ไม่อ่าน

| คีย์ | ความหมาย |
|---|---|
| `docs_dir` | โฟลเดอร์หนังสือ |
| `extra_dirs` | โฟลเดอร์อื่นที่ `<code>stem</code>` ชี้ไปได้ เช่น root ที่มี `payoff-builder.html` |
| `roots` | หน้าเริ่มของ B2 |
| `books[]` | `id`, `title`, `chapters` (regex ของ stem), `order_from` (หน้าสารบัญที่ใช้ลำดับลิงก์เป็นลำดับอ่าน) หรือ `order` (ลิสต์ stem), `preview` (บทที่ B3 ไม่ตรวจ) |
| `external[]` | `pattern` (regex ของ stem) และ `note` สำหรับเล่มที่อยู่นอก repo |
| `glossary.box_title` | ชื่อกล่องศัพท์ |
| `chapter_like` | regex ของ stem ที่ถือว่าเป็นชื่อบท ใช้ตัดสินว่า `<code>` ไหนเป็นการอ้างบท |
| `mentions` | `min_latin`, `min_thai`, `exclude_tags`, `exclude_box_titles` (ขึ้นต้นด้วย), `exclude_classes`, `exclude_regex`, `forward_pointer` (regex), `pointer_window` |
| `ignore_terms[]` | `term` และ `reason` — ชื่อเรียกที่ไม่ใช้จับการใช้ศัพท์ |
| `ignore[]` | `key` (รองรับ glob `*`) และ `reason` — ผลที่ยกเว้น |

## graph.json — `extract_book.py --out` หรือ `analyze.py --graph`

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
  "ignored": [{"...": "ผลที่ตรงกับ ignore", "ignored_because": "reason"}],
  "stale_ignores": [{"key": "...", "reason": "..."}],
  "impact": {"<stem ที่แก้>": {"<stem ที่กระทบ>": ["เหตุผล", "..."]}}
}
```

**รูปแบบ key** (ใช้เขียน `ignore`):

| การตรวจ | รูปแบบ key |
|---|---|
| B1 | `B1\|<ต้นทาง>\|<ปลายทาง[#anchor]>` |
| B2 | `B2\|<stem>` หรือ `B2\|book:<id>` |
| B3 | `B3\|<บทที่ใช้>\|<ชื่อศัพท์>` |
| B4 | `B4\|<ชื่อศัพท์>` |
| B5 | `B5\|<บท>\|<ชื่อศัพท์>` |
| B6 | `B6\|<บท>\|<บทถัดไป>` หรือ `B6\|book:<id>` หรือ `B6\|toc\|<บท>` |
| B7 | `B7\|<บท>` |

---

## config ส่วน `code` — ใช้โดย `analyze_code.py`

| คีย์ | ความหมาย |
|---|---|
| `roots` | โฟลเดอร์/ไฟล์โค้ดที่อ่าน (`.py .js .mjs .cjs .jsx .ts .tsx .mts .cts` · ไม่นับ `.d.ts`) · ไม่ใส่ = ทั้ง repo · ใน git repo อ่านเฉพาะไฟล์ที่ git รู้จัก (เคารพ `.gitignore`) |
| `repo_root` | รากที่ใช้ทำ path สัมพัทธ์ · ไม่ใส่ = รากของ git ที่ config อยู่ |
| `exclude` | ชื่อโฟลเดอร์ที่ข้าม (ค่าตั้งต้นรวม `fixtures`, `node_modules`, `__pycache__`, `dist`, `build`, `.next`, `coverage`, `vendor`) |
| `html_entries` | หน้าที่โหลด JS ด้วย `<script src>` — ให้ลำดับโหลดแก่ C5/C6 และ inline handler แก่ C2 · ไม่ใส่ = หาหน้า `.html` ที่มี `<script src>` ชี้ไฟล์ใน repo เอง |
| `entry_files` | glob ของไฟล์ ES module ที่ถูกเรียกจากนอกกราฟ (เพิ่มจากที่หาเอง) — export ทุกตัวถือว่าถูกใช้ ไฟล์ไม่ถูกรายงานว่าไม่มีใคร import |
| `entrypoints` | glob ของ `ไฟล์::ชื่อ` ที่ถือเป็นราก (ถูกเรียกจากนอกกราฟ) |
| `complexity` | `{"info": 11, "warn": 21}` — Python |
| `complexity_js` | `{"info": 21, "warn": 41}` — ES module / TypeScript (นับ `&&` `\|\|` `??` ternary ด้วย) |
| `duplicate_min_nodes` | ขนาด AST ขั้นต่ำของ C4 (ค่าตั้งต้น 40) |
| `pipeline.feeds` | `{"ไฟล์ตัวเลข": ["หน้า (glob ได้)"]}` — หน้าที่พิมพ์ตัวเลขจากไฟล์นั้น |
| `pipeline.declare[]` | `{"script", "writes": [glob], "reads": [glob]}` — การอ่าน/เขียนที่ path คำนวณตอนรัน |
| `pipeline.verified[]` | `{"output", "input", "blob", "reason"}` — ตรายืนยันของ P3: อินพุตเวอร์ชันนี้ (blob จาก `git hash-object`) ให้ผลเท่าเดิม · สร้างด้วย `--stamp` · หมดอายุเองเมื่ออินพุตเปลี่ยน |
| `pipeline.data_ext` | นามสกุลที่ P4 นับเป็นไฟล์ข้อมูล |
| `ignore[]` | `key` (glob ได้) + `reason` — แยกจาก `ignore` ของหนังสือ |

`--root DIR … [--html PAGE …]` ใช้แทน config ได้ทั้งหมด (ไม่มี feeds/ignore)
ไม่มี config และไม่ส่ง `--root` = ตรวจทั้ง repo ด้วยค่าตั้งต้น

## graph.json ของโค้ด — `analyze_code.py --graph` หรือ `extract_code.py --out`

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

ชนิด `module` ที่ id ขึ้นต้นด้วย `sym:` คือโมดูล IIFE ของ JS (`const App = (() => {…})()`)

`--json` ของรายงาน = `{"findings": [...], "skipped": [...]}` (รูปแบบ finding เดียวกับของหนังสือ)
`--json` คู่กับ `--changed`/`--diff` = list ของ `{file, ranges, symbols, callers, transitive, tests, entry, twins, outputs, downstream, pages}`

**รูปแบบ key ของโค้ด:**

| การตรวจ | รูปแบบ key |
|---|---|
| C1 | `C1\|<ไฟล์>,<ไฟล์>…` (เรียงตามตัวอักษร) |
| C2 · C3 | `C2\|<ไฟล์>::<ชื่อ>` เช่น `C3\|tools/nq_qa.py::main` |
| C4 | `C4\|<ไฟล์>::<ชื่อ>,<ไฟล์>::<ชื่อ>…` |
| C5 | `C5\|<ชื่อ global>` |
| C6 | `C6\|<ไฟล์>::<ผู้เรียก>\|<Mod.x>` หรือ `C6\|<หน้า>\|<ผู้ใช้>\|<ของที่ถูกใช้>` |
| P1 | `P1\|<สคริปต์>,<สคริปต์>…` |
| P2 | `P2\|<สคริปต์>\|<path หรือ glob>` |
| P3 | `P3\|<ไฟล์ผลลัพธ์>` · `P3\|<หน้า>\|<ไฟล์ตัวเลข>` · `P3\|verified\|<ผลลัพธ์>\|<อินพุต>` (ตราที่ไม่ได้ใช้) |
| P4 | `P4\|<ไฟล์>` |
