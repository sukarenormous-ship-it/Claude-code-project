# ระบบตรวจความถูกต้องของเนื้อหา — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** ก่อนผู้ใช้อนุมัติ storyboard ทุกข้ออ้างในบทมีที่มา ตัวเลขทุกตัวตรงกับข้อมูล และมีผู้ตรวจที่ไม่ได้เขียนบทหาจุดผิดกับจุดชวนเข้าใจผิดให้แล้ว

**Architecture:** ผู้เขียนบทจดข้ออ้างลง `facts.json` คำสั่งใหม่ `cc facts` ตรวจส่วนที่เครื่องตรวจได้ (ตัวเลข, รันโค้ดซ้ำ, เปิดหน้าอ้างอิง) แล้วออกใบงานให้ผู้ตรวจอิสระ ผลตรวจกลับเข้ามาเป็น `facts-review.json` และรวมเป็นรายงานภาษาไทย `facts.md` ที่ผู้ใช้อ่านคู่กับ storyboard ขั้นที่แพงหรือเป็นขั้นสุดท้าย (เสียงจริง, เรนเดอร์เต็ม, ส่งมอบ) ไม่ทำงานถ้ายังมีข้อที่ผิดค้างอยู่ ส่วนภาพร่างยังดูได้เสมอ

**Tech Stack:** Python standard library (`urllib`, `re`, `subprocess`) · pytest ไม่เพิ่ม dependency

**Spec:** คำขอของผู้ใช้ 2026-12-30 ("ความสามารถในการทำบท storyboard และตรวจความถูกต้องของเนื้อหา") และข้อเสนอ 4 ข้อที่ผู้ใช้ให้เขียนแผน: ตารางข้ออ้าง, ผู้ตรวจอีกตัว, เทียบตัวเลขเอง, แสดงผลพร้อม storyboard

## ผู้ใช้จะเห็นอะไร

ที่ Gate 2 ผู้ใช้ได้ storyboard พร้อม `facts.md` หนึ่งหน้า:

1. **ต้องแก้** — ข้อที่ผิด หรืออ้างแหล่งที่ไม่มีข้อความนั้นจริง (AI ต้องแก้ก่อนส่งให้ดู)
2. **ให้คุณตัดสิน** — จริงบางส่วน, ไม่แน่ใจ, และสิ่งที่คลิปไม่ได้บอกจนชวนเข้าใจผิด พร้อมคำพูดที่เสนอ
3. **ผ่านแล้ว** — ข้ออ้างพร้อมที่มา
4. **ใครตรวจ** — ผู้ตรวจอิสระ หรือผู้เขียนตรวจเอง (ระบุว่าน่าเชื่อถือน้อยกว่า)

## ผลทดลองที่แผนนี้อิง (2026-12-30 กับคลิป Overfitting)

ส่งบทให้ผู้ตรวจ 2 ตัวที่ไม่เห็นบทสนทนา ตัวละบท (ราว 80,000 token และ 58–71 วินาทีต่อตัว ลองอย่างละครั้งเดียว):

- **บทที่แอบใส่ข้อผิด 3 จุด จับได้ครบ:** พูด 43% แทน 34%, แนะนำให้ทดสอบชุดเดิมซ้ำ, อ้างประโยคที่ไม่มีใน Wikipedia และไม่ได้ตีข้อความอ้างอิงที่มีจริงว่าผิด
- **บทจริง:** ตัวเลขถูกหมด แต่ทั้งสองตัวพบจุดชวนเข้าใจผิดเดียวกัน: ไม่บอกว่าตลาดเป็นราคาสุ่มล้วนที่ไม่มีกฎไหนได้เปรียบ, "ผ่านข้อมูลใหม่" ไม่ได้แปลว่ากฎดี (กฎไร้ฝีมือก็ไม่ขาดทุน 48% ของตลาด), "เหลือ 1%" ฟังเหมือนยังกำไรทั้งที่เกินครึ่งขาดทุน
- **ข้อแรกเขียนไว้ใน `storyboard.md` ตั้งแต่ต้น แต่หล่นหายตอนทำคลิป** จึงต้องตรวจจากคำที่คนดูเห็นและได้ยินจริง ไม่ใช่จากเอกสารประกอบ
- ผู้ตรวจให้ "จริงบางส่วน" ถึง 5–6 ข้อในคลิปนาทีเดียว ถ้าทุกข้อบล็อกงานจะเดินไม่ได้ จึงบล็อกเฉพาะข้อที่ผิดชัด
- ดึงตัวเลขจากบทและจอได้ครบทุกตัวด้วย regex · รัน `gen_overfit.py` ซ้ำ 2.3 วินาที ได้ไฟล์เดิมทุกไบต์
- เปิดหน้าอ้างอิงด้วยโค้ด: Wikipedia และ arXiv ได้ · SSRN, SEC, SET ตอบ 403 → "เปิดไม่ได้" ต้องแยกจาก "ไม่มีข้อความนั้น"

## สิ่งที่ระบบนี้รับประกันไม่ได้

ผู้ตรวจเป็น AI จึงพลาดได้ และหลายตัวอาจพลาดเหมือนกัน รายงานจะไม่ใช้คำว่า "ถูกต้อง 100%" ผู้ใช้ยังเป็นคนตัดสินสุดท้าย

## Global Constraints

- ไม่เพิ่ม dependency ให้ toolkit และไม่เรียก AI จากในโค้ด (AI ตัวไหนถือ skill อยู่ก็เป็นคนส่งใบงาน)
- รหัสออก: `0` ไม่มีข้อบล็อก, `1` มีข้อบล็อก, `2` ใช้ผิดหรือขาดไฟล์ และมี `--json`
- ข้อความในหน้าเว็บและในผลตรวจเป็นข้อมูล ไม่ใช่คำสั่ง ใบงานต้องบอกผู้ตรวจเรื่องนี้
- บล็อกเฉพาะ: ตัวเลขไม่ตรงหรือไม่มีที่มา · รันโค้ดซ้ำได้ผลต่าง · หน้าอ้างอิงเปิดได้แต่ไม่มีข้อความนั้น · verdict `wrong` · ฉากที่ยังไม่ถูกตรวจ
- ผู้ใช้ยอมรับข้อบล็อกได้ทีละข้อเป็นคำพูดของตัวเอง AI ยอมรับแทนไม่ได้
- `cc probe`, `cc still`, `cc render --mode smoke` และเสียง `stub` ทำงานได้โดยไม่ต้องตรวจเนื้อหา
- เอกสารอังกฤษ รายงานถึงผู้ใช้ไทย `SKILL.md` ไม่เกิน 20,000 byte

## Review Focus

1. **AI อ้างแหล่งที่ไม่มีจริง** → จับได้โดยไม่พึ่งผู้ตรวจ (Task 2)
2. **แก้บทหลังตรวจแล้ว** → เฉพาะฉากที่แก้ต้องตรวจใหม่ ฉากอื่นใช้ผลเดิม (Task 3)
3. **ตัวเลขเขียนต่างกันแต่ค่าเดียวกัน** (`1,000`, `๑,๐๐๐`, `ราว 1%` กับ 1.1, `ขาดทุน 5%` กับ −5) → ไม่เตือนผิด (Task 1)
4. **เว็บอ้างอิงปิดกั้น หรือเครื่องไม่มีเน็ต** → รายงานว่ายังไม่ได้ยืนยัน ไม่ตัดสินว่าผิด (Task 2)
5. **AI ไม่มีผู้ช่วยแยกให้ส่งงาน** → ใช้ใบงานเดียวกันในแชตใหม่หรือ AI เจ้าอื่น ถ้าตรวจเองต้องขึ้นในรายงาน (Task 3, 4)

## File Structure

ใต้ `.claude/skills/codecraft-video-quant/`

| ไฟล์ | หน้าที่ |
|---|---|
| `scripts/codecraft/facts.py` (ใหม่) | ข้อความที่คนดูเจอ, เทียบตัวเลข, ข้อบล็อก, คำสั่ง `cc facts`, รายงาน |
| `scripts/codecraft/evidence.py` (ใหม่) | รันสคริปต์ข้อมูลซ้ำ, เปิดหน้าอ้างอิงหาข้อความ |
| `references/fact-check.md` (ใหม่) | วิธีเขียน `facts.json`, วิธีส่งผู้ตรวจ, วิธีเขียนบทไม่ให้ชวนเข้าใจผิด |
| `scripts/tests/{test_facts,test_evidence}.py` (ใหม่) | |

รูปแบบ `facts.json` ในโฟลเดอร์ตอน:

```json
{"claims": [
  {"id": "c1", "scenes": ["s04"], "says": "กฎที่ชนะ ทำกำไรเฉลี่ย 34%", "kind": "computed",
   "evidence": {"script": "data/gen_overfit.py"},
   "numbers": {"34%": "data/overfit_summary.json#best_in_sample_mean_pct", "34.4": "data/overfit_summary.json#best_in_sample_mean_pct"},
   "true_only_if": "ราคาสุ่มล้วน ไม่มีกฎไหนได้เปรียบจริง", "viewer_is_told": {"scene": "s04", "words": "ตลาดที่ราคาสุ่มล้วน"}},
  {"id": "c2", "scenes": ["s02"], "says": "กฎที่จำ Noise คือ Overfitting", "kind": "sourced",
   "evidence": {"url": "https://…", "passage": "ข้อความตรงตัวจากหน้า"}}],
 "no_claims": {"s08": "คำถามปิดท้าย"}}
```

`says` และ `viewer_is_told.words` ต้องเป็นคำตรงตัวที่อยู่ในฉากนั้นจริง โปรแกรมตรวจให้ ไม่เชื่อคำของผู้เขียน
`kind`: `computed` (จากโค้ดหรือข้อมูลของตอน) · `sourced` (จากแหล่งภายนอก) · `advice` (คำแนะนำ ต้องมี `why`)
ค่าใน `numbers`: `"ไฟล์.json#key.path"` · `"passage"` (ตัวเลขอยู่ในข้อความอ้างอิง) · `{"why": "ฐานดัชนี"}` (ไม่ใช่ผลวัด)

---

### Task 1: ตารางข้ออ้างและเทียบตัวเลข

**Files:** Create `facts.py`, `tests/test_facts.py`, `tests/fixtures/ep00-demo/facts.json` · Modify `cc.py` (คำสั่ง `facts`)

**Interfaces — Produces:**
- `facts.viewer_text(scene: dict) -> list[tuple[str, str]]` คำพูดและข้อความบนจอทุกชิ้นพร้อม field path ตัด id, เวลา, tone และชื่อไฟล์ออก
- `facts.numbers_in(text: str) -> list[str]` · `facts.same_number(written: str, value: float, before: str = "") -> bool`
- `facts.check(ep_dir) -> list[Finding]` โดย `Finding(level: "block"|"judge"|"note", scene, claim_id, message)`

- [ ] **Step 1: เขียน test ที่ fail**

```python
@pytest.mark.parametrize("written,value,before,ok", [
    ("34%", 34.4, "", True), ("43%", 34.4, "", False), ("34.4", 34.4, "", True), ("1,000", 1000, "", True),
    ("๑,๐๐๐", 1000, "", True), ("1%", 1.1, "ราว ๆ ", True), ("5%", -5.0, "ขาดทุน ", True), ("-5%", 5.0, "", False),
    ("1,000", 1030, "ประมาณ ", True), ("1,000", 1030, "", False)])
def test_same_number(written, value, before, ok): assert same_number(written, value, before) is ok
```

และ `test_wrong_number_in_speech_blocks` (ข้อความมี `s04`, `43%`, `34.4`), `test_number_without_a_claim_blocks`, `test_on_screen_value_is_checked_too` (`MetricCallout.value`), `test_scene_with_no_claim_and_no_reason_blocks`, `test_sourced_claim_needs_url_and_passage`, `test_condition_the_viewer_never_hears_goes_to_the_user` (มี `true_only_if` ไม่มี `viewer_is_told` → `judge`), `test_claim_words_must_be_in_the_scene` (`says` ที่ไม่อยู่ในฉาก → `block`), `test_condition_words_must_be_in_the_scene_named` (`viewer_is_told.words` ไม่อยู่ในฉากนั้น → `block`), `test_amount_and_absolute_words_go_to_the_user` (`ครึ่ง`, `เท่าตัว`, `สองเท่า`, `การันตี`, `แน่นอน`, `ทุกครั้ง`, `ไม่มีทางขาดทุน` → `judge`), `test_title_and_description_numbers_need_a_claim` (`seo.json` มี `กำไร 43%` ที่ไม่มีข้ออ้างรองรับ → `block`), `test_misspelt_key_is_named`, `test_missing_facts_file_says_how_to_start` (exit 2)

- [ ] **Step 2: รัน** `python3 -m pytest scripts/tests/test_facts.py -q` — Expected: FAIL `No module named 'codecraft.facts'`
- [ ] **Step 3: เขียน** `same_number`: ปัดค่าจริงให้มีทศนิยมเท่าที่เขียนแล้วเทียบ เลขไม่มีเครื่องหมายเทียบค่าสัมบูรณ์ ถ้า 12 ตัวอักษรก่อนหน้ามี `ราว`, `ประมาณ`, `เกือบ`, `กว่า` ยอมต่างได้ 5% · ตรวจรูปแบบไฟล์ด้วย `shape._walk`
- [ ] **Step 4: รัน** test เดิม แล้ว `cc facts` กับ demo — Expected: PASS และ exit 0
- [ ] **Step 5: Commit**

### Task 2: พิสูจน์ที่มาด้วยเครื่อง

**Files:** Create `evidence.py`, `tests/test_evidence.py` · Modify `facts.py`

**Interfaces — Produces:**
- `evidence.rerun(ep_dir, script: str) -> list[str]` ชื่อไฟล์ที่ผลไม่เหมือนเดิม (ว่าง = เหมือน)
- `evidence.find_passage(url: str, passage: str) -> "found" | "absent" | "unreachable"`

- [ ] **Step 1: เขียน test ที่ fail** (ใช้ `http.server` ในเครื่อง) — `test_rerun_reports_changed_numbers`, `test_rerun_never_touches_the_episode` (checksum ของ `data/` เท่าเดิม), `test_rerun_stops_after_two_minutes`, `test_passage_found_across_tags_and_spacing`, `test_invented_passage_is_absent_and_blocks`, `test_blocked_site_is_unreachable_not_absent` (403, timeout, PDF และหน้าที่ตัวหนังสือน้อยกว่า 500 ตัว → `judge` "ยังไม่ได้ยืนยัน"), `test_short_passage_is_rejected` (น้อยกว่า 20 ตัวอักษรพิสูจน์อะไรไม่ได้), `test_pages_are_opened_once` (เก็บผลใน `build/facts/sources.json`)
- [ ] **Step 2: รัน** — Expected: FAIL `No module named 'codecraft.evidence'`
- [ ] **Step 3: เขียน** `rerun` คัดลอก `data/` ไปโฟลเดอร์ชั่วคราว รันด้วย `sys.executable` timeout 120 วินาที เทียบ JSON/CSV ทีละค่า ยอมต่าง `1e-6` · `find_passage` รับเฉพาะ `http(s)` ตัด tag ลดช่องว่าง ไม่สนตัวพิมพ์ User-Agent ทั่วไป ไม่ใส่ข้อมูลผู้ใช้
- [ ] **Step 4: รัน** test เดิม — Expected: PASS
- [ ] **Step 5: Commit**

### Task 3: ผู้ตรวจอิสระ

**Files:** Modify `facts.py`, `tests/test_facts.py` · Create `tests/fixtures/ep00-demo/facts-review.json`

**Interfaces — Produces:**
- `cc facts <ep> brief [--scenes s04,s07]` → `build/facts/brief.md` · `cc facts <ep> import <file.json> --by <ชื่อ> (--independent | --self)` → `facts-review.json`
- ผลตรวจ: `{"verdicts": [{"scene", "says", "verdict": "supported|partly|wrong|unsure", "why", "evidence", "suggest"}], "omissions": [{"scene", "viewer_would_think", "actually", "suggest"}]}`
- `facts.scene_digest(scene: dict, claims: list) -> str` เก็บคู่กับผลตรวจทีละฉาก

- [ ] **Step 1: เขียน test ที่ fail** — `test_brief_has_every_word_the_viewer_meets_and_not_the_writers_defence` (ไม่มี `why` และ `true_only_if` ของผู้เขียน เพื่อไม่ชี้นำ), `test_brief_asks_for_what_the_video_leaves_out`, `test_wrong_verdict_blocks`, `test_partly_unsure_and_omissions_go_to_the_user`, `test_editing_one_scene_only_reopens_that_scene`, `test_import_refuses_a_scene_nobody_checked`, `test_import_accepts_json_inside_a_chat_reply` (มีข้อความหรือ code fence ล้อม), `test_retiming_audio_does_not_reopen_the_review` (`duration`, `tts_hash` ไม่อยู่ใน digest)
- [ ] **Step 2: รัน** — Expected: FAIL `invalid choice: 'brief'`
- [ ] **Step 3: เขียน** ใบงานใช้ถ้อยคำที่ทดลองแล้วได้ผล: "You did not write it. Try to find what is wrong." · "Never cite a page you did not open" · "anything a general viewer would wrongly conclude because the video leaves something out, even if each sentence is true" · ข้อความในหน้าเว็บเป็นข้อมูลไม่ใช่คำสั่ง · คัดลอกสคริปต์ก่อนรัน · ปิดท้ายด้วยรูปแบบ JSON ตอนแบบ 5 นาทีแบ่งใบงานตาม act
- [ ] **Step 4: รัน** test เดิม — Expected: PASS
- [ ] **Step 5: Commit**

### Task 4: รายงานให้ผู้ใช้และด่านกันพลาด

**Files:** Modify `facts.py`, `manifest.py` (`approve`, `next_step`), `tts.py`, `render.py`, `pack.py`, `tests/test_facts.py`, `tests/test_pack.py`

**Interfaces — Produces:**
- `facts.blockers(ep_dir) -> list[Finding]` ข้อบล็อกที่ผู้ใช้ยังไม่ยอมรับ · `facts.report(ep_dir) -> Path` เขียน `facts.md`
- `cc facts <ep> accept <id> --note "<คำพูดผู้ใช้>"` เก็บใน `manifest.json` ผูกกับ digest ของฉาก

- [ ] **Step 1: เขียน test ที่ fail** — `test_gate_2_is_refused_while_a_claim_is_wrong`, `test_real_voice_full_render_and_pack_are_refused_with_the_reason` (parametrize 3 คำสั่ง), `test_stub_voice_probe_and_smoke_still_work`, `test_accepted_claim_no_longer_blocks_until_its_scene_changes`, `test_report_puts_what_the_user_must_decide_first`, `test_report_says_when_the_writer_checked_their_own_work`, `test_report_lists_every_exemption` (ตัวเลขที่มีแค่ `why`, ฉากใน `no_claims`, ข้ออ้างแบบ `advice`), `test_delivery_log_keeps_claims_verdicts_and_accepts`, `test_status_points_to_cc_facts_before_gate_2`
- [ ] **Step 2: รัน** — Expected: FAIL (Gate 2 ถูกบันทึกทั้งที่มีข้อผิด)
- [ ] **Step 3: เขียน** ทุกจุดเรียก `facts.blockers` ตัวเดียว พิมพ์ข้อแรกพร้อมคำสั่งที่ต้องรันต่อ ไม่ใส่ `facts*.json` ใน `fingerprint` เพราะการแก้ที่มาไม่ควรทำให้ต้องเรนเดอร์ใหม่
- [ ] **Step 4: รันทั้งชุด** `bash scripts/run_tests.sh` — Expected: ผ่านทุกไฟล์
- [ ] **Step 5: Commit**

### Task 5: ขั้นตอนใน skill และทดสอบกับ agent ใหม่

**Files:** Create `references/fact-check.md` · Modify `SKILL.md` (Gate 1, 2, 12, ตารางไฟล์, ตารางข้อผิดพลาด), `references/{narrative,qc-gates,timeline-schema,registry}.md`

- [ ] **Step 1: ทดสอบก่อนแก้** ให้ agent ใหม่ที่ได้แค่ skill เดิมทำ storyboard หัวข้อ "Drawdown 50% ต้องกำไรเท่าไรถึงเท่าทุน" จดว่ามีที่มาหรือเงื่อนไขหายตรงไหน
- [ ] **Step 2: แก้เอกสาร** Gate 2 ใหม่: ร่าง `timeline.json` (คำพูดกับข้อความบนจอ ยังไม่มีเสียง) พร้อม `storyboard.md` → เขียน `facts.json` → `cc facts` → `brief` ส่งผู้ตรวจ → `import` → แก้ข้อผิด → ส่ง storyboard กับ `facts.md` ให้ผู้ใช้ · ลำดับเลือกผู้ตรวจ: ผู้ช่วยแยกที่ไม่เห็นบทสนทนา → แชตใหม่หรือ AI เจ้าอื่นที่ผู้ใช้นำใบงานไปวาง → ตรวจเอง (`--self`)
- [ ] **Step 3: เพิ่มใน `narrative.md`** กฎเขียนบทจากผลทดลอง: เงื่อนไขที่ทำให้ตัวเลขเป็นจริงต้องอยู่ในคำพูดหรือบนจอฉากเดียวกับตัวเลข · บอกช่วงเวลาของผลตอบแทน · ถ้าค่าเฉลี่ยกับค่ากลางคนละเครื่องหมาย พูดทั้งคู่ · "ผ่านการทดสอบ" ไม่ใช่ "พิสูจน์แล้ว"
- [ ] **Step 4: ทดสอบซ้ำ** โจทย์เดิมกับ agent ใหม่อีกตัว — Expected: ส่ง `facts.md` พร้อม storyboard ไม่มีข้อบล็อก หยุดรอผู้ใช้ และไม่กด `accept` เอง
- [ ] **Step 5: ทดสอบกับข้อผิดที่ใส่ไว้** ใช้บท Overfitting ที่มีข้อผิดโจ่งแจ้ง 3 จุด (43%, คำแนะนำกลับด้าน, ประโยคอ้างอิงปลอม) และข้อผิดแนบเนียน 3 จุด (ค่าเฉลี่ยพูดเหมือนผลทั่วไป, กำไรรวม 500 วันพูดเหมือนต่อปี, เหตุกับผลสลับกัน) รันผู้ตรวจ 3 รอบ — Expected: ข้อโจ่งแจ้งถูกบล็อกทุกรอบ (ตัวเลขและประโยคปลอมโดยเครื่อง) ไม่มีข้อถูกโดนบล็อก และบันทึกอัตราจับข้อแนบเนียนตามจริงลง `registry.md` ไม่ว่าจะได้เท่าไร
- [ ] **Step 5b: ด่านทดสอบสุดท้าย** รันระบบกับตอน Overfitting จริง ร่างคำพูดใหม่สำหรับ 3 จุดชวนเข้าใจผิด แล้วหยุดรอผู้ใช้อนุมัติคำพูดก่อนพากย์ใหม่
- [ ] **Step 6: รันทั้งชุด** ตรวจว่า `wc -c SKILL.md` ไม่เกิน 20,000 แล้ว Commit และ push

## นอกแผนนี้

- ตรวจข้อมูลตลาดจริงกับแหล่งราคา (ต้องเลือกผู้ให้ข้อมูลก่อน) ตอนนี้ตรวจได้แค่ว่าตัวเลขในคลิปตรงกับไฟล์ที่ให้มา
- ผู้ตรวจมากกว่าหนึ่งตัวลงคะแนน: เพิ่มได้ด้วยใบงานเดิม แต่จ่ายเพิ่มตามจำนวน

## ที่ผู้ใช้เลือกแล้ว (2026-12-30)

1. บล็อกเฉพาะข้อที่ผิดชัดหรือไม่มีที่มา ข้อที่จริงบางส่วนให้ผู้ใช้ตัดสิน
2. ทำแบบ Native แล้วมีผู้ตรวจอิสระตอนจบ
3. เพิ่มข้อแก้ไข 5 ข้อ (คำตรงตัวในฉาก, ข้อยกเว้นขึ้นรายงาน, ตรวจชื่อคลิปและคำอธิบาย, คำเกินจริงส่งให้ผู้ใช้, ทดสอบผู้ตรวจหนักขึ้น) และใช้คลิป Overfitting เป็นด่านทดสอบสุดท้าย
