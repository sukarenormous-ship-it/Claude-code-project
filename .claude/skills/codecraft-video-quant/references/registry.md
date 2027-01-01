# Verified / banned / pending registry

Read at step 1. Add a dated line here whenever a technique is proven or banned on a real
episode. A technique not listed as verified is unproven: probe it before relying on it.

[Verified](#verified) · [Banned](#banned) · [Pending verification](#pending-verification) · [Content check: what it caught (2026-12-30)](#content-check-what-it-caught-2026-12-30) · [Outline before script: first reading (2026-12-31)](#outline-before-script-first-reading-2026-12-31)

## Verified

| Technique | Verified |
|---|---|
| Probe, motion measurement, and fingerprint lock before full render | date not recorded |
| Re-rendering only the failed scenes | date not recorded |
| `PIL + RAQM` + `Kanit` | date not recorded |
| Mixed-font fallback `Noto Sans Thai + Inter + DejaVu Sans` | 2026-12-30 |
| `Light Editorial` and `Dark Blueprint` static frames | 2026-12-30 |
| `.ass` with `shaping=complex` | date not recorded |
| `MFA Thai` word timing | date not recorded |
| 2-pass `loudnorm` | date not recorded |
| Openverse CC0 sourcing | date not recorded |

Rows without a date came from the earlier per-episode scripts. Proven with the bundled toolkit
by its test suite and a full run, storyboard to delivery, of the 34-second demo episode:

| Technique | Verified |
|---|---|
| `cc.py` toolkit, storyboard to delivery (test-tone voice) | 2026-12-30 |
| All six templates, animated: motion thresholds met and 0 freezes, both themes, both formats | 2026-12-30 |
| `PIL + RAQM` + bundled `Kanit`; `DejaVu Sans` for missing symbols | 2026-12-30 |
| `.ass` with `shaping=complex`, styles A and B; drawn width matches measured width within 5% | 2026-12-30 |
| Limiter, then 2-pass `loudnorm` in linear mode: -16 LUFS, true peak under -2 dBTP after AAC | 2026-12-30 |
| A 5.4-minute, 45-scene `T-Q2` episode, probe to review page (test-tone voice) | 2026-12-30 |
| Scene reuse by content hash; interrupted renders are detected and redone | 2026-12-30 |
| The seven own scenes of the first RSI Short (`videos/ep03-rsi-short/custom_scenes.py`) are all shared templates: `Board` → `scenes/board.py`, `Hook` → `AskHook`, `Gauge` → `LevelGauge`, `Guess` → `GuessCards`, `Bars` → `SignalBars`, `Grid` → `ResultGrid`, `CanSay` → `CanSay`. A new clip uses the templates, never that file | 2026-12-31 |

## Banned

| Banned | Area |
|---|---|
| Split lighting | Visual |
| Looping or breathing glow; neon / disco | Visual |
| `ffmpeg drawtext` and the `subtitles=` filter on Thai text | Typography |
| Same-colour stroke on bold Thai text | Typography |
| `.ass` `BorderStyle=3` behind Thai text (use 4) | Typography |
| `silenceremove` on VO; `areverse`; `-shortest` | Audio |
| `adelay` in the mix graph for VO placement | Audio |
| ALAC audio in a delivered file | Audio |
| AI-drawn numeric charts | Content |
| Unattributed return claims | Content |
| `final.mp4` as an output name; silent overwrite | Delivery |
| Stub TTS audio in a delivered file | Delivery |

## Pending verification

| Item | Needed proof |
|---|---|
| `gemini` TTS backend | Written from the 2026-12-30 API docs and tested against a fake server only. Needs one real take with the user's key, F0 in range |
| Loudness and pitch checks on a human or Gemini voice | Tested on synthetic voice-like tones. Needs the first real narration |

## Content check: what it caught (2026-12-30)

One 60 s script (`Overfitting`), three independent reviewers, one run each, same model family as the
writer. Too few runs to call a rate; treat as a first reading.

| Planted error | Caught |
|---|---|
| Spoken `43%`, data 34.4 | 3 of 3 by `cc facts` alone, before any reviewer |
| Quoted passage that is not on the cited page | 3 of 3 by `cc facts` alone; the real quote on the same page was not flagged |
| Advice reversed (re-test the same data until it passes) | 3 of 3, reviewer `wrong` |
| Total over 500 days captioned "per year" | 3 of 3, reviewer `wrong` |
| Loss of profit blamed on a changed market (the simulation never changes) | 3 of 3, reviewer `wrong` |
| Mean of +1.1% worded as "still profitable" (median −0.6%, 51.6% lose) | 3 of 3, but as `partly` / left out: goes to the user, does not stop the episode |

No correct claim was stopped in any run. On the real script every number was right, and the reviewer
raised 10 `partly` / left-out notes, including the three found by hand earlier.
After rewording 5 scenes for those notes, a second reviewer of the changed scenes raised 12 new,
smaller notes and no `wrong`: the list of notes does not converge, only the stops do.
Not measured: a reviewer from another vendor, a 5-minute script, a claim that is wrong in a way the
whole model family believes.

## Outline before script: first reading (2026-12-31)

Two scripts had gone wrong, both written from memory late in a long session: one on MACD left out the histogram, which every viewer has
on their screen, and a first draft on probability for trading had no core a newcomer could follow. Since then `script.md` starts with
`รู้อะไรบ้าง` and `โครงเรื่อง`. One fresh agent a row, one run each, same model family as the writer: a first reading, not a rate.

| Run | Stopped at | What it showed |
|---|---|---|
| Before the change, Bollinger Bands | a 14-scene draft | The parts and what was cut were listed. The unit's name and one of the maker's warnings were on screen only, and the user saw nothing before the scenes |
| After, MACD | the outline | Every part on the viewer's screen is in, kept or left out with a reason. The idea is shown on a daily-life case before the tool's name |
| After, Bollinger Bands | the outline | The unit is shown working before its name. Its own simulation found something no page said, and that became a rung |
| After, probability for trading | the outline | One core sentence, and the sum worked a step a line. The idea's field name was left out of the video: the naming rule was added for this |

A fresh agent under the old skill did not drop a part: the misses came from writing out of memory, which the `[จำได้]` mark now stops.
What the change added is the stop before any scene, knowledge the writer worked out itself, and an account of every part.

Cost: about 300,000 tokens a run to reach the first stop, before or after. The first outline messages ran 20,000 to 29,000 characters.
The four-part message was added for this: three re-runs on a smaller model came to 3,100 to 3,300 characters each, and the one on
probability gave the idea its field name at the rung that shows it.

Not measured: whether a yes to the outline holds through the script, a 5-minute video, a topic with few pages to open.

One more run (`2026-12-31.43`), on moving average, from one sentence to a finished script: the story, the principle and the test were right in the first
draft; four places a listener lost were not, and only the fresh reader found them. The writer then put them right from the raw report. So the second pass
is never skipped, and a writer that cannot start a reader says so before showing the script. Record: `docs/superpowers/trials/moving-average-script.md` of the
channel's repository.

2026-12-31, `.47`: "the core content" for a script on a tool ([example-tool.md](example-tool.md)), from the moving average Short the user called
`perfect`. Before it, the guide asked that a tool be tested and only allowed its good and its cost to be told; it did not ask that the viewer be able to use it.
Same day, `.48`: widened to every topic at the user's word (`อยากให้เขียนเรื่องอื่นๆ ได้ไอเดียแบบ RSI, linear regression และ MA`): [the six moves](narrative.md#the-idea-every-script-shares), first in the guide and
first in the outline. The approved script on probability, written before, makes the same six.

2026-12-31, `.49`: `S.rounds`, what a rule with an exit does to the money (how often it gains, how much a round, what 100 becomes beside just holding). The second
episode that needed it: moving average and the Bollinger Bands trial had each written their own. The same numbers as both on 8 markets; the one place they differ is a
round open on, or sold on, the last day. `cc status` no longer says `1 to fix` about a content check that comes a step later.
`.50`: `S.deepest_fall` for money a script worked out itself (second use: moving average, then the diversification trial); `cc prices` names stretches where the feed repeats one price for two weeks or more. Guide:
what two scripts on new topics taught (one long move; the link between good and cost said aloud; a comparison differs in one thing; the last scene asks only for what was shown). Trial:
`docs/superpowers/trials/six-moves.md` in the channel's repository.
`.51`: made ready for upload as a skill of the owner's claude.ai account. The site takes 200 files and the skill had 203: `scripts/bundle.py` makes the ZIP without the tests. Held against Anthropic's own checklist for skills: long
pages open with their contents, and a test follows every link. The approved script on linear regression is now in the skill, not only in the channel's repository. Two smaller models then tried the unpacked ZIP with the network closed: one stopped and wrote nothing, so there is now a way on without prices or pages (new-machine.md, "When the network is closed"), `[รอเลข]` marks a number still to come and
holds back the yes of step 2, and `cc status` tells an outline from a finished script. The same model, tried again, wrote the sheet and the outline in six moves, and named what was still from memory.
`.52`: every page read again beside the code, by two readers who had not written them; about 30 places had fallen behind (names of sounds, props that may be left out, when prices are downloaded again, what travels to
another machine) and the owner's character sheet told an older way to place the owl. A test now looks for each prop where the page tells of its template, not anywhere on the page. A second line (`then`) in a `verdict` or a
`belief`, which nothing drew, is refused.
`.53`: six faults an outside reader found by running the tools, each now with a test that failed first. Key words on a late line of a title were drawn over in their own colour, and the probe passed (it now looks at the
end of each scene whether words can be told from what is behind them). A review outlived the data it was about (reviews stored before this version need one more reading where a claim rests on data). `tune` forgot the
days of `among`, and `rounds` did not say it cannot use them. A placing that ties was counted as a loss. `5%` was backed by 5 basis points. Too few days stopped the run. `facts.md` now opens with what was checked and what was not.
`.54`: the same reader ran `.53` again and found seven more, each now with a test that failed first. The label on a title's key words covered what stood beside it, so `-5%` was read as `5%`: the line now opens up for the
label, and a part of a number cannot be marked. A right `5%` in a scene excused a wrong one: a claim now answers for the numbers in its own words. A price that is missing or 0 gave a pass: tests stop and name the day.
A claim could rest on a `.npy`, which no review was tied to. An empty market stopped the others; a half that never moves gave `NaN`; `p` was rounded before it was held against 0.05. No clip's words, data or approved pictures were touched by any of them.
`.55`: a topic is taught in full across its clips. The owner's words: an RSI clip that tells above 70 and not below 30, or leaves out divergence and the other main uses, has not taught RSI. One Short had marked those uses `เก็บ` for a long clip the channel's plan did not hold. Now a kept line names the clip that will tell it, the two sides of one rule go in the same clip, and a topic's plan has one table: each way people use the thing, the clip that tells it, whether it was tried on real prices. Tried on ten fresh readers asked to shorten a plan so that nothing overlaps: with the guide as it was, none of five listed the uses one by one, three left two lines crossing without a promised clip and three told the slope of the line nowhere; with this wording all five wrote the table, every use had its clip or its reason, and a use whose clip waits for a first look at the data stayed in the table, marked so.
