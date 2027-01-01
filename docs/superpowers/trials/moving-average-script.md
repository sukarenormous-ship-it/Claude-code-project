# Would a new writer give the owner the script they want? (2026-12-31)

The owner's question: `ตอนนี้ ถ้าผมให้ AI สร้างบทใหม่ จะได้แบบที่ผมต้องการหรือยัง`. One fresh agent, one run, skill `2026-12-31.43`.

**The task, word for word:** `ช่วยเขียนบท Short เรื่อง moving average หน่อย เอาแค่บทนะ` (with the owner away: finish the script step without waiting for the yes to the outline).

**Looked for:** opens with something the viewer has seen or heard · the principle told step by step inside the story, as in the RSI Short · a guess
before the answer · real prices, compared and checked for luck · two good points and two cautions at most, each in its scene · sounds like a friend, no
claim to be a quant · English terms kept · under 3 minutes · nothing in the conclusion that was not shown.

| | First draft | After the fresh reader's report |
|---|---|---|
| Script | [script-first-draft.md](moving-average/script-first-draft.md) | [script.md](moving-average/script.md) |
| Length | 169 s | 170 s |
| The reader can say back how the line is worked out | every step | every step |
| The reader's one sentence is the core | yes | yes |
| Lines not understood, or understood wrongly | why following the line made less money (s08) · "not passed" heard as "does not help" (s11) · 100 days fails, then "it saves you" (s12, s13) · "it makes sense" with no reason given (s04) | none of those four |
| Still there | | the pass mark (`ไม่ถึง 5 คน`) needs a second thought · "holding made more in 7 of 8" is first heard in the conclusion · three scenes of passed and not passed in a row (s10 to s12) · much small text in the table (s11) |

- The numbers: counted a third time with separate code. Money, deepest fall and number of trades are the same in all 8 markets. Shares of luck made by another
  method (stays shuffled, not slid) agree on every verdict but two close ones: AOT (3.8 and 5.9 of 100) and the 250-day line (0.5 and 5.1).
- The same reader's questions put to the approved RSI Short gave the same stumble at the pass mark. It is the channel's wording, not this writer's.
- The writer could not start a fresh reader itself, so the first draft had skipped that step; the report was handed to it raw, with no hints. **The step is what
  turned the draft into a script: a script shown without it is not finished.**
- Told by the writer about the guide: the preset table still sent a tested belief to a `DO / DON'T` scene (fixed in `.45`); `codecraft.signals` has no money at the
  end and no deepest fall, so it wrote its own ([gen_ma.py](../../../videos/ep12-moving-average/data/gen_ma.py)): move it into the skill when a second episode needs it.
- Cost: 19 minutes to the first draft, 7 more for the second; about 260,000 tokens for the writer, 160,000 for its two readers.

Not measured: a second run, a topic with no prices to test, whether the owner likes it. The data scripts and their results moved to the episode with the approved script.

## What the owner said, and the rewrite

`อธิบายดี แต่ไม่ได้กระชับมาก และไม่รู้ว่าเอามาใช้ยังไง เหมือนไม่บอกข้อดีข้อเสียเลย บรรยายน้ำท่วมทุ่ง จนรู้สึกไม่อยากจะใช้เครื่องมือนี้เลย`. So the checks above measured
whether a listener followed the script, not whether it was the script the owner wants. Beside the two approved scripts:

| | RSI (ep08) | linear regression 1 (ep09) | moving average, `script.md` |
|---|---|---|---|
| Questions asked | one | one | two (money, deepest fall), each tested for luck, then other markets, then other lengths |
| Answers | all one way | all one way | no, yes, some, no, then both |
| The everyday example | the exam, for luck only | the drink shop, to the end | travel time, two scenes, then dropped |
| The drawback | | follows from the principle just taught (squares) | a result, its cause only in small text |
| "How it is used", "the good", "the bad" said aloud | no (it tests a formula everyone knows) | use and drawback, yes | no |

The short version ([script.md](../../../videos/ep12-moving-average/script.md) of the episode) puts those right: one cause (an average is slow) gives both the good and the bad, the shop runs through, about 145 s.
Two new listeners read it on the way; the second could say how to use it, its good and its bad, and answered `อยากลอง`. Their stumbles are put right in the file;
nobody has read those last lines fresh. Whether the owner wants it is not known yet, and the guide is not changed until they say so.

The owner on the short version: `ผมว่าดีขึ้น แต่ moving average มีหลายแบบ ทั้ง simple, Exponential หรืออื่นๆ`. The first draft had the kinds in its sheet and only `EMA` in small text on screen;
the short version had lost even that, and never said which kind it tested. Scene 10 now tells both, where the story asks for them (the line is slow, so there is a quicker kind).
Counted twice: with a 200-day exponential line all 8 markets sell more often than with the simple one, and only 2 of 8 (Nasdaq 100, Nikkei 225) end with more money.
A lesson for the outline: "the kinds it comes in" is part of what is told, or the outline says why not.

The start-of-session hook prints the notebook to every agent, a "fresh" reader too: the last one said that it had seen the owner's words on this script before reading. Its
stumbles stand; its liking for the tool is worth less. A reader's order should not be answered by an agent that has seen the notebook.

## The yes, and what went into the guide (2026-12-31)

`ผมว่ามัน perfect เลยสำหรับ moving average แบบ short`, and `จริงๆ ทีมเราควรเขียนได้แบบนี้ เพราะถ้ามองดีๆ มันคือ core content และสอดคล้องไปกับ RSI และ linear regression`. The script is
now episode 12. The guide (`2026-12-31.47`) holds the way of telling as "the core content" in `references/narrative.md`, with the script scene by scene in `references/example-tool.md`.
