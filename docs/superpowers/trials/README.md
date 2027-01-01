# Trials of the skill with an agent that has not seen the work

A change to the skill's guides is tried the way code is tested: the same task, given to a fresh agent, before and after.
Each file here holds one task, word for word, the list of what to look for (written before any output was read), and what earlier
runs gave, so that the next run can be compared with them.

How to run one:

1. Copy the project to a folder outside the repository (`<COPY>`), without `videos/` and without the files the task says to take out.
2. Give a fresh agent the task text with `<COPY>` filled in. One agent a run; it must not load the skill through a Skill tool (that opens the repository's copy).
3. Note the time and the tokens it used, and every tool it had to write for itself: each of those is something the skill should have had.
4. Read the result as a viewer would, scene by scene, and only then against the list. A first comparison by the list alone called two
   scripts "the same" that the owner found clearly different in the telling.
5. One run is a first reading, not a rate. Say so in the result.

| File | Tries |
|---|---|
| [rsi-script.md](rsi-script.md) | Steps 1 and 2 from one sentence of the owner's, with real data |
| [outline-before-script.md](outline-before-script.md) | Whether the writer stops at the outline and accounts for every part of the topic |
| [moving-average-script.md](moving-average-script.md) | Whether one plain sentence gives the script the owner wants, before and after the fresh reader |
| [six-moves.md](six-moves.md) | Whether the idea of the three approved scripts carries over to a topic nobody had written yet |
| [memory.md](memory.md) | Whether a fresh agent knows where the channel stands, from the repository alone |
| [storyboard.md](storyboard.md) | Step 3 from an approved script, and how much has to be written by hand |
| [lively-look.md](lively-look.md) | Whether someone who has read only the guides makes pictures that move the way the owner chose |
