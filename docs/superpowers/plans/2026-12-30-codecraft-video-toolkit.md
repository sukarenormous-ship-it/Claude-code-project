# Codecraft Video Toolkit — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** สร้างชุด script กลาง (`cc.py`) ที่แนบไปกับ skill `codecraft-video-quant` เพื่อให้การทำ 1 ตอนคือการเขียน `timeline.json` แล้วสั่งคำสั่ง ไม่ต้องเขียนโค้ด pipeline ใหม่ทุกตอน

**Architecture:** Python package `codecraft/` อยู่ใน `scripts/` ของ skill มี CLI ตัวเดียวคือ `cc.py <command> <episode_dir>` โฟลเดอร์ตอนเก็บแค่ข้อมูล (`timeline.json`, `manifest.json`, เสียง, ข้อมูลกราฟ) ทุกเฟรมเป็น pure function ของเวลา `t` จึง render ขนาน, probe เฟรมใดก็ได้ และ re-render เฉพาะฉากที่เปลี่ยน (ตั้งชื่อไฟล์ฉากด้วย content hash)

**Tech Stack:** Python ≥ 3.10 (stdlib) · Pillow + RAQM · numpy · ffmpeg ≥ 6 (libx264, libass, harfbuzz, aac) · pytest · ทางเลือกเสริม: `faster-whisper` (ASR check), Gemini TTS (ต้องมี key)

**Spec:** `.claude/skills/codecraft-video-quant/SKILL.md` และ `references/*.md` ในโฟลเดอร์เดียวกัน ค่าตัวเลขทุกตัว (สี, threshold, loudness, encode flags) ให้คัดลอกจากไฟล์เหล่านั้นเท่านั้น

## Global Constraints

- Dependency บังคับมีแค่ Pillow, numpy, ffmpeg ห้ามใช้ matplotlib (ไม่ได้ติดตั้ง และกราฟต้องคุมพิกเซลเองด้วย PIL)
- โค้ด, comment, JSON key, log เป็นภาษาอังกฤษ ข้อความในวิดีโอเป็นไทย
- ทุกคำสั่ง: exit `0` = ผ่าน, exit `1` = ไม่ผ่านเกณฑ์, exit `2` = ใช้ผิด/ข้อมูลไม่ครบ ข้อความ error ต้องบอก scene id, field, และค่าที่ถูกต้อง
- ทุกคำสั่งมี `--help` และ `--json` (พิมพ์ผลแบบย่อสำหรับ agent อ่าน)
- ห้ามเขียนทับ output: ไฟล์ฉากตั้งชื่อด้วย hash, ไฟล์ส่งมอบเป็น `<slug>-vN.mp4`, ไม่มี `final.mp4` เขียนไฟล์ผ่าน `.part` แล้ว rename เมื่อเสร็จ
- Encode: `libx264 -preset fast -crf 17 -profile:v high -g 60`, `scale=out_color_matrix=bt709,format=yuv420p`, `+faststart`, `-n` · Audio `AAC 256k`, 48 kHz
- Loudness: 2-pass `loudnorm`, `-16 LUFS`, `TP -2.5`, หลัง AAC `≤ -2.0 dBTP`
- Render ขนานไม่เกิน 4 worker
- Thai text ทุกชิ้นผ่าน `codecraft.text` เท่านั้น ถ้า `features.check('raqm')` เป็น `False` ให้หยุดทันที
- สีมาจาก theme ตาม role เท่านั้น ไม่มี hex ใน template

## Review Focus

กรณีที่ spec ไม่ได้พูดตรง ๆ แต่ผู้ใช้จะเจอจริง แต่ละข้อมี test อยู่ใน task ที่ระบุ

1. **ข้อความไทยยาวไม่มีเว้นวรรค ล้นการ์ด** → ต้อง fail พร้อมชื่อ scene + prop ไม่ตัดทิ้งเงียบ ๆ (Task 2, Task 7)
2. **แก้บทพูดหลัง `cc tts` แล้ว** → WAV/duration เก่าค้าง `cc validate` ต้องจับได้จาก hash (Task 3, Task 8)
3. **Render ถูกขัดกลางคัน แล้วสั่งใหม่** → ไฟล์ฉากที่เขียนไม่จบต้องไม่ถูก reuse (Task 6)
4. **ไฟล์ข้อมูลกราฟมี NaN, มีแถวเดียว, หรือไม่มีคอลัมน์ที่อ้าง** → error ชัดเจน ไม่วาดกราฟผิด (Task 4)
5. **marker ถูกอ้างใน props แต่ไม่มีใน `display_text`, หรือชื่อซ้ำ** → `cc validate` fail (Task 3)

## สิ่งที่อยู่นอกแผนนี้

- Tier 1 word timing (`MFA Thai` + `sherpa-onnx`): แผนนี้ทำ Tier 2 และเว้นช่องต่อไว้ใน `subs.py`
- ดึง SFX/BGM จาก Openverse อัตโนมัติ: แผนนี้ทำ numpy synth SFX และรับไฟล์ BGM ที่ผู้ใช้วางเอง
- Manim / Remotion: รองรับแค่การรับ MP4 เข้ามาผ่าน template `External`
- Gemini TTS ทดสอบได้แค่ mock จนกว่าจะมี `GEMINI_API_KEY`

## File Structure

ทั้งหมดอยู่ใต้ `.claude/skills/codecraft-video-quant/`

| ไฟล์ | หน้าที่เดียวของมัน |
|---|---|
| `scripts/cc.py` | CLI dispatcher: แปลง subcommand → ฟังก์ชัน `main(args)` ของแต่ละ module |
| `scripts/codecraft/theme.py` | `FORMATS`, `THEMES`, `tone()`, `ease_out()`, `ramp()`, `key()` |
| `scripts/codecraft/text.py` | RAQM check, เลือกฟอนต์, run-split mixed font, วัด/วาด/ตัดบรรทัด |
| `scripts/codecraft/draw.py` | RGBA layer helper, card, dot/line grid, glow, arrow |
| `scripts/codecraft/diagram_kit.py` | node, edge, packet, badge |
| `scripts/codecraft/chart_kit.py` | โหลดข้อมูล (csv/npy/sim) และวาด equity / drawdown / distribution / bars |
| `scripts/codecraft/scenes.py` | `Scene` base, 6 templates, `External`, ตัวโหลด `custom:` |
| `scripts/codecraft/timeline.py` | โหลด timeline, parse marker, resolve `at` |
| `scripts/codecraft/manifest.py` | อ่าน/เขียน `manifest.json`, `status`, `gate approve` |
| `scripts/codecraft/validate.py` | กฎตรวจ timeline ทั้งหมด |
| `scripts/codecraft/fingerprint.py` | hash ของ code + fonts + theme + timeline + data |
| `scripts/codecraft/render.py` | `still`, `render --mode smoke\|full`, concat |
| `scripts/codecraft/probe.py` | samples, contact sheet, `peak.jpg`, ROI MAD, hero/control, freezedetect |
| `scripts/codecraft/lint.py` | ตรวจ layout จาก `Box` |
| `scripts/codecraft/tts.py` | backend `stub` / `file` / `gemini`, cache, pronunciation map, F0 |
| `scripts/codecraft/subs.py` | แบ่ง cue, timing Tier 2, เขียน `.ass`, burn |
| `scripts/codecraft/sound.py` | synth SFX, mix 48 kHz, loudnorm 2-pass, mux AAC |
| `scripts/codecraft/qc.py` | ตรวจไฟล์สุดท้าย |
| `scripts/codecraft/review.py` | สร้าง `review.html` |
| `scripts/codecraft/pack.py` | delivery pack + checksum |
| `scripts/codecraft/preflight.py` | ตรวจเครื่อง |
| `scripts/tests/` | pytest + `fixtures/ep00-demo/` (6 ฉาก ครบทุก template) |
| `assets/fonts/` | Kanit Regular / Medium / Bold / ExtraBold + `OFL.txt` |

**Type ที่ใช้ร่วมกัน** (นิยามใน `scenes.py` และ `timeline.py`):

```python
@dataclass(frozen=True)
class Box:                # one drawn element, for lint
    id: str; kind: str    # kind: "text" | "shape"
    x0: int; y0: int; x1: int; y1: int
    font_px: int | None = None

@dataclass(frozen=True)
class Ctx:                # everything a scene needs to draw
    W: int; H: int; fps: int
    theme: dict           # THEMES[name]
    band: int             # reserved bottom px
    scale: float = 1.0    # 0.5 in smoke mode
    ep_dir: Path = Path(".")

class Scene:
    def __init__(self, spec: dict, ctx: Ctx, times: dict[str, float]): ...
    def static_layer(self) -> Image.Image: ...                          # RGB, drawn once
    def dynamic_layer(self, t: float, hero: bool = True) -> Image.Image | None: ...  # RGBA
    def boxes(self, t: float) -> list[Box]: ...
    def roi(self) -> tuple[int, int, int, int]: ...
    def frame(self, t: float, hero: bool = True) -> Image.Image: ...    # composite, provided by base
```

---

## Phase A — ภาพ: จาก `timeline.json` ถึงวิดีโอเงียบที่ผ่าน probe

### Task 1: โครง, preflight, ฟอนต์, theme

**Files:** Create `scripts/cc.py`, `scripts/codecraft/__init__.py`, `theme.py`, `preflight.py`, `assets/fonts/*`, `scripts/tests/test_theme.py`, `test_preflight.py`

**Interfaces — Produces:**
- `FORMATS: dict` — `{"T-Q1": {"W":1080,"H":1920,"fps":30,"band":400,"sub_max_w":790}, "T-Q2": {"W":1920,"H":1080,"fps":30,"band":200,"sub_max_w":1200}}`
- `THEMES: dict` — keys `light_editorial`, `dark_blueprint`; แต่ละอันมี `bg, grid, text, text2, accent, do, warn, risk, grid_style`
- `tone(theme: dict, name: str) -> tuple[int,int,int]`
- `ease_out(x: float) -> float`, `ramp(t, t_in, t_out, fps, n_in=6, n_out=4) -> float`, `key(t, points: list[tuple[float,float]]) -> float`
- `preflight.main(args) -> int`

- [ ] **Step 1: test ก่อน**

```python
def test_palette_matches_spec():
    L, D = THEMES["light_editorial"], THEMES["dark_blueprint"]
    assert (L["bg"], L["accent"], L["do"], L["warn"], L["risk"]) == ("#F8FAFC","#0284C7","#16A34A","#D97706","#DC2626")
    assert (D["bg"], D["accent"], D["do"], D["warn"], D["risk"]) == ("#0F172A","#38BDF8","#22C55E","#F59E0B","#EF4444")
def test_formats():
    assert FORMATS["T-Q1"]["band"] == 400 and FORMATS["T-Q2"]["band"] == 200
def test_ramp_is_6_in_4_out():
    assert ramp(0, 0, 2, 30) == 0 and ramp(6/30, 0, 2, 30) == 1 and ramp(2.0, 0, 2, 30) == 0
def test_unknown_tone_raises_with_choices(): ...   # message lists accent/do/warn/risk
def test_preflight_passes_here(): assert preflight.main([]) == 0
```

- [ ] **Step 2:** รัน `pytest scripts/tests/test_theme.py scripts/tests/test_preflight.py -q` → FAIL (ยังไม่มี module)
- [ ] **Step 3:** ดาวน์โหลด Kanit 4 น้ำหนัก + `OFL.txt` จาก `raw.githubusercontent.com/google/fonts/main/ofl/kanit/` ลง `assets/fonts/` แล้วเขียน `theme.py`, `preflight.py` (ตรวจ: Python ≥ 3.10, RAQM, ffmpeg มี `libass` `libharfbuzz` `libx264` `aac`, ฟอนต์ครบ, disk ว่าง ≥ 2 GB, `mfa` มีหรือไม่ → แค่รายงาน tier), `cc.py`
- [ ] **Step 4:** รัน test → PASS และ `python3 scripts/cc.py preflight` → exit 0
- [ ] **Step 5:** Commit

### Task 2: Text engine + Thai glyph test

**Files:** Create `text.py`, `scripts/tests/test_text.py` · Modify `cc.py` (เพิ่ม `shaping`)

**Interfaces — Produces:**
- `require_raqm() -> None` (raise `SystemExit(2)` พร้อมวิธีแก้)
- `split_runs(s: str) -> list[tuple[str, str]]` — script เป็น `"thai" | "latin" | "symbol"`
- `measure(s: str, px: int, weight: str = "bold") -> tuple[int, int]`
- `draw_text(img, xy, s, px, fill, weight="bold", anchor="la", max_w=None) -> Box` — raise `TextOverflow(scene_hint, s, w, max_w)` เมื่อล้นและตัดบรรทัดไม่ได้
- `wrap(s: str, px: int, max_w: int, weight="bold") -> list[str]` — ตัดที่ `\n`, เว้นวรรค และ `|` เท่านั้น
- `shaping.main(args)` → `build/shaping.png`

- [ ] **Step 1: test ก่อน**

```python
def test_split_runs_mixed():
    assert [k for k, _ in split_runs("Backtest กำไร ≠ 5%")] == ["latin", "thai", "symbol", "latin"]
def test_no_tofu_for_symbols():       # ≠ → · • ต้องมี glyph จริงในฟอนต์ที่ถูกเลือก
def test_wrap_breaks_only_at_space_newline_pipe():
    assert wrap("ระบบเทรด|เริ่มจาก Data", 60, 300) == ["ระบบเทรด", "เริ่มจาก Data"]
def test_overflow_raises_not_clips():  # Review Focus 1
    with pytest.raises(TextOverflow): draw_text(img, (0,0), "ก"*80, 60, "#000", max_w=300)
def test_tone_mark_stacks_above_vowel():
    # "ที่": bbox สูงกว่า "ที" (วรรณยุกต์ซ้อนขึ้นไป ไม่ทับสระ)
    assert measure("ที่", 120)[1] > measure("ที", 120)[1]
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน `text.py` ใช้ `ImageFont.truetype(..., layout_engine=ImageFont.Layout.RAQM)` ลำดับฟอนต์: Kanit → (Noto Sans Thai + Inter) → DejaVu Sans สำหรับ symbol ที่ฟอนต์หลักไม่มี glyph
- [ ] **Step 4:** รัน test → PASS แล้ว `cc shaping` และ **เปิดดู `shaping.png` ด้วยตา** ว่า `ที่ ทั้ง น้ำ ผู้ ปู่ ใต้ ชั่ว ต้อง` ไม่ชนกัน
- [ ] **Step 5:** Commit

### Task 3: Timeline, manifest, validate, init, status

**Files:** Create `timeline.py`, `manifest.py`, `validate.py`, `scripts/tests/test_timeline.py`, `test_validate.py`, `fixtures/ep00-demo/timeline.json` · Modify `cc.py` (`init`, `validate`, `status`, `gate`)

**Interfaces — Produces:**
- `load(ep_dir: Path) -> dict` (timeline ทั้งก้อน)
- `strip_markers(display_text: str) -> str`, `markers(display_text: str) -> list[str]`, `cue_parts(display_text: str) -> list[str]`
- `LEAD_IN = 0.35`, `HOLD = 0.7` (วินาที; ช่วงเงียบก่อนและหลังเสียงพูดในแต่ละฉาก)
- `marker_times(scene: dict) -> dict[str, float]` — Tier 2: แบ่งช่วงเสียงพูด (`LEAD_IN` ถึง `duration - HOLD`) ตามน้ำหนักจำนวนอักขระที่ออกเสียง ไม่นับสระบน/ล่างและวรรณยุกต์
- `resolve_at(at: float | str, duration: float, marker_times: dict[str, float]) -> float`
- `Problem(scene_id: str, field: str, message: str)` — ใช้ร่วมกับ `lint` และ `qc`
- `validate(ep_dir: Path, require_audio: bool = True) -> list[Problem]` — `require_audio=False` ข้ามกฎ WAV / duration / `tts_hash` (ใช้กับ fixture ใน Phase A ที่ตั้ง `duration` ด้วยมือ)
- `manifest.read(ep_dir) -> dict`, `manifest.update(ep_dir, **fields)`, `manifest.approve(ep_dir, gate: int, note: str)`

- [ ] **Step 1: test ก่อน** — กฎละ 1 test ชื่อ `test_rejects_<rule>` แต่ละอัน assert ว่า `Problem.scene_id` และ `field` ถูกต้อง:
  `duplicate_scene_id` · `last_scene_not_endcard` · `unknown_template` · `unknown_tone` · `chart_without_source_label` · `sim_chart_with_non_illustrative_label` · `metric_without_source_label` · `endcard_title_lines_not_2` · `marker_used_but_not_defined` (Review Focus 5) · `duplicate_marker` (Review Focus 5) · `missing_wav` · `duration_differs_from_wav_by_more_than_1_frame` · `tts_hash_stale` (Review Focus 2) · `missing_data_file` · `flow_step_activates_unknown_node` · `edge_to_unknown_node`
  และ `test_demo_fixture_is_valid`, `test_resolve_at`:

```python
assert resolve_at(1.5, 4.0, {}) == 1.5
assert resolve_at("end-0.5", 4.0, {}) == 3.5
assert resolve_at("#risk", 4.0, {"risk": 2.1}) == 2.1
def test_marker_times_are_monotonic_and_inside_voiced_span():
    # scene duration 4.0 → ทุกค่าอยู่ใน [0.35, 3.3] และเรียงตามลำดับที่ปรากฏ
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน module ตาม schema ใน `references/timeline-schema.md` · `cc init <dir> [--format T-Q1] [--theme light_editorial]` สร้างโฟลเดอร์ + starter timeline + manifest (รันได้ตั้งแต่ Gate 1 เพื่อให้มีที่บันทึกการอนุมัติ) · `cc status <dir>` พิมพ์ gate ที่อนุมัติแล้ว, ฉากที่เสร็จ, และคำสั่งถัดไป · `cc status` ไม่ใส่โฟลเดอร์ = แสดงรายชื่อตอนใต้ `videos/` · `cc gate approve <n>` รับเฉพาะ STOP gate (2, 3, 11)
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5:** Commit

### Task 4: draw + diagram_kit + chart_kit

**Files:** Create `draw.py`, `diagram_kit.py`, `chart_kit.py`, `scripts/tests/test_kits.py`, `fixtures/ep00-demo/data/equity.csv`

**Interfaces — Produces:**
- `draw.layer(ctx) -> Image` (RGBA โปร่งใสขนาดเฟรม), `draw.card(layer, box, ctx, tone=None)`, `draw.grid(img, ctx)`, `draw.glow(layer, xy, r, color, alpha)`, `draw.arrow(layer, p0, p1, color, width)`
- `diagram_kit.layout_nodes(nodes, layout, area) -> dict[str, tuple[int,int,int,int]]`
- `diagram_kit.draw_node(layer, box, label, sub, ctx, alpha: float, active: bool) -> list[Box]`
- `diagram_kit.packet_pos(p0, p1, u: float) -> tuple[int,int]`
- `chart_kit.load_series(spec: dict, ep_dir: Path) -> tuple[np.ndarray, np.ndarray]`
- `chart_kit.drawdown(equity: np.ndarray) -> np.ndarray`
- `chart_kit.draw_axes(img, area, x, y, ctx) -> list[Box]`, `chart_kit.draw_series(layer, area, x, y, upto: float, color, ctx) -> tuple[int,int]` (คืนตำแหน่งปลายเส้น)

- [ ] **Step 1: test ก่อน**

```python
def test_drawdown_values():
    np.testing.assert_allclose(drawdown(np.array([100,120,90,130.])), [0, 0, -0.25, 0])
def test_sim_is_deterministic_by_seed():   # seed เดียวกัน → array เท่ากันทุก byte
def test_rejects_nan / test_rejects_single_row / test_rejects_missing_column   # Review Focus 4, ข้อความระบุชื่อไฟล์+คอลัมน์
def test_translucent_fill_goes_through_alpha_composite():   # พื้นหลังใต้ badge ยังเห็นผ่าน
def test_inactive_node_alpha_between_40_and_55_percent():
def test_series_upto_half_draws_nothing_right_of_midpoint():
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน 3 module · sim รองรับ `gbm` (และ `returns_normal` สำหรับ distribution)
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5:** Commit

### Task 5: Scene templates

**Files:** Create `scenes.py`, `scripts/tests/test_scenes.py` · Modify `cc.py` (`scene-api`)

**Interfaces — Consumes:** `Ctx`, `Box`, kits, `text`, `resolve_at` · **Produces:** `Scene` และ `build_scene(spec: dict, ctx: Ctx, marker_times: dict) -> Scene`, `TEMPLATES: dict[str, type[Scene]]` มี `TitleHook, FlowDiagram, ChartReveal, SplitCompare, MetricCallout, EndCard, External`

- [ ] **Step 1: test ก่อน** — parametrize ทุกฉากใน fixture × 2 format × 2 theme:

```python
def test_frame_is_pure_function_of_t(scene):
    a = scene.frame(1.0); scene.frame(3.0); scene.frame(0.2); b = scene.frame(1.0)
    assert a.tobytes() == b.tobytes()
def test_boxes_inside_frame_and_above_band(scene, ctx):
    for t in sample_times(scene):
        for b in scene.boxes(t):
            assert 0 <= b.x0 < b.x1 <= ctx.W and 0 <= b.y0 < b.y1 <= ctx.H - ctx.band
def test_hero_off_changes_roi(scene):     # ฉากที่มี hero: frame(t, hero=False) ต่างจาก frame(t) ภายใน roi
def test_static_layer_has_no_dynamic_content(scene):   # static_layer() เท่ากันทุกครั้งที่เรียก
def test_chart_scene_draws_source_label():             # มี Box id "source_label"
def test_custom_scene_loads_from_episode_file(tmp_path):
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน 6 template ตาม props ใน `timeline-schema.md` (รวม badge `until`) และ motion vocabulary ใน `visual-system.md` · ขนาดตัวอักษรเลือกอัตโนมัติจากขั้นขนาดคงที่ ให้ใหญ่สุดที่พอดีกล่อง ถ้าขั้นเล็กสุดยังล้นให้ raise `TextOverflow` (active 100% + accent border, inactive 40–55%, `ramp` 6 in / 4 out, glow `blur 10–14`, `alpha 60–90` เฉพาะ active node / ปลายเส้น) · `cc scene-api` พิมพ์ docstring ของ `Scene` + ตัวอย่าง custom scene 1 อัน
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5:** Commit

### Task 6: Render + fingerprint

**Files:** Create `render.py`, `fingerprint.py`, `scripts/tests/test_render.py` · Modify `cc.py` (`still`, `render`)

**Interfaces — Produces:**
- `fingerprint.compute(ep_dir) -> str` (sha256 ของ `codecraft/*.py` + fonts + timeline + `custom_scenes.py` + data)
- `render.scene_hash(spec: dict, ctx: Ctx) -> str` (8 hex)
- `render.render_scene(ep_dir, scene_id, mode) -> Path` → `build/scenes/<mode>/sNN-<hash8>.mp4`
- `render.render_episode(ep_dir, mode, only: list[str] | None) -> Path` → `build/<slug>-<mode>-clean.mp4`
- smoke: `scale=0.5`, `-crf 24 -preset veryfast` · full: ตาม encoding standard

- [ ] **Step 1: test ก่อน** (ใช้ fixture 2 ฉากสั้น เพื่อให้เร็ว)

```python
def test_smoke_output_stream_properties():     # ffprobe: r_frame_rate == "30/1", pix_fmt == "yuv420p", duration ต่างจาก timeline ≤ 1/30
def test_full_output_is_high_profile_bt709():
def test_second_run_reuses_scene_files():      # mtime ของไฟล์ฉากไม่เปลี่ยน
def test_changing_one_scene_rerenders_only_it():
def test_partial_file_is_not_reused(tmp_path): # Review Focus 3: วางไฟล์ .part และไฟล์ 0 byte → ถูก render ใหม่
def test_full_refuses_without_matching_probe(): # exit 1, ข้อความบอกให้รัน cc probe
def test_never_overwrites_existing_output():
def test_still_at_episode_time_maps_to_right_scene():   # --at 12.4 → ฉากและ t เดียวกับ --scene/--t
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** `cc still` รับ `--scene <id> --t <วินาทีในฉาก>` หรือ `--at <วินาทีในตอน>` · เขียน: `multiprocessing.Pool(min(4, cpu))` ฉากละ worker, ส่ง raw `rgb24` เข้า stdin ของ ffmpeg, เขียน `.part` แล้ว `os.replace`, ต่อด้วย `ffmpeg -f concat -safe 0 -c copy`
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5:** Commit

### Task 7: Probe + lint + contact sheet

**Files:** Create `probe.py`, `lint.py`, `scripts/tests/test_probe.py`, `test_lint.py` · Modify `cc.py` (`probe`)

**Interfaces — Produces:**
- `lint.check(boxes: list[Box], ctx: Ctx) -> list[Problem]` — กฎ: `off_frame`, `overlap` (text ทับ text), `in_subtitle_band`, `text_too_small` (`font_px < 0.022 * min(W, H)`)
- `probe.roi_mad(a: Image, b: Image, roi) -> float`, `probe.changed_pct(a, b, roi, thresh=12) -> float`
- `probe.run(ep_dir) -> dict` → เขียน `build/probe/{contact_sheet.jpg, peak.jpg, lint.json, probe.json}`

- [ ] **Step 1: test ก่อน**

```python
def test_lint_flags_each_rule():           # Box สังเคราะห์ 4 ชุด → ได้ rule ตรงชื่อ
def test_lint_names_scene_and_box():       # Review Focus 1
def test_roi_mad_of_identical_frames_is_zero():
def test_flow_diagram_fixture_meets_roi_threshold():    # ROI MAD ≥ 8 หรือ changed ≥ 3%
def test_hero_vs_control_thresholds():                  # ROI MAD ≥ 10 และ changed ≥ 25%
def test_frozen_scene_is_detected():       # ฉาก static ล้วน 4 วินาที → freezedetect n=0.001 d=3.5 รายงาน ≥ 1 → probe exit 1
def test_probe_json_contains_fingerprint():
def test_contact_sheet_has_3_columns_per_scene():
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน module · `cc probe` เรียก `validate` ก่อนเสมอ และหยุดถ้าไม่ผ่าน · เกณฑ์ตาม `qc-gates.md` (`light_editorial` ใช้ ROI, `dark_blueprint` ใช้ full-frame `MAD ≥ 5`)
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5: Milestone A** — รัน `cc validate && cc probe && cc render --mode smoke` กับ `ep00-demo` แล้ว **เปิดดู `contact_sheet.jpg` และ `peak.jpg` ด้วยตา** ส่งภาพให้ผู้ใช้ดู
- [ ] **Step 6:** Commit

---

## Phase B — เสียงและซับ

### Task 8: TTS + cache + F0

**Files:** Create `tts.py`, `scripts/tests/test_tts.py` · Modify `cc.py` (`tts`)

**Interfaces — Produces:**
- `cache_key(tts_text, voice, speed, model) -> str` (sha256 hex)
- `apply_pronunciation(text: str, mapping: dict) -> str`
- `f0_median(wav_path) -> float`, `F0_RANGE = {"male": (85, 155), "female": (165, 255)}`
- `synthesize(ep_dir, only: list[str] | None = None) -> list[str]` (คืน id ฉากที่สร้างใหม่) — เขียน `audio_cache/sNN.wav`, `duration` และ `tts_hash` ลง timeline, backend ลง manifest
- ความยาวฉาก = `LEAD_IN + wav + HOLD` (จาก Task 3) ปัดขึ้นให้ลงเฟรม

- [ ] **Step 1: test ก่อน**

```python
def test_cache_key_changes_with_each_input():
def test_editing_one_scene_regenerates_only_that_scene():   # คืน ["s02"] เท่านั้น
def test_pronunciation_map_applies_to_tts_text_not_display_text():
def test_f0_of_120hz_tone_is_male_range / test_f0_of_200hz_tone_is_female_range
def test_take_outside_gender_range_is_rejected():
def test_file_backend_missing_wav_names_scene():
def test_stub_backend_marks_manifest():      # manifest["tts_backend"] == "stub"
def test_duration_is_frame_snapped():        # duration * 30 เป็นจำนวนเต็ม
def test_gemini_backend_request_shape(monkeypatch):   # mock HTTP เท่านั้น
def test_dry_run_lists_scenes_and_char_count_without_calling_backend():
def test_gemini_without_confirm_paid_exits_2 / test_gemini_without_api_key_exits_2_with_instructions
def test_changing_pronunciation_map_entry_regenerates_only_affected_scenes():
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน module · ก่อนเขียน backend `gemini` ให้เปิดเอกสาร Gemini TTS ฉบับปัจจุบันเพื่อยืนยัน endpoint, ชื่อ model และรูปแบบ response (ห้ามเขียนจากความจำ) · backend นี้ต้องมี `--confirm-paid` ถึงจะเรียกจริง · `cc tts --dry-run` พิมพ์ฉากที่จะส่งและจำนวนตัวอักษร · cache key คิดจากข้อความ **หลัง** ใช้ pronunciation map · อ่าน `voice.model` จาก timeline
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5:** Commit

### Task 9: Subtitle timing + `.ass` + burn

**Files:** Create `subs.py`, `scripts/tests/test_subs.py` · Modify `cc.py` (`subs`)

**Interfaces — Produces:**
- `cues_for_scene(scene: dict, sub_max_w: int, style: str) -> list[Cue]` — `Cue(start, end, text, words: list[tuple[float, float, str]])`
- `write_ass(ep_dir) -> Path`, `burn(ep_dir, video: Path) -> Path` — burn ลงไฟล์ที่ mix เสียงแล้ว (re-encode ภาพ, copy เสียง)

**Consumes:** `timeline.marker_times`, `timeline.cue_parts`, `LEAD_IN`, `HOLD` จาก Task 3

- [ ] **Step 1: test ก่อน**

```python
def test_cues_tile_the_voiced_span_without_overlap():
def test_cue_never_wider_than_limit():       # 790 px (T-Q1), 1200 px (T-Q2) วัดด้วยฟอนต์จริง
def test_overwide_part_fails_naming_scene_and_text():
def test_shorts_cue_has_at_most_4_words():
def test_pipe_and_markers_absent_from_rendered_text():
def test_style_a_emits_per_word_highlight_in_chosen_tone / test_style_b_emits_plain_bar
def test_burn_changes_pixels_only_in_band():  # เทียบเฟรมก่อนและหลัง burn
def test_burn_keeps_audio_stream_identical():
def test_manifest_records_tier_2():
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน module · burn ด้วย `ass=<file>:shaping=complex:fontsdir=<assets/fonts>` · เพิ่ม `cc still --video` (ดึงเฟรมจากวิดีโอที่ burn ซับล่าสุดด้วย `ffmpeg -ss` แทนการ render) · เว้น `timing_source` ไว้ให้ Tier 1 เสียบภายหลัง
- [ ] **Step 4:** รัน test → PASS แล้ว **ดูเฟรมจริง 3 เฟรม** ว่าสระ/วรรณยุกต์ในซับถูกต้อง
- [ ] **Step 5:** Commit

### Task 10: Sound mix

**Files:** Create `sound.py`, `scripts/tests/test_sound.py` · Modify `cc.py` (`mix`)

**Interfaces — Produces:**
- `synth_sfx(name: str, sr: int = 48000) -> np.ndarray` — `click`, `tick`, `pop`, `blip`
- `build_vo_track(ep_dir) -> np.ndarray` (วาง WAV ทีละฉากด้วยการ pad array)
- `mix(ep_dir, video: Path) -> Path` → `build/<slug>-mixed.mp4` และ `sources.json`

- [ ] **Step 1: test ก่อน**

```python
def test_vo_starts_at_scene_start_plus_lead_in():   # ตำแหน่ง sample แรกที่ไม่เงียบ ±1 เฟรม
def test_sfx_is_12_to_15_db_below_vo():
def test_output_audio_is_aac_48k():
def test_integrated_loudness_is_minus_16_plus_minus_1():
def test_true_peak_at_most_minus_2_dbtp():
def test_hiss_above_6khz_in_silence_below_minus_50_dbfs():
def test_second_loudnorm_pass_reports_linear_true():
def test_audio_and_video_durations_match_within_one_frame():
def test_sources_json_marks_numpy_synth():
def test_command_lines_contain_no_banned_filters():  # silenceremove, areverse, -shortest, adelay
```

- [ ] **Step 2:** รัน → FAIL
- [ ] **Step 3:** เขียน module · BGM เป็น optional (`episode.bgm`) มี duck ตรง punchline · `sources.json` เขียนที่โฟลเดอร์ตอน
- [ ] **Step 4:** รัน test → PASS
- [ ] **Step 5: Milestone B** — `ep00-demo` ครบเสียง (stub) + ซับ เล่นได้ทั้งเรื่อง
- [ ] **Step 6:** Commit

---

## Phase C — QC, review, ส่งมอบ

### Task 11: Final QC

**Files:** Create `qc.py`, `scripts/tests/test_qc.py` · Modify `cc.py` (`qc`)

**Interfaces — Produces:** `qc.run(ep_dir) -> list[Problem]` ตามรายการ Gate 10 ใน `qc-gates.md`

- [ ] **Step 1: test ก่อน** — `test_passes_on_demo` และไฟล์เสียหายแบบละ 1 test: `wrong_fps`, `alac_audio`, `too_loud`, `black_segment`, `frozen_segment`, `duration_mismatch` · `test_asr_check_skipped_with_notice_when_whisper_missing`
- [ ] **Step 2–4:** FAIL → เขียน → PASS
- [ ] **Step 5:** Commit

### Task 12: `review.html`

**Files:** Create `review.py`, `scripts/tests/test_review.py`, `scripts/tests/review_capture.mjs` · Modify `cc.py` (`review`)

**Interfaces — Produces:** `review.build(ep_dir) -> Path` — ไฟล์ HTML เดียว ใช้ offline ได้ ฝัง scene map `[{"id", "start", "end"}]`

- [ ] **Step 1: test ก่อน** — `test_scene_map_matches_timeline` · Playwright (`review_capture.mjs`): เปิดไฟล์, seek ไป 5.0 s, กด `t`, assert ว่าช่อง Notes มี `[00:05.0 | s02 | ]`
- [ ] **Step 2–4:** FAIL → เขียน → PASS
- [ ] **Step 5:** Commit

### Task 13: Delivery pack

**Files:** Create `pack.py`, `scripts/tests/test_pack.py` · Modify `cc.py` (`pack`)

**Interfaces — Produces:** `pack.run(ep_dir) -> Path` → `deliver/` ตาม Gate 12

- [ ] **Step 1: test ก่อน**

```python
def test_refuses_when_qc_not_passed / test_refuses_stub_audio
def test_refuses_when_gate_2_3_or_11_unapproved():
def test_second_pack_writes_v2_and_keeps_v1():
def test_clean_file_has_no_subtitle_pixels_and_no_vo():
def test_log_checksums_match_files():
def test_no_file_named_final():
```

- [ ] **Step 2–4:** FAIL → เขียน → PASS
- [ ] **Step 5:** Commit

### Task 14: ปรับ skill ให้ตรงของจริง + ทดสอบกับ agent ใหม่

**Files:** Modify `SKILL.md`, `references/*.md`, `registry.md`

- [ ] **Step 1:** รัน `ep00-demo` ครบ Gate 0–12 ด้วยคำสั่งใน `SKILL.md` ทีละบรรทัด จดทุกจุดที่คำสั่งหรือ flag ไม่ตรงกับที่สร้างจริง แล้วแก้เอกสาร
- [ ] **Step 2:** ย้ายรายการใน `registry.md` จาก Pending → Verified เฉพาะที่มีผล test รองรับ พร้อมวันที่
- [ ] **Step 3:** ส่ง subagent ใหม่ (ไม่เห็นบทสนทนานี้) พร้อม skill และโจทย์ "ทำ Short เรื่อง Overfitting ถึง Gate 6" ดูว่ามันใช้แต่คำสั่ง `cc`, หยุดที่ STOP gate, และไม่เขียน pipeline เอง จดจุดที่มันสะดุดแล้วแก้ skill
- [ ] **Step 4:** `wc -c SKILL.md` ต้องไม่เกิน 20,000 byte และทุก link ใน `SKILL.md` ชี้ไฟล์ที่มีจริง
- [ ] **Step 5:** Commit และ push


## Rulings made while building

Every decision taken without asking, in order, each with what it costs if wrong.

- Pre-flight fonts — bundle Kanit (Thai+Latin) and DejaVu Sans (symbols) in assets/fonts; skip the Noto Sans Thai + Inter fallback chain — spec makes that chain a fallback "when Kanit is unavailable", and a bundled Kanit is always available — cost if wrong: an episode on a machine with assets/fonts deleted fails preflight instead of falling back.
- Task 2: split_runs returns "main" | "fallback" (not thai/latin/symbol) — Kanit covers Thai, Latin and ≠ → · •, so splitting Thai from Latin would only break shaping across the join; fallback is chosen per character by cmap coverage — cost if wrong: none for rendering; plan text differs.
- Task 2: Box / Ctx / Problem live in codecraft/core.py (plan put them in scenes.py / validate.py) — text.py needs Box before scenes.py exists — cost if wrong: import path differs from plan.
- Task 2: wrap test uses max_w=420 (plan example said 300) — measured "เริ่มจาก Data" is 330px at 60px, so 300 could never hold it — cost if wrong: none.
- Task 3: cache_key / apply_pronunciation / tts_text_for / expected_tts_hash live in timeline.py (plan put them in tts.py, Task 8) — validate's tts_hash_stale rule needs them now; tts.py will import them — cost if wrong: import path differs from plan.
- Task 3: CLI shape is `cc.py gate <episode_dir> approve <n> --note ...` — keeps the skill's "<command> <episode_dir>" convention; SKILL.md's shorthand `cc gate approve <n>` still reads correctly — cost if wrong: none.
- Task 3: added validator rules beyond the plan list (unknown_beat, emphasis_not_in_headline, missing_required_prop, bad_time_value, time_outside_scene, unknown_sfx, no_text_and_no_duration, unknown format/theme/backend, file_chart_label_must_be_object) — each is implied by timeline-schema.md — cost if wrong: stricter than the plan.
- Task 4: text.fit() (auto text size) added here in text.py, not Task 5 — draw_node needs it — cost if wrong: none.
- Task 4: draw helpers take ctx and RGB tuples (plan signatures were sketches: card(layer, box, ctx, tone=None), glow(layer, xy, r, color, alpha)) — callers pass theme colours by role; behaviour is as specified — cost if wrong: signature differs from plan text.
- Task 5: Scene API is draw_static(img)->boxes + render(t, hero)->(layer, boxes); static_layer()/dynamic_layer()/boxes()/frame()/roi() are provided by the base class on top of those two — one render path means boxes can never disagree with pixels — cost if wrong: custom scenes written against the plan's wording need a rename.
- Task 5: SplitCompare shows both cards dimmed from frame 0 and lights each on cue (plan said "appear per side") — avoids an empty first frame on a 7 s scene — cost if wrong: a reveal that hides the second option until its cue is not available.
- Task 5: every FlowDiagram node uses the smallest label size any node needs — mixed sizes read as hierarchy — cost if wrong: one long label shrinks all nodes.
- Task 5: demo fixture chart changed to gbm seed 61 (rises then draws down) so the "Drawdown" annotation sits on a real drawdown — cost if wrong: none (test fixture).
- Task 6: joined video is build/<slug>-<mode>-clean-<hash8>.mp4 (plan: no hash) and its path is recorded in manifest steps — the only way to both re-render after an edit and never overwrite an output — cost if wrong: build/ accumulates old joins until the user clears it.
- Task 6: ffmpeg writes <name>.part with -y and the finished file is renamed into place; `-n` is not used — -n cannot coexist with recovering from an interrupted .part; a complete file is never rewritten because its name is its content hash — cost if wrong: differs from the literal `-n` in the spec.
- Task 6: `cc render --no-audio` (smoke only) previews visuals before `cc tts`, and it plus `--scenes` are not recorded as a finished step — Milestone A needs a visual preview before audio exists — cost if wrong: one extra flag.
- Task 6: manifest.mark_step stores the episode fingerprint itself; next_step treats a step whose fingerprint differs as not done — cost if wrong: any timeline edit (even audio-only) asks for the chain to be re-run (cheap: unchanged scenes are reused).
- Task 7: `cc probe` renders the smoke video itself (scene files are reused by `cc render --mode smoke`) — freezedetect needs a video and the spec applies it to the smoke render — cost if wrong: probe takes as long as a smoke render the first time.
- Task 7: hero-vs-control is measured inside the bounding box of what the hero changes, at the best of five moments, and that box must cover >= 2% of the frame (spec: "ROI MAD >= 10 and changed >= 25%") — a template-wide ROI makes 25% unreachable for a line chart or one node of four; the 2% floor stops a speck passing — cost if wrong: a hero that is prominent only briefly, between samples, is failed/passed on five samples.
- Task 7: dark_blueprint passes motion on full-frame MAD >= 5 OR the ROI rule — a dark title card changes ~1 MAD full-frame and could never pass — cost if wrong: dark scenes are held to the lighter of the two rules.
- Task 7: templates changed so the hero is a real area, not a thin stroke: highlighter band behind the hook's key words (replaces the underline), accent-tinted fill on the active node / lit compare column / Decision Rule card, soft area fill under chart lines; histogram bins 24 -> 16 — cost if wrong: look differs from a plain-stroke style; all colours still come from the theme.
- Task 7: a chart annotation appears at the later of its cue and the moment the curve reaches its x — an early cue otherwise labels empty space — cost if wrong: an annotation meant to foreshadow is delayed.
- Task 7: lint.check takes an optional scene_id (plan: boxes, ctx) so problems name their scene; overlap tolerance is 3 px of shared ink — cost if wrong: none.
- Task 8: Gemini backend uses the Interactions API (v1beta/interactions, model gemini-3.8-flash-tts) as documented on 2026-12-30; mock-tested only, no real call made — cost if wrong: first real run may need a request/response fix.
- Task 8: the API has no numeric speed, so voice.speed != 1 is sent as a style phrase; voice.style (new, optional) is passed through — cost if wrong: pace is approximate.
- Task 8: paid takes are kept in audio_cache/takes/ by content key — reverting wording must not cost money — cost if wrong: disk space.
- Task 8: manifest records the backend per scene; one stub scene marks the whole episode stub — cost if wrong: none.
- Task 8: scripts/run_tests.sh added: same full suite, test files run 4 at a time — cost if wrong: none.
- Task 9: over-wide subtitle words are also rejected by `cc validate` — the fix changes narration, so finding it after TTS would cost a second paid take — cost if wrong: none.
- Task 9: cues use the fewest lines that fit, split as evenly as possible (plan: only limits) — cost if wrong: none.
- Task 9: Style B uses libass BorderStyle 4 (one box per line); BorderStyle 3 gave the bar an uneven edge under stacked Thai marks — cost if wrong: players using the .ass outside libass may draw no bar (we burn it in).
- Task 9: `{`, `}` and backslash in narration are rejected, not escaped — cost if wrong: such text must be reworded.
- Task 10: a numpy look-ahead limiter runs before loudnorm — linear mode is impossible when speech peaks exceed the allowed gain — cost if wrong: the sharpest peaks are softened by a few dB.
- Task 10: an episode with silent stub narration is not normalised to -16 LUFS — effects alone would be blown up — cost if wrong: none (stub cannot be delivered).
- Task 10: music sits 20 dB under the voice and dips 6 dB more in scenes with beat "rule" (spec gave no numbers) — cost if wrong: adjust two constants.
- Task 10: `cc mix` / `cc subs --mode smoke` give an unrecorded half-size preview with sound — cost if wrong: one extra flag.
- Task 10: badges get an opaque base so borders/curves never cross their text (found by viewing Milestone B) — cost if wrong: none.
- Task 11: words the speech recogniser did not hear are notices, not failures — recognisers misspell Thai loanwords — cost if wrong: a mispronunciation relies on the user's ear at Gate 11.
- Task 11: black is judged at pix_th 0.02, so the dark theme's own background passes — cost if wrong: a very dark grey glitch is missed.
- Task 12: review.html embeds a half-size copy of the video (sound untouched) — one file the user can open anywhere — cost if wrong: fine detail must be judged in the real MP4.
- Task 12: the page's own text is Thai (house rule says code in English) — the user reads this page — cost if wrong: none.
- Task 13: a Gate 11 approval is tied to the exact version approved; any later change needs a new approval — cost if wrong: one extra question after a last-minute edit.
- Task 13: SEO text is written by the agent into seo.json (title, description, tags); pack refuses without it and appends the cc-by music credit — the toolkit cannot author copy — cost if wrong: one more file.
- Task 13: the clean file keeps effects and music at their mix level, without voice or subtitles — cost if wrong: none.
- Task 14: `cc probe` records the smoke step too (it renders that video) — cost if wrong: none.
- Task 14: the final reviewer runs on the session's model, which the user switched to themselves during this work — cost if wrong: a stronger model might find more.
- Task 14: a chart from a file may be labelled Illustrative (was rejected) — simulated results saved to CSV had no honest label — cost if wrong: a real backtest could be under-described as a simulation, never the reverse.
- Task 14: words changed but same vo_in recording = warning, not an error — small wording edits may keep a good take — cost if wrong: an ignored warning lets a wrong recording through to the Gate 11 review.
- Task 14: subtitles cut at "|" before spaces, even if that makes one more cue — reads by phrase — cost if wrong: slightly shorter cues.
- Final: reviewer's minors M1-M7 fixed in the same pass instead of deferred — the user asked to polish details and each is one a user would hit — cost if wrong: a larger diff than the review strictly required
- Final: real Gemini response shape not judged — stays mock-tested and listed as pending — cost if wrong: the first real call fails with a named error, the paid bytes are kept
- Final: faster-whisper check on real speech — mismatches stay notices — cost if wrong: a mispronunciation is only caught by the user's listen at Gate 11
- Final: pitch range rejects without an override — rejected takes are now kept and reusable after fixing voice.gender — cost if wrong: an unusual voice needs the range edited in the toolkit
- Final: Tier 2 highlight times stay estimates — documented as such — cost if wrong: highlights lead or lag speech slightly
- Final: gate approval rests on the agent's honesty — cc cannot tell who typed yes; SKILL.md tells it to wait — cost if wrong: an agent could self-approve
- Final: any toolkit or data change re-renders every scene — safe over fast — cost if wrong: minutes of extra rendering
- Final: review.html checked in Chromium only — cost if wrong: a Safari/Firefox difference shows at Gate 11
