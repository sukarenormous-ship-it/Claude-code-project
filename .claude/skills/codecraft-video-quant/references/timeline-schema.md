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
    "voice": {"backend": "gemini", "name": "<voice>", "speed": 1.0, "gender": "female"}
  },
  "scenes": [ ... ]
}
```

| Field | Values |
|---|---|
| `format` | `T-Q1` (1080×1920) or `T-Q2` (1920×1080). Both 30 fps |
| `theme` | `light_editorial` (default) or `dark_blueprint` |
| `subtitle_style` | `A` (active-word pop) or `B` (clean bar) |
| `voice.backend` | `gemini`, `file`, or `stub` — see [audio.md](audio.md) |
| `voice.gender` | `male` or `female`; selects the F0 check range |

## Scene fields

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | `s01`, `s02`, … unique, in play order |
| `beat` | yes | `hook`, `mechanism`, `tradeoff`, `rule`, `cta` |
| `template` | yes | A template name, `External`, or `custom:ClassName` |
| `display_text` | yes, except silent scenes | Narration as shown in subtitles. May contain `[#marker]` and `\|` |
| `tts_text` | no | Spoken form. Defaults to `display_text` with markers removed and `pronunciation_map.json` applied |
| `duration` | written by `cc tts` | Seconds, snapped to the frame grid. Set by hand only on a silent scene |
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
voice take. `|` in `display_text` marks a place where a subtitle cue may break; it is not shown.

## Template props

Every text prop accepts `\n` for a forced line break. `tone` is one of `accent`, `do`, `warn`,
`risk` ([visual-system.md](visual-system.md)).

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

Each step activates one node (others dim), optionally sends a packet along an edge, and
optionally pins a badge to the node.

### `ChartReveal`

| Prop | Meaning |
|---|---|
| `chart` | `equity`, `drawdown`, `distribution`, or `bars` |
| `title` | Chart title |
| `data` | See "Chart data and source labels" |
| `source_label` | **Required**, see below |
| `series_tone` | Tone of the main series (default `accent`) |
| `reveal` | `{"from": 0.3, "to": "end-1.0"}` — the draw-on window |
| `annotations` | `[{"at": "#drop", "x": 0.62, "text": "Drawdown −18%", "tone": "risk"}]`; `x` is 0–1 along the series |

### `SplitCompare`

| Prop | Meaning |
|---|---|
| `left`, `right` | `{"title": "DO", "tone": "do", "items": ["...", "..."]}` |
| `reveal` | `[{"at": 0.4, "side": "left"}, {"at": "#dont", "side": "right"}]` |

### `MetricCallout`

| Prop | Meaning |
|---|---|
| `metric` | Name, e.g. `Sharpe Ratio` |
| `value`, `unit` | Number and unit, from real data |
| `caption` | One line of meaning |
| `tone` | Tone of the number |
| `count_up` | `true` to animate from 0 |
| `source_label` | **Required** for any return, risk, or performance number |

### `EndCard`

| Prop | Meaning |
|---|---|
| `title_lines` | Exactly 2 lines |
| `rule` | The Decision Rule, 1 line |
| `cta` | Call to action |
| `question` | Comment prompt |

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
| `file` from a real backtest | `{"range": "2018-01 – 2024-12", "assumptions": "fee 0.1%, slippage 1 tick"}` |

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
