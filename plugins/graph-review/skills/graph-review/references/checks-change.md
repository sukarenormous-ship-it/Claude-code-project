# Before and after editing — `look.py` and `check_change.py`

## `look.py` — see everything before editing

| Part | Where it comes from | Watch out |
|---|---|---|
| Source | the current file on disk, with line numbers | over 80 lines is cut → `--lines` |
| Callers | `uses` edges pointing at this item, with the text of the calling line | if parameters or the return value change, update every place listed |
| Same method name elsewhere | searches `.name` across the repo, because the checker does not know variable types | only suspects; open them and check whether it is this one |
| Tests that reach it | BFS back along edges, nearest first | reaching ≠ checking the result — `check_change.py` answers the latter |
| Identical copy | C4 | edit one, then edit the other too |

“Callers: none found” does not mean it can be deleted: search the name across the repo first, including docs, config and scripts in unsupported languages.
The “one command gives you everything” idea comes from `codegraph_explore` in [codegraph](https://github.com/colbymchenry/codegraph) (MIT); all code is written from scratch.

## `check_change.py` — after editing

Compared with: the given `BASE` → if none given and there is uncommitted work, `HEAD` → if all committed, the fork point from the main branch

**1. Newly introduced problems** — S1, S2, S3, S5 of `seam.py` (see `checks-seam.md`), only those not in BASE

**2. Are the changed lines covered by a test** — mutation testing of the changed lines only:
1. Plant one bug at a time: negate condition · `and`↔`or` · `==`↔`!=` · `+`↔`-` · `*`↔`/` · `<`↔`<=` · `return value`→`None` (Python) · `Math.min`↔`max` (JS)
2. The graph says which test files reach that point, so the whole suite need not run · the nearest file runs first
3. Before planting bugs in a file, break the whole file once — if the tests still pass, they never load that file; reported once, then skipped
4. A test fails = caught · every file passes = no test covers that behaviour

A big change cannot be fully tried in the time available, so calculation code gets 3 shares and screens (`.tsx/.jsx`) 1 · within calculation code, a function where a bug already survived is tried further first
(the reasons and numbers behind this choice are in the `Picker` docstring in `scripts/mutate.py`)

| Message | Means | What to do |
|---|---|---|
| no test runs this file | breaking the whole file still passes the tests — more certain than the next row | same as the next row |
| no test reaches it | no test touches this code at all (per the graph) | write a test, or tell the user how it is verified instead |
| undetected | tests run this line (or one near it), but nothing notices the wrong result | follow the triage steps below |
| pass through but never check this part's result | every bug in the function survived | look at this before the others |
| exact boundary values | tests cannot tell `<` from `<=` | matters only when exact equality can really occur (counts, price levels) |
| tests already failing | only **additional** failures are compared | tell the user they were already failing, not because of this work |
| N points not tried yet | time or count limit reached — does not mean passed | important work: `--budget 180` |

### Triage
1. Open the line and find one real input that makes the result differ — none found = not a gap, skip it
2. The wrong result is a number, warning, status or written file → write a test with that input, then re-run
3. It is on-screen text or colour → a short note to the user is enough
4. Never write a test that copies the code or searches the source text just to silence the report

### How accurate (December 2026)
Tried on 5 real commits of a TS + Python project: 41 points reported; an independent judge read and ran the code point by point →
real gaps 25 · minor (text, colour) 8 · not gaps 8 (3 of these are covered by manually run browser tests).
Tried on outside projects: click (pytest, `src/`) · zustand (vitest, pnpm) · luxon (jest) → the first 10 points reported as survived all truly survived when the full test suite ran.
Takes no more than about 1 minute with defaults, but a big change is only partly tried: of 339 points, about 60 were tried.
Measures only “is a test really missing” — no evidence yet that reported points are where bugs will later occur.

### Safety and blind spots
- Browser/e2e tests the graph cannot follow are not run → screen lines may already be covered by a test; check the e2e folder first
- Works on a copy of the files git sees, in a temp folder, deleted at the end · packages in `node_modules` are symlinks to the real ones, but runner caches are written into the copy · `TMPDIR` points into the temp folder
- But the deliberately broken code **really runs** — for tests that connect to a database, send messages or write files outside the repo, use `--no-tests`
- Knows `unittest` · `pytest` · `node --test` · self-asserting `.mjs/.js/.cjs` scripts · installed `vitest`/`jest` (including monorepos that install them in a sub-package)
- Tests slower than about 1/3 of the time budget (at most 20 seconds) are not used to judge — the report names them
- Projects that need `TZ`/`LANG` or other variables set before running tests: set them before calling `check_change.py` too
- Tests that need files in `.gitignore` or git commands fail on the copy → shown as “already failing”
- Tests that call code by a route the graph cannot see (subprocess, HTTP) are not selected → may be reported as not covered when covered
- Does not say the code is correct: a test asserting a wrong value catches bugs just the same — for logic bugs use `/code-review`
