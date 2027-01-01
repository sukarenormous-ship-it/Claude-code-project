# แผน: จัดโค้ดให้ดูแลง่าย แล้วค่อยเพิ่มเครื่องมือ

สถานะ: **อนุมัติแล้ว 2026-12-30** รวมอินดิเคเตอร์ที่เหลือ · กำลังทำ · แทนที่หัวข้อ "ลำดับ" ของ [แผนเดิม](2026-12-30-skill-ready-for-real-use.md)

**เป้าหมาย:** อยากแก้เรื่องไหน เปิดโฟลเดอร์เดียว แก้ไฟล์เดียว และรู้ทันทีว่ากระทบอะไร

## 1. ตอนนี้ซับซ้อนตรงไหน

วัดด้วย skill **graph-review** ของเจ้าของช่อง (PR #33) กับโค้ดทั้งชุด ราว 7,100 บรรทัด 28 ไฟล์

| สิ่งที่พบ | ตอนนี้ | หมายความว่า |
|---|---|---|
| ไฟล์ที่เรียกกันวนเป็นวง | 1 วง 10 ไฟล์ | แก้ไฟล์หนึ่ง อีก 9 ไฟล์อาจพัง |
| ฟังก์ชันที่ซับซ้อนมาก (ทางแยกเกิน 40) | 6 ตัว สูงสุด 110 | อ่านไม่จบในรอบเดียว แก้แล้วพลาดง่าย |
| เพิ่มฉากใหม่หนึ่งแบบ | ต้องแก้ 4 ไฟล์ | ลืมไฟล์หนึ่งก็พัง |
| ไฟล์ตรวจเนื้อหา `facts.py` | 997 บรรทัด ทำ 8 หน้าที่ | ถูกแก้บ่อยที่สุดใน 20 commit ล่าสุด |
| โค้ดที่ไม่มีใครเรียก · โค้ดซ้ำ | 2 จุด · 1 คู่ | ตัดได้ |

## 2. หลักที่ใช้ 5 ข้อ

1. **หนึ่งไฟล์ หนึ่งหน้าที่** บอกหน้าที่ได้ในประโยคเดียวโดยไม่มีคำว่า "และ"
2. **ของที่ต้องแก้พร้อมกัน อยู่ด้วยกัน** ฉากหนึ่งแบบ = หนึ่งไฟล์ มีทั้งวิธีวาด ช่องข้อมูล และกฎของตัวเอง
3. **เรียกใช้ทางเดียว** ชั้นบนเรียกชั้นล่างได้ ชั้นล่างไม่เรียกย้อนขึ้น
4. **ข้อมูลหนึ่งอย่าง มีที่เดียว** เช่น รายชื่อฉาก ตอนนี้เขียนซ้ำ 4 ที่
5. **ไม่ทำเผื่อ** ไฟล์ที่ทำหน้าที่เดียวอยู่แล้ว (เสียงประกอบ วัดตัวอักษรไทย กราฟ) ย้ายเข้าโฟลเดอร์อย่างเดียว ไม่แกะข้างใน

## 3. โครงใหม่

```
codecraft/
  drawing/    วาดตัวอักษร กราฟ แผนภาพ สี
  episode/    อ่านบทและเวลา · จำว่าอนุมัติอะไรแล้ว
  scenes/     ฉากละไฟล์ (13 แบบ) + ส่วนที่ใช้ร่วมกัน
  signals/    ราคา · อินดิเคเตอร์ · ทดสอบสัญญาณ
  facts/      ตรวจเนื้อหา: ข้ออ้าง · ตัวเลข · แหล่งอ้างอิง · ผู้ตรวจ · รายงาน
  voice/      พูด · ฟังทวน · จับเวลา · คลังคำอังกฤษ
  video/      เรนเดอร์ · ผสมเสียง · ซับ · ตรวจภาพ · ตรวจไฟล์สุดท้าย
  workflow/   ขั้นตอน · อนุมัติ · หน้าให้ดูคลิป · ส่งมอบ
  validate.py ตรวจบททั้งไฟล์
```

ผมจำลองการแบ่งนี้กับโค้ดจริงแล้ว: **วงเรียกวนเหลือ 0 ทั้งระดับไฟล์และโฟลเดอร์** โดยไม่ต้องเขียนอะไรใหม่ แค่ย้ายที่

**ข้อแลก:** ไฟล์เพิ่มจาก 28 เป็นราว 60 ไฟล์ แต่จำนวนบรรทัดรวมใกล้เดิม ไฟล์เฉลี่ยเหลือราว 120 บรรทัด จากราว 250

**สิ่งที่ไม่เปลี่ยน:** คำสั่ง 19 คำสั่ง · ขั้นตอน 6 ขั้น · หน้าตาคลิป · รูปแบบไฟล์บท

## 4. เทียบกับแนวทางทางการของ Claude skill

| แนวทาง | ของเรา | ทำอะไร |
|---|---|---|
| `SKILL.md` ไม่เกิน 500 บรรทัด ([ที่มา](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)) | 158 | ผ่าน |
| คู่มือทุกไฟล์ลิงก์ตรงจาก `SKILL.md` ชั้นเดียว | ครบ | ผ่าน |
| คำอธิบาย skill ไม่เกิน 1,024 ตัวอักษร | 506 | ผ่าน |
| งานที่ทำซ้ำแบบเดิม ให้เป็นสคริปต์ที่รัน ไม่ใช่ให้ AI เขียนใหม่ | `cc.py` | ผ่าน |
| คู่มือเกิน 100 บรรทัดต้องมีสารบัญ | ขาด 3 ไฟล์ | เติม: narrative, registry, qc-gates |
| ไม่ใส่ข้อมูลที่จะล้าสมัย | registry มีประวัติการแก้ราว 90 บรรทัด | ย้ายไป `docs/` ของ repo ไม่ทิ้ง |
| บอกโปรแกรมที่ต้องมีใน `SKILL.md` | มีแค่ตอนรัน preflight | เติมหนึ่งบรรทัด |
| มีโจทย์ทดสอบอย่างน้อย 3 โจทย์ ให้ AI ที่ไม่รู้เรื่องลองทำ | แผนเดิมมี 1 | เพิ่มเป็น 3 |

แนวทางนี้ไม่ได้บอกว่าโค้ด Python ข้างในควรแบ่งไฟล์อย่างไร ส่วนนั้นใช้หลัก 5 ข้อด้านบน

## 5. ใช้ skill graph อย่างไร

- **วัดก่อนและหลังทุกขั้น** จึงไม่ต้องเขียนตัวตรวจใหม่ใส่ skill วิดีโอเลย
- **ก่อนแก้:** ถามว่าแก้ไฟล์นี้กระทบใคร ต้องรันทดสอบข้อไหน (ตัวทดสอบราคา 14 ข้อ แทนทั้ง 737) แล้วรันทั้งหมดก่อนบันทึก
- **ไม่รวมสอง skill เข้าด้วยกัน** คนละหน้าที่ ใช้คู่กัน

ข้อจำกัดที่เจอ: รอบแรกมันเตือนว่ามีโค้ดไม่มีใครเรียก 12 จุด เป็นจริง 2 จุด อีก 10 จุดเพราะมันไม่รู้ว่า `cc.py` เรียกคำสั่งด้วยชื่อ ต้องมีไฟล์ตั้งค่าเล็กๆ หนึ่งไฟล์
ลองแล้วเหลือ 2 จุดจริง

## 6. ลำดับงาน

| ขั้น | ทำอะไร | ผ่านเมื่อ |
|---|---|---|
| 1 | แยกโฟลเดอร์และตัดวงเรียกวน | วงเหลือ 0 · ภาพทุกฉากเหมือนเดิมทุกพิกเซล |
| 2 | ฉากละไฟล์ | เพิ่มฉากใหม่แก้โค้ดไฟล์เดียว |
| 3 | ซอยฟังก์ชันใหญ่ 6 ตัว | ไม่มีตัวไหนเกิน 20 ทางแยก · ข้อความเตือนเหมือนเดิม |
| 4 | คู่มือตามข้อ 4 และแผนที่หนึ่งหน้า "อยากแก้อะไร ไปไฟล์ไหน" | ครบทุกแถว |
| | **หยุดรายงานตัวเลขก่อน/หลังให้ดู แล้วทำต่อ** | |
| 5 | คลังคำอังกฤษ (แบบที่ 4) และแก้คำ "สุ่ม 100 รอบ" | overbought, oversold ใช้เสียงที่เลือกไว้ |
| 6 | เครื่องมือ 5 อย่าง: ราคาครบ → อินดิเคเตอร์ที่เหลือ → ทดสอบทั้งชุด → ตอบข้อโต้แย้ง → แผ่น storyboard | สคริปต์ RSI สั้นลงชัดเจน ตัวเลขเดิมทุกตัว |
| 7 | ทำ Short RSI ใหม่ด้วยของทั้งหมดนี้ | **ให้เจ้าของช่องดูและฟัง** |
| 8 | ให้ AI ที่ไม่รู้เรื่องลอง 3 โจทย์: ทำ Short Golden Cross · แก้หนึ่งฉากในคลิปเดิม · ทำบทเรื่อง quant | ไม่ต้องเขียนเครื่องมือเพิ่ม |

จากนั้นเริ่มคลิป quant · ขั้น 1–4 ไม่เพิ่มความสามารถใดๆ จึงหยุดกลางทางได้ทุกขั้น

## 7. บท RSI ที่จะเปลี่ยน

| ฉาก | เดิม | ใหม่ |
|---|---|---|
| s03 เสียง | แล้วลองสุ่มช่วงเวลามาเทียบ 100 รอบ ถ้ามีไม่ถึง 5 รอบที่ได้ดีเท่าของจริง เราถึงนับว่าผ่าน | แล้วเทียบกับช่วงเวลาอื่นกว่า 14,000 แบบ ถ้าไม่ถึง 5 ใน 100 ได้ดีเท่าของจริง เราถึงนับว่าผ่าน |
| s03 จอ | สุ่ม 100 รอบ ได้ดีเท่าของจริง ไม่ถึง 5 รอบ | เทียบช่วงเวลาอื่น 14,344 แบบ ได้ดีเท่าของจริง ไม่ถึง 5 ใน 100 |
| s05 เสียง | แต่ถ้าสุ่ม 100 รอบ ก็มีราว 18 รอบที่ได้ดีเท่านี้ | แต่ช่วงเวลาอื่นราว 18 ใน 100 ก็ได้ดีเท่านี้ |
| s05 จอ | สุ่ม 100 รอบ ได้ดีเท่านี้ราว 18 รอบ · เกณฑ์ 5 รอบ | ช่วงเวลาอื่นได้ดีเท่านี้ราว 18 ใน 100 · เกณฑ์ 5 ใน 100 |

14,344 เป็นของ S&P 500 ซึ่งเป็นตลาดที่สองฉากนี้พูดถึง ตลาดอื่นมี 4,459–13,986 แบบ คู่มือเขียนบทและตัวอย่าง RSI ใช้คำใหม่ตามด้วย

## 8. ความเสี่ยง

| เรื่อง | กันอย่างไร |
|---|---|
| ย้ายไฟล์แล้วผลเปลี่ยนโดยไม่รู้ตัว | เก็บภาพ ผลตรวจ และข้อความเตือนก่อนย้าย เทียบหลังทุกขั้น |
| ตัวจับว่า "โค้ดเปลี่ยนแล้ว ต้องเรนเดอร์ใหม่" มองแค่โฟลเดอร์ชั้นเดียว ย้ายแล้วจะเงียบไป | เขียนทดสอบให้ล้มก่อน แล้วแก้เป็นสิ่งแรก |
| ตัดคำอังกฤษใส่แล้วรอยต่อสะดุด | ผมฟังเองไม่ได้ เจ้าของช่องฟังที่ขั้น 7 |
| graph-review ยังอยู่ใน PR #33 ที่ยังไม่รวม | ใช้สำเนาชั่วคราวจาก branch นั้น ไม่แตะ PR |

---

# ส่วนสำหรับคนลงมือ

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans (or subagent-driven-development). Tick each `- [ ]`.

**Constraints:** Python stdlib + Pillow + numpy only. No new `cc` command, no new workflow step. Tests change only in import lines and patch targets during tasks 1–3.
A task ends with the full suite green, the baseline identical, and a commit. All paths are under `.claude/skills/codecraft-video-quant/scripts/`.

**Review focus:** (1) `code_hash()` after a file in a subfolder changes; (2) a market where a rule never fires; (3) a price file saved before high/low/volume existed;
(4) a banked English word the take skipped or said twice; (5) a scene with no narration on the storyboard sheet.

### Task 1: folders, one direction

**Files after the move** (verified free of cycles by simulation):

| Folder | Files |
|---|---|
| `drawing/` | core, theme (+ `ILLUSTRATIVE`), text, draw, chart_kit, diagram_kit |
| `episode/` | timeline, shape, manifest (read, write, update, mark_step, `STEPS`), fingerprint, takes (`stale`, `plan`, `heard_words`, store and digest of takes), cues (cutting and timing subtitles) |
| `scenes/` | base (Scene, Sprite, art), board, one file per template, `__init__` (`TEMPLATES`, `build_scene`, `scene_api_main`) |
| `signals/` | prices, indicators, chance, `__init__` re-exporting the names data scripts use |
| `facts/` | claims, numbers, check, evidence, glossary, reviewer, decisions, report (+ `facts_main`, `run`, `accept`) |
| `voice/` | wav, gemini, listen, local, worker, speak (`synthesize`, `tts_main`) |
| `video/` | ffmpeg, render, still, sound, subs, probe, lint, qc |
| `workflow/` | steps (status, gate, init, next_step), preflight, review, pack |
| root | paths, validate |

- [ ] Save a baseline in the scratchpad: SHA-256 of three frames per scene for `tests/fixtures/ep00-demo` and the RSI Short, the text output of `validate`, `facts --json` and `status` for both, and graph-review's `findings.json`.
- [ ] Failing test in `tests/test_signal_scenes.py`: `code_hash()` changes when a module inside a subfolder changes. Then make `code_hash` walk subfolders (labels keep the relative path).
- [ ] Move; fix `Path(__file__).parents[n]` in `voice`, `evidence`, `review`; update `COMMANDS` in `cc.py`.
- [ ] Custom scenes now import `from codecraft.drawing import draw, text`; change the printed scene contract and the import lines of saved episodes. No compatibility shims.
- [ ] Add `graph-review.json` beside `cc.py`: roots, and `entrypoints` `*_main`, `preflight.py::main`, `worker.py::*`, `conftest.py::pytest_configure`, `signals/*::*`.
- [ ] Remove `evidence.page_text` and `_tl` in `test_validate.py` after searching the repo for each name; merge the duplicate `edit` helper of `test_render.py` and `test_tts.py` into `helpers.py`.
- [ ] Expected: C1 = 0, C2 warn = 0, C4 = 0; baseline identical.

### Task 2: one scene, one file

**Produces:** on every template class: `PROPS: dict` (shape spec), `REQUIRED: tuple[str, ...]`, `problems(cls, props: dict, ep_dir: Path) -> Iterator[tuple[str, str]]` yielding (field, message). `scenes.TEMPLATES: dict[str, type[Scene]]` is the only list of scene names.

- [ ] Failing test: a template class registered in the test, with its own `PROPS`, `REQUIRED` and `problems`, is accepted by `validate` and its messages come out, with no other module changed.
- [ ] Move each branch of `validate._check_props` and each entry of `shape.PROPS` and `REQUIRED_PROPS` to its scene. The shared `source_label` rule lives once in `scenes/base.py`. Delete `timeline.TEMPLATE_NAMES`.
- [ ] Expected: every message in `test_validate.py` unchanged.

### Task 3: the big functions

| Function (branches) | Split into |
|---|---|
| `validate._check_props` (110) | gone after task 2 |
| `facts.check` (89) | one function per question: claim well formed, evidence by kind, condition told to the viewer, every scene covered, every number backed, glossary, `seo.json`. `check` lists them in today's order |
| `facts.brief` (54), `import_review` (53), `report` (54) | gather, then write; one function per section |
| `tts_main` (48) | argument parsing, one function per action |

- [ ] Expected: C3 for these below 21; `test_facts.py`, `test_tts.py` and the baseline unchanged. The other 12 functions at 21–31 are left until someone needs to edit them.

### Task 4: documents

- [ ] `scripts/MAP.md`, one page: "to change X, open Y", the layer order, how to add a scene, an indicator and a check. One line in `SKILL.md` points to it, for changing the toolkit only.
- [ ] `## Contents` in narrative, registry, qc-gates. Move "Changes in …" from registry to `docs/superpowers/codecraft-video-quant-history.md`. One line of required programs in `SKILL.md`.

### Task 5: English words the voice cannot say

**Produces:** `voice/words.py`: `banked(text, gender) -> list[str]`; `put_in(take: Path, script: str, heard: list, gender: str) -> list[str]` (words replaced). Files: `assets/voices/male-words/overbought.wav`, `oversold.wav`; the file name is the word.

- [ ] A word's place in the take comes from its neighbours in the script (`match` already lays script over transcript), because the word itself is what was misheard. Cut at the quietest moment within 60 ms; match loudness; 8 ms fades.
- [ ] Tests on made-up audio: the word is replaced and later marker times move by the difference; a take where the neighbours are not heard is refused and spoken again; a replaced word is not reported as misread; another voice than `local` is left alone.
- [ ] `cc voice word <word> "<English sentence>" <out.wav>` makes a new one to listen to. It goes into the folder only after the user says it sounds right (written in `references/audio.md`).
- [ ] Wording of section 7 in `narrative.md`, `example-rsi.md`, `timeline-schema.md`; rename `random_as_good_of_100` to `others_as_good_of_100` and add `positions` (how many were compared) to what `after` returns.

### Task 6: five tools

- [ ] **Prices** (`signals/prices.py`): `Market(time, close, high=None, low=None, volume=None)`; `Market.usable_from(field) -> str | None` = first day after which every 250-day stretch has at least 90% real values (`high > low`, `volume > 0`). `cc prices` prints it per market. Files without the new arrays still load.
- [ ] **Indicators** (`signals/indicators.py`), each a line per day, NaN until there is enough history, as charting sites draw it: `ema(price, n)`; `macd(price, fast=12, slow=26, signal=9) -> (line, signal)`; `bollinger(price, n=20, width=2) -> (middle, upper, lower)` (population deviation); `stochastic(high, low, close, n=14, smooth=3) -> (k, d)`; `new_high(price, n)`, `new_low(price, n)` (first close beyond the previous `n` closes, today left out); `unusual_volume(volume, n=20, times=2)` (against the average of the `n` days before). Each test compares with a value worked out another way (a plain loop from the definition), and checks that changing tomorrow's price never changes today's value.
- [ ] **Test all** (`signals/chance.py`): `Rule(signal: Callable[[Market], ndarray], expect: str)`; `test_all(prices, rules: dict[str, Rule], days=20) -> dict` with `assets.<market>.tests.<rule>`, `totals`, `days`, `pass_below_pct`. A rule that never fires is listed with `signals: 0` and left out of the totals.
- [ ] **Objections** (same file): `other_days(prices, rule, days=(5, 10, 40, 60))`; `tune(prices, make_rule, choices, days=20)`: best choice on the first half, its result on the second half, and how many choices were tried.
- [ ] **Storyboard sheet** (`video/sheets.py`, with the contact sheets from probe): `cc probe` also writes `build/probe/storyboard.jpg`: one frame per scene when everything is on screen, its id and seconds, the narration below. `SKILL.md` step 3 shows this one to the user.
- [ ] Expected: `videos/ep03-rsi-short/data/gen_rsi.py` rewritten on these gives the same numbers in `rsi_summary.json`.

### Task 7–8: the clip, then three fresh runs

- [ ] Rebuild the RSI Short in a scratch copy from `videos/ep03-rsi-short/`, no custom code, new wording; content check of changed scenes; user watches with sound; then replace the saved episode.
- [ ] Three fresh agents get only the skill and a one-line request. Record what each had to invent. Anything invented twice goes into the skill; anything one sentence would have settled goes into the guide.
