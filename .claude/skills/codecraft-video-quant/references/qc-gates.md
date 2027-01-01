# Quality gates: probe, final QC, review, delivery

Read at step 3 (`cc probe`), step 5 (`cc probe`, `cc qc`, `cc review`) and step 6 (`cc pack`).

## Contents

[Probe and smoke test](#probe-and-smoke-test) · [Final QC](#final-qc) · [Review loop (step 5)](#review-loop-step-5) · [Delivery pack (step 6)](#delivery-pack-step-6)

## Probe and smoke test

`cc probe` writes everything below into `build/probe/` and exits non-zero on any failure.

| Output | What to do with it |
|---|---|
| `storyboard.jpg` | Show the user at step 3. Each scene once, at its last moment, with its length and its words. A longer episode has more sheets (`storyboard_2.jpg`, `storyboard_3.jpg`): show them all |
| `contact_sheet.jpg` | View once. Start / mid / end frame of every scene, 9 scenes to a sheet (10 in a long video; then `contact_sheet_2.jpg` and so on) |
| `peak.jpg` | View at phone width. It must read in a ~3-second glance |
| `lint.json` | Text off-frame, overlapping text, content inside the subtitle band, text smaller than 2.2% of the frame's short side, words that cannot be told from what is behind them at the end of the scene |
| `probe.json` | Motion scores per scene, and the fingerprint |

`cc probe` runs `cc validate` first. To look at one moment closely:
`cc still --scene s03 --t 1.2` (seconds into the scene) or `cc still --at 12.4` (seconds into
the episode) or `--at 01:12.4`, as review notes give them.

**Motion thresholds**

| Check | Threshold | Applies to |
|---|---|---|
| ROI motion | `ROI MAD ≥ 8`, or `changed_pixels ≥ 3%`, inside the active diagram / chart zone | theme `light_editorial` |
| Full-frame motion | `MAD ≥ 5`, or the ROI rule above | theme `dark_blueprint` |
| Hero vs control (hero element toggled off, same time and seed) | ROI `MAD ≥ 10` **and** `changed ≥ 25%` | every scene with a hero element; measured inside the box it changes, which must cover ≥ 2% of the frame |
| Freezes | `freezedetect n=0.001 d=3.5` reports `0` | the smoke render `cc probe` makes |
| Nothing new beside a moving owl | at most 4 s | the lively look, scenes with the owl: measured with the owl left out |

MAD is the mean absolute pixel difference (0–255) between a scene's start, mid, and end
frames. The ROI is the zone each template reports for its diagram or chart. Every template
animates its own hero element (the active node and packet, the curve, the number, the
revealed column); you do not declare it. `peak.jpg` is the frame with the most on screen.

Light Editorial keeps about 60–70% clean whitespace. Do **not** add visual noise to raise a
full-frame score; the ROI is what is measured.

When a scene fails, the message says what its template can do about it. In general it is holding
still for too long: add a step, reveal, or annotation tied to something the narration says, or split
the scene in two. Never add decoration.

**Two-tier smoke test:** `cc render --mode smoke` renders at half size (`540×960` for `T-Q1`,
`960×540` for `T-Q2`) to check layout, pacing, and legibility before the full-size render.

**Fingerprint lock:** `probe.json` stores a hash of the toolkit code, fonts, pictures, `timeline.json`, `custom_scenes.py`,
and the episode's `data/`, `external/`, `audio_cache/` and `bgm/`. `cc render --mode full` refuses to run when the current hash
differs. Re-run `cc probe` after any change.

## Final QC

`cc qc` checks, and exits non-zero on any failure:

- frame size, duration and fps match the timeline; video is H.264 High, `yuv420p`, `bt709`
- audio is AAC (never ALAC) at 48 kHz; loudness, true peak and, without music, the hiss in the pauses within target ([audio.md](audio.md))
- `freezedetect` and `blackdetect` report nothing unexpected
- every chart scene carries its source label
- no subtitle cue overflows or collides
- words heard as something else in the takes `cc tts` listened to are listed again as a notice

Not checked by `cc qc`: compare every number shown in a chart or metric against its source
data yourself before you show the clip; the user listens on headphones.

## Review loop (step 5)

`cc review` writes `build/review.html`, an offline viewer. The user pauses, presses **Capture
(`t`)**, and copies notes shaped `[timestamp | scene_id | note]`. The timestamp is episode time.

The same loop serves a request to change one scene of an older clip. Show the user the new words first; the rest follows their yes. What is open in the
other scenes does not stop `cc tts --scenes <id>` or a preview, only the full render: say what it is, do not fix it unasked. An older clip may
also draw differently with today's toolkit, so compare the untouched scenes of `build/probe/storyboard.jpg` with the clip the user has seen.

For each note:
1. `cc still --at <timestamp>` (with `--video`, the frame with its subtitles) and look at it before changing anything. If the note
   could mean either the scene text or the subtitle, ask the user which.
2. Edit only that scene's entry in `timeline.json`. If words or numbers the viewer meets changed:
   update `facts.json`, `cc facts brief --scenes <id>`, a reviewer, `cc facts import`
   ([fact-check.md](fact-check.md)); then the user's yes to the new words (`cc gate <episode_dir> approve 3`), and `cc tts` if spoken words changed.
   Templates size text to fit its box: to make text larger, shorten the copy, add `\n`, or
   use fewer items.
3. `cc probe`, then `cc render --mode full`. Unchanged scenes are reused. (`--scenes <ids>` renders
   only a preview of those scenes; `cc mix` still needs the whole episode.)
4. `cc mix`, `cc subs`, `cc qc`, `cc review` again.

The step is approved when the user says there are no more notes. "Looks good" about one fix is
approval of that fix only; ask whether anything else remains. Then record it with
`cc gate <episode_dir> approve 5 --note "<their words>"`. It approves that exact version: any later
change needs a new look.

## Delivery pack (step 6)

Write `seo.json` in the episode folder, in Thai:
`{"title": "...", "description": "...", "tags": ["..."]}`. Credit for `cc-by` music is added for you.
Then run `cc facts`: a number in the title or description must be one a claim in `facts.json` backs.

Run `cc pack` once step 5 is approved. Each run writes the next version number into
`deliver/`:

- `<slug>-vN.mp4` — final
- `<slug>-vN-clean.mp4` — no subtitles, no VO; effects and music stay
- `<slug>-vN-thumb.jpg` — the last frame of the first scene
- `<slug>-vN-seo.txt`
- `<slug>-vN-log.json` — approvals, sources, checksums, and the content check (claims, reviewer
  verdicts, anything the user accepted)

It refuses when QC has not passed, when audio is `stub`, when step 2, 3, or 5 is
unapproved, or when the content check has an open `FIX` or is older than the script. After packing, stop. Publishing is the user's action; this skill never uploads.
