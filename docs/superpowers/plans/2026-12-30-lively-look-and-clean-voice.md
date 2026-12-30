# Lively Look and Clean Voice: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The RSI Short gets a clean, soft voice and pictures that move with the words, and that look becomes the skill's template for every new clip.

**Architecture:** One new key, `episode.look`, chooses between `calm` (what every finished clip has) and `lively`. All movement lives in one new file, `drawing/lively.py`; `scenes/base.py` and `scenes/board.py` use it, so the scene templates get it without being rewritten. The voice is fixed at its source: a cleaner reference recording, and no speeding up or pitch change of finished speech.

**Tech Stack:** Python, Pillow, numpy, ffmpeg, VoxCPM2 (already installed by `cc voice setup`). Nothing new.

**Spec:** the user's messages of 2026-12-30 (three sample clips; "ทำตามที่เสนอ แต่วางแผนใหม่ก่อน เพราะเราจะเอาอันนี้ไปเป็น template และ upgrade skill ของเรา") and the measurements below.

## What was measured

Voice, scene s05 (DNSMOS, out of 5, higher is cleaner). The first three rows are the same recording:

| Take | Noise | Speech | Overall |
|---|---|---|---|
| Today's reference, straight from the model | 3.84 | 3.54 | 3.15 |
| Same file, sped up 1.1 (what `finish()` does) | 3.65 | 3.32 | 2.88 |
| Same file, sped up 1.1 and pitch lowered (what `finish()` does to a high take) | 3.50 | 2.85 | 2.43 |
| Cleaned reference (hard), straight from the model | 4.02 | 3.19 | 2.94 |
| Today's reference, 25 steps instead of 10, straight from the model | 4.12 | 3.55 | 3.31 |
| The row above, made softer with ffmpeg (`bass` +9 dB at 260 Hz, `treble` -2 dB at 5.5 kHz) | 4.11 | 3.57 | 3.31 |
| For comparison: scene s05 of the clip the user heard | 3.25 | 3.47 | 2.80 |

- Speeding up and lowering the pitch damages the speech itself. That is the echo.
- Cleaning the old reference hard lowers the noise but costs clarity. It is not needed: more steps give the same low noise and keep the
  clarity, and the softening costs none. (One line, one take each: Task 1 repeats it on more lines.) Today's reference was asked to be "slightly fast": the hurry comes from there too.
- The user chose today's voice with 25 steps and the softening ("เสียง 3 ดีสุด ชัดขึ้น"), and heard a hiss when it is turned up. It sits in
  the gaps, at 1 to 3 kHz (-65 dB, the other bands -77 to -101); the reference recording has it too. RNNoise (`pyrnnoise`, free, 15 MB)
  before the softening brings it to -87 dB, speech score 3.55 to 3.51, every word still heard. No new reference voice is needed.
- Pace while speaking: sample 1 about 13 characters a second, sample 3 about 18 (its first 14 s), ours 15 to 19, and about 15 without the
  speed-up. So the speed itself is not the fault; the many breaks are. Do not slow the voice down further. Pauses: samples 1 to 4 in 10 s, ours 7 to 9.
- Low part of the voice against the middle: samples 0 to -5 dB, ours -13 dB. That is why it sounds thin.

Picture (share of the time that anything moves): samples 84 %, 99 %, 95 %; ours 23 %.

## Global Constraints

- No new command. The workflow stays at six steps. One file has one job. Code that a sentence in `references/` can replace is not written.
- A finished clip looks exactly as before: without `episode.look`, 0 of the 42 comparison frames may differ.
- Every movement is tied to a word being spoken. Something new every 2 to 3 s, then it holds still long enough to be read.
- Never overshoot on a bar, a curve, an axis or a counted value: for a moment it would show a wrong number.
- Red, green and amber keep their meaning (overbought / fails, oversold / passes, caution). A tag without a meaning is blue or black.
- At most three scenes of a Short carry a picture; never over a chart, a number or the subtitles. The owl files are about 440 px tall and are not enlarged past that.
- No film stills, memes, logos or other people's clips.
- Free tools only. A paid generation needs the user's yes first.
- Assets are never deleted: the old reference voice is kept under a new name.
- The repository is public: no price files, no videos, none of the user's sample clips.

## Review Focus

1. A scene whose voice is still the silent stub, or whose WAV is missing: the owl breathes and does not crash or jump.
2. A scene spoken again with the same words: the owl moved to the old loudness, so that scene must be drawn again, and only that one.
3. The freeze check of `cc probe` cannot see a picture that stands still behind a breathing owl.
4. A cue in the last half second of a scene: the pop must be finished before the scene ends.
5. Half-size previews (`smoke`): tilt, shadow and outline scale with the picture.

---

## Part A: the voice

### Task 1: Samples for the user to choose by ear

**Files:** scratchpad only.

- [x] **Step 1:** New reference voices from a description: two made, both too high for a man (178 and 211 Hz). Stopped: the user prefers today's voice.
- [x] **Step 2:** The line of scene s05 without the speed-up, with 25 steps, softened: chosen by the user as the best of three.
- [x] **Step 3:** The same without the hiss in the gaps, in two versions (3a, 3b), sent to the user.
- [x] **Step 4:** Instead of two more lines, the whole RSI Short in the chosen sound.

**STOP 1: the user chooses a voice.**

### Task 2: The chosen sound in the skill

**Files:** `scripts/codecraft/voice/soften.py` (new), `local.py`, `worker.py`, `narration.py`; `tests/test_soften.py` (new), `tests/test_voice.py`; `references/audio.md`

- [x] The user chose voice 9 of nine: today's reference, 25 steps, no hiss in the gaps, gentle starts, stops of at most 0.2 s, a fuller low part.
- [x] `finish(raw, out)` has no speed and no pitch any more; `cc tts` refuses a `speed` for the local voice when something has to be spoken.
- [x] The skill's own output is the chosen file: compared second by second, likeness 1.000 (only the silence at both ends is gone).

### Task 3: Fewer, shorter breaks

- [x] Counted in 18 spoken scenes: ` |` became a stop 86 times in 102, `|` alone 5 in 24, a space beside a number or an English word seldom.
      So this is a rule for the script (`references/subtitles-thai.md`), not code.

### Task 4: The recorded words in the new sound

**Files:**
- Modify: `assets/voices/male-words/overbought.wav`, `oversold.wav`, `references/audio.md`
- Test: `scripts/tests/test_words.py`

- [ ] **Step 1:** Record the two English words again with `cc voice word`, listen back that they are heard as `overbought` and `oversold`.
- [ ] **Step 2:** All tests, then commit "Record overbought and oversold in the clean voice".

---

## Part B: the look, first on three scenes

**The script changed after this plan was written** (2026-12-30: "ผมชอบบทคุณครูใจดีนะ เข้าใจง่ายขึ้นมาก"). It has 12 scenes, in
`references/example-rsi.md`. What that changes below: the 100 people appear in their own scene (3a) and light up in the answer (5); the coins need
a drawn picture (3a) that comes back in "What about other markets?" (6); the guess is a scene of its own (3b). The length is the user's to judge by the
finished clip: "ถ้าเกินไปหน่อยแต่งานสมบูรณ์ ผมเลือกความสมบูรณ์".

### Task 5: `episode.look`, and the movements

**Files:**
- Create: `scripts/codecraft/drawing/lively.py`
- Modify: `scripts/codecraft/drawing/core.py` (`Ctx.look: str = "calm"`), `episode/shape.py` (`EPISODE["look"]`), `episode/timeline.py` (`make_ctx`), `validate.py`, `scenes/base.py` (`Scene.place`), `scripts/MAP.md`
- Test: Create `scripts/tests/test_lively.py`

**Interfaces:**
- Produces, all pure functions of time:
  - `pop(t, at, fps) -> tuple[float, float]`: (size, alpha). 0.88 → 1.06 → 1.00 in 8 frames.
  - `stamp(t, at, fps) -> tuple[float, float]`: 1.6 → 1.00 in 6 frames, never below 1.
  - `drop(t, at, fps) -> tuple[float, float]`: (share of the height still to fall, alpha); lands in 7 frames, no bounce.
  - `sway(t, loud) -> tuple[float, float]`: (width, height) factors: breathing of 1 %, plus up to 4 % with the voice; the area stays the same.
  - `sized(img, x, y, size, foot=False) -> tuple[Image, int, int]`: the picture at that size around its centre, or standing on its foot.
  - `tag(lay, centre, words, px, colour, ctx, tilt) -> Box`: words on a solid label, tilted, with a hard shadow.
  - `sticker(pic, width) -> Image`: the picture with a white outline and a soft shadow.
- `Scene.place(lay, sp, alpha, rise, at=None, how="pop")`: in `calm`, as today, whatever `how` says.

- [ ] **Step 1: Write the failing tests**

```python
def test_a_pop_ends_exactly_at_full_size():
    sizes = [lively.pop(1 + i / 30, 1.0, 30)[0] for i in range(1, 12)]
    assert max(sizes) == pytest.approx(1.06, abs=0.01) and sizes[8:] == [1.0, 1.0, 1.0]

def test_a_stamp_is_never_smaller_than_the_real_thing():
    assert min(lively.stamp(1 + i / 30, 1.0, 30)[0] for i in range(1, 12)) == 1.0

def test_the_owl_only_breathes_when_nobody_speaks():
    assert all(abs(lively.sway(t / 10, 0.0)[1] - 1) <= 0.011 for t in range(100))

def test_a_clip_without_a_look_is_drawn_as_before(demo_episode):
    assert make_ctx(load(demo_episode), demo_episode).look == "calm"

def test_an_unknown_look_is_named(tmp_path):
    ep = demo(tmp_path, lambda tl: tl["episode"].update(look="livley"))
    assert any(p.field == "episode.look" and "lively" in p.message for p in validate(ep))
```

- [ ] **Step 2:** Run them. Expected: FAIL, no module `lively`.
- [ ] **Step 3:** Write `lively.py` and the small changes around it.
- [ ] **Step 4:** All tests, and the comparison with the last commit. Expected: `frames that differ: none of 42`.
- [ ] **Step 5:** Commit "A lively look, off unless a clip asks for it".

### Task 6: The owl moves with the voice

**Files:**
- Modify: `scripts/codecraft/episode/takes.py`, `scenes/board.py` (`Board.picture`), `video/render.py` (`scene_hash`)
- Test: `scripts/tests/test_lively.py`, `scripts/tests/test_render.py`

**Interfaces:**
- Produces: `takes.loudness(ep_dir, sid, fps) -> list[float]`: 0..1 for each frame of the voice, `[]` when there is no recording. Smoothed over 3 frames, so it follows syllables and not single sounds.

- [ ] **Step 1: Write the failing tests:** loudness of a silent take is all 0; of a missing one `[]`; a scene with a picture in the lively look has a new `scene_hash` when its WAV changes, one without a picture has not; the owl's foot stays at the same height in every frame.
- [ ] **Step 2:** Run them, see them fail. **Step 3:** Implement. **Step 4:** All tests and the 42 frames.
- [ ] **Step 5:** Commit "The mascot moves with the voice".

### Task 7: Tags, one hundred people, and falling cards

**Files:**
- Modify: `scenes/board.py` (`Board.later(key, at, *painters, how="pop")`; `Board.pill` draws a `tag` when lively), `scenes/ask_hook.py`, `scenes/signal_bars.py` (`luck` as 100 people), `scenes/result_grid.py` (cells fall, a pass is stamped), `references/timeline-schema.md`
- Test: `scripts/tests/test_signal_scenes.py`

- [ ] **Step 1: Write the failing tests** (`lively_bars`, `lively_grid`: fixtures that build one scene with `look: lively` from the demo episode)

```python
def test_as_many_people_light_up_as_the_data_says(lively_bars):        # luck.value 17, limit 5
    scene = lively_bars(value=17, limit=5)
    assert scene.lit(t=scene.dur) == 17 and scene.lit(t=scene.luck_at) == 0 and len(scene.people) == 100

def test_a_bar_never_passes_its_value(lively_bars):
    scene = lively_bars()
    full = scene.bar_rect(0, scene.dur)
    assert all((r := scene.bar_rect(0, t / 30)) is None or r[1] >= full[1] for t in range(int(scene.dur * 30)))

def test_only_the_passed_test_is_stamped(lively_grid):
    assert [c.stamped for c in lively_grid(passed={(3, 1)}).cells].count(True) == 1
```

- [ ] **Step 2:** Run them, see them fail. **Step 3:** Implement. People: 5 rows of 20; the first `limit` places are outlined as the pass mark; they light up one by one in 1.4 s while the number counts with them.
- [ ] **Step 4:** All tests and the 42 frames. Look at frames of each scene at the start, in the pop and at rest, full size and half size.
- [ ] **Step 5:** Commit "Tags, one hundred people and falling cards".

### Task 8: The three trial scenes

**Files:** the RSI episode's working copy (outside the repository).

- [ ] **Step 1:** Set `look` to `lively`; apply the four approved changes of on-screen words (s05b "อีก 7 ตัว ไม่ผ่านเลย", s03 "เทียบเป็น 100 คน", s06 "ผลทุกแบบไม่รวมปันผล…", s08 "คุณดู RSI ที่เส้นไหน 70/30 หรือ 80/20?"). The spoken words are the new script's.
- [ ] **Step 2:** Speak s01, s05 and s06 in the new voice; render and mix only these. Sounds: one soft `tick` for a falling card, `pop` for a tag, never on two things at once.
- [ ] **Step 3:** Measure: something new at least every 3 s, noise at least 4.0, pauses at most 5 in 10 s. Look at the frames.
- [ ] **Step 4:** Send the 33 s, beside the same three scenes of the old clip.

**STOP 2: the user says yes, or what to change.** Nothing below starts before that.

---

## Part C: the whole clip, then the skill

### Task 9: The RSI Short, complete

**Files:** scenes the clip uses that were not in the trial (`level_gauge.py`, `guess_cards.py`, `can_say.py`, `end_card.py`), `video/probe.py`, the episode.

**Interfaces:**
- Produces: `Scene.beats() -> list[float]`: when something new appears. `cc probe` prints the longest wait of each lively scene and stops above 4 s, naming the two times. It replaces the freeze check only where a picture moves all the time.

- [ ] **Step 1:** Failing test: a lively scene with an owl and nothing new for 5 s is stopped by `cc probe`; the same scene with a tag in the middle passes.
- [ ] **Step 2:** Implement, then bring the four scenes into the look. All tests, 42 frames.
- [ ] **Step 3:** Speak all scenes, content check on the changed words, `cc probe`, `render`, `mix`, `subs`, `qc`, `review`.
- [ ] **Step 4:** Tell the user the exact length. The new script runs well over two minutes; the user chose a complete piece over the number of seconds. Say it, and cut nothing without asking.

**STOP 3: the user approves the clip.** Then the episode in the repository is replaced (without prices and video).

### Task 10: The look becomes the template

**Files:**
- Modify: `workflow/steps.py` (`cc init` writes `"look": "lively"`), the other templates (`title_hook.py`, `metric_callout.py`, `split_compare.py`, `chart_reveal.py`, `flow_diagram.py`), `references/visual-system.md` ("Motion vocabulary": what pops, what is stamped, what never overshoots, tag colours, the rhythm of 2 to 3 s), `references/example-rsi.md` (the finished clip as the model, scene by scene: word, movement, sound), `references/timeline-schema.md`, `SKILL.md`, `scripts/MAP.md`, the history
- Test: `scripts/tests/test_scenes.py`: every template draws in both looks, portrait and landscape

- [ ] **Step 1:** The failing test over all templates and looks. **Step 2:** Implement. **Step 3:** All tests, 42 frames.
- [ ] **Step 4:** Commit "New clips start in the lively look".

### Task 11: Proof that it is a template

- [ ] **Step 1:** An AI that has not seen this work makes the first 30 s of the Golden Cross Short in the new look, from the skill alone (its script and data exist).
- [ ] **Step 2:** Fix in the skill what stopped it, not in its clip. Send the user the 30 s.
- [ ] **Step 3:** Review the content checks: which never caught anything in RSI and Golden Cross. Propose what to drop.

## Not in this plan

- AI-generated video of the owl (paid; the figure may change from shot to shot). Look at it again after two clips in the new look.
- An owl whose wings move: it needs the owl drawn in separate parts.
- A larger owl: it needs larger original pictures from the user.
- Subtitles in boxes: the tags already carry the key word; two boxed texts at once would compete.
