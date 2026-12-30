# Narrative structure and format presets

Read at step 1 (topic) and step 2 (script).

## Contents

[Format presets](#format-presets) · [Testing a belief: the channel's own story](#testing-a-belief-the-channels-own-story) · [Length](#length) · [Five-beat pattern](#five-beat-pattern) · [Openings](#openings) · [Script pacing](#script-pacing) · [Words the channel uses](#words-the-channel-uses) · [Talk like a kind teacher](#talk-like-a-kind-teacher) · [Thai that a Thai would say](#thai-that-a-thai-would-say) · [Claims the viewer can trust](#claims-the-viewer-can-trust)

## Format presets

| ID | Format | Runtime and grid | Structure |
|---|---|---|---|
| `T-Q1` | Short explainer | 45–70 s for one idea, over two minutes for a tested belief with two sides ([Length](#length)) · `1080×1920 @ 30 fps` | Contrarian Hook (3 s) → Flow + Case → Gain vs Trade-off → `DO / DON'T` → CTA |
| `T-Q2` | Long deep-dive | 2.5–6 min · `1920×1080 @ 30 fps` | Hook (15–20 s) → **3 Acts** (each: Hook → Mechanism / Chart → Trade-off → Rule) → Summary + End Card |

## Testing a belief: the channel's own story

Use this whenever the topic is something people already believe or trade on (an indicator, a famous
number, a saying). Full scripts in both lengths: [example-rsi.md](example-rsi.md). For a topic with
nothing to test (how a system works, what a term means), use the five-beat pattern below. A term people trust (`Sharpe ratio เกิน 2 คือดี`) is
both: explain it in one scene, then test the belief about it. For a belief,
this story replaces the preset's structure: no `DO / DON'T` scene is needed.

1. **Open with the belief**, in the words people use. Not with a definition.
2. **One question carries the whole video**, asked in the first scene and answered in the last.
3. **Teach the belief fairly first**: how people really use it and why it sounds right. Then test it.
4. **Turn the story with two real pictures**: one where it worked perfectly, one where it failed. Say that
   both were picked. That is why every case has to be counted.
5. **Give the pass mark before the result**, and never a result without what it is compared with.
6. **Ask the viewer's objection for them** (`งั้นหาเลขเฉพาะตัวเลยสิ`) and test that too.
7. **Conclude no more than the evidence**: `ยังไม่เห็นหลักฐาน`, not `ใช้ไม่ได้`. Leave a question the viewer can
   use on the next claim they hear.
8. **A belief with two sides gets both sides tested and told** (buy and sell, up and down). If only one
   was tested, say so in the scene. The two sides often come out differently, and that is the story. In a Short the second side of a buy-only belief
   (golden cross, then death cross) gets one short scene, or its own video and a line on screen.

**Show the thinking, never claim the title.** The channel does not present its maker as a quant: no `คำถามของ quant`,
`quant อย่างเรา`, `ปิดแบบ quant`, in speech, on screen, or in the title, description and tags. Viewers may conclude it
themselves from how the video tests things. The speaker says `ผม` (the user's choice, 2026-12-30; a female voice says `เรา`) and talks to the viewer (`อย่าดูทีละภาพครับ`). The word itself is
fine when the topic is the field or other people (`กองทุน quant`).

**The test period is always on screen.** Every scene that shows a result from real data shows the market, the
first and last month of the data, and the holding period: `S&P 500 รายวัน · ม.ค. 1970 – ธ.ค. 2026 · 20 วันถัดไป`. It
need not be spoken. When several markets have different starts, show each start. An example chart shows its own
window and says it was picked. If other settings you tried gave a different result, say so on screen too.

**Saying a p value.** What is counted: the same number of trades with the same gaps between them, moved together to
other days (`others` in the result, 14,344 for the S&P 500), and how often their AVERAGE is as good. Say it as people who do not use
the signal, set up once (`ผมเลยสมมติคนขึ้นมา 100 คน ซื้อขายกี่ครั้งก็เท่ากัน แค่เลือกวันโดยไม่ดู RSI`), then counted: `แต่อย่าเพิ่งดีใจนะ เพราะ 100 คนที่ไม่ดู
RSI เมื่อกี้ ก็มีราวๆ 17 คนที่ทำได้ดีเท่านี้ ผมตั้งไว้ว่าต้องไม่ถึง 5 ก็เลยยังไม่ผ่าน`. Counts, because a second % beside a return sounds like a profit. Not these:
- `ช่วงอื่นทุก 100 ช่วง ก็มี 17 ช่วงที่ได้ดีเท่านี้`: heard as single 20-day periods, and of those about half do this well, not 17 in 100.
- `RSI ทุก 100 คน`: the ear joins `RSI` and the number. Put the number before the name: `ใน 100 คนที่ไม่ดู RSI`.
- `สุ่ม 100 รอบ`, `ซื้อมั่วๆ`: nothing is random, and it is not 100. Readers keep suggesting these words, because they are easy; they are still wrong.
- `โอกาสบังเอิญ 17%`: the viewer hears that the other 83% is real.

For the same reason ask which side `ได้ผลกว่า`, not `แม่นกว่า`, when the measure is the average return.
Do not ask `มีใครเคยพิสูจน์ไหม` when published tests exist; ask `จริงไหม`.

Run a data script from the episode's `data/` with the toolkit on its path: `PYTHONPATH="${CLAUDE_SKILL_DIR}/scripts" python3 gen_x.py` (an absolute path).
`codecraft.signals` runs all of this: `test_all` (every rule on every market, with the count), `other_days` and `tune` (the two objections
viewers raise next). Its first lines show how.

Fix the rule, the period and the pass mark before looking at any result, and count every variant tried:
the video states how many tests were run and how many would pass by luck. The voice gives the tests planned
beforehand, and the screen says what they share (`ถือ 20 วันเหมือนกันทุกรอบ`); a pass found afterwards was told in its own scene, and the full count goes in the description. Choose the holding period from how
long the signal is meant to last (20 trading days for a fast one such as RSI; about 250 for a slow one such as a 50/200-day cross), and say it.
Days are trading days: 250 is a year for a stock index, 8 months for Bitcoin. For a rule with an exit (buy here, sell there) mark every day it is in the
market with `S.between(buy, sell)` and test one day at a time (`days=1`). `after` judges the average and, as `up_p`, how often the price rose: when the two
disagree, the viewer hears both. `others_as_good_of_100` is rounded: a test that passes with 4.6 shows 5, so say `ไม่ถึง 5 คน` there. A reason needs its ordinary day too: "the cross comes late" says nothing until you know how late any other day is. A result that passes is told
as plainly as one that fails. When the data does not support the angle you started with, change the angle.

**A Short is not the long video cut down.** It takes one belief and one test:

| | Long | Short |
|---|---|---|
| Spine | belief → origin → how people use it → the turn → test → objection → conclusion | belief → why people believe it → **the viewer guesses** → answer → "what about others?" → conclusion → question |
| Ways of using it | all the common ones | one |
| Origin and formula | told | one sentence |
| Numbers spoken | one comparison a scene | one comparison a side, plus the chance figure when it decides the result |
| The turn (two pictures) | yes | left out; the guess does its job |
| Pass mark | spoken in its own scene | spoken just before the guess |
| Ending | three questions, then the comment question | one question spoken; the comment question on the end card |

The guess is the heart of the Short: ask it just before the answer, and make both answers believable.
What does not fit becomes another Short.

### Fill-in template

Short:

| Beat | Fill in |
|---|---|
| 1. Belief | what people say, in their words; the question; an offer to go and look together |
| 2. Why believed | the term in one breath (what it looks at, what high and low mean), why the belief makes sense. Grant that it does |
| 3. The test | the data, since when, what is watched, for how long |
| 3a. Luck | why one good number is not enough, with something from daily life (many people tossing coins); then the 100 people and the pass mark |
| 3b. Guess | its own short scene, after a pause: two answers, both believable |
| 4. Answer, side one | the verdict first in plain words, then the number, then the same thing on ordinary days |
| 5. Answer, side two | the verdict, the number, then how many of the 100 did as well |
| 6. Others | how many markets, how many tries, how many passed, how many luck alone would pass (go back to the coins) |
| 7. Conclusion, question | reassure the person who uses it; no more than the evidence; one or two questions they can keep |

One picture cannot stay alive for 20 s of speech, so the set-up is several scenes. The words for all of these: the Short in [example-rsi.md](example-rsi.md). How the 100 people are counted stays as it is there, because other words were untrue;
the comparison from daily life should be the topic's own (coins, guessing an exam, grades).

Long: opening (belief, question) → part 1 origin (where from, what it measures, the number is a setting) →
part 2 use (how people really use it, then the turn) → part 3 test (pass mark, each result, the total, the
objection) → close (what can be said, three questions).

The template is the minimum for a belief that can be tested, not a form every topic must fit. Judging the fit
is your job:

- Before writing, ask of each beat: does this topic have it, and does the viewer need it here? Then ask what this
  topic needs that the template lacks (a formula, a risk, a story, who should not use it) and add it.
- A beat that does not fit is changed or replaced, not filled with empty words. A topic with nothing to test takes
  another structure altogether.
- At step 2 tell the user what you changed from the template and why, in a line or two.
- The table names ideas, on purpose without sentences: a sentence with gaps in it gets filled in, and sounds filled in. Tell it ([Talk like a kind teacher](#talk-like-a-kind-teacher)).

## Length

A complete story comes before the target time. When a script needs a little more to make sense (a condition,
the other side, the reason a viewer would ask for), do not cut it to hit the number: propose the extra time to
the user, saying how many seconds and what they buy, and show the shorter version's gap. The user decides.
The user's rule (2026-12-30): a complete piece comes before the number of seconds. When something must go, drop a whole idea; never squeeze the
words, because dropped `ถ้า`, `ก็`, `มัน` is what makes a script sound read out. Cut repetition first. A belief with two sides, told kindly, takes over two minutes (the RSI Short in the
example does); 45 to 70 s is for a topic with one idea. YouTube takes a vertical video of up to 3 minutes as a Short, so stay under 170 s. When the
user has set a hard limit, keep to it and tell them what was left out.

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

For the five-beat pattern (a tested belief opens with `AskHook`). Say in `script.md` which one you chose. Set it in `TitleHook.props.opening`.

| Value | Opening |
|---|---|
| `contrarian` *(default)* | Large keyword hook on frame 0 |
| `broken_chart` | Sharp equity-drop anomaly |
| `split` | A vs B split |
| `three_line` | Mid-case / 3-line logic |

## Script pacing

- The channel's `local` voice says about 13.8 characters of Thai a second (letters, vowels, tone marks and single spaces counted), measured on the
  12 scenes of the RSI Short: from 11.7 in a scene full of numbers to 16.3. Add 0.55 s a scene. Two minutes hold about 1,600 characters. Another voice may differ.
- Thai narration runs at about 3–4 syllables per second. A 5-minute video is about
  650–800 Thai words.
- Treat this as a drafting budget only. Real scene durations come from the generated WAVs
  (`cc tts`), never from an estimate.
- Put a space only where a speaker would breathe: every space becomes a pause. A subtitle break inside a breath is a `|` with no
  space beside it (`เพราะ 100 คน|ที่ไม่ดู RSI เมื่อกี้ |ก็มีราวๆ 17 คน`: one pause).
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
  those sources at step 2, and add the entry (`use`, `means`, `avoid`, `approved` with the user's
  words and the date) only after their yes. One decision per term; it then holds for every episode.
- There is no limit on how many terms stay in English. The only test is which wording the viewer
  understands better: when the English term is clearer, use it.

## Talk like a kind teacher

What the user asked for (2026-12-30): the way Thai people really talk, from someone kind who wants you to understand. The first RSI script was polished
three times and still sounded like a table read aloud, because it was written as one. So do not polish: **write down the facts of one scene,
close them, and tell a friend who has just started, aloud. Write what your mouth said.** Then open the facts and check every number and condition.

A told line has these; a line without them was written, not told:

| | Told | Written |
|---|---|---|
| Answer first, then the number | ขายไปก็ไม่ได้ช่วยอะไร ผ่านไป 20 วัน ราคายังขึ้นต่อเฉลี่ย 0.78% | ข้าม 70 แล้ว อีก 20 วันเฉลี่ยบวก 0.78% ช่วงทั่วไปบวก 0.71% |
| The small words are there (`มัน`, `ก็`, `ถ้า`, `พอ`, `แล้ว`, `เลย`) | ซึ่งปกติผ่านไป 20 วัน มันก็ขึ้นเฉลี่ย 0.71% อยู่แล้ว | ช่วงทั่วไปบวก 0.71% |
| At most three new things in one breath | ผมเลยสมมติคนขึ้นมา 100 คน / ซื้อขายกี่ครั้งก็เท่ากัน / แค่เลือกวันโดยไม่ดู RSI | แล้วเทียบกับคนสมมติ 100 คนที่ไม่ดู RSI ซื้อขายบ่อยเท่ากัน แค่คนละวัน ถ้ามีไม่ถึง 5 คน... |
| Words people use | ปกติ, ฟลุก, รอบ, ขึ้นเฉลี่ย, หลุด 30 | ช่วงทั่วไป, บังเอิญผ่าน, แบบ, เฉลี่ยบวก, คนสมมติ |
| Somebody is spoken to, every scene or two | อย่าเพิ่งดีใจนะ / จำเรื่องโยนเหรียญได้ไหมครับ | nothing but statements |

Kindness is in what is explained, not in more `ครับ`:

- The hardest idea gets something from daily life first (`เหมือนให้คนเยอะๆ มาโยนเหรียญ`, `เหมือนเปลี่ยนกติกาหลังรู้ผลแล้ว`), and a later scene goes back to it.
- Say why the belief makes sense before testing it, and look after the person who holds it: `ใครใช้ RSI อยู่ ไม่ต้องตกใจนะครับ`.
- Doubt your own good result aloud: `แต่ผมยังไม่กล้าเชื่อนะครับ`.
- Leave out `ไม่ยากเลย`, `ง่ายๆ`: the viewer who is lost there feels slow. About one `ครับ` a scene is enough.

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
- When the user calls a phrase unnatural, record it: a word or term goes to `avoid` in [glossary.json](glossary.json), so `cc facts`
  stops it next time; a sentence goes into the table below.

### The second pass

Asking for natural Thai while writing does not remove translated Thai; reading the draft again as a separate task does. So before the
user sees a script (a translated article too):

1. Give the Thai lines alone, numbered, to an agent with a fresh context: no English, no sources, nothing about what you meant. Its
   whole prompt is:

   > คุณเป็นคนไทยที่กำลังฟังคลิปนี้ครั้งแรก ไม่ใช่ผู้เชี่ยวชาญ ไม่ต้องเปิดไฟล์หรือค้นอะไร อ่านทีละบรรทัดตามลำดับ รอบเดียว แล้วตอบเป็นตาราง
   > ทุกบรรทัด: (ก) เข้าใจว่าบรรทัดนี้บอกอะไร พูดด้วยคำของตัวเอง ถ้าไม่เข้าใจให้บอกว่าตรงไหน (ข) ท่อนไหนที่คนไทยไม่พูดแบบนี้เวลาคุยกัน
   > ยกท่อนนั้นมา และบอกว่าคุณจะพูดว่าอะไร ถ้าไม่มีให้เขียนว่า "ไม่มี" อย่าหาเรื่องแก้เพื่อให้มีคำตอบ
   > ท้ายตารางตอบสั้นๆ: คนพูดฟังเป็นคนแบบไหน และมีตรงไหนที่ฟังเหมือนอ่านให้ฟัง ดูถูกคนฟัง หรือเยิ่นเย้อบ้าง

   For an article, `ฟังคลิป` becomes `อ่านบทความ` and `พูดแบบนี้เวลาคุยกัน` becomes `เขียนแบบนี้`.
2. Compare (ก) with what the line is meant to say. A line understood wrongly comes first, however smooth it is.
3. Rewrite with the source and the data open. Never paste a suggestion in unchecked: `ถึงจะเชื่อว่าไม่ฟลุก` was smooth, and wrong,
   because passing a test is not proof. For a line that says how something was counted, work out from the data the number its words
   literally describe; when that is not the number in the line, the line is wrong. Do this before the user
   settles the words (`cc facts` comes later, at step 3): once, a sentence was approved first and found wrong after.
4. When the reader stumbles on more than a few lines, or hears someone reading, do not patch the lines: a patched script passed this step and the user still heard
   "คำพูดมันยังแปลกๆ". Give a fresh agent the facts alone, without your lines, have it tell them to a friend, and write from that.
5. Send only the lines you rewrote for being misunderstood to one more fresh reader. Then stop: show the user the script and what is
   still open. The user decides; an AI reader is not a Thai viewer.

With no way to start a fresh agent, read the Thai alone, aloud, yourself, and tell the user that it was you.

Lines the user has settled. Read them before writing; they show the voice better than rules do:

| Before | After | Why |
|---|---|---|
| ช่วงที่ผ่านมา ปกติใช้ 14 วัน ฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน | ช่วง 14 วันที่ผ่านมา ฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน | a clause wedged into the sentence |
| ข้าม 70 แล้ว อีก 20 วันเฉลี่ยบวก 0.78% ช่วงทั่วไปบวก 0.71% แทบไม่ต่างกัน ขายไปก็ไม่ได้เปรียบ | ขายไปก็ไม่ได้ช่วยอะไรครับ ผ่านไป 20 วัน ราคายังขึ้นต่อเฉลี่ย 0.78% ซึ่งปกติผ่านไป 20 วัน มันก็ขึ้นเฉลี่ย 0.71% อยู่แล้ว แทบไม่ต่างกันเลย | the answer first; `ช่วงทั่วไป`, `ได้เปรียบ` are report words |
| แต่เราลองเพิ่มทีหลัง เลยยังสรุปไม่ได้ | แต่ผมยังไม่กล้าเชื่อนะ เพราะมาลองตอนที่รู้แล้วว่า 20 วันไม่ผ่าน อาจจะดีจริงหรือฟลุกก็ได้ ต้องไปลองกับข้อมูลใหม่ก่อน | the reason was missing; `ลองไปเรื่อยๆ เดี๋ยวก็เจออันที่ผ่าน` said it was luck, which nobody knows |
| ตัวละสองฝั่ง | ลองทั้ง 70 ทั้ง 30 | `ฝั่ง` already meant something else |
| 70 กับ 30 ยังไม่ใช่คำสั่งซื้อขาย | ไม่ใช่ว่าเห็น 70 แล้วต้องขาย เห็น 30 แล้วต้องซื้อ | `คำสั่งซื้อขาย` is an order in a trading app |

## Claims the viewer can trust

Checked at step 3 by `cc facts` and a reviewer ([fact-check.md](fact-check.md)). Write to these from the first draft:

- The condition that makes a number true sits in the same scene as the number, spoken or on screen.
- Every return states its period (`ใน 500 วัน`, `ต่อปี`). A bare percentage is heard as "per year".
- When the mean and the median have different signs, or most cases lose, say both.
- A chart of one example is labelled as one example.
- "Passed the test" is never worded as "proven"; say what passing does not show.
- Give the cause the data or code shows, not the one that sounds familiar.
