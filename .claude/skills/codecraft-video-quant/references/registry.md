# Verified / banned / pending registry

Read at step 1. Add a dated line here whenever a technique is proven or banned on a real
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

## Content check: what it caught (2026-12-30)

One 60 s script (`Overfitting`), three independent reviewers, one run each, same model family as the
writer. Too few runs to call a rate; treat as a first reading.

| Planted error | Caught |
|---|---|
| Spoken `43%`, data 34.4 | 3 of 3 by `cc facts` alone, before any reviewer |
| Quoted passage that is not on the cited page | 3 of 3 by `cc facts` alone; the real quote on the same page was not flagged |
| Advice reversed (re-test the same data until it passes) | 3 of 3, reviewer `wrong` |
| Total over 500 days captioned "per year" | 3 of 3, reviewer `wrong` |
| Loss of profit blamed on a changed market (the simulation never changes) | 3 of 3, reviewer `wrong` |
| Mean of +1.1% worded as "still profitable" (median −0.6%, 51.6% lose) | 3 of 3, but as `partly` / left out: goes to the user, does not stop the episode |

No correct claim was stopped in any run. On the real script every number was right, and the reviewer
raised 10 `partly` / left-out notes, including the three found by hand earlier.
After rewording 5 scenes for those notes, a second reviewer of the changed scenes raised 12 new,
smaller notes and no `wrong`: the list of notes does not converge, only the stops do.
Not measured: a reviewer from another vendor, a 5-minute script, a claim that is wrong in a way the
whole model family believes.

## Changes in 2026-12-30.12

- User decision (2026-12-30): what every episode uses ships with the skill, and size is no reason to leave it out.
- Six steps with three looks by the user (script, storyboard, clip) replace the 13 gates. Approvals are now steps 2, 3 and 5;
  the content check belongs to step 3.
- Root cause of pictures ahead of the voice: marker times were guessed from character counts. `cc tts` now listens to the take and
  times every marker; on the RSI Short 21 of 22 were within 0.2 s of times found by hand, and the other hand time was the wrong one.
  Both used the same listener, so a person still watches once with sound.
- `codecraft.signals`: one signal test for every technical-analysis episode; gives the same 208 numbers as the two earlier scripts.
- Scenes `AskHook`, `LevelGauge`, `GuessCards`, `SignalBars`, `ResultGrid`, `CanSay`; indicator lines in `ChartReveal`; `art:` pictures.

## Changes in 2026-12-30.11

- User decision (2026-12-30): the RSI script is the model for the channel. Its eight principles, the long and the
  Short shape are in [narrative.md](narrative.md); both scripts are in [example-rsi.md](example-rsi.md).
  Length is a target, not a limit: propose a little more time when the story needs it, unless the user sets one.
- An independent reviewer found `โอกาสบังเอิญ 18%` in the model script: right number, wrong meaning. The wording
  for a p value is now in [narrative.md](narrative.md) (user approved the corrected script, 2026-12-30).
- User decision (2026-12-30): the word `quant` may be used, but never to describe the maker; viewers draw that
  conclusion themselves ([narrative.md](narrative.md)).
- `EndCard` takes an optional `picture` (the channel's owl); first used in the RSI Short.
- Found on the RSI Short: cues and subtitles ran up to 2 s ahead of the voice, because `0.78%` was counted as three
  letters. Numbers and initials are now counted as they sound, and `heard_at` pins markers to the real take.
- The local male voice says about 12 characters a second, not 16: a 1,100-character Short is 95 s before any speed-up.
- Pictures of real people and things: a licensed photo or our own drawing ([visual-system.md](visual-system.md)).

## Changes in 2026-12-30.10

- Channel glossary ([glossary.json](glossary.json), per project `videos/glossary.json`): technical
  terms stay in English and are never translated; `cc facts` stops on a ruled-out rendering and on an
  English term the glossary does not hold; the reviewer's brief asks for `language` notes.
- User decision (2026-12-30): `กฎ` for *trading rule* reads as a translation; the channel says
  `กลยุทธ์`. `in-sample`, `out-of-sample`, `fee`, `equity curve` stay in English. Entries whose
  `approved` is empty are a starter list the user has not confirmed one by one.
- User decision (2026-12-30): no limit on the number of English terms in a script; use the English term
  whenever it is the clearer one.

## Changes in 2026-12-30.9

- Content check added: `facts.json`, `cc facts` (`brief`, `import`, `accept`), `facts.md`,
  [fact-check.md](fact-check.md). Gate 2 now needs a drafted `timeline.json` and `cc facts` exit 0.
- Gate 2 approval, a real voice, the full render and the delivery pack refuse while a `FIX` is open
  or the check is older than the script. Previews and `stub` voice do not.
- Banned: citing a page that was not opened; `cc facts accept` without the user's words; editing a
  reviewer's answer.
- After an independent code review (2026-12-30), same version: a reviewer's answer is tied to its
  brief by a code; a `wrong` survives a second look at the same words; a reviewer who gives a scene no
  verdict is reported; words changed after Gate 2 need the user's yes again; a data script must write
  the JSON its claims cite; `facts.md` no longer lists an unopened source as found; 404 pages are named;
  pages in Thai encodings and Thai-letter addresses are read; `5 ล้าน`, `10k`, `x10`, `10,20,30%` are read
  as numbers; damaged files are named instead of crashing; a source-only fix needs no new render.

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
