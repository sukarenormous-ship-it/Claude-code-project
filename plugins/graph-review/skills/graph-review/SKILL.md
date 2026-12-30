---
name: graph-review
description: >-
  Maps who calls, imports and tests what, by building a dependency graph of a Python/JavaScript/TypeScript repo.
  Use BEFORE editing, renaming, splitting, refactoring or deleting an existing function or file (shows its source,
  callers and tests in one command), AFTER editing (finds newly broken links and changed lines no test protects),
  before merging or reviewing a branch, and when asked to find unused code or files, circular imports, broken imports
  or duplicate functions, or to review or clean up a codebase.
  Also checks HTML books for broken links, unreachable pages and terms used before they are defined.
  ใช้ก่อนแก้/ลบ/แยก/เปลี่ยนชื่อโค้ดเดิม, หลังแก้เสร็จ, ก่อน merge, ตรวจโค้ด, หาโค้ดตาย, import วน, แก้ตรงนี้กระทบอะไร,
  เทสต์คุมไหม, ตรวจหนังสือ, หาลิงก์เสีย.
  Not for logic bugs, style, or checking whether content is correct.
---

# Graph Review — check relationships with a graph

The scripts build the graph and run the checks (pure Python stdlib; run from inside any repo, no config needed).
Claude reads the real context, judges and explains — it does not compute the graph itself.

Write the full path in every command and run one command at a time; do not keep the path in a shell variable —
otherwise every call asks for permission.
(If `${CLAUDE_SKILL_DIR}` is not substituted, e.g. on claude.ai, use the folder this SKILL.md is in.)

## Writing or editing code

| When | Command | What you get |
|---|---|---|
| **Before** editing/deleting/renaming existing code | `python3 "${CLAUDE_SKILL_DIR}/scripts/look.py" name [name…]` | The source · callers with the calling line · what it uses · tests that reach it |
| **After** editing | `python3 "${CLAUDE_SKILL_DIR}/scripts/check_change.py"` | Newly introduced problems · changed lines no test covers (about 1 minute at most) |
| **Before merging** | `python3 "${CLAUDE_SKILL_DIR}/scripts/check_change.py" main` then `/code-review` | The above for the whole branch + logic bugs, which the graph cannot find |

`look.py` takes `name` · `file::name` · `file:line` · `file` (whole-file summary) and `A B --path` (how A reaches B).
Use it instead of grepping a name and opening files one by one — the source shown is the current file content; no need to re-read it.

**Skip it** for a small edit to something used in one file, or when the repo has no tests and no cross-file callers — just run the tests as usual.

After `check_change.py`:
- Newly introduced problems → fix before moving on.
- Lines no test covers → read them, then choose: write a test (numbers, money, risk, file writes) or tell the user why it is not worth it (UI text). Never write a test that copies the code just to silence the report.
- It reruns the repo's tests many times against deliberately broken code, **on a temporary copy**. If the tests touch a real database, service or account, use `--no-tests`.

Meaning, blind spots and options: `references/checks-change.md`

## Whole-repo review · book review · impact

**Read `references/full-review.md` before starting** — steps, report format, all commands and the ignore rules.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --keys --json <scratchpad>/findings.json   # all code in the repo
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --diff main        # who the changes affect, which tests to run, which files to regenerate
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze_code.py" --order            # run order of scripts that produce files for each other
python3 "${CLAUDE_SKILL_DIR}/scripts/analyze.py" --keys --json <scratchpad>/findings.json        # HTML book (needs a config)
```

- Results are heuristic: read the real context of every error/warn before reporting it.
- Never delete code on a "nothing calls it" result without searching the whole repo for that name first.
- Edit code or books only when the user asks · other people's repos are read-only.
- Never edit the skill's scripts to silence a result.

## Reference files — open only what you need

| Topic | File |
|---|---|
| What `look.py` / `check_change.py` output means, blind spots | `references/checks-change.md` |
| Whole-repo review steps, commands, rules | `references/full-review.md` |
| Triage: which results are real, with examples | `references/triage.md` |
| C1–C6 P1–P4 · S1–S5 · B1–B8 | `references/checks-code.md` · `checks-seam.md` · `checks-book.md` |
| Config and JSON | `references/schema.md` |
