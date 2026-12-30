# Narrative structure and format presets

Read at Gate 1 (brief) and Gate 2 (storyboard).

## Format presets

| ID | Format | Runtime and grid | Structure |
|---|---|---|---|
| `T-Q1` | Short explainer | 45–60 s · `1080×1920 @ 30 fps` | Contrarian Hook (3 s) → Flow + Case → Gain vs Trade-off → `DO / DON'T` → CTA |
| `T-Q2` | 5-minute deep-dive | 4–6 min · `1920×1080 @ 30 fps` | Hook (15–20 s) → **3 Acts** (each: Hook → Mechanism / Chart → Trade-off → Rule) → Summary + End Card |

## Five-beat pattern

One pass per Short. One pass per act in a 5-minute video. Timings are for a 45 s Short.

| Beat | Time | Content | Usual template |
|---|---|---|---|
| 1. Contrarian Hook | 0–3 s | Bust a misconception at once, e.g. *"Backtest กำไรสวย ≠ เทรดจริงได้กำไร"* | `TitleHook` |
| 2. Mechanism + concrete case | 3–15 s | Progressive flow, e.g. `Data → Signal → Risk Check → Execution` | `FlowDiagram`, `ChartReveal` |
| 3. Gain vs trade-off | 15–28 s | Pair every real benefit with its real cost, e.g. less emotion vs overfitting / slippage | `ChartReveal`, `MetricCallout` |
| 4. Decision Rule | 28–38 s | Crisp `DO / DON'T` on when to use and when to avoid | `SplitCompare` |
| 5. Next step / CTA | 38–45 s | Deep-dive question, or a tool / method comparison prompt | `EndCard` |

## Openings

Confirm the choice with the user at Gate 3. Set it in `TitleHook.props.opening`.

| Value | Opening |
|---|---|
| `contrarian` *(default)* | Large keyword hook on frame 0 |
| `broken_chart` | Sharp equity-drop anomaly |
| `split` | A vs B split |
| `three_line` | Mid-case / 3-line logic |

## Script pacing

- A 45–60 s Short holds about 150–200 Thai syllables of narration.
- Thai narration runs at about 3–4 syllables per second. A 5-minute video is about
  650–800 Thai words.
- Treat this as a drafting budget only. Real scene durations come from the generated WAVs
  (`cc tts`), never from an estimate.
- Write speech, not prose. Read each line aloud: join sentences with spoken connectors
  (เนี่ย, ก็, แหละ, เลย, นะครับ / นะคะ), as if telling a friend.
- In `tts_text`, put a space only where a speaker would breathe. Every space becomes a pause;
  spacing by subtitle phrase makes the voice sound read out.
- Keep English terms in English letters (`noise`, not `นอยส์`) so they get an English accent.
- Do not end a scene on a short key word. Put one or two light words after it, or the voice may
  swallow it: `กฎที่แค่โชคดีด้วยเหมือนกัน`, not `กฎที่แค่โชคดี`.
- Give a short Thai gloss the first time an English Quant term appears.

## Claims the viewer can trust

Checked at Gate 2 by `cc facts` and a reviewer ([fact-check.md](fact-check.md)). Write to these from the first draft:

- The condition that makes a number true sits in the same scene as the number, spoken or on screen.
- Every return states its period (`ใน 500 วัน`, `ต่อปี`). A bare percentage is heard as "per year".
- When the mean and the median have different signs, or most cases lose, say both.
- A chart of one example is labelled as one example.
- "Passed the test" is never worded as "proven"; say what passing does not show.
- Give the cause the data or code shows, not the one that sounds familiar.
