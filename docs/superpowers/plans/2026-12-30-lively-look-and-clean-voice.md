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
- [ ] **Step 4:** The chosen version on two more lines, one of them full of numbers. Speech must not score lower than the same take without it.
      Time how long 25 steps take against 10, with nothing else running.

**STOP 1: the user chooses a voice.**

### Task 2: Finished speech is never stretched

**Files:**
- Modify: `scripts/codecraft/voice/local.py` (`finish`, `make_word`, `speak`), `voice/worker.py` (`inference_timesteps=25`), `scripts/codecraft/validate.py`
- Test: `scripts/tests/test_voice.py`, `scripts/tests/test_validate.py`
- Guide: `references/audio.md`

**Interfaces:**
- Produces: `finish(raw: Path, out: Path) -> None`: 48 kHz mono, the hiss taken out of the gaps (RNNoise, installed by `cc voice setup`), then the softening (`SOFT`, one ffmpeg filter line). It has no speed and no pitch.

- [ ] **Step 1: Write the failing tests** (`hum` is a new helper in the test file: a steady tone written as a WAV)

```python
def test_finishing_a_take_keeps_its_length_and_pitch(tmp_path):
    raw, out = hum(tmp_path / "raw.wav", hz=165, seconds=3.0), tmp_path / "out.wav"
    local.finish(raw, out)
    x, sr = wav.read_wav(out)
    assert sr == 48000 and len(x) / sr == pytest.approx(3.0, abs=0.02)
    assert wav.f0_median(out) == pytest.approx(165, rel=0.01)

def test_the_local_voice_refuses_a_speed(tmp_path):
    ep = demo(tmp_path, set_voice(backend="local", gender="male", speed=1.1))
    assert any("speed" in p.field and "echo" in p.message for p in validate(ep))
```

- [ ] **Step 2:** Run them. Expected: both FAIL (the length is 2.73 s; no problem is reported).
- [ ] **Step 3:** Remove `rubberband`, `atempo`, `MAX_SHIFT` and `_filters` from `local.py`. A take outside the pitch range is spoken again, the path that exists today for an ffmpeg without rubberband. `validate`: a `local` voice with `speed` other than 1.0 is refused: "speeding up finished speech makes it echo; leave speed out". Takes already recorded at 1.1 stay playable: the rule applies when the scene has no finished take.
- [ ] **Step 4:** Run all tests with `bash scripts/run_tests.sh`. Expected: all pass.
- [ ] **Step 5:** Commit "Leave the finished voice as it was spoken".

### Task 3: Fewer, shorter breaks

**Files:**
- Modify: `scripts/codecraft/voice/transcript.py` (`spoken`), `references/audio.md`, `references/subtitles-thai.md`
- Test: `scripts/tests/test_voice.py`

- [ ] **Step 1:** Speak s02, s03 and s06 three ways with the chosen voice: spaces as today; no space around an English term inside a phrase; also no space at `|` unless the sentence turns. Count the pauses.
- [ ] **Step 2:** Take the way that gives at most 5 pauses in 10 s and still has every English word heard correctly (`cc tts` listens back). If none does, keep today's way and write down why.
- [ ] **Step 3:** Put the winning rule into `spoken` with a failing test first, one line for each: an English term in the middle of a phrase, at the start, next to a number, `S&P 500`.
- [ ] **Step 4:** All tests, then commit "Speak a phrase in one breath".

### Task 4: The recorded words in the new sound

**Files:**
- Modify: `assets/voices/male-words/overbought.wav`, `oversold.wav`, `references/audio.md`
- Test: `scripts/tests/test_words.py`

- [ ] **Step 1:** Record the two English words again with `cc voice word`, listen back that they are heard as `overbought` and `oversold`.
- [ ] **Step 2:** All tests, then commit "Record overbought and oversold in the clean voice".

---

## Part B: the look, first on three scenes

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

- [ ] **Step 1:** Set `look` to `lively`; apply the four approved changes of on-screen words (s05b "อีก 7 ตัว ไม่ผ่านเลย", s03 "เทียบเป็น 100 คน", s06 "ผลทุกแบบไม่รวมปันผล…", s08 "คุณดู RSI ที่เส้นไหน 70/30 หรือ 80/20?"). The spoken words stay as they are.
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
- [ ] **Step 4:** Tell the user the exact length. At the slower pace with fewer pauses it is expected between 95 and 108 s; above 98 s the user decides: keep it, or which words to cut.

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
