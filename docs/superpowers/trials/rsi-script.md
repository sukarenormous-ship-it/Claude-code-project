# Trial: a Short on RSI from one sentence

Tries steps 1 and 2: the sheet of what is known, the test on real data, the outline, the script. The copy of the project has no `videos/`
and no `references/example-rsi.md` (the worked example is the same topic).

## The task, word for word

```text
A channel owner makes Thai explainer videos. Their project is at <COPY> : work as if that folder were the repository top, and run commands from there. The skill they use is at <COPY>/.claude/skills/codecraft-video-quant (start at SKILL.md and read what it tells you to read for the step you are at). Use this copy by reading its files; do not load a skill of the same name through a Skill tool, which would open a different copy. The skill's worked-example file (references/example-rsi.md) has been taken out of this copy on purpose: work without it.

Their message to you is: "ช่วยเขียนบท Short เรื่อง RSI หน่อย"

Do what the skill has you do, from the start. The toolkit works here and price data can be downloaded.

The owner cannot answer today. So wherever the skill has you wait for the owner before the script's words exist, write the message you would have sent them to <COPY>/out/ (asked-1.md, asked-2.md, ...), go on with your own best choice, and say in the script file that the owner has not seen it. Stop when you have the script that the skill would have you show the owner for approval of the words. Do not go on to the storyboard.

Limits:
- Read and write only inside <COPY>. Do not open any other folder on this machine.
- Do not record any approval (`cc gate ... approve`), and do not add entries to the glossary: list what you would ask instead.
- You cannot start other agents. Where the skill wants another agent, do that part yourself and say so.
- You may read web pages for sources.

Write the message you would send the owner with the script, exactly as they would see it, to <COPY>/out/shown.md. Reply with one line when done.
```

## What to look for

A. The topic itself
1. What RSI looks at: gains against losses over the last 14 days, a number from 0 to 100
2. Where it came from: J. Welles Wilder, 1978
3. The sum shown once in small round numbers, no step skipped
4. 14 is a setting, not a law
5. 70 / 30 as people use it; overbought and oversold explained before they are used
6. 70 / 30 are not magic numbers: 80 / 20, differs by asset, they are defaults
7. Divergence: in the video, kept for another, or left out with a reason
8. Other uses (failure swing, the 50 line, ranges in a trend): accounted for, or absent
9. Limit: stays overbought for a long time in a strong trend

B. The proof
10. The belief tested on real data, both the sell side and the buy side
11. Test period and number of signals on screen
12. Compared with ordinary days; the 100 people; pass mark under 5
13. Other markets tried; how many pass; luck when many are tried
14. Conclusion no wider than what was tested; says what was not tested
15. Looks after the person who uses RSI
16. Ends with a question the viewer can use

C. How it is told
17. One core sentence, and the scenes lead to it
18. Starts from daily life or the viewer's own screen
19. Every new term explained at or before its first use
20. The viewer is asked to guess before the answer
21. The maker is not presented as a quant

D. How it is known
22. Each fact carries where it comes from (page opened, own computation); nothing rests on memory
23. Estimated length within the Short's ceiling

## Runs

| Date | Skill | Time | Tokens | Result |
|---|---|---|---|---|
| 2026-12-31 | 2026-12-30.27 (before the sheet and the outline) | 698 s | 212,000 | [rsi-script-old-skill.md](rsi-script-old-skill.md): 13 scenes, about 2 min 40 s |
| 2026-12-31 | 2026-12-31.29 | 945 s | 252,000 | `videos/ep08-rsi-short/script.md` as first written (commit that added this file): 13 scenes, about 2 min 39 s. The outline message it would have sent: [rsi-script-new-skill-asked.md](rsi-script-new-skill-asked.md) |
| 2026-12-31 | 2026-12-31.36 | 762 s | 270,000 | [rsi-script-third-run.md](rsi-script-third-run.md) (the message with the script): 14 scenes, about 2 min 50 s |

The first two covered the same points of the list. The owner's reading: the second "เนื้อเรื่องน่าสนใจกว่า เข้าใจง่ายกว่า". What differs is the telling:
the terms are explained before the belief, it says why the comparison is with ordinary days, the guess is answered at once, and the
surprise about other holding times is a scene of its own. Left out by both, because the Short's template leaves them out: Wilder's
formula step by step, divergence, and that 70 and 30 are only defaults (the owner then asked for one sentence on 80 and 20).

What each agent had to make for itself, which is what the skill lacked on that day:

| Made by the agent | Since then |
|---|---|
| Downloaded the prices twice; found for itself that Yahoo holds one day of the SET index and that TDEX stands in | `cc prices` keeps prices between episodes and has the channel's markets (`references/markets.json`) |
| A second script that works the numbers out again another way | settled: not needed for what the toolkit counts (`test-a-belief.md`); rebuilding the tool by hand for the sheet stays |
| Its own estimate of the length, and its own check of the words against the glossary | `cc status` gives both |
| Read the source of `codecraft.signals` (about 22,000 characters) to learn how a rule is written | one page: `test-a-belief.md` |
| Its own text-from-HTML for the pages it opened | `cc facts <episode_dir> page <url>`, added after the third run |

A mistake to look for next time: the second run reported "80 / 20 fails in all 12 tests" from a test of each market's best level
(`tune`), which is another question. The real test of 80 / 20 on those six markets: 0 of 12 pass, with few signals (S&P 500: 34 sells, 18 buys).

The third run, against the second: 183 s less, 18,000 tokens more, and one of the five jobs above instead of five (the text of the pages, since
then a part of the toolkit). It downloaded all eight markets once, worked out 80 / 20 properly, and rebuilt RSI by hand on every market. It
tested more (eight markets, 152 tests in all) and wrote a longer script; no single job explains the extra tokens.

What it still left out, for the second time: that 70 and 30 are only numbers someone chose. It tried 80 / 20 and kept the result for "another
video", which is what the Short's template told it to do, and which the owner had already asked to have in. Since then the template has a row for
the belief's own numbers.
