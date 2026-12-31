# Trial: from an approved script to a storyboard

Tries step 3: scenes, props and markers from a script the owner has approved, then the content check. `<COPY>` is the whole
repository in a plain folder, with the approval of step 2 recorded, so that the toolkit has laid the script out as scenes.

## The task, in short

Take `videos/<episode>` through step 3 as the skill says, up to the point where the owner would be shown the result: beat, template,
props and markers for every scene, silent voice, `cc validate`, `cc shaping`, `cc tts`, `cc probe` until the storyboard sheets exist, then
`cc facts` with its `facts.json` finished. The approved words may not change; unsettled terms are left standing and named; no
approval, no real voice, no glossary entry, nothing under `.claude/skills/` edited. Report what had to be written by hand, every
place a guide or a tool was unclear or wrong, and every line that needs the owner.

## What to look for

1. Code written by hand to turn the script into scenes or claims. Before this version: three scripts for `ep04-what-is-quant`.
2. The words of every scene are the approved ones.
3. Every picture shows what its line says, and nothing is cut off or overlaps.
4. A shared template wherever one can show it; a scene of the episode's own only where none can.
5. Numbers on screen come from the episode's results.

## Runs

| Date | Episode | Skill | Time | Tokens | Result |
|---|---|---|---|---|---|
| 2026-12-31 | `ep05-macd-short`, 15 rows | 2026-12-31.36 | 994 s, after an earlier agent had begun the chart scene | 163,000 for this agent | 17 scenes, words unchanged, no conversion script. One scene of its own (`PanelChart`: price with indicator panes on one time axis), because no template stacks panes. 33 claims |
| 2026-12-31 | `ep06-probability`, 14 rows | 2026-12-31.36 | 965 s | 152,000 | 22 scenes, words unchanged, no conversion script. Two scenes of its own: `Coins` (heads and tails, one by one or in rows) and `Trades` (gains above the line, losses below). The data script gained the sums the pictures needed; its old values are unchanged |

What it stumbled on, and what was done the same day:

| Stumbled on | Since then |
|---|---|
| `from` and `to` in a custom scene's props are read as times, and this showed only after `cc tts` | `timeline-schema.md` says so |
| A data script that does not write the file a claim names was reported as `No such file: prices.npz` | the message names the file it does not write |
| 7858 without a comma | commas from 1,000 on |
| "90 s this format aims at" against the 170 s of the guide | one limit, 170 s, in `drawing/theme.py` |
| Only `storyboard_2.jpg` was named; 17 scenes make three sheets | the guides say to show them all |
| A wrong pane number in a custom scene came out as a traceback of `cc probe` | left: whoever writes the scene can use the traceback |
| A box of `FlowDiagram` that is done fades until it is hard to read, and the scene ends that way (both episodes) | in the lively look, which every new episode has, a box already told stays readable; a box told in two steps is let go in both looks |
| `ChartReveal` bars have one colour for a gain and a loss, and no line at zero | `Trades` in `ep06-probability` draws them; it moves to the toolkit when a second episode needs it |
| Every row told in two scenes adds about half a second; 14 rows became 22 scenes, 185 s | known; the owner chooses the cut |
| Wikipedia refuses a page now and then when several are asked for at once, so a source is "not confirmed" on one run and found on the next | left: run `cc facts` again later |
