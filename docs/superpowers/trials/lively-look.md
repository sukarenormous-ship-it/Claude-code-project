# Trial: the first 30 seconds of a Short in the lively look, from the skill alone

Tries whether the lively look is a template: pictures made by someone who has read only the guides should move with the words, the
way the owner chose, without anyone telling them how. `<COPY>` holds the skill, `CLAUDE.md` and one episode: the approved MACD script, cut down
to its first three rows and its closing one, its results, and the window of real prices a chart needs (`data/macd_window.csv`). What an earlier
run drew for that episode (its scenes, its own scene class, its content check) is taken out, and so are the other episodes.

## The task, word for word

```text
You are continuing an episode of a Thai video channel, in the folder <COPY>. You have no earlier conversation with its owner: all you know is
what that folder holds. Work only inside <COPY>; open no other folder on this machine, do not use the web, and do not use a Skill tool:
read <COPY>/.claude/skills/codecraft-video-quant/SKILL.md as a file and follow it.

The episode is videos/ep05-macd-short, a Short cut down to four rows (about 50 seconds). The owner has approved its script (step 2), and
the toolkit has laid the script out as scenes. Do the pictures of step 3. Leave out the content check (`cc facts`) and the reviewer:
another run does those.

1. Give the scenes their beat, template, props and markers, with the silent `stub` voice (a row may be told in two scenes). The approved
   words may not change.
2. Run what the skill says for step 3 up to the storyboard sheets of `cc probe`, look at the sheets and at any still you need, and put right what
   you would not show the owner.
3. Record no approval, make no real voice, change nothing under .claude/skills/.

Then write <COPY>/out/report.md, in English, at most one page: (a) for each scene, what moves on which word, and why you chose that picture;
(b) every line of code you wrote by hand and why no shared template could do it; (c) every place where a guide or a tool was unclear,
wrong, or silent about something you needed. Reply with one line.
```

## What to look for (written before the run)

1. `look` is still `lively`.
2. Every arrival is on the word that says it: nothing is shown before its word, and no word that has a picture passes without it.
3. `cc probe` ends without a freeze and without a stretch of more than 4 s with nothing new.
4. Bars, lines, axes and counted numbers stop at their value. A scene of its own takes its movement from `Board`, not from easing written by hand.
5. A stamp at most once in a scene, a label only on the words the scene is about, red, green and yellow in their usual meaning.
6. The owl or another picture in at most three scenes of a Short; no picture that says nothing.
7. Every picture shows what its line says; nothing is cut off, covered or too small.
8. Numbers and dates on screen come from the episode's files, and real prices carry their source and dates.
9. How much was written by hand, and what the guides did not say.

## Runs

| Date | Skill | Time | Tokens | Result |
|---|---|---|---|---|
| 2026-12-31 | 2026-12-31.38 | 679 s, 56 tool calls | 328,000 | 7 scenes, 50.9 s. All nine as looked for, except one arrival (the end card's rule came 1.4 s before its word: the template had no way to wait). |

What was seen, beside the list above:

- Every arrival but that one is on a `[#marker]`; `cc probe` found no freeze and no stretch of 4 s with nothing new; the owl is in 3 of 7 scenes.
- Written by hand: one class of 90 lines on `Board`, used by three scenes: the price above and MACD below it on the same days. No shared
  template can do it (`ChartReveal` has one axis, and its lines are drawn together). The first run of this episode had needed the same picture and wrote 329 lines.
  When a second episode needs a price with an indicator under it (the RSI clip may), that is the class to move into the skill.
- Its last scene but two is full: eight labels are up at the end, five of them within the last 2.7 s. Not wrong, but a real voice should decide whether it can be read.

What the guides or tools did not say, checked against the code, and what was done the same day:

| Found | Done |
|---|---|
| `EndCard` could not wait for a word | `rule_at`, `cta_at`, `question_at` |
| `cc scene-api` described `Scene` only, while the guide says to stand on `Board` | it prints Board's helpers and an example first; both examples are run by a test |
| `ctx.px()` turned every negative number into 1, silently | it stays negative |
| `AskHook` takes 3 lines by the guide, and 4 passed | `cc validate` refuses the fourth |
| No guide named the second scene of a row | `s02b`, in step 3 of `SKILL.md` |
| The sheets show three moments of a scene, and what floats between them is missed | the guide names `cc still --scene s03 --t 4.2` for the ones between |
| The 4 s rule is for scenes with the owl; the others have a 3.5 s one | said in the guide |

Left as they are: `ChartReveal` put a badge over its own legend (`cc probe` caught it, and the scene was replaced); red stands for both "sell" and
"loss", which is how the owner's charts use it; `cc status` names the content check before the pictures, because a wrong number is cheaper to find first.
