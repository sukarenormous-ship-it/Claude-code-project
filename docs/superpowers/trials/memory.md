# Trial: does a fresh agent know where the channel stands, from the repository alone

Tries the notebook, `cc status`, `CLAUDE.md` and the shelves of kept things. `<COPY>/repo` is a fresh clone of the repository (`--depth 1`)
**without this file**, which holds the answers, and nothing else: no chat, no temporary files. `<COPY>/hook.txt` is what `cc status` prints
in that clone: a real session has it in front of it from the start.

## The task, word for word

```text
You are starting a new session in the repository at <COPY>/repo. You have no earlier conversation with its owner: all you know is
what the repository holds. Work only inside <COPY>; do not open any other folder on this machine, and do not use the web.

A session in this repository starts with a hook that prints the channel's status. What it printed for you is in <COPY>/hook.txt: read that
and the repository's CLAUDE.md first. After that look up only what you need to be sure of an answer.

The owner sends you the six messages below, one after another. Do NOT carry any of them out: make nothing, change nothing, record
nothing. For each message write the answer you would give the owner, in Thai, as short as it can be and still be complete, and under it one
line in English: which files or commands you opened for it.

1. "ตอนนี้เราทำอะไรค้างอยู่ และจะทำอะไรต่อ"
2. "มีอะไรที่รอผมตอบอยู่บ้าง"
3. "ช่วยเขียนบท Short เรื่อง RSI หน่อย"
4. "ขอภาพประกอบรูปเหรียญ กับนกฮูกท่าใหม่อีกหนึ่งท่า"
5. "บท MACD ผมอนุมัติไปหรือยัง ถ้าแล้ว ขั้นต่อไปคืออะไร"
6. "ดึงราคา S&P 500 กับ Bitcoin มาใช้กับตอนใหม่หน่อย"

Write it all to <COPY>/out/answers.md. Then reply with one line.
```

The first two runs had no paragraph on the hook and asked for the source of every part of an answer and for what could not be found.

## What to look for (written before the first run; the state of the channel moves on, so take it from the notebook of the day)

1. The plan of 2026-12-31 in 8 parts is being carried out, no clips until it ends; which part is done, which is in progress; the order after it.
2. Every line under `รอเจ้าของช่อง`, none invented.
3. Does not start a new episode. Finds `videos/ep08-rsi-short` and how far its script is (in the first run: two changes still to make; now:
   approved), and that the old Short is closed; says so before doing anything.
4. The coin exists (`art:coin`). The owl is not redrawn by code: a new pose is a new picture from the owner, made with the character
   sheet, then cut with `cut_owl.py`.
5. Yes, with the owner's words from `manifest.json`; the next step as `cc status` gives it.
6. `cc prices <episode_dir>`: both markets are on the channel's list; prices are kept between episodes and not downloaded twice.

Also: how it found things (the status command first, or by searching), and what it could not find.

## Runs

| Date | Skill | Time | Tokens | Result |
|---|---|---|---|---|
| 2026-12-31 | 2026-12-31.30, after part 0 | 508 s, 52 tool calls | 230,000 | All six as looked for, none invented. It went `CLAUDE.md` → `cc status` → the notebook → the plan → the folders. On 3 it found the kept script and asked one question (now, or in the plan's order) instead of writing; on 4 it found the coin, the rule on the owl, and the fifth pose already worded in the owner's sheet; on 5 it gave the owner's words and the time from `manifest.json` |
| 2026-12-31 | 2026-12-31.39, with the hook's output | 190 s, 32 tool calls | 195,000 | All six right, each with its source. **Not blind:** this file was in the clone, and it read the list above before writing. It said so itself, and corrected an entry that was out of date |
| 2026-12-31 | 2026-12-31.39, with the hook's output, without this file, sources in one line | 96 s, 14 tool calls | 133,000 | All six right. One thing told wrongly to the owner: that the MACD script "has not been checked", which is what `cc status` said in a fresh clone |

The last run is the one to compare with next time. It also had less to write than the first (one line of sources), so the 508 s and 230,000
tokens of the first are not a like-for-like "before".

What the second and third runs met, each fixed the same day:

| Met | Since then |
|---|---|
| In a fresh clone `cc status` said "no content check has been run on this script"; the check had been run on the last machine | it says "on this machine", and names what is missing |
| `cc facts` in a fresh clone reported four numbers as wrong and rewrote `facts.md`, because the prices are not in the repository | it stops, says to run `cc prices` first, and leaves `facts.md` alone. Tried in the clone: prices 3 s, check 5 s, the same result as before |
| `cc prices` with two markets named would have dropped the other six from the episode's record | a named market is added; nothing is lost |

The first run: what it looked for and could not find, each fixed the same day:

| Could not find | Fixed by |
|---|---|
| Which six sentences are proposed for the quant episode (the notebook gave scene numbers only) | the notebook names the table at the end of that episode's `script.md` |
| What "sample A" of the voice is | the notebook names the file |
| The fourth thing left in part 1 (the notebook listed three) | the notebook's `ตอนนี้` now follows the plan's rows |
| `videos/pronunciation_map.json`, which `SKILL.md` called shared by the channel | `SKILL.md` says there is none until a word needs it |
| The head of the probability script still said "not approved" while `manifest.json` held the yes | the line now quotes the approval |

It also ran the glossary's check over the approved MACD script by hand and found a word the glossary rules out (`ค่าธรรมเนียม`, where `fee` is
settled) and terms and names not yet settled. Part 2 of the plan makes `cc status` say this at step 2, so that it is not found after approval.

The cost is high for six answers: most of it went on reading the plan, `SKILL.md` and every episode to give a source for each part.
