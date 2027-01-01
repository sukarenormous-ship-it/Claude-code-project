# Visual system: palette, motion, lighting, end card

Read at step 3, when choosing a theme, writing scene props or a custom scene, and for the end card.
The toolkit already applies everything here to the templates; these rules matter when
you choose props, colours (`tone`), or write `custom_scenes.py`.

## Colour palettes

| Role | `tone` value | **Light Editorial** *(default)* — `light_editorial` | **Dark Blueprint** *(alt)* — `dark_blueprint` |
|---|---|---|---|
| Background | — | `#F8FAFC` | `#0F172A` |
| Grid / card border | — | `#E2E8F0` (dot grid) | `#1E293B` (line grid) |
| Primary / secondary text | — | `#0F172A` / `#475569` | `#F8FAFC` / `#94A3B8` |
| Primary accent (flow / data) | `accent` | `#0284C7` (blue) | `#38BDF8` (cyan) |
| Edge / DO / pass | `do` | `#16A34A` (green) | `#22C55E` (emerald) |
| Trade-off / warning | `warn` | `#D97706` (amber) | `#F59E0B` (amber) |
| Risk / drawdown / DON'T | `risk` | `#DC2626` (red) | `#EF4444` (red) |

Use colour by role only. A colour never means two things in one episode.

## Motion vocabulary

Allowed motions, each tied to a meaning:

| Motion | Means |
|---|---|
| Data packet moving along an arrow | Something flows from one stage to the next |
| Curve drawing on left to right | Time passing; a result accumulating |
| Active node highlight | "This is the step being explained now" |
| Count-up on a metric | The size of a number is the point |

- Active node: `100%` alpha with accent border. A node not told yet is dimmed to `40–55%`.

`episode.look` decides how things arrive. `cc init` sets `lively`, the channel's look. An episode with no `look` is `calm` (everything fades in within
6 frames): leave it so when the clip was already made that way.

| In the lively look | Moves like this | Use it for |
|---|---|---|
| pop | grows a little past its size, rests after 8 frames | words, boxes, cards, badges: what the voice has just reached |
| stamp | lands from above the page in 6 frames | a verdict, or a pass in a table; at most one in a scene |
| drop | falls into its place in 7 frames | the cards of a table, one by one |
| label | a solid label in the colour of its meaning: it comes in tilted, swings to level in 9 frames, and rests straight | the few words the scene is about |
| sway | the owl moves with the loudness of the voice | the owl, wherever it stands but in the `rule` of `GuessCards`; while nobody speaks it only breathes |

- Each movement belongs to a word: give it the word's `[#marker]`. Nothing moves to fill time, and nothing you add loops.
- Something new every 2 to 3 seconds, then still long enough to read. `cc probe` stops at a stretch of more than 4 s with nothing new, owl left out;
  a scene without the owl may not stand still for more than 3.5 s at all.
- The sheets show a scene's first, middle and last moment. Look at the ones between, where things arrive, with `cc still --scene s03 --t 4.2`.
- A bar, a curve, an axis or a counting number never goes past its value, not for one frame: only what is written beside it may pop.
- A custom scene gets all of this by standing on `Board`: `cc scene-api` prints its helpers and an example that works in both looks.

## Lighting

- Light Editorial: high-key and clean. Dark Blueprint: soft radial vignette.
- Accent glow only on the packet that travels or the curve tip: `blur 10–14 px`, `alpha 60–90`.
- **Banned:** split lighting, looping or breathing screen glow, neon / disco.

## Pictures of real people and things

A person, a book, a product or a place the script names:

1. Look for a real photo that may be used. Open the page that states its licence; a search result or a
   site that hosts the picture is not a licence. Accept CC0, public domain or CC BY, with a believable
   origin (who took it, when). CC BY-SA may bind the whole video to the same licence: ask the user first.
   Book, album and film covers and logos are normally copyrighted.
2. Record source, author and licence in `script.md`, and show the credit on screen.
3. None that passes, or too small to be sharp: draw it. Draw the kind of thing, not a copy of the real
   design, and say on screen that it is a drawing (`ภาพวาดประกอบ ไม่ใช่ปกหนังสือจริง`).
4. Never generate or draw a realistic face of a real person. Show their name instead.

## The channel's own pictures

In `assets/art/`, drawn for this channel, used as `"picture": "art:<name>"`. The code that drew them and the owl's source pictures are in `assets/art/make/`. `owl-think`, `owl-ok`, `owl-explain`, `owl-warn` are the
mascot. The rest: `box`, `coin` (a baht coin), `dice`, `hourglass`, `magnifier`, `scales`, `shield`, `slips` (a box of paper slips, some up and some down: drawing by luck), `warning`.

1. At most three scenes of a Short carry a picture; most scenes need none.
2. A picture must mean something in its scene (dice for chance), never decorate it.
3. Never over a chart, a number or the subtitles. The templates set the size (the owl's own rules: [channel.md](channel.md#the-owl)); in a custom
   scene draw the owl and `slips`, whose files are about 440 px tall, no larger than 1.5 times that.

## End card

Theme background. No lanterns, no red-gold frames.

| Zone | Content | `EndCard` prop |
|---|---|---|
| Top | 2-line episode title | `title_lines` |
| Middle | 1-line **Decision Rule** in a box | `rule` |
| Bottom (inside safe zone) | Clean CTA and a comment question | `cta`, `question` |

Never apply a same-colour stroke to bold Thai text.

## Safe zones

| Format | Reserved for subtitles |
|---|---|
| `T-Q1` (`1080×1920`) | bottom `≥ 400 px` |
| `T-Q2` (`1920×1080`) | bottom `≥ 200 px` |

Scene content never enters the reserved band. `cc probe` lint fails if it does.
