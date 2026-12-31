# Reviewing a whole repo or a whole book library

`<skill>` in commands = the folder SKILL.md is in · what each code checks: the tables at the top of `checks-code.md` and `checks-book.md`

## Steps

1. Run `analyze.py` or `analyze_code.py` with `--keys --json <scratchpad>/findings.json` — only the part the user asked for.
2. Triage **every** error and warn result per `triage.md`.
   - Open the file at that line and read the real context before judging. Never judge from the report text alone.
   - Sort into three piles:
     - **Real problem** → report it
     - **Wrong or intentional result** → propose adding an `ignore` (key + reason) to the config
     - **The author's decision** (e.g. the whole book has no next-chapter links) → ask the user
3. Report in Thai, in this order:
   - Summary numbers
   - Real problems by severity, each with file:line · what happens · why it matters · how to fix
   - Proposed ignores, with reasons
   - Questions for the author
4. Edit books or code only when the user asks.
   - Books → follow the rules of the `knowledge-book` skill
   - Code → `look.py` before editing, `check_change.py` after
   - After a fix, rerun until that result is gone
5. If you edit the config or the skill's scripts, run the tests before committing: `python3 -m unittest discover -s "<skill>/tests"`

## Commands — code

```bash
python3 "<skill>/scripts/analyze_code.py" --keys --json <scratchpad>/findings.json   # C1–C6, P1–P4 (--all shows info)
python3 "<skill>/scripts/analyze_code.py" --diff main                  # all changed ranges: callers · tests to run · files/pages to regenerate
python3 "<skill>/scripts/analyze_code.py" --changed tools/nq_figures.py:236-241      # same as above, ranges given by hand
python3 "<skill>/scripts/analyze_code.py" --order                      # script run order (upstream first)
python3 "<skill>/scripts/analyze_code.py" --stamp docs/nq-figures.json # verification stamp for P3, after proving the edit does not change the output
python3 "<skill>/scripts/analyze_code.py" --root src --html index.html # limit to some folders
python3 "<skill>/scripts/seam.py" main --all --keys                    # big jobs: where new code touches existing code (S1–S5)
```

- Reads every file git knows; finds HTML that loads `<script src>` and framework entry files by itself.
- Config (if any) is found by itself from the current folder up to the git root: `graph-review.json` · `.graph-review.json` · `.claude/graph-review.json` · `tools/graph-review.json` — format in `schema.md`.
- To store ignores only, `{"code": {"ignore": [...]}}` is enough.
- Exits with code 1 when there is an error-level result that is not ignored.

## Commands — HTML books

Needs a config that says which books and which chapters — if there is none, draft one per `schema.md` and show the user first.

```bash
python3 "<skill>/scripts/analyze.py" --keys --json <scratchpad>/findings.json   # whole-library report B1–B7 (--all shows info · --only B1,B3)
python3 "<skill>/scripts/analyze.py" --changed docs/theory-part2.html  # B8: after editing this page, which pages to recheck
python3 "<skill>/scripts/analyze.py" --where "Sharpe ratio"            # where this term is defined and used (for triage)
```

## Rules

- **Never edit the scripts to silence a result.**
  - A wrong result at one spot → use `ignore`
  - A wrong result that follows a pattern (broad words like "spread") → use `ignore_terms`
  - Edit a script only for a real bug, and always add that case to `tests/fixtures/book`, `tests/fixtures/code`, `tests/fixtures/esm` or `tests/test_resolve.py`
- Every ignore needs a `reason` saying why it is not a problem. The report names ignores that no longer match any result; delete them.
- The graph catches only what a graph can represent. It does not check the correctness of content, formulas or wording, so the knowledge-book expert panel is still needed.
- When adding a new book, add it to `books` in the config (chapters regex + `order_from` contents page).
- If an intro chapter deliberately previews the whole book, put it in `preview` instead of ignoring term by term.
- When adding a script that produces numbers for a new page, add the `numbers file → page` pair to `code.pipeline.feeds`; otherwise P3 cannot check that page's freshness.
- A stamp in `code.pipeline.verified` (P3) is allowed only after proving the output does not change (`--check` passes, or an equivalent proof), and `reason` must say how it was verified and what is still missing.
- Code-check results are heuristic: variable types are unknown and JS/TS is read without a full parse, so never delete code on a C2 result without searching the whole repo for that name first.
- A file called from somewhere the checker cannot see (loaded through a bundler plugin, an external CLI) → put a glob in `code.entry_files` instead of ignoring export by export.
- Reviewing someone else's repo: read-only. Never write a config or edit code in that repo until the user asks.
