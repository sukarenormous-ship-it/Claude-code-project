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
