---
name: codecraft-video-quant
description: >-
  Produces Thai-language programmatic explainer videos (9:16 Shorts and 5-minute 16:9
  deep-dives) on Tech, System Design, and Quant / algorithmic-trading topics, rendered
  from code (Python PIL + numpy + ffmpeg) instead of AI-generated footage. Use when the
  user asks to ทำคลิป, ทำวิดีโอ, ทำ Shorts / Reels / TikTok, explainer, storyboard,
  สคริปต์วิดีโอ, พากย์เสียง / TTS, ซับไตเติล, or to revise, re-render, QC, or package an
  episode; or mentions Codecraft, timeline.json, or an episode folder under videos/.
metadata:
  version: 2026-12-30.11
  base: codecraft-video (2026-12-17)
---

# Codecraft Video — Tech / Quant Explainer

Episodes are **data, not code**: the agent writes `timeline.json`; the bundled toolkit
renders, measures, and checks it. Never re-implement what a `cc.py` command already does.

## Non-negotiables

- **Language:** Communicate, plan, and report with the user in **Thai**. Narration, on-screen
  copy, diagrams, and subtitles are **Thai**; technical terms stay in English and are never
  translated ([glossary.json](references/glossary.json), rules in [narrative.md](references/narrative.md)).
  Code, comments, JSON keys, and logs stay English.
- **Visual-meaning first:** Every motion explains a mechanism or trade-off. No motion added
  to keep the screen busy.
- **No AI-drawn charts or numbers:** Charts, axes, equations, and numbers come from code and
  real arrays. Simulated charts carry the label `Illustrative / ข้อมูลจำลอง`; real backtests
  carry date range and key assumptions (fees, slippage). No unattributed return claims.
- **Checked content:** Every number the viewer meets matches its data and every claim has a source,
  tested by `cc facts` and by a reviewer who did not write the script, before the user approves the
  storyboard. Never call a script "verified"; say what was checked and by whom.
- **Gate discipline:** Approval covers only the stage that was proposed. At every gate marked
  **STOP**, show the output and wait for the user. Never publish or upload: hand over the
  delivery pack and stop.
- **Cost-first:** Confirm with the user before any paid generation or external sub-tool.
- **Never delete** raw / clean / silent / final assets without per-file approval and verified
  checksums.
- **Versioned outputs:** `<slug>-v1.mp4`, `-v2.mp4`. Never `final.mp4`. Never overwrite.
- **Disclosure:** Flag AI-generated content wherever the platform offers a disclosure toggle.

## Toolkit

All commands run as `python3 "${CLAUDE_SKILL_DIR}/scripts/cc.py" <command> <episode_dir>`
(written `cc <command>` below; the episode folder is always the first argument and is left out
below for brevity). Each has `--help`. `cc preflight` and `cc scene-api` take no episode folder.
Exit codes: `0` pass, `1` a check failed, `2` wrong usage or missing input.

If a command fails or lacks something you need, fix or extend the toolkit and its tests
(`bash scripts/run_tests.sh`). Do not hand-write a replacement pipeline inside an episode.

A 5-minute episode takes minutes per step (render ≈ 2.5, probe ≈ 1, subs ≈ 2 on 4 CPUs). Run those
in the background, or with a long timeout. If one is cut off, run it again: finished scenes are kept.
Do not edit the episode while a step runs; the step will refuse to record its result.

**Start of every session, and after any context compaction:** run `cc status`. It prints the
approved gates, finished steps, and the next command from `manifest.json`, and says when an edit
made a step out of date. Trust it over
memory. With no episode folder it lists the episodes under `videos/`.

Helper commands, usable at any gate:

| Command | Use |
|---|---|
| `cc gate <episode_dir> approve <n> --note "<what they approved>"` | Record a user approval of STOP gate 2, 3, or 11 |
| `cc facts`, `cc facts brief [--scenes <ids>]`, `cc facts import <answer> --by "<who>" --independent` | Check claims and numbers, write the reviewer's work order, store the review ([fact-check.md](references/fact-check.md)) |
| `cc status <episode_dir> --times` | List when each scene starts and each `#marker` falls |
| `cc still --at <time>` or `--scene <id> --t <scene_seconds>` | Render one frame to look at; `<time>` is seconds or `MM:SS.s`. Add `--video` to take the frame from the current subtitled video instead |
| `cc tts --retake <ids>` | Another reading of the same words from a generated voice (a paid voice charges again) |
| `cc scene-api` | Print the contract for a custom scene |
| `cc probe --no-audio`, `cc render --mode smoke --no-audio` | Look at the visuals before any narration exists |
| `cc subs --mode smoke` | Quick half-size preview with sound and subtitles |

## Workflow

| Gate | Do | Passes when | Read first |
|---|---|---|---|
| 0. Preflight | `cc preflight` | exit 0 (RAQM, fonts, ffmpeg libass/harfbuzz, disk) | [registry.md](references/registry.md) |
| 1. Brief | `cc init <episode_dir>`, then answer the 3 viewer questions: which misconception hooks them / which mechanism and trade-off they learn / which Decision Rule they take away. Decide where each number will come from: a script in `data/`, or a page you open | you have drafted all 3 answers in Thai, for the storyboard | [narrative.md](references/narrative.md), and [example-rsi.md](references/example-rsi.md) when the topic is a belief to test |
| 2. Plan & storyboard — **STOP** | Pick format (`T-Q1` or `T-Q2`) and theme (`Light Editorial` default). Write `storyboard.md` in the episode folder, with the brief and the proposed opening (narration already split with `\|` as in [subtitles-thai.md](references/subtitles-thai.md)): scene · time · speech · diagram/chart · keywords · motion · SFX. Draft `timeline.json` with every spoken line and all on-screen text (no audio and no `duration` on narrated scenes: storyboard times are estimates; `cc validate --no-audio`; to look at frames, `cc tts` with the silent `stub` voice first). Then the content check: write `facts.json`, `cc facts`, `cc facts brief`, an independent reviewer, `cc facts import`, and fix every `FIX` line. Show the user `storyboard.md` and `facts.md`, with your recommendation on each `ให้คุณตัดสิน` item | `cc facts` exits 0, and the user approves storyboard, format, and theme | [narrative.md](references/narrative.md), [fact-check.md](references/fact-check.md), [visual-system.md](references/visual-system.md) |
| 3. Pre-prod locks — **STOP** | Confirm opening, subtitle style and highlight colour, TTS source (backend, voice, speed), and whether a paid backend may be used | user confirms all four. You may ask for Gates 2 and 3 in one message; record each separately. No voice yet: use `stub` (silent), and say the video cannot be delivered until a real voice replaces it | [subtitles-thai.md](references/subtitles-thai.md), [audio.md](references/audio.md) |
| 4. Asset prep | Finish `timeline.json` (cues, motion, SFX), then `cc shaping` (view the image) and `cc tts` | glyph test clean; every scene has a WAV and a measured duration | [timeline-schema.md](references/timeline-schema.md), [visual-system.md](references/visual-system.md), [subtitles-thai.md](references/subtitles-thai.md), [audio.md](references/audio.md) |
| 5. Build | `cc validate` | exit 0 | [timeline-schema.md](references/timeline-schema.md) |
| 6. Probe & smoke | `cc probe` (it also makes the smoke render). View `contact_sheet.jpg` and `peak.jpg` | lint clean, ROI motion thresholds met, 0 freezes | [qc-gates.md](references/qc-gates.md) |
| 7. Full render & mix | `cc render --mode full`, then `cc mix` | fingerprint matches probe; loudness within target | [render-encode.md](references/render-encode.md), [audio.md](references/audio.md) |
| 8. Subtitles | `cc subs`. Inspect Thai vowels and tone marks on real frames | no collisions, no tofu, cue widths within limit | [subtitles-thai.md](references/subtitles-thai.md) |
| 9. End card | `cc still --video --scene <end card id> --t <its last second>` and view it | Decision Rule, 2-line title, CTA, and comment question all visible and clear of the subtitle band | [visual-system.md](references/visual-system.md) |
| 10. Final QC | `cc qc` | exit 0 | [qc-gates.md](references/qc-gates.md) |
| 11. Review loop — **STOP** | `cc review`, give the user `review.html`, and ask them to listen once on headphones. Fix **only failed scenes**, following the review-loop steps in the reference | user says there are no remaining notes | [qc-gates.md](references/qc-gates.md) |
| 12. Delivery pack — **STOP** | Write `seo.json`, run `cc facts` (title and description numbers are checked too), then `cc pack`, add dated lines to [registry.md](references/registry.md) for anything this episode proved or banned, then hand over `deliver/` | the pack is written. Then stop: the user publishes. This skill never uploads | [qc-gates.md](references/qc-gates.md) |

Gates without **STOP** are self-checks: advance when the pass condition holds, and report the
result in Thai. A failing gate is fixed and re-run, never skipped.

**If a fix changes what the user approved** (a scene added or removed, narration or a number
reworded), update `storyboard.md` and `facts.json`, run `cc facts` (a changed scene needs a new review:
`cc facts brief --scenes <ids>`), tell the user exactly what changed, and wait for their yes before
the full render. Record it with `cc gate <episode_dir> approve 2` again.

**If scene ids change** (a scene inserted or moved), run `cc tts` at once: audio is stored by id. With
`voice.backend` `file`, rename the recordings in `vo_in/` first.

After **any** edit to `timeline.json`, data, or `custom_scenes.py`: `cc facts` if words or numbers
the viewer meets changed, `cc tts` if spoken words changed, then `cc probe` (it runs `cc validate` first), then carry on from the gate you were at.

## Episode folder

One folder per episode, e.g. `videos/ep01-backtest-vs-live/`. It holds data and outputs only.

| Path | Role |
|---|---|
| `storyboard.md` | The brief and the storyboard the user approved at Gate 2 |
| `facts.json`, `facts-review.json`, `facts.md` | The claims and their sources (you write) · the reviewer's verdicts (`cc facts import` writes) · the Thai report the user reads at Gate 2 (`cc facts` writes) |
| `timeline.json` | Single source of truth: scenes, `tts_text`, `display_text`, props, cues, SFX |
| `manifest.json` | Cross-session state: approved gates, finished steps and their fingerprints, voice backend, subtitle tier. Written by `cc` only |
| `audio_cache/` | Per-scene WAVs (`s01.wav`, …). A scene is regenerated only when `SHA-256(tts_text, voice, speed, model, style)` changes |
| `vo_in/` | Human VO files, when `voice.backend` is `file` |
| `bgm/`, `sources.json` | Background music and the licence record of every sound |
| `seo.json` | Thai `title`, `description`, and `tags` for the delivery pack |
| `data/` | Chart arrays (`.csv` / `.npy`) with their source noted in the timeline, the script that made them, and a summary `.json` holding every number the video states |
| `custom_scenes.py`, `external/` | Only when no template fits: custom scene classes, or MP4s from Manim (see [render-encode.md](references/render-encode.md)) |
| `build/` | Scene MP4s, probes, contact sheets, `review.html` (regenerable) |
| `deliver/` | Versioned final pack |

`videos/pronunciation_map.json` is shared by the whole channel.

## Engine routing

- **Default — toolkit templates:** `TitleHook`, `FlowDiagram`, `ChartReveal`, `SplitCompare`
  (`DO / DON'T`), `MetricCallout`, `EndCard`. Covers cards, flows, splits, and
  equity / drawdown / distribution charts with exact Thai typography.
- **Manim:** only for math derivations, vectors / matrices, or 3D plots. Export the scene MP4
  and reference it with template `External` ([render-encode.md](references/render-encode.md)).
- **Remotion:** only for a multi-episode series that needs a shared React component library.

## Always banned

Thai text through `ffmpeg drawtext` or the `subtitles=` filter · same-colour stroke on bold
Thai text · `silenceremove` on VO · `areverse` · `-shortest` · `adelay` for VO placement ·
ALAC audio · split lighting · looping or breathing glow · neon / disco · AI-drawn numeric
charts · unattributed return claims · stub TTS in a delivered file · a source you did not open ·
`cc facts accept` without the user's own words · editing a reviewer's answer.
Full list: [registry.md](references/registry.md).

## Common mistakes

| Mistake | Fix |
|---|---|
| Editing scene durations by hand after changing a line | Re-run `cc tts`; durations come from the WAV |
| Timing a cue in seconds against narration | Anchor it to a `[#marker]` in `display_text` |
| Re-rendering the whole episode for one fix | `cc probe`, then `cc render --mode full`: unchanged scenes are reused |
| Changing code or timeline after `cc probe`, then rendering | Re-run `cc probe`; the fingerprint must match |
| Adding motion to raise a full-frame score on Light Editorial | Thresholds apply to the ROI, not the whole frame |
| Opening many probe frames one by one | View `contact_sheet.jpg` once |
| A number in the script differs from the data, so the claim is edited to match the script | Fix the script. `facts.json` records what is true, not what was written |
| Telling the reviewer what the script means, or what you expect | Give only the brief's path. A primed reviewer repeats your blind spots |
| A caveat written in `storyboard.md` but never said or shown | Put it in the scene and quote it in `viewer_is_told` |
