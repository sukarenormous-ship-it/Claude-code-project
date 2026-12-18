# รูปแบบไฟล์

## config — `tools/graph-review.json`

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
