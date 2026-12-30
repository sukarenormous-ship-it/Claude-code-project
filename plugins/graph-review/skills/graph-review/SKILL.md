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

## ตรวจทั้ง repo · ตรวจหนังสือ · ดูผลกระทบ

**อ่าน `references/full-review.md` ก่อนเริ่ม** — ขั้นตอน รูปแบบรายงาน คำสั่งทั้งหมด และกฎการยกเว้น

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --keys --json <scratchpad>/findings.json   # โค้ดทั้ง repo
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --diff main        # ที่แก้ทั้งหมดกระทบใคร ต้องรันเทสต์ไหน ผลิตไฟล์ไหนใหม่
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --order            # ลำดับรันสคริปต์ที่ผลิตไฟล์ให้กัน
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze.py" --keys --json <scratchpad>/findings.json        # หนังสือ HTML (ต้องมี config)
```

- ผลเป็น heuristic: อ่านบริบทจริงทุกข้อที่เป็น error/warn ก่อนรายงาน
- ห้ามลบโค้ดตามผล “ไม่มีใครเรียก” โดยไม่ค้นชื่อนั้นทั้ง repo ก่อน
- แก้โค้ดหรือหนังสือเฉพาะเมื่อผู้ใช้สั่ง · repo ของคนอื่นอ่านอย่างเดียว
- ห้ามแก้สคริปต์ของ skill เพื่อให้ผลเงียบ

## ไฟล์อ้างอิง — เปิดเฉพาะที่ต้องใช้

| เรื่อง | ไฟล์ |
|---|---|
| ผลของ `look.py` / `check_change.py` แปลว่าอะไร จุดบอด | `references/checks-change.md` |
| ขั้นตอนตรวจทั้งคลัง คำสั่ง กฎ | `references/full-review.md` |
| คัดกรองว่าผลไหนจริง พร้อมตัวอย่าง | `references/triage.md` |
| C1–C6 P1–P4 · S1–S5 · B1–B8 | `references/checks-code.md` · `checks-seam.md` · `checks-book.md` |
| config และ JSON | `references/schema.md` |
