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

These were verified with the earlier per-episode scripts. The bundled toolkit re-proves each
one as it is built; see "Pending verification".

## Banned

| Banned | Area |
|---|---|
| Split lighting | Visual |
| Looping or breathing glow; neon / disco | Visual |
| `ffmpeg drawtext` and the `subtitles=` filter on Thai text | Typography |
| Same-colour stroke on bold Thai text | Typography |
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
| Bundled toolkit (`scripts/cc.py`) | Not built yet. Plan: `docs/superpowers/plans/2026-12-30-codecraft-video-toolkit.md` |
| Animated `FlowDiagram` and `ChartReveal` scenes | ROI MAD and `freezedetect` results from the first episode's `cc probe` |
| `gemini` TTS backend | A real take generated with the user's key, F0 in range |
| Tier 1 word timing inside `cc subs` | Not wired in. Needs an episode timed with `MFA Thai` through the toolkit |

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
