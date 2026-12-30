# เสียงพากย์ที่ AI ตัวไหนก็สร้างได้ — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** AI ตัวไหนที่เปิด skill `codecraft-video-quant` ก็สร้างเสียงพากย์ไทยเสียงเดียวกันได้ โดยไม่ต้องมี API key และไม่ผูกกับ Gemini

**Architecture:** เพิ่ม backend `local` ใน `cc tts` ที่เรียกโมเดลเสียงแบบเปิด VoxCPM2 ในเครื่อง โมเดลอยู่ใน venv แยก (`~/.cache/codecraft/voice`) ตัว toolkit จึงยังต้องการแค่ Pillow, numpy, ffmpeg เสียงประจำช่องเป็นไฟล์อ้างอิงที่แนบไปกับ skill ทุกเครื่องจึงได้เสียงคนเดิม AI ที่รันคำสั่งไม่ได้ใช้ทาง `file`: toolkit ออกใบบทพากย์ให้ แล้วรับไฟล์เสียงจากที่ไหนก็ได้

**Tech Stack:** Python ≥ 3.10 · `voxcpm` 2.0.3 + `torch` 2.9 (CPU) · `faster-whisper` · ffmpeg · pytest

**Spec:** คำขอของผู้ใช้ 2026-12-30 ("เสียงพากย์ คุณทำให้ผมเลย … วางแผนก่อนว่า AI ตัวไหนใช้ skill นี้ก็สร้างเสียงได้") และ `.claude/skills/codecraft-video-quant/references/audio.md`

## สามทางที่ได้เสียง

| ใครใช้ skill | ทาง | ต้องมี | ค่าใช้จ่าย |
|---|---|---|---|
| AI ที่รันคำสั่งได้ (Claude Code, Codex, Gemini CLI, Copilot ฯลฯ) | `local` (ค่าเริ่มต้นใหม่) | ดาวน์โหลดครั้งแรกราว 9 GB, RAM 8 GB, ไม่ต้องมีการ์ดจอ | ฟรี |
| AI แบบแชตที่รันคำสั่งไม่ได้ (แอป Gemini, ChatGPT) หรือผู้ใช้อัดเอง | `file` | ใบบทพากย์จาก `cc tts --script` แล้ววางไฟล์เสียงใน `vo_in/` | แล้วแต่บริการ |
| ใครก็ตามที่มี `GEMINI_API_KEY` | `gemini` (มีอยู่แล้ว) | key ใน environment | มี free tier จำกัดจำนวน หรือจ่ายตามใช้ ต้องถามผู้ใช้ก่อนทุกครั้ง |

## ผลทดลองที่แผนนี้อิง (2026-12-30, 4 CPU ไม่มีการ์ดจอ)

- VoxCPM2: สัญญาอนุญาต Apache-2.0 ใช้เชิงพาณิชย์ได้ รองรับไทย เสียงออก 48 kHz
- โหลดโมเดล 17 วินาที ใช้ RAM ราว 6.5 GB ช้ากว่าเวลาจริงราว 5–8 เท่า
- `torch` ตัวล่าสุดใช้ไม่ได้ (`torch.jit.script` หายไป) ต้องล็อก `2.9.*`
- สั่งแค่คำบรรยายเสียง แต่ละฉากจะได้คนละเสียง ต้องสร้างเสียงอ้างอิง 1 คลิปแล้วให้ทุกฉากพูดตามเสียงนั้น
- คำบรรยายเสียงต้องเป็นภาษาอังกฤษ คำบรรยายไทยให้คลิปยาวผิดปกติ (8.6 วินาที เทียบกับ 4.5)
- `faster-whisper` อ่านไฟล์เองแล้วพังกับ PyAV รุ่นใหม่ ต้องถอดเสียงด้วย ffmpeg แล้วส่ง array 16 kHz
- พากย์ตอนตัวอย่างครบ 8 ฉาก (41 วินาที) ใช้เวลา 4.5 นาที ถอดเสียงกลับมาได้ถูกคำทุกฉาก รวม `1,000` และ `34%` (คะแนนตรงดิบ 0.74–1.00) ส่วนที่ไม่ตรงมีแค่คำพ้องเสียง (กฎ/กด) กับศัพท์อังกฤษที่ถอดเป็นตัวอังกฤษ
- เสียงผู้ชายที่ออกแบบไว้อยู่ในเกณฑ์ (126–133 Hz) เสียงผู้หญิงแบบแรกแหลมเกินเกณฑ์ 255 Hz ในบางฉาก จึงต้องคัดเสียงอ้างอิงที่ค่ากลางราว 185–220 Hz
- revision ที่ทดลอง: `openbmb/VoxCPM2` `7936080b41163874f38610f46f438e2c0757f9fd` · `mobiuslabsgmbh/faster-whisper-large-v3-turbo` `0a363e9161cbc7ed1431c9597a8ceaf0c4f78fcf`

ตัวเลือกที่ตัดออก: `edge-tts` (สิทธิ์ใช้เชิงพาณิชย์ไม่ชัดเจน), MMS-TTS และ F5-TTS ต้นฉบับ (ห้ามใช้เชิงพาณิชย์), OmniVoice (หน้าโมเดลไม่ระบุสัญญาอนุญาต), VachanaTTS (ยังไม่ได้ทดลอง)

## Global Constraints

- toolkit หลักยังต้องการแค่ Pillow, numpy, ffmpeg ห้าม `import torch`, `voxcpm`, `faster_whisper` ใน `scripts/codecraft/` นอกจาก `voice_worker.py` ซึ่งรันด้วย Python ของ venv แยกเท่านั้น
- การติดตั้งครั้งแรก (ราว 9 GB) ต้องบอกขนาดและรอผู้ใช้ตกลง: `cc voice setup` ที่ไม่มี `--confirm-download` พิมพ์ขนาดแล้ว exit 2
- รุ่นล็อกตายตัว: `voxcpm==2.0.3`, `torch==2.9.*`, `torchaudio==2.9.*` และ revision ของโมเดลทั้งสองเป็น commit hash
- เสียงอ้างอิงต้องสร้างจากโมเดล ห้ามโคลนเสียงคนจริงเว้นแต่เป็นเสียงผู้ใช้เองและผู้ใช้สั่ง
- ทุกคำสั่ง: exit `0` ผ่าน, `1` ไม่ผ่านเกณฑ์, `2` ใช้ผิดหรือขาดของ และมี `--json`
- เสียงที่ผู้ใช้ฟังแล้วต้องไม่เปลี่ยนเอง: seed คงที่ เก็บทุก take ใน `audio_cache/takes/`

## Review Focus

1. **เครื่อง RAM หรือดิสก์ไม่พอ** → บอกก่อนดาวน์โหลด ไม่ใช่พังกลางทาง (Task 1)
2. **การติดตั้งหรือการพากย์ถูกตัดกลางคัน** (AI หลายตัวจำกัดเวลาคำสั่ง) → รันซ้ำแล้วทำต่อ ฉากที่เสร็จแล้วไม่ทำใหม่ (Task 1, 2)
3. **โมเดลพูดตกคำหรือพูดเกิน** → ต้องจับได้ด้วยการถอดเสียง และลองใหม่เอง (Task 3)
4. **ไฟล์เสียงจากบริการอื่นเป็น mp3/m4a หรือชื่อไม่ตรงฉาก** → รับได้ หรือบอกชื่อที่ถูก (Task 4)
5. **AI ที่ไม่ใช่ Claude เปิด skill** → หา `cc.py` เจอโดยไม่มีตัวแปร `CLAUDE_SKILL_DIR` (Task 5)

## File Structure

ใต้ `.claude/skills/codecraft-video-quant/`

| ไฟล์ | หน้าที่ |
|---|---|
| `scripts/codecraft/voice.py` (ใหม่) | หา/ติดตั้ง venv, คำสั่ง `cc voice`, ส่งงานให้ worker |
| `scripts/codecraft/voice_worker.py` (ใหม่) | รันใน venv เท่านั้น: รับงาน JSON ทีละบรรทัด พูดหรือถอดเสียง |
| `scripts/codecraft/tts.py` | backend `local`, ใบบทพากย์, รับไฟล์หลายนามสกุล |
| `scripts/codecraft/qc.py` | ใช้ตัวถอดเสียงของ `voice.py` แทนของเดิม |
| `assets/voices/{female,male}.wav` + `.json` (ใหม่) | เสียงประจำช่อง: คลิปอ้างอิง, ข้อความในคลิป, ที่มา, สัญญาอนุญาต |

---

### Task 1: ติดตั้งเครื่องเสียงแบบแยกส่วน

**Files:** Create `scripts/codecraft/voice.py`, `scripts/tests/test_voice.py` · Modify `scripts/cc.py`, `scripts/codecraft/preflight.py`

**Interfaces:**
- Produces: `home() -> Path` (`$CODECRAFT_VOICE_HOME` หรือ `~/.cache/codecraft/voice`), `status() -> dict` (`{"ready": bool, "missing": [str], "disk_gb": float, "ram_gb": float}`), `setup(confirm: bool) -> None`, `voice_main(argv) -> int`, `class VoiceUnavailable(Exception)`

- [ ] **Step 1: เขียน test ที่ fail** — `test_setup_states_size_and_stops_without_confirmation` (exit 2, มีคำว่า `9 GB` และ `--confirm-download`, ไม่เรียก subprocess), `test_setup_refuses_when_disk_or_memory_is_short` (exit 1 บอกเลขที่ต้องมีและที่มี: ดิสก์ 12 GB, RAM 8 GB), `test_setup_resumes_after_interruption` (มี venv แล้วแต่ไม่มีโมเดล → เรียกเฉพาะขั้นดาวน์โหลด), `test_status_lists_what_is_missing`, `test_versions_are_pinned` (คำสั่ง pip มีครบสามรุ่นใน Global Constraints)
- [ ] **Step 2: รัน** `python3 -m pytest scripts/tests/test_voice.py -q` — Expected: FAIL `No module named 'codecraft.voice'`
- [ ] **Step 3: เขียน `voice.py`** — ขั้นติดตั้งสี่ขั้น (`venv`, `torch` จาก `https://download.pytorch.org/whl/cpu`, `voxcpm faster-whisper`, ดาวน์โหลดโมเดล) แต่ละขั้นเสร็จแล้วเขียนไฟล์ `.done-<step>` ข้ามขั้นที่เสร็จ ถ้าโฮสต์ถูกบล็อกให้บอกชื่อโฮสต์ (`download.pytorch.org`, `huggingface.co`) `preflight` แสดงบรรทัด `info voice:` โดยไม่ทำให้ fail
- [ ] **Step 4: รัน** test เดิม — Expected: PASS แล้วรัน `cc voice setup --confirm-download` จริง 1 ครั้ง — Expected: exit 0 และ `cc voice status` บอก `ready`
- [ ] **Step 5: Commit**

### Task 2: backend `local`

**Files:** Create `scripts/codecraft/voice_worker.py`, `assets/voices/*` · Modify `tts.py`, `validate.py` (`BACKENDS`), `manifest.py` (`STARTER` ใช้ `local`/`female`), `sound.py` (แถว `voice` ใน `sources.json`), `tests/test_tts.py`

**Interfaces:**
- Consumes: `voice.home()`, `VoiceUnavailable`
- Produces: `voice.speak(jobs: list[dict]) -> Iterator[tuple[str, Path]]` โดย job = `{"id", "text", "ref_wav", "ref_text", "seed", "out"}` โหลดโมเดลครั้งเดียวต่อการรัน และคืนผลทีละฉากทันทีที่เสร็จ

- [ ] **Step 1: เขียน test ที่ fail** (ใช้ worker ปลอมที่เขียน WAV) — `test_local_backend_speaks_every_scene_with_one_model_load`, `test_finished_scenes_survive_a_crash_on_a_later_scene` (ฉาก 3 ล้ม → s01, s02 บันทึกแล้ว และรันซ้ำทำแค่ s03 เป็นต้นไป), `test_changing_the_reference_clip_makes_takes_stale` (digest ของคลิปอยู่ใน cache key), `test_unknown_voice_name_lists_the_choices`, `test_channel_voices_sit_well_inside_their_pitch_range` (ผู้หญิง 185–220 Hz, ผู้ชาย 105–140 Hz), `test_not_installed_says_how_to_install` (exit 2 มี `cc voice setup`), `test_local_retake_uses_the_next_seed_and_is_free` (ไม่ต้อง `--confirm-paid`)
- [ ] **Step 2: รัน** `python3 -m pytest scripts/tests/test_tts.py -q` — Expected: FAIL `'local' is not allowed`
- [ ] **Step 3: เขียน** worker เรียก `VoxCPM.generate(text, cfg_value=2.0, inference_timesteps=10, prompt_wav_path, prompt_text, reference_wav_path)` หลัง `torch.manual_seed(seed)` โหลดด้วย `load_denoiser=False, optimize=False` seed แรกคือ 7 · `assets/voices/*.json` = `{"text", "gender", "made_with": "VoxCPM2", "license": "Apache-2.0", "description"}`
- [ ] **Step 4: รัน** test เดิม แล้วพากย์ตอน demo จริง — Expected: PASS และ `cc validate` exit 0
- [ ] **Step 5: Commit**

### Task 3: ฟังทวนอัตโนมัติ

**Files:** Modify `voice_worker.py`, `voice.py`, `tts.py`, `qc.py`, `tests/test_tts.py`, `tests/test_qc.py`

**Interfaces:**
- Produces: `voice.listen(wavs: list[Path]) -> list[str]`, `voice.match(want: str, heard: str) -> float` (0–1 นับเฉพาะตัวอักษรและเลข ตัดวรรณยุกต์ออก และถือว่า `กฎ/กด` เสียงเดียวกัน)

- [ ] **Step 1: เขียน test ที่ fail** — `test_match_ignores_spacing_and_homophones` (`"กฎที่ชนะ"` กับ `"กดที่ชนะ"` ≥ 0.95), `test_match_sees_a_dropped_phrase` (หายหนึ่งวลีจากสี่ < 0.85), `test_low_match_is_retried_with_a_new_seed` (ลองไม่เกิน 3 take เก็บ take ที่ตรงที่สุด), `test_still_low_after_three_takes_is_reported_not_hidden` (exit 1 พิมพ์ข้อความที่ต้องการคู่กับที่ได้ยิน และแนะนำ `pronunciation_map.json`), `test_english_terms_do_not_count_against_a_take` (`"โอเวอร์ฟิตติ้ง"` ได้ยินเป็น `"Overfitting"`)
- [ ] **Step 2: รัน** — Expected: FAIL `has no attribute 'match'`
- [ ] **Step 3: เขียน** ใช้โมเดล `large-v3-turbo` int8 รับ array 16 kHz จาก ffmpeg เกณฑ์ผ่าน `0.85` หลังตัดคำใน `pronunciation_map.json` ออกจากทั้งสองฝั่ง
- [ ] **Step 4: รัน** test เดิมและทั้งชุด — Expected: PASS
- [ ] **Step 5: Commit**

### Task 4: ใบบทพากย์สำหรับ AI ที่รันคำสั่งไม่ได้

**Files:** Modify `tts.py`, `tests/test_tts.py`

**Interfaces:**
- Produces: `cc tts <ep> --script` → `vo_in/SCRIPT.md`; `_recording(ep_dir, sid) -> Path | None` หา `sNN` นามสกุล `.wav .mp3 .m4a .ogg .flac .aac`

- [ ] **Step 1: เขียน test ที่ fail** — `test_script_lists_file_name_words_and_target_length_per_scene`, `test_mp3_recording_is_accepted`, `test_two_recordings_for_one_scene_is_an_error`, `test_unrecognised_file_names_are_listed` (`เสียง1.mp3` → บอกชื่อที่ต้องเป็น `s01.mp3`)
- [ ] **Step 2: รัน** — Expected: FAIL `unrecognized arguments: --script`
- [ ] **Step 3: เขียน** ใบบทมีคำอ่านหลังใช้ `pronunciation_map.json` แล้ว พร้อมย่อหน้าสไตล์เสียงที่คัดลอกไปวางในบริการพากย์ไหนก็ได้
- [ ] **Step 4: รัน** test เดิม — Expected: PASS
- [ ] **Step 5: Commit**

### Task 5: ให้ AI ทุกค่ายหา skill เจอ

**Files:** Create `.agents/skills/codecraft-video-quant` (symlink ไป `.claude/skills/codecraft-video-quant`), `AGENTS.md`, `scripts/tests/test_docs.py` · Modify `SKILL.md`, `references/audio.md`, `references/subtitles-thai.md`, `references/registry.md`

ตามเอกสารทางการที่อ่านวันนี้: Gemini CLI และ Codex อ่าน `.agents/skills/` ส่วน Copilot อ่านทั้ง `.claude/skills/` และ `.agents/skills/` ไม่มีเจ้าไหนนอกจาก Claude กล่าวถึงตัวแปร `CLAUDE_SKILL_DIR`

- [ ] **Step 1: เขียน test ที่ fail** — `test_docs_do_not_depend_on_one_vendor` (ไม่มี `CLAUDE_SKILL_DIR` ใน `SKILL.md` และ `references/`), `test_skill_opens_from_the_shared_folder` (`.agents/skills/codecraft-video-quant/scripts/cc.py --help` exit 0), `test_every_backend_is_documented`
- [ ] **Step 2: รัน** `python3 -m pytest scripts/tests/test_docs.py -q` — Expected: FAIL ทั้งสาม
- [ ] **Step 3: แก้เอกสาร** `SKILL.md` ใช้คำว่า "the folder that holds this SKILL.md" แทนตัวแปร Gate 3 มีลำดับเลือกเสียง: `cc voice status` พร้อม → `local`; ไม่พร้อม → เสนอติดตั้งพร้อมขนาด; ติดตั้งไม่ได้ → `file` กับใบบท; `gemini` เมื่อผู้ใช้เลือกเท่านั้น · `AGENTS.md` ชี้ไปที่ `SKILL.md` ในห้าบรรทัด สำหรับ AI ที่ไม่สแกนโฟลเดอร์ skill
- [ ] **Step 4: ทดสอบกับ agent ใหม่** ที่ได้แค่ path ของ skill และคำสั่ง "ทำเสียงพากย์ตอนนี้" ไม่มีตัวแปรของ Claude — Expected: ใช้ `cc voice status` แล้วเลือกทางถูก ไม่เขียน pipeline เอง และไม่ดาวน์โหลดก่อนถาม
- [ ] **Step 5: รันทั้งชุด** `bash scripts/run_tests.sh` — Expected: ผ่านทุกไฟล์ แล้ว Commit

## นอกแผนนี้

- เวลารายคำจาก Whisper สำหรับ highlight ซับ (ทำต่อได้ เพราะ Task 3 มีตัวถอดเสียงแล้ว)
- โคลนเสียงผู้ใช้เอง: โครงสร้างรองรับ (เพิ่มคลิปใน `assets/voices/`) แต่ทำเมื่อผู้ใช้สั่ง
- ทดสอบบน Codex และ Gemini CLI จริง: เครื่องนี้ไม่มีสองตัวนั้น Task 5 ทดสอบได้แค่ agent ที่ไม่มีตัวแปรของ Claude

## สิ่งที่ผู้ใช้ต้องเลือก

1. เสียงประจำช่อง: ผู้หญิงหรือผู้ชาย (ฟังจากคลิปตัวอย่างสองเสียง)
2. ตกลงให้ `local` เป็นค่าเริ่มต้น ซึ่งดาวน์โหลดราว 9 GB ครั้งแรกในแต่ละเครื่อง หรือให้ใช้ `gemini` เป็นหลัก
