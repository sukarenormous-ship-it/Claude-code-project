# `timeline.json` schema

Read at step 3 before writing the timeline, and when `cc validate` reports an error.
`cc init` writes a starter file. `cc validate` is the authority: when it disagrees with this
page, trust the validator's message.

[Top level](#top-level) · [Scene fields](#scene-fields) · [Markers and cue times](#markers-and-cue-times) · [Template props](#template-props) (`AskHook`, `LevelGauge`, `GuessCards`, `SignalBars`, `HundredPeople`, `ResultGrid`, `CanSay`, `TitleHook`, `FlowDiagram`, `ChartReveal`, `SplitCompare`, `MetricCallout`, `EndCard`, `External`, `custom:`) · [Chart data and source labels](#chart-data-and-source-labels) · [Worked example](#worked-example)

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
    "voice": {"backend": "stub", "model": "", "name": "", "speed": 1.0, "gender": "male"},
    "bgm": {"file": "bgm/track.mp3", "license": "cc0", "source": "<url>"}
  },
  "scenes": [ ... ]
}
```

| Field | Values |
|---|---|
| `format` | `T-Q1` (1080×1920) or `T-Q2` (1920×1080). Both 30 fps |
| `theme` | `light_editorial` (default) or `dark_blueprint` |
| `look?` | `lively`, which `cc init` sets: things pop in on their word, a verdict is stamped, the owl moves with the voice ([motion](visual-system.md#motion-vocabulary)). Left out it is `calm`, the look of the clips made before |
| `subtitle_style` | `A` (active-word pop) or `B` (clean bar) |
| `subtitle_highlight` | Style A only: `accent` or `warn` |
| `voice.backend` | `local`, `file`, `gemini`, or `stub`: see [audio.md](audio.md) |
| `voice.model`, `voice.name`, `voice.speed` | As agreed with the user at step 3. `model` is not used by `file` or `stub` |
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
| `heard_at` | written by `cc tts` | `{"marker": seconds}`: where each `[#marker]` and subtitle break is really spoken in the current take, from the start of the scene (WAV time + 0.2). A value you set yourself is kept until the take changes |
| `duration` | written by `cc tts` | Seconds, a whole number of frames. Set by hand only on a silent scene |
| `props` | yes | Template-specific, below |
| `sfx` | no | `[{"at": <time>, "name": "click" \| "tick" \| "pop" \| "blip"}]` |

## Markers and cue times

Every `at` in `props` or `sfx` is scene-relative and takes one of:

| Form | Meaning |
|---|---|
| `0.3` | 0.3 seconds after the scene starts. In a spoken scene only up to 1 s (the opening); later cues need a marker, because typed seconds do not move with the voice |
| `"#risk"` | The moment the word after `[#risk]` in `display_text` is spoken |
| `"end-0.5"` | 0.5 seconds before the scene ends |

Marker times are heard in the voice (`heard_at`), so they survive a new take; before there is a voice they are estimates. A part
with no `at` comes at a default moment that knows nothing about the words: give every part that belongs to a word its marker.

`|` in `display_text` marks a place where a subtitle cue may break. `|` and `[#marker]` tags
are never shown or spoken. A marker name uses only `A-Z a-z 0-9 _` (not Thai, not `-`), and markers
go in `display_text` only. `cc validate` fails when a piece between breaks is too wide for one
subtitle line: fix it before `cc tts`, because the change alters the narration. `{`, `}`, and `\`
cannot be shown.

The last scene must use template `EndCard`.

## Template props

`cc validate` rejects a field name it does not know, a number or text of the wrong type, and any
character the bundled fonts cannot draw (emoji included).

In a custom scene's props the names `at`, `from`, `to`, `until` and any name ending in `_at` are times, at any depth: seconds, `"#marker"` or
`"end-<s>"`. Give a calendar date another name (`first_day`, not `from`).

Every text prop accepts `\n` for a forced line break, except the titles in `SplitCompare`, badges and annotations: these are one line. Templates size text to fit its box, so
shorter copy renders larger. `tone` is one of `accent`, `do`, `warn`, `risk`
([visual-system.md](visual-system.md)).

### Scenes for testing a belief

One for each beat of the Short in [narrative.md](narrative.md), in both formats. Give an `at` marker to everything the
narration names, so it appears when it is said. When the voice says two things about one box, give it a second line with its
own time, `"then": {"text": "ไม่ถึง 5 คน", "at": "#rule"}`: a box that says everything at once leaves the picture still for too long.

| Template | Shows | Props (`?` = optional) |
|---|---|---|
| `AskHook` | The belief, the question, a picture | `lines?`: up to 3 of `{text, tone?, at?}` (at most 2 with a picture in 9:16) · `question` · `question_at?` · `picture?` |
| `LevelGauge` | A 0-100 indicator; the pointer goes past the high level, then below the low one | `title` · `high`, `low`: `{level, name, sub?, tone?, at?}` · `belief?`: `{text, tone?, at?}` |
| `GuessCards` | Two sides to choose between, then the pass mark | `title` · `title_at?` (the question comes, and the cards take turns) · `cards`: exactly 2 of `{title, sub?, tone?, move?: "up"/"down", at?}` (`move` draws the price path) · `rule?`: `{title, text, picture?, at?, title_at?, then?}` · `source_label?` |
| `SignalBars` | After the signal against an ordinary day, and the verdict | `title` · `count?` · `bars`: 2 of `{label, value, tone?, at?}` · `unit?` (after each value, `%` when left out) · `signed?` (`false` for a count: `25 ครั้ง`, not `+25 ครั้ง`) · `level_at?` (draws the gap) · `luck?`: `{text, value, limit, unit, at?, value_at?, limit_at?}` (`unit`: what the numbers count, `คนใน 100`; `value_at` and `limit_at`: when the voice says how many did as well, and the pass mark) · `verdict?`: `{text, tone?, at?}` · `extra?`: `{text, tone?, at?, then?}` · `source_label` |
| `HundredPeople` | The 100 people who went by luck, and how many did as well | `title` · `count?` (small line under the title) · `fill?`: `{from, to}` (they walk in) · `lit?`: `{value, text, tone?, at?}` (`value` people light up; then `source_label` is required) · `say?`: `{text, tone?, at?, then?}` · `verdict?`: `{text, tone?, at?}` · `source_label?` |
| `ResultGrid` | Every market and side tried, passes standing out | `title` · `columns`: `{title, tone?}` · `rows`: `{name, sub?, results: [true, false]}` · `fill?`: `{from, to}` · `pass_at?` · `recount_at?` (counts the tries again; only with `luck`) · `pass_word?` (default `ผ่าน`) · `luck?`: `{text, tone?, at?, then?}` · `source_label` |
| `CanSay` | What the result does not say, and what it does | `cannot`, `can`: `{title, text, at?, text_at?}` (`text_at`: the text comes on its own word); `can` also takes `tone` |

```json
{"template": "SignalBars", "display_text": "ส่วนฝั่ง 30 ดูดีกว่าครับ|[#a]ขึ้นเฉลี่ย 1.17% |ปกติก็ขึ้น[#b]แค่ 0.71% |แต่อย่าเพิ่งดีใจนะ |เพราะ 100 คน|ที่ไม่ดู RSI เมื่อกี้ |[#luck]ก็มีราวๆ 17 คน|ที่ทำได้ดีเท่านี้ |[#no]เลยยังไม่ผ่าน",
 "props": {"title": "หลุด 30 แล้วซื้อ", "count": "เกิดสัญญาณ 150 ครั้ง",
  "bars": [{"label": "หลังหลุด 30", "value": 1.17, "tone": "do", "at": "#a"}, {"label": "ปกติ", "value": 0.71, "at": "#b"}],
  "luck": {"text": "ไม่ดู RSI 100 คน ทำได้เท่านี้ราว 17 คน", "value": 17, "limit": 5, "unit": "คน", "at": "#luck"},
  "verdict": {"text": "ยังไม่ผ่าน", "tone": "warn", "at": "#no"},
  "source_label": {"source": "S&P 500 รายวัน", "range": "ม.ค. 1970 – ธ.ค. 2026", "assumptions": "20 วันทำการถัดไป ไม่รวมปันผล fee และ slippage"}}}
```

### `TitleHook`

| Prop | Meaning |
|---|---|
| `opening` | `contrarian` (default), `broken_chart`, `split`, `three_line` |
| `kicker` | Small line above the headline (optional) |
| `headline` | The hook. Large |
| `emphasis` | Substring of `headline` to colour; `emphasis_tone` sets the tone (default `risk`). The whole of a number with its sign and unit (`-5%`, not `5%`), a whole English word, whole Thai letters: a part is refused. In the lively look the words get a label, and the line opens up to make room for it |

### `FlowDiagram`

| Prop | Meaning |
|---|---|
| `layout` | `row`, `column`, or `grid`; left out, `column` in 9:16 and `row` in 16:9 |
| `nodes` | `[{"id": "data", "label": "Data", "sub": "ราคา + volume"}]` |
| `edges` | `[["data", "signal"], ...]` |
| `steps` | `[{"at": "#signal", "activate": "signal", "packet": ["data", "signal"], "badge": {"text": "...", "tone": "warn"}}]` |

Each step must `activate` one node (those not told yet are dim; in the `calm` look, all the others). `packet` and `badge` are optional. A
badge stays on its node until the scene ends, or until `"until": <time>` inside the badge.

### `ChartReveal`

One chart draws one series, and may carry its indicators (`lines`). To compare two periods, draw one line and mark the change with an
annotation; to compare two results, use two scenes.

| Prop | Meaning |
|---|---|
| `chart` | `equity`, `drawdown`, `distribution`, or `bars` |
| `title` | Chart title |
| `data` | See "Chart data and source labels" |
| `source_label` | **Required**, see below |
| `series_tone` | Tone of the series (default `accent`; `risk` for a `drawdown`) |
| `lines` | Optional, `equity` only: indicator columns of the same file on the same axis, `[{"y": "ma50", "label": "MA 50", "tone": "warn"}]`. A legend names them; list the price column too when the viewer must tell it from the lines |
| `reveal` | `{"from": 0.3, "to": "end-1.0"}`: the draw-on window |
| `annotations` | `[{"at": "#drop", "x": 0.62, "text": "Drawdown −18%", "tone": "risk"}]`; `x` is 0–1 along the series. It points at the price, or at an indicator with `"on": "ma50"` (where two averages cross, the price is elsewhere). It appears at `at`, or when the curve reaches `x` if that is later. The badge finds a free spot beside its point |

### `SplitCompare`

| Prop | Meaning |
|---|---|
| `left`, `right` | `{"title": "DO", "tone": "do", "items": ["...", "..."]}` |
| `reveal` | `[{"at": 0.4, "side": "left"}, {"at": "#dont", "side": "right"}]`. Items follow their card 0.3 s apart. When the narration takes longer over them, add `"items_at": ["#a", "#b", "#c"]`, one time per item, so each appears as it is spoken |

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
| `source_label` | **Required**, whatever the number |

### `EndCard`

| Prop | Meaning |
|---|---|
| `title_lines` | Exactly 2 lines |
| `rule` | The Decision Rule, 1 line |
| `rule_title` | Optional words above the rule (default `Decision Rule`) |
| `cta` | Call to action |
| `question` | Comment prompt |
| `rule_at`, `cta_at`, `question_at` | Optional: when each arrives. Give `rule_at` the `[#marker]` of the word that says the rule; left out, they come one after another |
| `picture` | Optional. `"art:owl-ok"`, or a transparent PNG in the episode's `external/` folder. It never covers words |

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
  "display_text": "ระบบเทรดเริ่มจาก Data |แล้วกลายเป็น [#signal]Signal|ผ่าน [#risk]Risk Check |ก่อนส่ง [#exec] Execution",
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
