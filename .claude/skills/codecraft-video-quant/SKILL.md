---
name: codecraft-video-quant
description: >-
  Produces Thai-language programmatic explainer videos (9:16 Shorts and 5-minute 16:9
  deep-dives) on Tech, System Design, and Quant / algorithmic-trading topics, rendered
  from code (Python PIL + numpy + ffmpeg) instead of AI-generated footage. Use when the
  user asks to เขียนบท, ขอบท, ทำคลิป, ทำวิดีโอ, ทำ Shorts / Reels / TikTok, explainer, storyboard,
  สคริปต์วิดีโอ, พากย์เสียง / TTS, ซับไตเติล, also when only the script of a clip on an indicator,
  statistics or trading is wanted; or to revise, re-render, QC, or package an
  episode; or mentions Codecraft, timeline.json, or an episode folder under videos/.
compatibility: Python 3.10+, numpy, Pillow with RAQM, ffmpeg with libass, libharfbuzz and libx264; `cc preflight` checks them
metadata:
  version: 2027-01-01.55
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
- **Approvals:** Approval covers only the stage that was proposed. At every step marked
  **✅**, show the output and wait for the user. Never publish or upload: hand over the
  delivery pack and stop.
- **Cost-first:** Confirm with the user before any paid generation or external sub-tool.
- **Never delete** raw / clean / silent / final assets without per-file approval and verified
  checksums.
- **Versioned outputs:** `<slug>-v1.mp4`, `-v2.mp4`. Never `final.mp4`. Never overwrite.
- **Disclosure:** Flag AI-generated content wherever the platform offers a disclosure toggle.

## Toolkit

All commands run as `python3 "${CLAUDE_SKILL_DIR}/scripts/cc.py" <command> <episode_dir>`
(written `cc <command>` below; the episode folder is always the first argument and is left out
below for brevity), from the project's top folder, where `videos/` is. If `CLAUDE_SKILL_DIR` is empty, it is the folder of this file. Each but `cc preflight` and `cc scene-api` has `--help`; those two and `cc voice` take no episode folder.
Exit codes: `0` pass, `1` a check failed, `2` wrong usage or missing input.

Needs Python 3.10+, Pillow with RAQM, numpy, and ffmpeg with libass, libharfbuzz and libx264; `cc preflight` checks them,
and that Thai text, a chart and the mascot are drawn here as in the channel's clips. The channel's own voice is installed by `cc voice setup`.
A claude.ai chat, a machine that has made no clip yet, or another channel taking this skill: [new-machine.md](references/new-machine.md) says what works there. Before
changing a colour, the voice, a picture or anything else a viewer would recognise: [channel.md](references/channel.md).

If a command fails or lacks something you need, fix or extend the toolkit and its tests, in the channel's repository: [scripts/MAP.md](scripts/MAP.md) says
which file to open. Do not hand-write a replacement pipeline inside an episode.

A 5-minute episode takes minutes per step (render ≈ 2.5, probe ≈ 1, subs ≈ 2 on 4 CPUs). Run those
in the background, or with a long timeout. If one is cut off, run it again: finished scenes are kept.
Do not edit the episode while a step runs; the step will refuse to record its result.

**Start of every session, and after any context compaction:** run `cc status`, unless a hook has just printed it (the channel's repository has
one). With no episode folder it opens with the channel's notebook and lists the episodes under `videos/` ([the notebook](#the-notebook)). For one
episode it prints the approved steps, the finished commands and the next command, from `manifest.json`, and says when an edit made a step out of
date. Trust it over memory.

Helper commands, usable at any step:

| Command | Use |
|---|---|
| `cc gate <episode_dir> approve <n> --note "<what they approved>"` | Record the user's yes to step 2, 3 or 5 |
| `cc gate <episode_dir> close --note "<why>"`, `cc gate <episode_dir> reopen` | An episode the user will not go on with (replaced, kept for reference): `cc status` stops asking for its next step · work on it again |
| `cc facts`, `cc facts page <url>`, `cc facts brief [--scenes <ids>]`, `cc facts import <answer> --by "<who>" --independent` | Check claims and numbers, keep the text of a source page to quote from, write the reviewer's work order, store the review ([fact-check.md](references/fact-check.md)) |
| `cc status <episode_dir> --times` | List when each scene starts and each `#marker` falls |
| `cc still --at <time>` or `--scene <id> --t <scene_seconds>` | Render one frame to look at; `<time>` is seconds or `MM:SS.s`. Add `--video` to take the frame from the current subtitled video instead |
| `cc tts --retake <ids>` | Another reading of the same words from a generated voice (a paid voice charges again) |
| `cc scene-api` | Print the contract for a custom scene |
| `cc probe --no-audio`, `cc render --mode smoke --no-audio` | Look at the visuals before any narration exists |
| `cc subs --mode smoke` | Quick half-size preview with sound and subtitles |

## Workflow

Six steps. The user looks at the steps marked **✅** (twice at step 2: the outline, then the words) and listens once at step 4: show the output, ask, and wait.

| Step | Do | Done when | Read first |
|---|---|---|---|
| 1. Topic | `cc preflight` once a session, `cc init <episode_dir>` (a long video: add `--format T-Q2`). Start `script.md` with `## รู้อะไรบ้าง`: the whole topic, each line marked with how it is known, before any angle ([Know the whole topic, then choose](references/narrative.md#know-the-whole-topic-then-choose)). Choose the belief to test and test it on real data before writing a word: `cc prices`, then a data script: for a buy or sell signal, or for one thing said to move with another, it holds only the rule and calls `codecraft.signals` ([test-a-belief.md](references/test-a-belief.md) is all you need: do not read the toolkit's code, and do not count its results again); for anything else (a ratio, a cost, a portfolio) it works the numbers out itself, under the same rules: decide what to measure first, compare with doing nothing special, and check the main numbers with a second piece of code. No price or page can be reached: do not stop, show the outline all the same ([how](references/new-machine.md#when-the-network-is-closed)) | the sheet covers every part of the topic, the result is in `data/*.json`, and it, not your first idea, decides the angle | [narrative.md](references/narrative.md), [fact-check.md](references/fact-check.md); [test-a-belief.md](references/test-a-belief.md) and [example-tool.md](references/example-tool.md) for a tool; [example-rsi.md](references/example-rsi.md) for a belief to test |
| 2. Script **✅** | First `## โครงเรื่อง` ([the six moves](references/narrative.md#the-idea-every-script-shares) that every script of this channel makes, core, how many clips, viewer, ladder, what is in, kept and left out). Aim for one clip with one question; split only what does not fit; make the long video after the Short, from the same sheet, by putting back what the Short kept out ([One clip, or several?](references/narrative.md#one-clip-or-several)). Show it in a message that reads in two minutes, ask what is missing or wrong, and wait for the user's yes ([the outline](references/narrative.md#know-the-whole-topic-then-choose)). Then `script.md`: a table with one row a scene, its first row `| ฉาก | เสียงพูด | บนจอ |` and after those any column you need (where each number comes from), as in [example-tool.md](references/example-tool.md) and [example-rsi.md](references/example-rsi.md). Run `cc status <episode_dir>`: until the script has its yes it prints the length of each scene and of the whole at the real voice's pace, the words the glossary does not hold, and the lines still `[จำได้]`. Put right what it marks, or say why not. Say what differs from the template and why. Before the user sees it, a fresh agent reads the words and the screen, nothing else, and you fix what it stumbled on ([The second pass](references/narrative.md#the-second-pass)) | every line of [A finished script](references/narrative.md#a-finished-script) is answered at the end of `script.md`, and the user approves the words | [narrative.md](references/narrative.md) |
| 3. Storyboard **✅** | The yes of step 2 put every row of the script in `timeline.json` as a scene: its id, its words, and its template when the table names one. Give each scene its beat, template, props and `[#markers]` (a row may be told in two scenes, `s02` and `s02b`); voice `stub` (silent). `cc validate --no-audio`, `cc shaping`, `cc tts`, `cc probe`. `cc facts` (its first run writes a starting `facts.json` from the scenes and the sheet: finish it, run again); an independent reviewer checks every scene once (`brief`, `import`), then only the scenes you changed once more. Show the user `build/probe/storyboard.jpg` (each scene once, its words below; more than 8 scenes, 12 in a long video: `storyboard_2.jpg` and so on, show them all), `facts.md` with your advice on each `ให้คุณตัดสิน` item, anything reworded since step 2, and ask which voice to use | `cc facts` and `cc probe` exit 0; the user approves pictures, content check and voice | [timeline-schema.md](references/timeline-schema.md), [visual-system.md](references/visual-system.md), [fact-check.md](references/fact-check.md) |
| 4. Voice | Set `episode.voice`. Speak the hardest scenes first: `cc tts --scenes <ids>` for one with a year, one with a decimal or a percent, and each one with an English term this voice has not said in a clip before. Send those to the user and ask them to listen. After their yes, `cc tts` for the rest: it speaks, listens back, and times every `[#marker]` and subtitle break from the real voice | exit 0; every `CHECK` line listened to or read, and retaken when wrong; the user has heard the hardest scenes | [audio.md](references/audio.md) |
| 5. Clip **✅** | `cc probe`, `cc render --mode full`, `cc mix`, `cc subs`, `cc qc`, `cc review`. Look at real frames for Thai marks and at the last second of the end card. Give the user the video and `build/review.html`; ask them to watch once with sound | `cc qc` exits 0; the user has no more notes | [qc-gates.md](references/qc-gates.md), [subtitles-thai.md](references/subtitles-thai.md) |
| 6. Hand over | `seo.json`, `cc facts` (title and description too), `cc pack`: it ends with what this episode made that the skill does not have (own scenes, pictures, data scripts that count on their own, words). The first use stays in the episode; when a second episode needs one, move it into the skill with a test and a dated line in [registry.md](references/registry.md). Tell the user what is new, and add a dated line for anything proved or banned | `deliver/` is written. Stop: the user publishes. This skill never uploads | [qc-gates.md](references/qc-gates.md) |

Record each yes with `cc gate <episode_dir> approve <2, 3 or 5> --note "<their words>"`.

**A yes with a condition is not yet a yes.** Meet the condition, show it, then record the approval. The note holds
only the user's own words.

Checks between the user's looks are yours: fix what fails, run it again, never skip it, and report in Thai.

**The words are finished before the voice starts.** A real voice is the slow step (15 minutes for an 88 s Short) and with a paid voice the
dear one, so every doubt about a sentence is settled in text, at step 2 or 3. The toolkit keeps the order: `approve 2` needs `script.md` with its table of scenes, keeps the words that were said yes to and lays them out as scenes
(a scene already written is left as it is); from then on `cc validate` names every scene whose words differ from them;
`approve 3` needs the script's yes and a clear content check, and a real voice needs `approve 3`. Until then scenes get their length from the
silent `stub` voice. Once a scene has a real voice, `stub` refuses to replace it: look at pictures with `cc probe --no-audio`.

**If a fix changes what the user approved** (a scene added or removed, narration or a number reworded), put the new words in `script.md`
and, after the user's yes to them, `cc gate <episode_dir> approve 2` again; update
`facts.json`, run `cc facts` (a changed scene needs a new review: `cc facts brief --scenes <ids>`), tell the user exactly
what changed, and wait for their yes before the voice of that scene and the full render: `cc gate <episode_dir> approve 3` again.
The other scenes do not wait (`cc tts --scenes <ids>`). A pause moved in the narration (a space or `|`) is not a change of words:
it needs no review and no new yes.

**If scene ids change** (a scene inserted or moved), run `cc tts` at once: audio is stored by id. With
`voice.backend` `file`, rename the recordings in `vo_in/` first.

After **any** edit to `timeline.json`, data, or `custom_scenes.py`: `cc facts` if words or numbers
the viewer meets changed, or the data behind them, `cc tts` if spoken words changed, then `cc probe` (it runs `cc validate` first), then carry on from the step you were at.

## The notebook

`videos/NOTEBOOK.md` is the channel's memory between sessions and between machines: what is going on, what waits for the user, what comes
next, what is parked, and what the user decided that no guide holds yet. It is one page, in Thai: a line `ปรับล่าสุด: YYYY-MM-DD HH:MM UTC`, then a list under each of `## ตอนนี้`, `## รอเจ้าของช่อง`, `## ทำต่อ`, `## พักไว้`, `## ตัดสินแล้ว`. `cc status` prints its first three parts and says
when it is older than the last approval, or too long.

Write in it at three moments, in the same turn, and set its `ปรับล่าสุด` line to the time:

1. **The user decides something**: their words, dated, under `ตัดสินแล้ว`; a rule that holds for every clip goes into the guide it belongs to instead.
2. **A question to the user is left open at the end of a turn**: under `รอเจ้าของช่อง`, worded so that they can answer it without the chat. Take it out when answered.
3. **A piece of work is finished, parked or dropped**: move its line.

Before making anything new (a data script, a scene, a picture, a term), look at what is there: the notebook, the episode folders, `assets/`, and `cc status`.

## Episode folder

One folder per episode, numbered on from the last one, e.g. `videos/ep01-backtest-vs-live/`. Commit `manifest.json` and `audio_cache/sNN.*` with the
rest. The first is the only record of what the user approved; without the second, changing one scene in a fresh copy means speaking the whole clip again. It holds data and outputs only.

| Path | Role |
|---|---|
| `script.md` | What is known of the topic, the outline, and the script the user approved at step 2 |
| `facts.json`, `facts-review.json`, `facts.md` | The claims and their sources (you write) · the reviewer's verdicts (`cc facts import` writes) · the Thai report the user reads at step 3 (`cc facts` writes) |
| `timeline.json` | Single source of truth: scenes, `tts_text`, `display_text`, props, cues, SFX |
| `manifest.json` | Cross-session state: approvals, finished steps and their fingerprints, voice backend. Written by `cc` only |
| `audio_cache/` | Per-scene WAVs (`s01.wav`, …), what was heard in each (`s01.heard.json`), and every take. A scene is regenerated only when `SHA-256(tts_text, voice, speed, model, style)` changes |
| `vo_in/` | Human VO files, when `voice.backend` is `file` |
| `bgm/`, `sources.json` | Background music and the licence record of every sound |
| `seo.json` | Thai `title`, `description`, and `tags` for the delivery pack |
| `data/` | Chart arrays (`.csv` / `.npy`) with their source noted in the timeline, the script that made them, and a summary `.json` holding every number the video states (a claim rests on a `.json` or `.csv`) |
| `custom_scenes.py`, `external/` | Only when no template fits: custom scene classes, or MP4s from Manim (see [render-encode.md](references/render-encode.md)) |
| `build/` | Scene MP4s, probes, contact sheets, `review.html` (regenerable) |
| `deliver/` | Versioned final pack |

`videos/pronunciation_map.json` is shared by the whole channel; it is made when the first word needs it ([audio.md](references/audio.md)), and there is none yet.

## Engine routing

- **Default: toolkit templates.** To test a belief: `AskHook`, `LevelGauge`, `GuessCards`, `SignalBars`, `HundredPeople`,
  `ResultGrid`, `CanSay`. For everything: `TitleHook`, `FlowDiagram`, `ChartReveal` (with indicator lines), `SplitCompare`
  (`DO / DON'T`), `MetricCallout`, `EndCard`. The owl and the drawn pictures are `"art:<name>"`
  ([visual-system.md](references/visual-system.md)). A custom scene is the last resort: if the next episode would want
  it too, add it to the toolkit with a test instead.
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
| A script the viewer follows and does not want: it cannot be told how to use the thing, what it is good at, what it costs or why | The six moves of the three scripts the user likes best, written before the outline ([narrative.md](references/narrative.md#the-idea-every-script-shares)), whole script in [example-tool.md](references/example-tool.md) |
| Two questions squeezed into one Short, or a series planned only because there is more to say | Cut what is said twice, then the table in [One clip, or several?](references/narrative.md#one-clip-or-several). What is merely more goes to `เก็บ`, for the long video |
| Writing scenes from what you remember of the topic | Fill `รู้อะไรบ้าง` first: every part, each line marked with how it is known. A `[จำได้]` line carries nothing |
| Telling the reviewer what the script means, or what you expect | Give only the brief's path. A primed reviewer repeats your blind spots |
| A caveat written in `script.md` but never said or shown | Put it in the scene and quote it in `viewer_is_told` |
