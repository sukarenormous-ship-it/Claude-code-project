# graph-review — a general skill for checking relationships with a graph

Checks Python / JavaScript / TypeScript code (ES modules, JSX, Next.js, CommonJS) in any repo with no config,
and checks HTML books when a config is present · pure Python 3 stdlib, nothing to install.

## Install

**In Claude Code (every repo):**
```
/plugin marketplace add sukarenormous-ship-it/claude-code-project
/plugin install graph-review@claude-code-project
```
Then call it with `/graph-review:graph-review` or say "review this repo's code with the graph".

**One repo only:** copy the `skills/graph-review` folder to `.claude/skills/graph-review` in that repo
(this repo uses a symlink `.claude/skills/graph-review → plugins/graph-review/skills/graph-review`).

**Run it yourself without Claude:** (from inside the repo to check)
```bash
S=<path>/skills/graph-review/scripts
python3 $S/look.py function_name     # before editing: the source · who calls it · which tests reach it
python3 $S/check_change.py           # after editing: newly introduced problems · changed lines no test covers
python3 $S/check_change.py main      # before merging: the whole branch
python3 $S/analyze_code.py           # whole-repo review
```
`check_change.py` runs the repo's tests against deliberately broken code on a temporary copy. If the tests touch real systems, add `--no-tests`.

## What it checks

| | |
|---|---|
| S1–S5 | Seams between new code and existing code, compared with the commit before the work started |
| C1 | Circular imports (`import type` not counted) |
| C2 | Code/files nothing calls · exports nothing imports |
| C3 | Overly complex functions (separate thresholds for Python and JS/TS) |
| C4 | Duplicate functions (Python) |
| C5 · C6 | JS: global name collisions · use of something not exported / a missing file / a file not loaded yet |
| P1–P4 | File-production pipeline: cycles · missing inputs · stale outputs · files nothing uses |
| B1–B8 | HTML books: dangling references · unreachable pages · terms used before they are defined · reading order |

Details: `skills/graph-review/SKILL.md` and `skills/graph-review/references/`

## Tests

```bash
python3 -m unittest discover -s skills/graph-review/tests
```

Measure whether Claude invokes the skill on its own (costs money): `skills/graph-review/tests/triggers/run.py`

## Credits

The "one command gives you everything" idea behind `look.py` comes from [codegraph](https://github.com/colbymchenry/codegraph) (MIT). All code is written from scratch.
