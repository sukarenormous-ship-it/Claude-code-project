# graph-review — skill กลางสำหรับตรวจความสัมพันธ์ด้วยกราฟ

ตรวจโค้ด Python / JavaScript / TypeScript (ES modules, JSX, Next.js, CommonJS) ของ repo ไหนก็ได้
โดยไม่ต้องมี config และตรวจหนังสือ HTML เมื่อมี config · ใช้ Python 3 stdlib ล้วน ไม่ต้องติดตั้งอะไร

## ติดตั้ง

**ใน Claude Code (ทุก repo):**
```
/plugin marketplace add sukarenormous-ship-it/claude-code-project
/plugin install graph-review@claude-code-project
```
แล้วเรียกด้วย `/graph-review:graph-review` หรือพูดว่า "ตรวจโค้ด repo นี้ด้วยกราฟ"

**เฉพาะ repo เดียว:** ก๊อปโฟลเดอร์ `skills/graph-review` ไปไว้ที่ `.claude/skills/graph-review` ของ repo นั้น
(repo นี้ใช้ symlink `.claude/skills/graph-review → plugins/graph-review/skills/graph-review`)

**รันเองโดยไม่ผ่าน Claude:** (จากในโฟลเดอร์ของ repo ที่จะตรวจ)
```bash
S=<path>/skills/graph-review/scripts
python3 $S/look.py ชื่อฟังก์ชัน        # ก่อนแก้: ตัวโค้ด · ใครเรียก · เทสต์ไหนเดินถึง
python3 $S/check_change.py           # หลังแก้: ปัญหาที่เพิ่งเกิด · บรรทัดที่แก้แต่เทสต์ไม่คุม
python3 $S/check_change.py main      # ก่อน merge: ทั้ง branch
python3 $S/analyze_code.py           # ตรวจทั้ง repo
```
`check_change.py` รันเทสต์ของ repo กับโค้ดที่ถูกทำให้ผิดบนสำเนาชั่วคราว ถ้าเทสต์ต่อระบบจริงให้ใส่ `--no-tests`

## ตรวจอะไร

| | |
|---|---|
| S1–S5 | รอยต่อของงานใหม่กับของเดิม เทียบกับ commit ก่อนเริ่มงาน |
| C1 | import วนกัน (ไม่นับ `import type`) |
| C2 | โค้ด/ไฟล์ที่ไม่มีใครเรียก · export ที่ไม่มีใคร import |
| C3 | ฟังก์ชันซับซ้อนเกิน (เกณฑ์ Python และ JS/TS แยกกัน) |
| C4 | ฟังก์ชันซ้ำ (Python) |
| C5 · C6 | JS: ชื่อ global ชนกัน · เรียกของที่ไม่ได้ export / ไฟล์ที่ไม่มี / ยังไม่โหลด |
| P1–P4 | สายผลิตไฟล์: วน · อินพุตหาย · ผลลัพธ์ค้าง · ไฟล์ที่ไม่มีใครใช้ |
| B1–B8 | หนังสือ HTML: อ้างอิงลอย · หน้าที่เดินไปไม่ถึง · ศัพท์ใช้ก่อนนิยาม · ลำดับอ่าน |

รายละเอียด: `skills/graph-review/SKILL.md` และ `skills/graph-review/references/`

## เทสต์

```bash
python3 -m unittest discover -s skills/graph-review/tests
```

วัดว่า Claude เรียก skill เองไหม (มีค่าใช้จ่าย): `skills/graph-review/tests/triggers/run.py`

## ที่มา

แนวคิด “คำสั่งเดียวได้ครบ” ของ `look.py` มาจาก [codegraph](https://github.com/colbymchenry/codegraph) (MIT) โค้ดเขียนใหม่ทั้งหมด
