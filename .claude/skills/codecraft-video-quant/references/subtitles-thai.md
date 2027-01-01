# Subtitles and Thai typography

Read at step 3 (style, `cc shaping`) and step 5 (`cc subs`).

## Styles

| Format | Style | Look |
|---|---|---|
| `T-Q1` Shorts | **A** — active-word pop | Current word highlighted in the accent blue (`accent`) or amber (`warn`) |
| `T-Q2` 5-minute | **B** — clean subtitle bar | One bar, no per-word highlight |

Confirm style and highlight colour with the user at step 3. Set `episode.subtitle_style` and
`episode.subtitle_highlight`.

## Fonts and shaping

- First choice: `Kanit Bold / ExtraBold` drawn through `PIL + RAQM`
  (`features.check('raqm') == True`; the toolkit fails fast when it is `False`).
- Kanit and `DejaVu Sans` are bundled in `assets/fonts/`. Symbols Kanit lacks (`✓ ✗ σ`) switch to
  DejaVu Sans; a character in neither font is an error, never a silent `□`.
- Burned subtitles use an `.ass` file through the `ass` filter with complex shaping:

  ```bash
  ffmpeg -i mixed.mp4 -vf "ass=subs.ass:shaping=complex:fontsdir=${CLAUDE_SKILL_DIR}/assets/fonts" -c:a copy ...
  ```

  `cc subs` builds the `.ass` and runs this command on the mixed video.
- **Banned for Thai:** `ffmpeg drawtext`, and the `subtitles=` filter.

## Thai glyph test (every episode)

`cc shaping` renders `build/shaping.png` with:

```
ที่ ทั้ง น้ำ ผู้ ปู่ ใต้ ชั่ว ต้อง
```

View the image. Stop immediately if any vowel or tone mark collides, floats, or shows as `□`.
After `cc subs`, check the same marks on real frames from the video.

## Cue rules

- Shorts: `≤ 4` words per cue. A number goes with the word beside it and is not counted (`25 จาก 28 ครั้ง` is one line); with a sign after it (`17%`) it counts.
- Width limit: `≤ 790 px` on 9:16, `≤ 1200 px` on 16:9. `cc subs` measures every cue with the
  real font and fails on overflow.
- Write technical terms in English in `display_text`, as [glossary.json](glossary.json) spells them,
  and explain each in plain Thai the first time ([narrative.md](narrative.md)).
- Thai has no spaces between words. Put a space or `|` in `display_text` where a cue may
  break. `cc subs` cuts at `|` first and at a plain space only when a piece is too long, so put `|`
  between phrases. A "word" for the 4-word limit is one such piece. `|` and `[#marker]` tags are never
  shown or spoken.
- **A space before the `|` makes the voice stop; `|` alone does not.** In 18 spoken scenes the voice stopped at 86 of 102 ` |`, and at 5 of 24 `|`.
  A stop at every subtitle sounds chopped, and every word after a stop hits hard. Write `|` alone while the thought goes on, and ` |` only where
  a person would breathe: before a turn (`แต่`), a new sentence, or a result. That is about one breath in 30 letters:
  `ส่วนฝั่ง 30 ดูดีกว่าครับ|ขึ้นเฉลี่ย 1.17% |แต่อย่าเพิ่งดีใจนะ |เพราะ 100 คน|ที่ไม่ดู RSI เมื่อกี้ |ก็มีราวๆ 17 คน|ที่ทำได้ดีเท่านี้`
- Two short phrases that fit one subtitle are joined, so an answer straight after its question is read before it is said.
  End the scene on the question, and answer in the next one.

## Timing

Subtitles follow the voice, not a guess: `cc tts` listens to each take and records when every subtitle break is spoken
([audio.md](audio.md)). Between two breaks, words share the time by how long they sound, so in Style A the highlight
may be a fraction of a word early or late inside one phrase. Shorter phrases (more `|`) keep it closer.
Before a voice exists, all times are estimates; they are good enough only for looking at a draft.
