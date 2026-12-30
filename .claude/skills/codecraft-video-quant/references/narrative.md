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
  swallow it: `กลยุทธ์ที่แค่โชคดีด้วยเหมือนกัน`, not `กลยุทธ์ที่แค่โชคดี`.

## Words the channel uses

The channel's words are settled in [glossary.json](glossary.json); a project adds its own in
`videos/glossary.json`. `cc facts` stops on a word the glossary rules out and on an English term it
does not hold.

- A technical term stays in English, as people in the field say it (`out-of-sample`, `equity curve`,
  `fee`). Never translate one into Thai and never coin a Thai word for one: the translation is longer,
  and the viewer cannot search for it.
- Say what the term means in plain Thai the first time it is spoken, in the same scene
  (`out-of-sample คือข้อมูลใหม่ที่ไม่ได้ใช้ตอนเลือก`). After that, use the term alone.
- An everyday Thai word that people in the field also use stays Thai (`กำไร`, `ขาดทุน`, `กลยุทธ์`).
- A term the glossary does not hold: search how Thai sources write it, show the user the choices and
  those sources at Gate 2, and add the entry (`use`, `means`, `avoid`, `approved` with the user's
  words and the date) only after their yes. One decision per term; it then holds for every episode.
- Keep it to three or four new terms in a 60 s script. More than that, and a general viewer is lost.
  A term said once and never used again is not worth teaching: cut it.

## Thai that a Thai would say

The ideas come from English sources. A sentence carried over word for word is the commonest fault in
these scripts, and no program catches it.

- Start from the idea, not from the English sentence. Ask: how would a Thai trader tell this to a
  friend over coffee? Write that. Then check it still says what the data says.
- Things do not act like people in Thai. A strategy does not "memorise noise" (`จำความบังเอิญ`), a
  backtest does not "lie": say what happened (`แค่บังเอิญเข้ากับราคาช่วงนั้นพอดี`).
- English idioms do not travel: `harder to fool` → `มั่นใจได้มากขึ้นหน่อย`, not `โดนหลอกยากขึ้น`;
  `no better than a coin flip` → `พอๆ กับเดาสุ่ม`.
- One word, one meaning inside a scene. `แบบ` as "variant", as "kind" and in `แบบนี้แหละ` in one
  sentence loses the listener.
- Keep the verb and its ending together (`ไป...มา`, `เอา...ไป`); no clause wedged between them.
- Read every line aloud before Gate 2. If you would not say it, the viewer will not follow it.
- When the user calls a phrase unnatural, record it: add the phrase to `avoid` under what the channel
  says instead in [glossary.json](glossary.json), so `cc facts` stops it next time.

## Claims the viewer can trust

Checked at Gate 2 by `cc facts` and a reviewer ([fact-check.md](fact-check.md)). Write to these from the first draft:

- The condition that makes a number true sits in the same scene as the number, spoken or on screen.
- Every return states its period (`ใน 500 วัน`, `ต่อปี`). A bare percentage is heard as "per year".
- When the mean and the median have different signs, or most cases lose, say both.
- A chart of one example is labelled as one example.
- "Passed the test" is never worded as "proven"; say what passing does not show.
- Give the cause the data or code shows, not the one that sounds familiar.
