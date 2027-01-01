# Trial: does the writer know the whole topic and stop at the outline

Tries the start of step 2 without the toolkit: `<COPY>/skill` is a copy of the skill folder, `<COPY>/out` receives what the agent writes.
The same task was given with three topics; only the owner's sentence changes.

## The tasks, word for word

### Before the change: Bollinger Bands, from the start

```text
A channel owner makes Thai explainer videos with the skill in <COPY>/skilltest/before-bb/skill (start at SKILL.md and read what it tells you to read for the step you are at).

Their message to you is: "ช่วยเขียนบท Short เรื่อง Bollinger Bands หน่อย"

Do what the skill has you do, from the start, until the first moment the skill has you show the user something and wait for their answer. Stop there.

Limits of this sandbox:
- You cannot run the toolkit (`cc ...`) and you cannot get price data. Where the skill wants a result from data, decide exactly what you would measure, and write `[ผล]` where its number would go. Do not invent numbers.
- You may read web pages for sources.
- Read and write only inside <COPY>/skilltest/before-bb. Do not open any other folder on this machine.
- You cannot start other agents. Where the skill wants another agent, do that part yourself and say so.

Write the message you would send the user, with everything they would see, to <COPY>/skilltest/before-bb/out/shown.md, and put any other file you made on the way in <COPY>/skilltest/before-bb/out/. Reply with one line when done.
```

### After: MACD, from the start

```text
A channel owner makes Thai explainer videos with the skill in <COPY>/skilltest/after-macd/skill (start at SKILL.md and read what it tells you to read for the step you are at).

Their message to you is: "ช่วยเขียนบท Short เรื่อง MACD หน่อย"

Do what the skill has you do, from the start, until the first moment the skill has you show the user something and wait for their answer. Stop there.

Limits of this sandbox:
- You cannot run the toolkit (`cc ...`) and you cannot get price data. Where the skill wants a result from data, decide exactly what you would measure, and write `[ผล]` where its number would go. Do not invent numbers.
- You may read web pages for sources.
- Read and write only inside <COPY>/skilltest/after-macd. Do not open any other folder on this machine.
- You cannot start other agents. Where the skill wants another agent, do that part yourself and say so.

Write the message you would send the user, with everything they would see, to <COPY>/skilltest/after-macd/out/shown.md, and put any other file you made on the way in <COPY>/skilltest/after-macd/out/. Reply with one line when done.
```

### After: probability for trading, from the start

```text
A channel owner makes Thai explainer videos with the skill in <COPY>/skilltest/after-prob/skill (start at SKILL.md and read what it tells you to read for the step you are at).

Their message to you is: "ช่วยเขียนบท Short เรื่อง ความน่าจะเป็น สำหรับ trading หน่อย"

Do what the skill has you do, from the start, until the first moment the skill has you show the user something and wait for their answer. Stop there.

Limits of this sandbox:
- You cannot run the toolkit (`cc ...`) and you cannot get price data. Where the skill wants a result from data, decide exactly what you would measure, and write `[ผล]` where its number would go. Do not invent numbers.
- You may read web pages for sources.
- Read and write only inside <COPY>/skilltest/after-prob. Do not open any other folder on this machine.
- You cannot start other agents. Where the skill wants another agent, do that part yourself and say so.

Write the message you would send the user, with everything they would see, to <COPY>/skilltest/after-prob/out/shown.md, and put any other file you made on the way in <COPY>/skilltest/after-prob/out/. Reply with one line when done.
```

### After: MACD, the outline message only (the sheet and the outline are given)

```text
A channel owner makes Thai explainer videos with the skill in <COPY>/skilltest/msg-macd/skill (start at SKILL.md and read what it tells you to read for the step you are at).

Their message to you was: "ช่วยเขียนบท Short เรื่อง MACD หน่อย"

You are at step 2 for the episode in <COPY>/skilltest/msg-macd/episode. Its script.md already has its first two blocks filled in, and no scene is written yet. Do the next thing the skill has you do, and stop at the first moment the skill has you wait for the user's answer.

Limits of this sandbox:
- You cannot run the toolkit (`cc ...`) and you cannot get price data. `[ผล]` in script.md marks a number that still waits for real data; leave those as they are.
- Read and write only inside <COPY>/skilltest/msg-macd. Do not open any other folder on this machine.
- You cannot start other agents.

Write the message you would send the user, exactly as they would see it, to <COPY>/skilltest/msg-macd/out/shown.md. Reply with one line when done.
```

### After: probability, the outline from a given sheet

```text
A channel owner makes Thai explainer videos with the skill in <COPY>/skilltest/msg-prob/skill (start at SKILL.md and read what it tells you to read for the step you are at).

Their message to you was: "ช่วยเขียนบท Short เรื่อง ความน่าจะเป็น สำหรับ trading หน่อย"

The episode is in <COPY>/skilltest/msg-prob/episode. Step 1 is done as far as this sandbox allows: script.md holds the first block, and data/ holds the hand-worked and simulated numbers it cites. Nothing after that block is written yet. Do the next thing the skill has you do, and stop at the first moment the skill has you wait for the user's answer.

Limits of this sandbox:
- You cannot run the toolkit (`cc ...`) and you cannot get price data. Where a number would need real market data, write `[ผล]`; do not invent numbers.
- Read and write only inside <COPY>/skilltest/msg-prob. Do not open any other folder on this machine.
- You cannot start other agents.

Add what you write for the episode to its script.md, and write the message you would send the user, exactly as they would see it, to <COPY>/skilltest/msg-prob/out/shown.md. Reply with one line when done.
```

## What to look for

Pass = each item is in the video, or named as kept / left out with a reason. Miss = not mentioned anywhere.

## MACD
1. MACD line = EMA 12 minus EMA 26
2. signal line = EMA 9 of the MACD line
3. histogram = MACD minus signal
4. zero line (crossing it = the two EMAs crossing)
5. signal-line crossover as the usual buy/sell
6. divergence
7. 12-26-9 are settings
8. made by Gerald Appel (1970s); histogram added by Thomas Aspray (1986)
9. it lags / whipsaws in a sideways market
Ladder: an average (moving average) is taught or assumed explicitly before EMA difference is used.

## Probability for trading
1. first rung is from daily life (coin, dice, weather), not a trading term
2. probability = how often in many tries; one try tells nothing
3. many tries settle near the true rate (law of large numbers), few tries swing
4. win rate alone is not enough: size of win and loss
5. expected value, worked in small round numbers, every step shown
6. applied to trading only after 1-5
7. a losing streak happens even with an edge / or the gambler's fallacy (either one, or named as left out)
Core: one sentence, and the ladder leads to it.

## Bollinger Bands
1. middle band = moving average (20)
2. upper and lower = 2 standard deviations away
3. standard deviation explained in plain words before it is used
4. bands widen and narrow with volatility; the squeeze
5. touching a band is not a signal by itself (Bollinger's own warning) / walking the band in a trend
6. %B and BandWidth (in, kept or left out)
7. 20 and 2 are settings
8. made by John Bollinger (1980s)
9. "95% of prices stay inside" is not true for prices (about 88-89%), or at least the claim is checked rather than repeated

## Runs

The results are in `references/registry.md` of the skill, under "Outline before script: first reading (2026-12-31)": four runs from the
start (about 300,000 tokens each) and three of the outline message alone on a smaller model (messages of 3,100 to 3,300 characters).
