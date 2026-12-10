# Schema ของ vault

vault คือโฟลเดอร์ `research/` ไฟล์ markdown ทุกไฟล์ที่มี `type:` ใน frontmatter เป็น node และทุกการ์ดใน `papers/cards/` เป็น node แม้ไม่มี frontmatter (lint จะเตือน) ไฟล์อื่น เช่น `updates/` หรือแผนงาน ไม่ใช่ node

## รหัสของ node

| ชนิด | รหัส | ที่อยู่ |
|---|---|---|
| ไฟล์ทั่วไป | path ใน vault ไม่มี `.md` | `papers/cards/2014-anton-connected-stocks`, `notes/data/binance-vision-bulk` |
| ไอเดีย | `ideas/I-001` | `ideas/I-001.md` (ไฟล์ทั่วไปที่ `type: idea`) |
| คำถาม | `watchlist#Q1` | `## Q1 — ...` ใน `.claude/skills/paper-watch/watchlist.md` |
| งานใน OpenAlex ที่ไม่มีการ์ด | `oa:W123` | มาจากรายการอ้างอิงใน `graph/cache/openalex/` |
| ตัวช่วยคิด | `operator:<ชื่อ>` | ช่อง "ตัวช่วยคิดที่ใช้" ของไอเดีย |

ลิงก์ `[[ชื่อ]]` หาเป้าหมายตามชื่อไฟล์เหมือน Obsidian: ถ้าชื่อซ้ำกันสองที่ ให้ใส่ path บางส่วน เช่น `[[data/crypto]]` รหัสสั้นใช้ได้ด้วย: `I-001`, `Q5`, `oa:W123`

## ชนิดของ node (`type:`)

| type | โฟลเดอร์ | ช่อง frontmatter ที่ใช้ |
|---|---|---|
| `idea` | `ideas/` | `status`, `questions`, `markets`, `cards`, `operators`, `mechanisms` |
| `paper` | `papers/cards/` | `kind`, `check`, `ids`, `questions`, `markets`, `mechanisms`, `same_as`, `carded`, `summary` |
| `community` | `papers/cards/` (เฟส 3) | เหมือน `paper` และ `check` เป็น `secondary` เสมอ |
| `mechanism` | `notes/mechanisms/` | `markets`, `supports`, `contradicts` |
| `dataset` | `notes/data/` | `access`, `markets`, `ideas`, `for_market` |
| `market` | `notes/markets/` | – |
| `source` | `notes/sources/` (เฟส 3) | `access`, `markets` |
| `concept` | `notes/concepts/` | อิสระ |

## ค่าที่กำหนดไว้

**`check`** (สถานะการตรวจของการ์ด): `full` อ่านฉบับเต็มแล้ว · `partial` อ่านฉบับเต็มบางส่วน · `abstract` อ่านบทคัดย่อ · `secondary` จากแหล่งทุติยภูมิ รายละเอียดว่าอ่านส่วนไหนยังเขียนในบรรทัด "สถานะการตรวจ" ของการ์ดเหมือนเดิม

**`kind`**: `academic` · `working-paper` · `practitioner` · `other-field` · `community`

**`access`** (ใครดึงข้อมูลได้):

| ค่า | ความหมาย | เงื่อนไข |
|---|---|---|
| `here` | ผู้ช่วยดึงได้จาก environment นี้ | ต้องเคยดึงไฟล์หรือ endpoint จริงสำเร็จ และเขียนวันที่ไว้ในโน้ต |
| `here-unverified` | เว็บเปิดได้ แต่ยังไม่ได้ดึงไฟล์จริง | |
| `user` | ผู้ใช้ต้องดึงมาให้ | environment นี้เข้าไม่ได้ หรือต้อง login |
| `paid` | ต้องซื้อ | |
| `unknown` | ยังไม่รู้ว่าแหล่งไหน | |

## ขอบ (edge)

ขอบที่มีชนิดมาจาก frontmatter ส่วน `[[...]]` และลิงก์ `.md` ในเนื้อหาเป็นขอบชนิด `mentions`

| key ใน frontmatter | ชนิดขอบ | ความหมาย |
|---|---|---|
| `questions` | `answers` | การ์ดหรือไอเดียตอบคำถามใน watchlist |
| `markets` | `market` | ทำกับตลาดไหน |
| `mechanisms` | `mechanism` | อาศัยกลไกไหน |
| `supports` / `contradicts` | `supports` / `contradicts` | หลักฐานที่สนับสนุนหรือขัดกับเป้าหมาย |
| `builds_on` | `builds_on` | ต่อยอดจาก |
| `ideas` (ในโน้ตข้อมูล) | `used_by` | ไอเดียที่ต้องใช้ข้อมูลนี้ |
| `for_market` (ในโน้ตข้อมูล) | `used_by` | ทุกไอเดียที่ติดป้ายตลาดนั้นต้องใช้ข้อมูลนี้ |
| `same_as` | `same_as` | งานเดียวกันคนละรหัส เช่น การ์ดที่รวมสองงาน |
| `cards` (ในไอเดีย) | `derived_from` | การ์ดที่เป็นที่มาของไอเดีย |
| `operators` (ในไอเดีย) | `operator` | ตัวช่วยคิดที่ใช้ แต่ละชื่อเป็น node `operator:<ชื่อ>` |

ในเนื้อไฟล์ไอเดีย `[[...]]` ในช่อง `กลไกที่สมมติ` ให้ขอบ `mechanism` และในช่อง `ข้อมูลที่ต้องใช้` ให้ `needs_data` ส่วนช่องอื่นเป็น `mentions` ขอบ `mentions` ที่ซ้ำกับขอบที่มีชนิดระหว่างคู่เดียวกัน (ทิศใดก็ได้) ถูกตัดทิ้ง

## ส่วนที่สคริปต์สร้าง

แก้ด้วยมือไม่ได้ เพราะ `sync` เขียนทับ:

- ตารางระหว่าง `<!-- data:start -->` และ `<!-- data:end -->` ใน `ideas.md` สร้างจากโน้ตใน `notes/data/`
- ส่วน "ลิงก์ย้อนกลับ" ระหว่าง `<!-- backlinks:start -->` และ `<!-- backlinks:end -->` ท้ายโน้ตทุกไฟล์ใน `notes/` และทุกไฟล์ใน `ideas/`
- สารบัญไอเดียใน `ideas.md` และหัวข้อ "ไอเดียต่อยอด" ในการ์ด เป็นของ `ideas_tool.py sync` ใน idea-lab
- `graph/graph.json` และ `graph/cache/`

## frontmatter ที่ parser อ่านได้

parser ใช้แค่ไลบรารีมาตรฐาน จึงอ่าน YAML ได้เฉพาะรูปแบบนี้:

```yaml
---
type: paper
check: full                       # ข้อความหลัง " #" คือหมายเหตุ
ids:                              # map ชั้นเดียว
  doi: 10.1111/jofi.12149
  arxiv: 2308.08031
questions: [Q1, Q2]               # รายการบรรทัดเดียว
mechanisms:                       # หรือรายการหลายบรรทัด
  - forced-flow-reversal
---
```

`summary` ของการ์ดคือสรุป 2–3 ประโยคที่ `query brief` และ `query show` พิมพ์ ใช้แทนการเปิดการ์ดทั้งใบเมื่อต้องการแค่รู้ว่างานนี้คืออะไร
