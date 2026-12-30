# Seam check — does the new work fit the existing code

`seam.py BASE` compares the code now with BASE (the commit before the work started) and reports only where new code touches existing code.
Ordinary work uses `check_change.py`, which already includes S1–S3, S5; use `seam.py` directly to walk every touch point in a big change.
Read-only: the code at BASE is extracted to a temp folder with `git archive`.

| Code | Catches | Level |
|---|---|---|
| S1 | `analyze_code.py` findings not in BASE — separates old debt from what was just added | same as the original finding · complexity (C3) is always info |
| S2 | import/call edges between new code and existing code, both directions — counts new files and new functions in existing files (key ends in `|new`/`|old`) | info |
| S3 | same name used without an import: `localStorage`/`sessionStorage`/`indexedDB` · `/api/…` · data files · env | calling a missing route = error · new route nothing calls = warn · the rest info |
| S4 | exports in new files, or changed existing code, that no test reaches (`check_change.py` answers this in more detail) | warn |
| S5 | CSS rules in new files that use only existing classes, so they affect existing pages | warn |

## Triage
- S2 in the "existing code uses new code" direction is where existing code can break; look there first
- S3 shared items: open both sides and check that the data format matches, and who clears it, who backs it up
- S4 that is a route or file reader → write a test · a screen checked in the browser → say which suite covers it

## Blind spots (check by hand every time)
- Conditions on existing page/mode names that do not know the new value (`tab !== "settings"`) → search everywhere that variable is compared
- Two parts on the same page, neither aware the other changed → must be used together for real in the browser
- Rules in the repo's docs (checksum files, check suites that must run) → read the handoff docs and the combined check script, then run them all
- Numbers → compare with the existing calculation engine on the same data
- Behaviour of existing pages → walk the site reproducibly before and after, then compare · two servers must never share one `node_modules` (bundler caches collide)
- Names built at runtime (`"/api/" + x`) and classes set from variables
