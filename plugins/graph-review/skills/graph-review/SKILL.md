---
name: graph-review
description: >-
  Maps who calls, imports and tests what, by building a dependency graph of a Python/JavaScript/TypeScript repo.
  Use BEFORE editing, renaming, splitting, refactoring or deleting an existing function or file (shows its source,
  callers and tests in one command), AFTER editing (finds newly broken links and changed lines no test protects),
  before merging or reviewing a branch, and when asked to find unused code or files, circular imports, broken imports
  or duplicate functions, or to review or clean up a codebase.
  Also checks HTML books for broken links, unreachable pages and terms used before they are defined.
  ใช้ก่อนแก้/ลบ/แยก/เปลี่ยนชื่อโค้ดเดิม, หลังแก้เสร็จ, ก่อน merge, ตรวจโค้ด, หาโค้ดตาย, import วน, แก้ตรงนี้กระทบอะไร,
  เทสต์คุมไหม, ตรวจหนังสือ, หาลิงก์เสีย.
  Not for logic bugs, style, or checking whether content is correct.
---

# Graph Review — ตรวจความสัมพันธ์ด้วยกราฟ

สคริปต์สร้างกราฟและตรวจ (Python stdlib ล้วน รันจากในโฟลเดอร์ของ repo ไหนก็ได้ ไม่ต้องมี config)
Claude อ่านบริบทจริง ตัดสิน และอธิบาย — ไม่คำนวณกราฟเอง

เขียน path เต็มในทุกคำสั่ง และรันทีละคำสั่ง ไม่เก็บ path ในตัวแปร shell — ไม่อย่างนั้นระบบจะถามอนุญาตทุกครั้ง
(ถ้า `${CLAUDE_SKILL_DIR}` ไม่ถูกแทนค่า เช่นบน claude.ai ให้ใช้โฟลเดอร์ที่ SKILL.md นี้อยู่)

## เขียนหรือแก้โค้ด

| ตอนไหน | คำสั่ง | ได้อะไร |
|---|---|---|
| **ก่อน** แก้/ลบ/เปลี่ยนชื่อของเดิม | `python3 "${CLAUDE_SKILL_DIR}/scripts/look.py" ชื่อ [ชื่อ…]` | ตัวโค้ด · ผู้เรียกพร้อมบรรทัดที่เรียก · สิ่งที่มันใช้ · เทสต์ที่เดินถึง |
| **หลัง** แก้เสร็จ | `python3 "${CLAUDE_SKILL_DIR}/scripts/check_change.py"` | ปัญหาที่เพิ่งเกิด · บรรทัดที่แก้แต่ไม่มีเทสต์คุม (ไม่เกินราว 1 นาที) |
| **ก่อน merge** | `python3 "${CLAUDE_SKILL_DIR}/scripts/check_change.py" main` แล้ว `/code-review` | ข้างบนทั้ง branch + บั๊กเชิงตรรกะ ซึ่งกราฟหาไม่ได้ |

`look.py` รับ `ชื่อ` · `ไฟล์::ชื่อ` · `ไฟล์:บรรทัด` · `ไฟล์` (สรุปทั้งไฟล์) และ `A B --path` (A เรียกไปถึง B ทางไหน)
ใช้แทนการ grep หาชื่อแล้วเปิดทีละไฟล์ — โค้ดที่แสดงคือเนื้อไฟล์ปัจจุบัน ไม่ต้องอ่านซ้ำ

**ไม่ต้องใช้** เมื่อแก้จุดเล็กที่ใช้ในไฟล์เดียว หรือ repo ไม่มีเทสต์และไม่มีผู้เรียกข้ามไฟล์ — รันเทสต์ตามปกติพอ

หลัง `check_change.py`:
- ปัญหาที่เพิ่งเกิด → แก้ก่อนไปต่อ
- บรรทัดที่เทสต์ไม่คุม → เปิดอ่าน แล้วเลือก: เขียนเทสต์ (ตัวเลข เงิน ความเสี่ยง การเขียนไฟล์) หรือบอกผู้ใช้ว่าไม่คุ้มเพราะอะไร (ข้อความหน้าจอ) · ห้ามเขียนเทสต์ที่ลอกโค้ดเพียงเพื่อให้รายงานเงียบ
- มันรันเทสต์ของ repo ซ้ำหลายรอบกับโค้ดที่ถูกทำให้ผิด **บนสำเนาชั่วคราว** · ถ้าเทสต์ต่อฐานข้อมูล บริการ หรือบัญชีจริง ให้ใช้ `--no-tests`

ความหมาย จุดบอด และตัวเลือก: `references/checks-change.md`

## ตรวจทั้ง repo หรือดูผลกระทบ

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --keys --json <scratchpad>/findings.json   # C1–C6, P1–P4 (--all ดู info)
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --diff main                  # ช่วงที่แก้ทั้งหมด: ผู้เรียก · เทสต์ที่ต้องรัน · ไฟล์/หน้าที่ต้องผลิตใหม่
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --changed tools/nq_figures.py:236-241      # เหมือนข้างบน ระบุช่วงเอง
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --order                      # ลำดับรันสคริปต์ (ต้นน้ำก่อน)
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --stamp docs/nq-figures.json # ตรายืนยันสำหรับ P3 หลังพิสูจน์ว่าการแก้ไม่เปลี่ยนผล
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --root src --html index.html # จำกัดเฉพาะบางโฟลเดอร์
python3 "${CLAUDE_SKILL_DIR}/scripts/seam.py" main --all --keys                    # งานใหญ่: ของใหม่แตะของเดิมตรงไหน (S1–S5)
```

- อ่านทุกไฟล์ที่ git รู้จัก หา HTML ที่โหลด `<script src>` และไฟล์ entry ของ framework เอง
- config (ถ้ามี) หาเองจากโฟลเดอร์ปัจจุบันถึงราก git: `graph-review.json` · `.graph-review.json` · `.claude/graph-review.json` · `tools/graph-review.json` — รูปแบบใน `references/schema.md`
- เก็บข้อยกเว้นอย่างเดียวใช้แค่ `{"code": {"ignore": [...]}}`
- ออกด้วยรหัส 1 เมื่อมีผลระดับ error ที่ไม่ได้ยกเว้น

## ตรวจหนังสือ HTML

ต้องมี config ที่บอกว่าเล่มไหน บทไหน — ถ้าไม่มี ให้ร่างตาม `references/schema.md` ให้ผู้ใช้ดูก่อน

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze.py" --keys --json <scratchpad>/findings.json   # รายงานทั้งคลัง B1–B7 (--all ดู info · --only B1,B3)
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze.py" --changed docs/theory-part2.html  # B8: แก้หน้านี้แล้วต้องตรวจหน้าไหนต่อ
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze.py" --where "Sharpe ratio"            # ศัพท์นี้นิยามและถูกใช้ที่ไหน (ใช้ตอนคัดกรอง)
```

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

## ขั้นตอนเมื่อขอให้ตรวจทั้งคลัง

1. รัน `analyze.py` หรือ `analyze_code.py` ด้วย `--keys --json <scratchpad>/findings.json` — เฉพาะส่วนที่ผู้ใช้ขอ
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
   - โค้ด → `look.py` ก่อนแก้ `check_change.py` หลังแก้
   - แก้แล้วรันซ้ำให้ผลนั้นหายไป
5. ถ้าแก้ config หรือสคริปต์ของ skill ให้รันเทสต์ก่อน commit: `python3 -m unittest discover -s "${CLAUDE_SKILL_DIR}/tests"`

## กฎ

- **ห้ามแก้สคริปต์เพื่อให้ผลเงียบ**
  - ผลผิดเฉพาะจุด → ใช้ `ignore`
  - ผลผิดที่เป็นแบบแผน (คำกว้างอย่าง "spread") → ใช้ `ignore_terms`
  - แก้สคริปต์เฉพาะเมื่อเป็นบั๊กจริง และเพิ่มกรณีนั้นลงใน `tests/fixtures/book`, `tests/fixtures/code`, `tests/fixtures/esm` หรือ `tests/test_resolve.py` ทุกครั้ง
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

- `scripts/look.py` · `scripts/check_change.py` (+ `mutate.py` ใส่บั๊กและรันเทสต์บนสำเนา) — ใช้ตอนเขียนโค้ด
- `scripts/analyze_code.py` · `scripts/seam.py` · `scripts/analyze.py` — ตรวจโค้ด · รอยต่อ · หนังสือ
- `scripts/extract_code.py` · `extract_esm.py` · `jslex.py` · `extract_book.py` · `graphcore.py` — สร้างกราฟและอัลกอริทึม
- `references/checks-change.md` · `checks-code.md` · `checks-seam.md` · `checks-book.md` — นิยาม วิธีจับ และจุดบอด
- `references/triage.md` — วิธีคัดกรอง พร้อมตัวอย่างจริง · `references/schema.md` — รูปแบบ config และ JSON
- `tests/` — unit test กับ repo และหนังสือจำลอง · `tests/triggers/` — ชุดวัดว่า Claude เรียก skill เองไหม
