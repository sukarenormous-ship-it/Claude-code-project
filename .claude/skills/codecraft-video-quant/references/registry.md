# Verified / banned / pending registry

Read at Gate 0. Add a dated line here whenever a technique is proven or banned on a real
episode. A technique not listed as verified is unproven: probe it before relying on it.

## Verified

| Technique | Verified |
|---|---|
| Probe, motion measurement, and fingerprint lock before full render | date not recorded |
| Re-rendering only the failed scenes | date not recorded |
| `PIL + RAQM` + `Kanit` | date not recorded |
| Mixed-font fallback `Noto Sans Thai + Inter + DejaVu Sans` | 2026-12-30 |
| `Light Editorial` and `Dark Blueprint` static frames | 2026-12-30 |
| `.ass` with `shaping=complex` | date not recorded |
| `MFA Thai` word timing | date not recorded |
| 2-pass `loudnorm` | date not recorded |
| Openverse CC0 sourcing | date not recorded |

Rows without a date came from the earlier per-episode scripts. Proven with the bundled toolkit
by its test suite and a full Gate 2-12 run of the 34-second demo episode:

| Technique | Verified |
|---|---|
| `cc.py` toolkit, Gates 2-12 end to end (test-tone voice) | 2026-12-30 |
| All six templates, animated: motion thresholds met and 0 freezes, both themes, both formats | 2026-12-30 |
| `PIL + RAQM` + bundled `Kanit`; `DejaVu Sans` for missing symbols | 2026-12-30 |
| `.ass` with `shaping=complex`, styles A and B; drawn width matches measured width within 5% | 2026-12-30 |
| Limiter, then 2-pass `loudnorm` in linear mode: -16 LUFS, true peak under -2 dBTP after AAC | 2026-12-30 |
| A 5.4-minute, 45-scene `T-Q2` episode, Gates 4-11 (test-tone voice) | 2026-12-30 |
| Scene reuse by content hash; interrupted renders are detected and redone | 2026-12-30 |

## Banned

| Banned | Area |
|---|---|
| Split lighting | Visual |
| Looping or breathing glow; neon / disco | Visual |
| `ffmpeg drawtext` and the `subtitles=` filter on Thai text | Typography |
| Same-colour stroke on bold Thai text | Typography |
| `.ass` `BorderStyle=3` behind Thai text (use 4) | Typography |
| `silenceremove` on VO; `areverse`; `-shortest` | Audio |
| `adelay` in the mix graph for VO placement | Audio |
| ALAC audio in a delivered file | Audio |
| AI-drawn numeric charts | Content |
| Unattributed return claims | Content |
| `final.mp4` as an output name; silent overwrite | Delivery |
| Stub TTS audio in a delivered file | Delivery |

## Pending verification

| Item | Needed proof |
|---|---|
| `gemini` TTS backend | Written from the 2026-12-30 API docs and tested against a fake server only. Needs one real take with the user's key, F0 in range |
| Loudness and pitch checks on a human or Gemini voice | Tested on synthetic voice-like tones. Needs the first real narration |
| Pronunciation check with `faster-whisper` | Tested with a stand-in; the package is not installed |
| Tier 1 word timing inside `cc subs` | Not wired in. Needs an episode timed with `MFA Thai` through the toolkit |

## Changes in 2026-12-30.8

- Shorter silence between scenes (0.55 s, was 1.05 s), so narration runs on like one person talking.
- `SplitCompare` lists can appear item by item as they are spoken (`items_at`).
- Script pacing rules for spoken Thai and for English terms.

## Changes in 2026-12-30.7

- `cc validate` checks the shape of `timeline.json` first: wrong types, unknown or missing fields,
  text no font can draw, malformed markers, and chart columns that do not exist.
- Charts show the `x` column: first and last value, or every bar's name when they fit.
- `cc tts --retake`; paid takes are kept even when rejected; `voice.style` is part of the cache key.
- A replaced recording or a changed voice backend is reported before anything is rendered.
- Hiss is measured inside each narrated scene, not only in the silence the toolkit adds.
- A step whose episode was edited while it ran is not recorded.
- `cc still --at` takes `MM:SS.s`.

## Changes in 2026-12-30.6

- Toolkit built: `scripts/cc.py` and `scripts/codecraft/`, with tests (`bash scripts/run_tests.sh`).
- Episode folder comes first in every command, including `cc gate <episode_dir> approve <n>`.
- `cc probe` makes the smoke render. A re-render after a fix is `cc render --mode full`.
- Gate 11 approves one exact version. `cc pack` needs `seo.json`.
- Banned: `.ass` `BorderStyle=3` for the Style B bar (uneven edge under stacked Thai marks).

## Changes in 2026-12-30.5

- Split the single file into `SKILL.md` + `references/`; gates now name the command to run and
  mark which ones stop for the user.
- Description rewritten around trigger phrases.
- Fixed three dead section references (openings, subtitle style, end card).
- Episodes hold data only; pipeline code moves to the bundled toolkit.
- Burn command made explicit: `ass=…:shaping=complex`.
- `-g 48` → `-g 60` (2-second GOP at 30 fps; 48 was a 24 fps value).
- Scene files named by content hash, so `-n` and scene re-renders no longer conflict.
- Added: contact sheet, layout lint, marker-anchored cues, `cc status` resume, optional
  ASR check of narration, `stub` audio guard.
