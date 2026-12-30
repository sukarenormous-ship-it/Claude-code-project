# `timeline.json` schema

Read at Gate 4 before writing the timeline, and at Gate 5 when `cc validate` reports an error.
`cc init` writes a starter file. `cc validate` is the authority: when it disagrees with this
page, trust the validator's message.

## Contents

- Top level
- Scene fields
- Markers and cue times
- Template props: `TitleHook`, `FlowDiagram`, `ChartReveal`, `SplitCompare`, `MetricCallout`, `EndCard`, `External`, `custom:`
- Chart data and source labels
- Worked example

## Top level

```json
{
  "episode": {
    "id": "ep01",
    "slug": "backtest-vs-live",
    "title": "Backtest สวย ≠ เทรดจริงกำไร",
    "format": "T-Q1",
    "theme": "light_editorial",
    "subtitle_style": "A",
    "subtitle_highlight": "accent",
    "voice": {"backend": "gemini", "model": "<model id>", "name": "<voice>", "speed": 1.0, "gender": "female"},
    "bgm": {"file": "bgm/track.mp3", "license": "cc0", "source": "<url>"}
  },
  "scenes": [ ... ]
}
```

| Field | Values |
|---|---|
| `format` | `T-Q1` (1080×1920) or `T-Q2` (1920×1080). Both 30 fps |
| `theme` | `light_editorial` (default) or `dark_blueprint` |
| `subtitle_style` | `A` (active-word pop) or `B` (clean bar) |
| `subtitle_highlight` | Style A only: `accent` or `warn` |
| `voice.backend` | `gemini`, `file`, or `stub` — see [audio.md](audio.md) |
| `voice.model`, `voice.name`, `voice.speed` | As agreed with the user at Gate 3. `model` is not used by `file` or `stub` |
| `voice.style` | Optional, `gemini` only: delivery in words, e.g. `"calm, clear teacher"` |
| `bgm` | Optional. `file`, `license`, and `source` are all required. `license` is `cc0` or `cc-by` (then add `"attribution"`) |
| `voice.gender` | `male` or `female`; selects the F0 check range |

## Scene fields

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | `s01`, `s02`, … unique, in play order |
| `beat` | yes | `hook`, `mechanism`, `tradeoff`, `rule`, `cta`, `summary` |
| `template` | yes | A template name, `External`, or `custom:ClassName` |
| `display_text` | yes, except silent scenes | Narration as shown in subtitles. May contain `[#marker]` and `\|` |
| `tts_text` | no | Spoken form. Defaults to `display_text` with markers removed and `pronunciation_map.json` applied |
| `heard_at` | no | `{"marker": seconds}`: where a `[#marker]` is really spoken in the current take, measured from the start of the scene (WAV time + 0.2). Pictures, sounds and subtitles then follow the voice instead of an estimate. `cc tts` removes it when the take changes |
| `duration` | written by `cc tts` | Seconds, a whole number of frames. Set by hand only on a silent scene |
| `props` | yes | Template-specific, below |
| `sfx` | no | `[{"at": <time>, "name": "click" \| "tick" \| "pop" \| "blip"}]` |

## Markers and cue times

Every `at` in `props` or `sfx` is scene-relative and takes one of:

| Form | Meaning |
|---|---|
| `1.5` | 1.5 seconds after the scene starts |
| `"#risk"` | The moment the word after `[#risk]` in `display_text` is spoken |
| `"end-0.5"` | 0.5 seconds before the scene ends |

Prefer markers for anything that must land on a spoken word: they survive a re-generated
voice take. Marker times come from the subtitle timing tier, so on Tier 2 they are estimates
from the scene's audio length ([subtitles-thai.md](subtitles-thai.md)).

`|` in `display_text` marks a place where a subtitle cue may break. `|` and `[#marker]` tags
are never shown or spoken. A marker name uses only `A-Z a-z 0-9 _` (not Thai, not `-`), and markers
go in `display_text` only. `cc validate` fails when a piece between breaks is too wide for one
subtitle line: fix it before `cc tts`, because the change alters the narration. `{`, `}`, and `\`
cannot be shown.

The last scene must use template `EndCard`.

## Template props

`cc validate` rejects a field name it does not know, a number or text of the wrong type, and any
character the bundled fonts cannot draw (emoji included).

Every text prop accepts `\n` for a forced line break, except the titles in `SplitCompare`. Templates size text to fit its box, so
shorter copy renders larger. `tone` is one of `accent`, `do`, `warn`, `risk`
([visual-system.md](visual-system.md)).

### `TitleHook`

| Prop | Meaning |
|---|---|
| `opening` | `contrarian` (default), `broken_chart`, `split`, `three_line` |
| `kicker` | Small line above the headline (optional) |
| `headline` | The hook. Large |
| `emphasis` | Substring of `headline` to colour; `emphasis_tone` sets the tone (default `risk`) |

### `FlowDiagram`

| Prop | Meaning |
|---|---|
| `layout` | `row`, `column`, or `grid` |
| `nodes` | `[{"id": "data", "label": "Data", "sub": "ราคา + volume"}]` |
| `edges` | `[["data", "signal"], ...]` |
| `steps` | `[{"at": "#signal", "activate": "signal", "packet": ["data", "signal"], "badge": {"text": "...", "tone": "warn"}}]` |

Each step must `activate` one node (the others dim). `packet` and `badge` are optional. A
badge stays on its node until the scene ends, or until `"until": <time>` inside the badge.

### `ChartReveal`

One chart draws one series. To compare two periods, draw one line and mark the change with an
annotation; to compare two results, use two scenes.

| Prop | Meaning |
|---|---|
| `chart` | `equity`, `drawdown`, `distribution`, or `bars` |
| `title` | Chart title |
| `data` | See "Chart data and source labels" |
| `source_label` | **Required**, see below |
| `series_tone` | Tone of the series (default `accent`) |
| `reveal` | `{"from": 0.3, "to": "end-1.0"}` — the draw-on window |
| `annotations` | `[{"at": "#drop", "x": 0.62, "text": "Drawdown −18%", "tone": "risk"}]`; `x` is 0–1 along the series. It appears at `at`, or when the curve reaches `x` if that is later. The badge finds a free spot beside its point |

### `SplitCompare`

| Prop | Meaning |
|---|---|
| `left`, `right` | `{"title": "DO", "tone": "do", "items": ["...", "..."]}` |
| `reveal` | `[{"at": 0.4, "side": "left"}, {"at": "#dont", "side": "right"}]`. Items follow their card 0.3 s apart. When the narration takes longer over them, add `"items_at": ["#a", "#b", 6.5]`, one time per item, so each appears as it is spoken |

### `MetricCallout`

| Prop | Meaning |
|---|---|
| `metric` | Name, e.g. `Sharpe Ratio` |
| `value`, `unit` | Number and unit, from real data |
| `caption` | One line of meaning |
| `prefix` | Optional text before the number, e.g. `"+"` |
| `tone` | Tone of the number |
| `count_up` | `true` to animate from 0 |
| `at` | When the number appears (or starts counting). Default 0.3 s; use a marker when the number is spoken later |
| `source_label` | **Required** for any return, risk, or performance number |

### `EndCard`

| Prop | Meaning |
|---|---|
| `title_lines` | Exactly 2 lines |
| `rule` | The Decision Rule, 1 line |
| `cta` | Call to action |
| `question` | Comment prompt |
| `picture` | Optional. A transparent PNG in the episode's `external/` folder, e.g. the channel's mascot. It never covers words |

### How long a scene can hold

`cc probe` fails when too little changes for 3.5 s. `EndCard` and `MetricCallout` have no steps to
add, so keep an `EndCard` under about 10 s and a `MetricCallout` under about 7 s. A `TitleHook` holds
about 6 s. Split the narration over two scenes when it runs longer. In other templates add a step, reveal or annotation.
`cc status <episode_dir> --times` lists scene starts and marker times.

### `External` and `custom:`

See [render-encode.md](render-encode.md).

## Chart data and source labels

```json
"data": {"file": "data/equity.csv", "x": "date", "y": "equity"}
"data": {"sim": "gbm", "seed": 7, "params": {"mu": 0.08, "sigma": 0.2, "n": 250}}
```

| Data | `source_label` must be |
|---|---|
| `sim` | `"Illustrative / ข้อมูลจำลอง"` |
| `file` holding your own simulation | The same label, or `{"source": "Illustrative / ข้อมูลจำลอง", "range": "1,000 ตลาดสุ่ม"}`. Keep the script that made it beside it in `data/` |
| `file` computed from a formula, no market data | `{"source": "คำนวณจากสูตร ไม่ใช่ผลเทรดจริง", "range": "<the formula or its inputs>"}` |
| `file` from a real backtest | `{"range": "2018-01 – 2024-12", "assumptions": "fee 0.1%, slippage 1 tick"}` |
| `file` with other real data | `{"source": "SET index, daily close", "range": "2018-01 – 2024-12"}` |

`x` is optional: the first and last value are written under the chart (every bar's, when they fit).
`sim` is `gbm` (a price path; `params`: `mu`, `sigma` per year, `n` days, `s0` start) or `returns_normal`
(`n` random returns with mean `mu` and spread `sigma`; use with `distribution`). `distribution` bins the
values itself. `bars` draws one bar per row.

A `source_label` object is shown as `source · range · assumptions`.

Every number a scene states (`value`, captions, annotations, speech) needs a source in `facts.json`.
A data script therefore also writes a small summary `.json` holding those numbers
([fact-check.md](fact-check.md)).

`cc validate` rejects a chart or metric with no source label, and a `sim` chart with any other label.

## Worked example

```json
{
  "id": "s02",
  "beat": "mechanism",
  "template": "FlowDiagram",
  "display_text": "ระบบเทรดเริ่มจาก Data | แล้วกลายเป็น [#signal] Signal | ผ่าน [#risk] Risk Check | ก่อนส่ง [#exec] Execution",
  "props": {
    "layout": "row",
    "nodes": [
      {"id": "data", "label": "Data"},
      {"id": "signal", "label": "Signal"},
      {"id": "risk", "label": "Risk Check"},
      {"id": "exec", "label": "Execution"}
    ],
    "edges": [["data", "signal"], ["signal", "risk"], ["risk", "exec"]],
    "steps": [
      {"at": 0.2, "activate": "data"},
      {"at": "#signal", "activate": "signal", "packet": ["data", "signal"]},
      {"at": "#risk", "activate": "risk", "packet": ["signal", "risk"]},
      {"at": "#exec", "activate": "exec", "packet": ["risk", "exec"]}
    ]
  },
  "sfx": [{"at": "#signal", "name": "blip"}, {"at": "#risk", "name": "blip"}, {"at": "#exec", "name": "pop"}]
}
```
