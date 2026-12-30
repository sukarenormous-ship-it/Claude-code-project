# Subtitles and Thai typography

Read at Gate 3 (style lock), Gate 4 (`cc shaping`), and Gate 8 (`cc subs`).

## Styles

| Format | Style | Look |
|---|---|---|
| `T-Q1` Shorts | **A / P** — active-word pop | Current word highlighted in `#0284C7` or `#D97706` |
| `T-Q2` 5-minute | **B** — clean subtitle bar | One bar, no per-word highlight |

Confirm style and highlight colour with the user at Gate 3. Set `episode.subtitle_style`.

## Fonts and shaping

- First choice: `Kanit Bold / ExtraBold` drawn through `PIL + RAQM`
  (`features.check('raqm') == True`; the toolkit fails fast when it is `False`).
- Fallback when Kanit is unavailable: run-split mixed fonts — `Noto Sans Thai` for Thai,
  `Inter` for Latin and digits, `DejaVu Sans` for symbols (`≠ → · •`). This prevents `□` tofu.
- Burned subtitles use an `.ass` file through the `ass` filter with complex shaping:

  ```bash
  ffmpeg -i clean.mp4 -vf "ass=subs.ass:shaping=complex:fontsdir=<fonts_dir>" ...
  ```

  `cc subs` builds the `.ass` and runs this command.
- **Banned for Thai:** `ffmpeg drawtext`, and the `subtitles=` filter.

## Thai glyph test (every episode)

`cc shaping` renders `build/shaping.png` with:

```
ที่ ทั้ง น้ำ ผู้ ปู่ ใต้ ชั่ว ต้อง
```

View the image. Stop immediately if any vowel or tone mark collides, floats, or shows as `□`.
After `cc subs`, check the same marks on real frames from the video.

## Cue rules

- Shorts: `≤ 4` words per cue.
- Width limit: `≤ 790 px` on 9:16, `≤ 1200 px` on 16:9. `cc subs` measures every cue with the
  real font and fails on overflow.
- Write standard English Quant terms in `display_text`; add a brief Thai gloss on first
  appearance.
- Thai has no spaces between words. Put a space or `|` in `display_text` where a cue may
  break. `|` is removed from the rendered text.

## Timing tiers

| Tier | For | Method |
|---|---|---|
| **1** — production | Word-level Style A / P | `MFA Thai`, cross-checked with `sherpa-onnx` |
| **2** — fast, zero setup | Style B on 5-minute videos | Exact per-scene `sNN.wav` duration + short sentence split (`≤ 2` clauses), timed by syllable / character weight, or by `faster-whisper` |

`cc subs` records the tier it used in `manifest.json`. Style A / P on Tier 2 timing is an
approximation: tell the user at Gate 3 and offer Tier 1 or Style B instead.

Run `mfa version` to see whether Tier 1 is available. If it is missing, use Tier 2.
