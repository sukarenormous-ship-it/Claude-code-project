# Rendering, encoding, and custom scenes

Read at step 5, and at step 3 before using template `External`, writing `custom_scenes.py`,
or running any manual ffmpeg command.

## Grid

| Format | Frame | Reserved bottom band |
|---|---|---|
| `T-Q1` Shorts | `1080×1920 @ 30 fps` | `≥ 400 px` |
| `T-Q2` 5-minute landscape | `1920×1080 @ 30 fps` | `≥ 200 px` |

Only if the user supplies AI-generated footage to mix in: keep the source at
`720×1280 @ 24 fps`, record a checksum of each approved take, and assert that pixels inside
face regions are unchanged by any overlay. Bring it in through template `External`.

## Encoding standard

`cc render` applies this. Any manual encode must match it, or `concat -c copy` breaks.

```
-c:v libx264 -preset fast -crf 17 -profile:v high -g 60
-vf scale=out_color_matrix=bt709,format=yuv420p
-colorspace bt709 -color_primaries bt709 -color_trc bt709
-movflags +faststart
```

- `-g 60` is a 2-second GOP at 30 fps.
- No silent overwrite. Every video is written as `.part` and renamed when complete, and named by
  content hash (`build/scenes/full/s03-<hash8>.mp4`), so a changed scene gets a new name and an
  unchanged scene is reused. A manual ffmpeg command uses `-n`.
- Audio: **AAC 256k**. Verify with `ffprobe`. Never ship ALAC.
- Scenes render in parallel with `≤ 4` workers, then join with `ffmpeg -f concat -c copy`.

## How frames are produced

- **A frame is a pure function of scene time `t`.** Same `t`, same pixels, in any order and
  in any worker. No state carried between frames, no unseeded randomness.
- **Static layer:** scene chrome that never moves (dot grid, cards, axes, static text) is
  drawn once per scene. Each frame composites only the dynamic elements on top.

## Custom scenes

Use a custom scene only when no template can express the idea. In
`timeline.json` set `"template": "custom:ClassName"`; the class lives in the episode's
`custom_scenes.py` and subclasses `codecraft.scenes.Scene`. Run
`cc scene-api` to print the base-class contract and one worked example.

Rules for custom drawing code:

- **Pillow RGBA rule:** draw translucent badges and fills on a separate `RGBA` layer and merge
  with `alpha_composite()`. Never draw `alpha < 255` directly onto the background.
- Take colours from the theme by role (`accent`, `do`, `warn`, `risk`). No literal hex values.
- Draw text only through the toolkit text helper, so Thai shaping and mixed-font fallback apply.
- Return every text and shape box you draw from `draw_static` and `render`, so layout lint can see it.
- Keep content out of the reserved bottom band.

## Manim and other external scenes

Render the scene to MP4 at the episode's frame size and fps, then reference it:

```json
{"id": "s05", "template": "External", "props": {"file": "external/s05.mp4"}}
```

`cc render` re-encodes it to the encoding standard so it joins cleanly.
