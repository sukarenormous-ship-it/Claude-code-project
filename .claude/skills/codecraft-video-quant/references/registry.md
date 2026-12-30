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
by its test suite and a full run, storyboard to delivery, of the 34-second demo episode:

| Technique | Verified |
|---|---|
| `cc.py` toolkit, storyboard to delivery (test-tone voice) | 2026-12-30 |
| All six templates, animated: motion thresholds met and 0 freezes, both themes, both formats | 2026-12-30 |
| `PIL + RAQM` + bundled `Kanit`; `DejaVu Sans` for missing symbols | 2026-12-30 |
| `.ass` with `shaping=complex`, styles A and B; drawn width matches measured width within 5% | 2026-12-30 |
| Limiter, then 2-pass `loudnorm` in linear mode: -16 LUFS, true peak under -2 dBTP after AAC | 2026-12-30 |
| A 5.4-minute, 45-scene `T-Q2` episode, probe to review page (test-tone voice) | 2026-12-30 |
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
