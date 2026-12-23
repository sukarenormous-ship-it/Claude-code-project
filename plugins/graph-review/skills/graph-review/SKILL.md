---
name: graph-review
description: >-
  ตรวจความสัมพันธ์ในคลังด้วยทฤษฎีกราฟ สองส่วน (1) หนังสือ HTML ใน docs/: อ้างอิงลอย, หน้าที่หน้าแรก
  เดินไปไม่ถึง, ศัพท์ใช้ก่อนบทที่นิยาม, นิยามซ้ำ, กล่อง 📖 ที่เนื้อบทไม่ใช้, ลำดับอ่านขาด
  (2) โค้ด Python / JavaScript / TypeScript (ES modules, JSX, Next.js, CommonJS) ของ repo ไหนก็ได้
  แม้ไม่มี config: import วน, โค้ด/ไฟล์ที่ไม่มีใครเรียก, export ที่ไม่มีใคร import, import ชื่อที่ไม่ได้
  export หรือไฟล์ที่ไม่มี, ฟังก์ชันซับซ้อนเกิน, โค้ดซ้ำ, ไฟล์ตัวเลข/หน้าที่เก่ากว่าสคริปต์ต้นทาง,
  ลำดับรันสคริปต์ และ "แก้ตรงนี้กระทบอะไร/ต้องรันเทสต์ไหน"
  (3) รอยต่อของงานใหม่กับของเดิม. Use when the user asks to ตรวจหนังสือ/ตรวจโค้ด/
  ตรวจความสอดคล้อง/หาลิงก์เสีย/ศัพท์ใช้ก่อนนิยาม/โค้ดตาย/โค้ดซ้ำ/import วน/ไฟล์ figures ค้าง/
  ต้องรันสคริปต์ไหนก่อน/แก้ไฟล์นี้กระทบอะไร/ของใหม่ประสานกับของเดิมไหม, asks for a dependency graph, or before
  the expert-panel step of knowledge-book. Not for writing chapters (use knowledge-book), not
  for judging whether content or numbers are correct, and not a linter for style or type errors.
---

# Graph Review — ตรวจความสัมพันธ์ด้วยกราฟ

สองชุดตรวจ ใช้ config เดียวกัน:
- **หนังสือ** — `analyze.py`: กราฟของหน้า · ศัพท์ในกล่อง 📖 · ลิงก์ · `<code>อ้างบท</code>` · การใช้ศัพท์
- **โค้ด** — `analyze_code.py`: กราฟของฟังก์ชัน · import · การเรียก · สคริปต์ ↔ ไฟล์ที่อ่าน/เขียน ↔ หน้าที่ใช้ตัวเลข

**ใช้กับ repo ไหนก็ได้** (skill กลาง — ติดตั้งเป็น plugin `graph-review` หรือ symlink ไว้ใน `.claude/skills/`):
- สคริปต์อยู่ใน `${CLAUDE_SKILL_DIR}/scripts` ของ skill นี้ (ถ้าตัวแปรนี้ไม่ถูกแทนค่า เช่นบน claude.ai ให้ใช้โฟลเดอร์ที่ SKILL.md นี้อยู่ เช่น `/mnt/skills/user/graph-review`) · รันจากในโฟลเดอร์ของ repo ที่จะตรวจ · ใช้ Python stdlib ล้วน
- หา config เองจากโฟลเดอร์ปัจจุบันขึ้นไปถึงราก git: `graph-review.json` · `.graph-review.json` · `.claude/graph-review.json` · `tools/graph-review.json`
- **ไม่มี config ก็ตรวจโค้ดได้:** อ่านทุกไฟล์ที่ git รู้จัก (เคารพ `.gitignore` ข้าม `node_modules`, `dist`, `.next`, `build`, `vendor` …) · หาหน้า HTML ที่โหลด `<script src>` เอง · หาไฟล์ entry ของ framework เอง
- ตรวจหนังสือต้องมี config (ต้องบอกว่าเล่มไหน บทไหน) — ถ้าผู้ใช้ขอตรวจหนังสือใน repo ที่ไม่มี ให้ร่าง config ตาม `references/schema.md` ให้ผู้ใช้ดูก่อน

**Claude ไม่คำนวณกราฟเอง** — หน้าที่ของ Claude คือคัดกรองผลโดยอ่านบริบทจริง แล้วอธิบายและเสนอวิธีแก้
ผู้ใช้ขอแค่ส่วนไหนให้รันส่วนนั้น ถ้าไม่ระบุให้ถาม หรือรันทั้งสองเมื่อขอ "ตรวจทั้งคลัง"

## คำสั่ง — หนังสือ

```bash
S="${CLAUDE_SKILL_DIR}/scripts"
python3 $S/analyze.py                                   # รายงานทั้งคลัง (error + warn · --all ดู info)
python3 $S/analyze.py --keys --json <scratchpad>/findings.json   # key สำหรับข้อยกเว้น + ผลเต็มเป็น JSON
python3 $S/analyze.py --changed docs/theory-part2.html  # B8: แก้หน้านี้แล้วต้องตรวจหน้าไหนต่อ
python3 $S/analyze.py --where "Sharpe ratio"            # ศัพท์นี้นิยามและถูกใช้ที่ไหน (ใช้ตอนคัดกรอง)
python3 $S/analyze.py --only B1,B3                      # เฉพาะบางการตรวจ
python3 -m unittest discover -s "${CLAUDE_SKILL_DIR}/tests"   # หลังแก้สคริปต์ของ skill
```

## คำสั่ง — โค้ด

```bash
python3 $S/analyze_code.py                              # รายงาน C1–C6, P1–P4 (--all ดู info, --keys ดู key)
python3 $S/analyze_code.py --changed tools/nq_figures.py:236-241   # แก้ช่วงนี้: ผู้เรียก · เทสต์ที่ต้องรัน · ไฟล์/หน้าที่ต้องผลิตใหม่
python3 $S/analyze_code.py --diff main                  # เหมือนข้างบน แต่เอาช่วงที่แก้จาก git diff (รวมไฟล์ใหม่)
python3 $S/analyze_code.py --order                      # ลำดับรันสคริปต์ (ต้นน้ำก่อน) พร้อมอ่าน/เขียนอะไร
python3 $S/analyze_code.py --stamp docs/nq-figures.json   # ตรายืนยันสำหรับ P3 หลังพิสูจน์แล้วว่าการแก้ไม่เปลี่ยนผล
python3 $S/analyze_code.py --root src --html index.html # จำกัดเฉพาะบางโฟลเดอร์ (ไม่ต้องมี config)
```

repo ที่ไม่เคยตรวจ: รัน `analyze_code.py --keys --json <scratchpad>/findings.json` ได้ทันที แล้วคัดกรอง
ถ้าผู้ใช้อยากเก็บข้อยกเว้น ให้สร้าง `graph-review.json` ที่ราก repo ที่มีแค่ `{"code": {"ignore": [...]}}`

config: ส่วน `books`/`mentions`/`ignore` เป็นของหนังสือ · ส่วน `code` เป็นของโค้ด (roots, html_entries, entry_files, เกณฑ์, pipeline.feeds/declare/verified, ignore ของตัวเอง)
ออกด้วยรหัส 1 เมื่อมีผลระดับ error ที่ไม่ได้ยกเว้น · ใช้ stdlib ล้วน ไม่ต้องติดตั้งอะไร

## คำสั่ง — รอยต่อ

```bash
python3 $S/seam.py main --all --keys       # ของใหม่แตะของเดิมตรงไหน และตรงนั้นขาดอะไร (S1–S5)
```

ความหมาย วิธีคัดกรอง และสิ่งที่ต้องตรวจเองเพราะกราฟมองไม่เห็น: `references/checks-seam.md`

## การตรวจหนังสือ

| รหัส | ตรวจอะไร | ระดับ |
|---|---|---|
| B1 | อ้างอิงลอย: `href` หรือ `<code>ชื่อบท</code>` ที่ไม่มีไฟล์และไม่อยู่ในรายชื่อเล่มภายนอก · anchor `#id` ที่หน้าปลายทางไม่มี | error · warn |
| B2 | หน้าที่เดินลิงก์จาก `roots` ไปไม่ถึง (รายงานเฉพาะ "ทางเข้า" ของแต่ละกลุ่ม) | warn |
| B3 | ใช้ศัพท์ก่อนบทที่นิยาม ในเล่มเดียวกัน | warn · ครั้งแรกมีคำชี้ไปบทหลัง → info |
| B4 | ศัพท์นิยามซ้ำหลายบท | warn ในเล่ม · info ข้ามเล่ม |
| B5 | ศัพท์ในกล่องไม่โผล่ในเนื้อบท (ไม่นับชั้น ⚪ "ไว้เปิดอ้างอิง") | info |
| B6 | บทไม่มีลิงก์ไปบทถัดไปในลำดับอ่าน · บทไม่อยู่ในสารบัญ | warn · info |
| B7 | บทไม่มีกล่องศัพท์ — B3–B5 ตรวจบทนี้ไม่ได้ | info |
| B8 | `--changed`: หน้าที่อ้างถึง หรือใช้ศัพท์ที่นิยามใน หน้าที่แก้ | รายงานผลกระทบ |

นิยามทางกราฟ วิธีจับ และผลผิดที่รู้แล้วของแต่ละข้อ: `references/checks-book.md`

## การตรวจโค้ด

| รหัส | ตรวจอะไร | ระดับ |
|---|---|---|
| C1 | import วนกัน (SCC) | warn · ทุกเส้นเป็น import ในฟังก์ชัน → info |
| C2 | โค้ดที่เดินจากราก (main, เทสต์, โค้ดระดับไฟล์, หน้า HTML, ไฟล์ entry ของ framework) ไปไม่ถึง · ES module ที่ไม่มีใคร import ทั้งไฟล์ · export ที่ไม่มีใคร import | warn · เมธอด/ชื่อในสตริง/export ที่เป็นค่า/มีแต่เทสต์เรียก → info |
| C3 | cyclomatic complexity | Python info ≥ 11 · warn ≥ 21 · JS/TS info ≥ 21 · warn ≥ 41 |
| C4 | ฟังก์ชันซ้ำ ต่างกันแค่ชื่อตัวแปร (hash ของ AST ที่เปลี่ยนชื่อแล้ว) | warn |
| C5 | ชื่อ global ของ JS ชนกันข้ามไฟล์ที่โหลดในหน้าเดียวกัน (สคริปต์ธรรมดา ไม่ใช่ ES module) | warn |
| C6 | JS เรียก `Mod.x` ที่ไม่ได้ export · ใช้ของจากไฟล์ที่โหลดทีหลังหรือไม่ได้โหลด · ES module import ชื่อที่ปลายทางไม่ได้ export หรือไฟล์ที่ไม่มี | error · warn |
| P1 | สคริปต์ผลิตไฟล์ให้กันเป็นวง | error |
| P2 | สคริปต์อ่านไฟล์ที่ไม่มีและไม่มีใครผลิต | warn |
| P3 | ไฟล์ผลลัพธ์/หน้าผลิตก่อนที่สคริปต์หรือข้อมูลต้นทางจะเปลี่ยนจริง (git · Python เทียบ AST จึงไม่นับ comment) — รายงานที่ต้นเหตุพร้อมปลายน้ำ | warn |
| P4 | ไฟล์ข้อมูลที่ผลิตแล้วไม่มีใครอ่านและไม่ได้ผูก feeds | info |

นิยาม ราก วิธีจับ และจุดบอดของแต่ละข้อ: `references/checks-code.md`

## ขั้นตอน (ทำทุกครั้ง)

1. รัน `analyze.py` หรือ `analyze_code.py` ด้วย `--keys --json <scratchpad>/findings.json`
2. คัดกรอง **ทุก** ผลระดับ error และ warn ตาม `references/triage.md`
   - เปิดไฟล์ที่บรรทัดนั้นแล้วอ่านบริบทจริงก่อนตัดสิน ห้ามตัดสินจากข้อความในรายงานอย่างเดียว
   - แยกเป็นสามกอง:
     - **ปัญหาจริง** → รายงาน
     - **ผลผิดหรือตั้งใจ** → เสนอเพิ่ม `ignore` (key + reason) ใน config
     - **เป็นการตัดสินใจของผู้เขียน** (เช่น ทั้งเล่มไม่มีลิงก์บทถัดไป) → ถามผู้ใช้
3. รายงานเป็นภาษาไทย ตามลำดับนี้:
   - ตัวเลขสรุป
   - ปัญหาจริง เรียงตามความรุนแรง แต่ละข้อบอก ไฟล์:บรรทัด · เกิดอะไร · ทำไมสำคัญ · แก้ยังไง
   - ข้อยกเว้นที่เสนอ พร้อมเหตุผล
   - คำถามถึงผู้เขียน
4. แก้หนังสือหรือโค้ดเฉพาะเมื่อผู้ใช้สั่ง
   - หนังสือ → ทำตามกฎของ skill `knowledge-book`
   - โค้ด → รัน `--changed` ก่อนแก้ เพื่อรู้ผู้เรียกและเทสต์ที่ต้องรัน
   - แก้แล้วรันซ้ำให้ผลนั้นหายไป
5. ถ้าแก้ config หรือสคริปต์ ให้รันเทสต์ก่อน commit

## กฎ

- **ห้ามแก้สคริปต์เพื่อให้ผลเงียบ**
  - ผลผิดเฉพาะจุด → ใช้ `ignore`
  - ผลผิดที่เป็นแบบแผน (คำกว้างอย่าง "spread") → ใช้ `ignore_terms`
  - แก้สคริปต์เฉพาะเมื่อเป็นบั๊กจริง และเพิ่มกรณีนั้นลงใน `tests/fixtures/book`, `tests/fixtures/code` หรือ `tests/fixtures/esm` ทุกครั้ง
- ทุกข้อยกเว้นต้องมี `reason` ที่บอกว่าทำไมจึงไม่ใช่ปัญหา ข้อยกเว้นที่ไม่ตรงกับผลใดแล้ว รายงานจะบอก ให้ลบทิ้ง
- กราฟจับได้เฉพาะสิ่งที่กราฟแทนได้ ไม่ได้ตรวจความถูกต้องของเนื้อหา สูตร หรือสำนวน จึงยังต้องมีคณะผู้เชี่ยวชาญของ knowledge-book
- เมื่อเพิ่มเล่มใหม่ ให้เพิ่มลงใน `books` ของ config (regex ของ chapters + `order_from` หน้าสารบัญ)
- ถ้ามีบทนำที่ตั้งใจเล่าล่วงหน้าทั้งเล่ม ให้ใส่ไว้ใน `preview` แทนการยกเว้นทีละคำ
- เมื่อเพิ่มสคริปต์ที่ผลิตตัวเลขให้หน้าใหม่ ให้เพิ่มคู่ `ไฟล์ตัวเลข → หน้า` ใน `code.pipeline.feeds` ไม่อย่างนั้น P3 ตรวจความสดของหน้าไม่ได้
- ตราใน `code.pipeline.verified` (P3) ใส่ได้เฉพาะเมื่อพิสูจน์แล้วว่าผลไม่เปลี่ยน (`--check` ผ่าน หรือพิสูจน์เทียบเท่า) และ `reason` ต้องบอกว่ายืนยันด้วยวิธีไหน ยังขาดอะไร
- ผลของการตรวจโค้ดเป็น heuristic: ไม่รู้ชนิดตัวแปร และ JS/TS อ่านแบบไม่ parse เต็ม จึงห้ามลบโค้ดตามผล C2 โดยไม่ค้นชื่อนั้นทั้ง repo ก่อน
- ไฟล์ที่ถูกเรียกจากที่ตัวตรวจไม่เห็น (โหลดผ่าน plugin ของ bundler, CLI ภายนอก) → ใส่ glob ใน `code.entry_files` แทนการยกเว้นทีละ export
- ตรวจ repo ของคนอื่น: อ่านอย่างเดียว ห้ามเขียน config หรือแก้โค้ดลง repo นั้นจนกว่าผู้ใช้สั่ง

## ไฟล์ใน skill นี้

- `scripts/graphcore.py` — อัลกอริทึมกราฟ: BFS, SCC (Tarjan), topological sort, longest path, articulation point
- `scripts/extract_book.py` — HTML → กราฟ (`--out graph.json` ใช้ดูกราฟดิบ)
- `scripts/analyze.py` — การตรวจ B1–B8 + รายงาน + `--where`
- `scripts/extract_code.py` — Python (ast) + JS สคริปต์ธรรมดา/IIFE + ไฟล์ที่สคริปต์อ่าน/เขียน → กราฟ · หาไฟล์และ config เอง
- `scripts/extract_esm.py` — ES module / TypeScript / JSX / CommonJS: import-export, barrel, alias ใน tsconfig, ไฟล์ entry
- `scripts/jslex.py` — ตัวตัดคำ JS/TS/JSX ที่ใช้ร่วมกัน (ลบ comment/สตริง/regex แล้วนับปีกกา)
- `scripts/seam.py` — การตรวจรอยต่อ S1–S5 เทียบกับ commit ก่อนเริ่มงาน
- `scripts/analyze_code.py` — การตรวจ C1–C6, P1–P4 + ผลกระทบ + ลำดับรัน
- `references/schema.md` — รูปแบบ config · graph.json · findings.json
- `references/checks-book.md` · `references/checks-code.md` — รายละเอียดแต่ละการตรวจ
- `references/triage.md` — วิธีคัดกรอง พร้อมตัวอย่างจากการรันกับคลังจริง
- `tests/` — unit test ของอัลกอริทึม · หนังสือจำลอง · repo จำลอง (Python/JS และโปรเจกต์ TS แบบ Next.js) ที่ฝังข้อผิดไว้ทีละแบบ
