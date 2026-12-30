# ตรวจทั้ง repo หรือทั้งคลังหนังสือ

`<skill>` ในคำสั่ง = โฟลเดอร์ที่ SKILL.md อยู่ · แต่ละรหัสตรวจอะไร: ตารางต้นไฟล์ `checks-code.md` และ `checks-book.md`

## ขั้นตอน

1. รัน `analyze.py` หรือ `analyze_code.py` ด้วย `--keys --json <scratchpad>/findings.json` — เฉพาะส่วนที่ผู้ใช้ขอ
2. คัดกรอง **ทุก** ผลระดับ error และ warn ตาม `triage.md`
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
5. ถ้าแก้ config หรือสคริปต์ของ skill ให้รันเทสต์ก่อน commit: `python3 -m unittest discover -s "<skill>/tests"`

## คำสั่ง — โค้ด

```bash
python3 "<skill>/scripts/analyze_code.py" --keys --json <scratchpad>/findings.json   # C1–C6, P1–P4 (--all ดู info)
python3 "<skill>/scripts/analyze_code.py" --diff main                  # ช่วงที่แก้ทั้งหมด: ผู้เรียก · เทสต์ที่ต้องรัน · ไฟล์/หน้าที่ต้องผลิตใหม่
python3 "<skill>/scripts/analyze_code.py" --changed tools/nq_figures.py:236-241      # เหมือนข้างบน ระบุช่วงเอง
python3 "<skill>/scripts/analyze_code.py" --order                      # ลำดับรันสคริปต์ (ต้นน้ำก่อน)
python3 "<skill>/scripts/analyze_code.py" --stamp docs/nq-figures.json # ตรายืนยันสำหรับ P3 หลังพิสูจน์ว่าการแก้ไม่เปลี่ยนผล
python3 "<skill>/scripts/analyze_code.py" --root src --html index.html # จำกัดเฉพาะบางโฟลเดอร์
python3 "<skill>/scripts/seam.py" main --all --keys                    # งานใหญ่: ของใหม่แตะของเดิมตรงไหน (S1–S5)
```

- อ่านทุกไฟล์ที่ git รู้จัก หา HTML ที่โหลด `<script src>` และไฟล์ entry ของ framework เอง
- config (ถ้ามี) หาเองจากโฟลเดอร์ปัจจุบันถึงราก git: `graph-review.json` · `.graph-review.json` · `.claude/graph-review.json` · `tools/graph-review.json` — รูปแบบใน `schema.md`
- เก็บข้อยกเว้นอย่างเดียวใช้แค่ `{"code": {"ignore": [...]}}`
- ออกด้วยรหัส 1 เมื่อมีผลระดับ error ที่ไม่ได้ยกเว้น

## คำสั่ง — หนังสือ HTML

ต้องมี config ที่บอกว่าเล่มไหน บทไหน — ถ้าไม่มี ให้ร่างตาม `schema.md` ให้ผู้ใช้ดูก่อน

```bash
python3 "<skill>/scripts/analyze.py" --keys --json <scratchpad>/findings.json   # รายงานทั้งคลัง B1–B7 (--all ดู info · --only B1,B3)
python3 "<skill>/scripts/analyze.py" --changed docs/theory-part2.html  # B8: แก้หน้านี้แล้วต้องตรวจหน้าไหนต่อ
python3 "<skill>/scripts/analyze.py" --where "Sharpe ratio"            # ศัพท์นี้นิยามและถูกใช้ที่ไหน (ใช้ตอนคัดกรอง)
```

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
