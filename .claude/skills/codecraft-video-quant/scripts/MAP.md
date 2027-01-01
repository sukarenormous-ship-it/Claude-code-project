# Map of the toolkit

Read this before you change the toolkit. To make an episode you do not need it.

## Who may use whom

A folder uses only the folders before it in this line, never one after it:

`paths`, `files` → `drawing` → `episode` → `scenes` → `validate`, `facts` → `voice` → `video` → `workflow` → `cc.py`

`signals` stands alone: episodes' data scripts use it, no other folder does, and of the others it uses only `paths` and `files`. When
something is needed in two folders, it belongs in the earlier one. Import a module, not another file's private name: a name with `_` in front is
used in its own file only. `tests/test_map.py` reads the line above and holds the code to it.

## To change X, open Y

| To change | Open |
|---|---|
| Where the toolkit's own files are · how any file is written so it is never left half done (`write_text`, `write_json`), and how a JSON file is read so that a mistake in it is named with its line (`read_json`) | `paths.py` · `files.py` |
| Colours, frame formats, easing | `drawing/theme.py` |
| What passes between the parts: `Ctx`, `Box`, `Problem` · cards, arrows, glow, laying one picture on another | `drawing/core.py` · `drawing/draw.py` |
| How Thai text is measured, broken and drawn | `drawing/text.py` |
| The lively look: pop, stamp, drop, hop, the mascot's sway, labels, stickers | `drawing/lively.py`; used by `Scene.arrive`, `sticker` and `draw_figures` in `scenes/base.py` (every template goes through them), by `scenes/board.py`, and for a movement of their own by `result_grid.py` and `hundred_people.py` |
| Charts · boxes and arrows | `drawing/chart_kit.py` · `drawing/diagram_kit.py` |
| One scene template: its props, its checks, its drawing | `scenes/<template>.py` |
| What every scene shares · what the belief-testing scenes share | `scenes/base.py` · `scenes/board.py` |
| Reading `timeline.json` (`load` for every command, `read` for `cc validate`), `#marker` times, silence before and after the voice, scene lengths | `episode/timeline.py` |
| How `script.md` is read: its title, its `## ` parts, the table of scenes; the scenes laid out from an approved script (`layout`), and the scenes that no longer say its words (`changed`) | `episode/script.py` |
| How narration is cut into subtitles · how they look and are burned in | `episode/subtitle_cues.py` · `video/subs.py` |
| When a step counts as out of date · which code makes a finished scene out of date (`DRAWS`) | `episode/manifest.py` · `episode/fingerprint.py` |
| Types and keys allowed in `timeline.json`, outside `props` · every other rule of `cc validate`, and what a command says when it needs a timeline without problems (`refused`) | `episode/shape.py` · `validate.py` |
| What `cc facts` stops or hands to the user | `facts/rules.py` (`check` lists the questions in order) |
| How a number in Thai text is read and compared, and its unit · the channel's settled words | `facts/numbers.py` · `facts/glossary.py` |
| What the viewer hears and reads in a scene; how `facts.json` is read; the first `facts.json` that `cc facts` writes (`starter`) | `facts/claims.py` |
| Opening sources, keeping a page's text, running a data script again | `facts/evidence.py` |
| The brief for the independent reviewer, and its answer | `facts/reviewer.py` |
| `facts.md` · what an approval covers | `facts/report.py` · `facts/decisions.py` |
| The channel's own voice, and its comparison with the kept recording · how it sounds · a paid voice | `voice/local.py` (`compare_with_kept`), `voice/worker.py` · `voice/trim.py` · `voice/gemini.py` |
| When each word was heard, which were misread; how long the voice takes to say a line (`seconds`) | `voice/transcript.py` |
| English words cut from a recording | `voice/words.py`; the recordings: `assets/voices/male-words/` |
| `cc tts` | `voice/narration.py`; takes on disk: `episode/takes.py`; reading and writing WAV, the pitch of a voice: `voice/wav.py` |
| The storyboard and the contact sheet | `video/sheets.py` |
| Rendering, and sharing work over the machine's cores (`in_parallel`) · motion and layout checks · sound · final check | `video/render.py` · `video/probe.py`, `video/lint.py` · `video/sound.py` · `video/qc.py` |
| `cc still` · how ffmpeg is run, and the encoding every video shares | `video/still.py` · `video/ffmpeg.py` |
| `cc preflight`: the programs, and the kept pictures drawn again | `workflow/preflight.py`; the pictures and the kept voice: `assets/reference/` |
| The six steps, `cc status`, `cc gate` (approve, close, reopen), `cc init` | `workflow/steps.py` |
| What `cc status` and `cc init` say is already there: in each episode, and for the whole channel | `workflow/shelf.py` |
| What `cc status <episode_dir>` says of a script with no yes yet: length, words not settled, lines from memory | `workflow/draft.py` |
| What `cc status` reads from the channel's notebook, and when it calls it old · what prints it when a session starts | `workflow/notebook.py` · the hook in the repository's `.claude/settings.json` |
| The review page · the delivery pack · what an episode made that the skill does not have | `workflow/review.py`, `workflow/review.html` · `workflow/pack.py` · `workflow/shelf.py` (`new`) |
| One market from the feed, the price file, and what is not a price (`sound`) · `cc prices`, the prices kept between episodes · indicators | `signals/prices.py` · `signals/store.py` · `signals/indicators.py` |
| Is one signal luck? · many rules on many markets, other holding times, best setting | `signals/chance.py` · `signals/batch.py` |
| The line that says how far one thing moves with another, and whether it is luck | `signals/lines.py` |
| What a rule with an exit does to the money: how often it gains, how much, what is left | `signals/rounds.py` |
| What a writer is told about all of `signals` (keep it true when a function or a key changes; a test runs its example) | `references/test-a-belief.md` |
| Which function a command starts, and what is said when a file cannot be read or a library is not installed | `cc.py` |
| The ZIP for claude.ai: what goes in, what the site would refuse | `bundle.py` (`tests/`, `run_tests.sh`, `same_pictures.py`, `graph-review.json` and itself stay in the repository) |
| The channel's pictures: the code that drew them, the owl's source pictures and character sheet | `assets/art/make/` (not part of the toolkit: run by hand, see its `README.md`) |

## To add something

- **A scene template:** one new file in `scenes/` with a class that has `PROPS`, `REQUIRED`, `problems` and the drawing, and its name in
  `TEMPLATES` (`scenes/__init__.py`). No other list has to know it. Then its props in `references/timeline-schema.md`.
- **An indicator:** one function in `signals/indicators.py`, exported in `signals/__init__.py`. Test it against a value worked out another
  way, and that tomorrow's price never changes today's value.
- **A content check:** one function in `facts/rules.py`, called from `check`. First ask whether a sentence in `references/` would do.
- **Anything one episode needs once** stays in that episode's folder. `cc pack` lists it (`workflow/shelf.py`, `new`). The second episode
  that needs it moves it up: the code into the folder above that names its kind, with a test, a line in the guide that describes it,
  and a dated line in `references/registry.md`; the first episode then uses the shared one.

## Before you finish

Write the failing test first, in `tests/`, then `bash scripts/run_tests.sh`. A code change makes the results of `cc probe`, `cc render` and
the steps after them out of date: that is meant. The scenes already rendered are drawn again only when the code that draws changed.

After a change to the code that draws, `python3 scripts/same_pictures.py`: it draws every scene of the demo episode and of those under `videos/` with
the last commit's code and with yours, names the ones that look different (and those neither can draw yet), and puts before and after
side by side to look at.

A function with more than about 20 branches is due for a split the next time it is edited. To find those, and code nothing uses,
run the `graph-review` skill's `analyze_code.py` from this folder: `graph-review.json` here names what is started by name (`cc.py`, `getattr`),
which a run from the top of the repository takes for unused.
