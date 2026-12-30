# Triage results before reporting

The scripts can only say what connects to what. Deciding which results are "real problems" takes reading the context.
**Every error and warn result must go through this step** before it is reported to the user.

`<skill>` in commands = the folder SKILL.md is in

## How to see the context

```bash
sed -n '<line>p' docs/<file>.html | sed 's/<[^>]*>/ /g'          # the reported line
python3 "<skill>/scripts/analyze.py" --where "<term>"   # where it is defined, where it is used, and as what wording
```

Also look at the `as` field in the JSON, or "as …" in the `--where` output: it shows the actual text that was matched.

## Decision tree (B3 needs the most triage)

1. **Does the matched word really mean that term?**
   - **No** — another meaning, or part of another word → wrong result
     - One spot → `ignore`
     - A pattern across the library → `ignore_terms`
2. **Did the author name it ahead on purpose?** E.g. a chapter map, mini contents, symbol table, or a "the next book covers" list
   - **Yes** → `ignore` with a reason
   - If the whole chapter is like that → put the chapter in `preview`
3. **Is there already a pointer to the chapter that teaches it, in wording the script does not recognise?**
   - **Yes** → add that wording pattern to `forward_pointer` instead of ignoring spot by spot
4. **Does this chapter explain the term itself, in a paragraph?**
   - **Yes** → real problem, but the problem is the glossary box is in the wrong chapter → propose moving the term into this chapter's box
5. **Used in passing with no explanation**
   - → real problem → propose adding a short explanation plus a pointer to the chapter that teaches it, or avoiding the word until then

## Real examples from the first run (December 2026)

| Result | Verdict | Why |
|---|---|---|
| `B3\|theory-part4\|swap` | wrong → ignore | It is "var swap", not the interest-rate swap defined in pillars-part1 |
| `B3\|theory-part2\|discount factor` | wrong → ignore | It is "Stochastic Discount Factor", that chapter's own SDF |
| Every `spread` result | wrong by pattern → ignore_terms | Defined as bid-ask, but the library uses it for yield, pairs, valuation and credit spread too |
| `B3\|nq-part0\|ใครอยู่อีกฝั่ง` | intentional → ignore | It is the 8-station map in the intro chapter |
| All of theory-part1 | intentional → preview | The chapter says itself that it is an overview of the whole field books A and B will cover |
| `B3\|math-part6\|stationary` | real problem (box in wrong chapter) | The 🚶 box in math-part6 explains stationary in full, but the term sits in math-part9's box |
| `B3\|math-part1\|Delta` | real problem | "Delta ≈ 0.5 (option ATM)" is written in chapter 1 with no explanation, though it is taught in chapter 3 |
| `B3\|math-part2\|Delta` | intentional → automatic info | The first use is followed by "จะกางเต็มใน Part III" (a forward pointer) |

## Never

- Never ignore a whole check (e.g. `B3|*`) to get a clean report. Ignores must always be specific and have a reason.
- Never conclude something is a problem from the report text alone; the scripts do not know meaning.
- Never choose for the author on design decisions, e.g. the whole book has no next-chapter links, or a book has no contents page. Ask the user.

---

## Triage of code results

```bash
sed -n '<a>,<b>p' <file>                                    # read the actual function body
grep -rn "<name>" --include=*.py --include=*.js --include=*.html .   # search the whole repo for the name before calling code dead
python3 "<skill>/scripts/analyze_code.py" --changed <file>:<a>-<b>   # who calls it, which tests reach it
```

| Check | Ask yourself before judging |
|---|---|
| C2 | Is this name called in a way the graph cannot see — HTML not in `html_entries`, external tools, string dispatch tables, called by name from a CLI? · If yes → `entrypoints` or `ignore` · If no → propose deleting (do not delete yourself yet) |
| C2 export (info) | Is it an API kept on purpose for other pages/the future? — ask the user |
| C3 | Do the branches come from several steps chained together (can be split into functions) or from a real state machine (lexer/parser — `ignore` with a reason)? |
| C4 | Duplicate within one file → almost always a real problem · across files in `tools/` → the scripts may be meant to run standalone; ask the user before proposing a shared module |
| C6 | Check whether the module gets properties added later (`Mod.x = …`) or uses `window.x` — the checker does not see those |
| P3 | Does the code edit (comments no longer count) really change the output? — if the script has `--check`, recommend running it first (needs data in `$NQ_DATA_DIR`) · never run a script that writes files unless told to · if you can prove the output is unchanged → `--stamp` adds a stamp with the proof method · fix the single root cause; the downstream items in the message follow by themselves |

### Real examples from the first run (December 2026)

| Result | Verdict | Why |
|---|---|---|
| `C4\|tools/nq_figures.py::_ema,tools/nq_figures.py::_ema_series` | real problem → merged | Two functions in one file, identical line for line, used in different places (Part 2-3 section vs Part 8) · proved by AST and by running on synthetic data that the output is unchanged |
| `C4\|tools/blending_figures.py::_ll_gaussian,tools/copula_figures.py::ll_gaussian` | intentional → ignore + comment | Across files — scripts in `tools/` run standalone and do not import each other · a comment in both files says to edit them together · the ignore says "must be identical"; if one day they differ, the ignore is reported as stale = a sign the edit was incomplete |
| `C2\|js/greeks.js::Greeks.rho` (info) | intentional → ignore | Exported but app.js never calls it — the fifth Greek, which belongs in the module's full set; no load cost |
| `C2\|js/greeks.js::Greeks.calendarSpreadPnL` (info) | real problem was elsewhere → fixed | Traced who should have called it: the Calendar/Diagonal Spread lesson in `js/lessons.js` uses `chartType: 'timeCurve'`, but `renderTimeCurveChart` reads only `strike/premium/sigma/daysToExpiry` — the lesson's sliders had no effect and the chart was not a spread · dead code was the symptom, not the problem · tracing further found two more bugs: `normalCDF` substituted x instead of x/√2 (BS prices wrong across the app) and a default σ of 0.25 while the slider is in % |
| `C3\|…/extract_code.py::js_blank` | intentional → ignore | A state-machine tokenizer; splitting it into functions makes it harder to read |
| `trie_pattern` showing up in `--changed` for `load_terms` | checker bug → fixed script + fixture | A nested function named `build` shadowed the module-level `build` — added local-variable awareness and planted this case in fixtures/code |

## Whole-library fix round (December 2026) — ⚠️ 52 → 0

| Result | What was done |
|---|---|
| B2 for books pm/arb/eye + the math book's start page | Added a "ชุดคู่มือเดิม" section (`#series`) to the home page |
| B2 theory-part1-narrative-pilot | ignore — an experimental draft; the real version is linked |
| B6 in every book | Added `<nav class="next-chapter">` at the end of each chapter: next + back to contents |
| B4 duplicate definitions within a book | Home is the first chapter; later chapters use `(↩ <code>original chapter</code>)` · preview intro chapters point forward with `→ <code>` · two half-lives that really differ → given separate names |
| B3 where the chapter teaches the term itself (outlier, stationary, autocorrelation, random walk, Gaussian copula) | Moved the definition's home to this chapter; the old chapter becomes `↩` |
| B3 used in passing | Added `(เจอกันใน <code>chapter that teaches it</code>)` → drops to info |
| B3 pointer "Part 3 จะกลับมา" that the script did not recognise | Added the pattern to `forward_pointer` |
