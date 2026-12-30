# Visual system: palette, motion, lighting, end card

Read at Gate 2 when choosing a theme, at Gate 4 when writing scene props or a custom scene,
and at Gate 9 for the end card.
The toolkit already applies everything here to the six templates; these rules matter when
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

- Active node: `100%` alpha with accent border. Inactive nodes dim to `40–55%`.
- Enter and exit with `ramp`: 6 frames in, 4 frames out, `ease_out`.
- No gratuitous bounce or glitch.

## Lighting

- Light Editorial: high-key and clean. Dark Blueprint: soft radial vignette.
- Accent glow only on the active node or the curve tip: `blur 10–14 px`, `alpha 60–90`.
- **Banned:** split lighting, looping or breathing screen glow, neon / disco.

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
