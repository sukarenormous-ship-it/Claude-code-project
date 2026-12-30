# Quality gates: probe, final QC, review, delivery

Read at Gate 6 (`cc probe`, smoke), Gate 10 (`cc qc`), Gate 11 (`cc review`), Gate 12 (`cc pack`).

## Gate 6 — probe and smoke test

`cc probe` writes everything below into `build/probe/` and exits non-zero on any failure.

| Output | What to do with it |
|---|---|
| `contact_sheet.jpg` | View once. Start / mid / end frame of every scene on one image |
| `peak.jpg` | View at phone width. It must read in a ~3-second glance |
| `lint.json` | Text off-frame, overlapping boxes, content inside the subtitle band, text too small |
| `probe.json` | Motion scores per scene, and the fingerprint |

To look at one moment closely: `cc still --scene s03 --t 1.2`.

**Motion thresholds**

| Check | Threshold | Applies to |
|---|---|---|
| ROI motion | `ROI MAD ≥ 8`, or `changed_pixels ≥ 3%`, inside the active diagram / chart zone | Light Editorial |
| Full-frame motion | `MAD ≥ 5` | Dark full-frame scenes |
| Hero vs control (hero element toggled off, same time and seed) | ROI `MAD ≥ 10` **and** `changed ≥ 25%` | every scene with a hero element |
| Freezes | `freezedetect n=0.001 d=3.5` reports `0` | smoke render |

Light Editorial keeps about 60–70% clean whitespace. Do **not** add visual noise to raise a
full-frame score; the ROI is what is measured.

**Two-tier smoke test:** `cc render --mode smoke` renders low-res (`960×540` or `640×360`
equivalent for the format) to check layout, pacing, and legibility before the full-size render.

**Fingerprint lock:** `probe.json` stores a hash of the toolkit code, fonts, theme,
`timeline.json`, and chart data. `cc render --mode full` refuses to run when the current hash
differs. Re-run `cc probe` after any change.

## Gate 10 — final QC

`cc qc` checks, and exits non-zero on any failure:

- duration and fps match the timeline; video is H.264 High, `yuv420p`, `bt709`
- audio is AAC (never ALAC); loudness and true peak within target ([audio.md](audio.md))
- `freezedetect` and `blackdetect` report nothing unexpected
- every chart scene carries its source label
- no subtitle cue overflows or collides
- when `faster-whisper` is installed: transcribes each scene's audio and lists words that
  differ from `display_text` (catches TTS mispronunciation). Skipped with a notice otherwise

Still done by a person: listen on headphones for pitch and hiss; confirm chart numbers
against the source data.

## Gate 11 — review loop

`cc review` writes `build/review.html`, an offline viewer. The user pauses, presses **Capture
(`t`)**, and copies notes shaped `[timestamp | scene_id | note]`.

For each note:
1. `cc still --scene <id> --t <t>` and look at the frame before changing anything.
2. Edit only that scene's entry in `timeline.json` (re-run `cc tts` if the words changed).
3. `cc probe`, then `cc render --mode full --scenes <ids>`. Unchanged scenes are reused.
4. `cc mix`, `cc subs`, `cc qc`, `cc review` again.

## Gate 12 — delivery pack

`cc pack` writes `deliver/`:

- `<slug>-vN.mp4` — final
- `<slug>-vN-clean.mp4` — no subtitles, no VO
- thumbnail
- SEO text (title, description, tags) in Thai
- production log with checksums

It refuses when QC has not passed, when audio is `stub`, or when a STOP gate is unapproved.
After packing, wait for an explicit publish command.
