#!/usr/bin/env python3
"""After editing code: which problems were newly introduced, and which changed lines no test covers

    python3 <skill>/scripts/check_change.py             # uncommitted work · if all committed, compares with the main branch
    python3 .../check_change.py main                    # compare with the given commit/branch
    python3 .../check_change.py --no-tests              # graph only, no test run (fast)
    python3 .../check_change.py --budget 180             # big change: allow more time

1. Newly introduced problems (seam.py): broken/circular imports, code nothing calls, missing routes, etc. — only those not in BASE
2. Plants small bugs in the changed lines, on a temporary copy, then runs the tests the graph says reach them (mutate.py)
Exit code 1 when a newly introduced problem is error level · details and triage: references/checks-change.md
"""

import argparse
import os
import signal
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402
import mutate  # noqa: E402
import seam  # noqa: E402
from analyze import ICON, RANK, apply_ignores  # noqa: E402


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def default_base(repo):
    """(commit, description): uncommitted work → HEAD · none → the fork point from the main branch"""
    if git(repo, "status", "--porcelain"):
        return "HEAD", "uncommitted work"
    head = git(repo, "rev-parse", "HEAD")
    names = [git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD"), "origin/main", "origin/master", "main", "master"]
    for name in filter(None, names):
        mb = git(repo, "merge-base", "HEAD", name)
        if mb and mb != head:
            return mb, f"since branching from {name}"
    if git(repo, "rev-parse", "--verify", "-q", "HEAD~1"):
        return "HEAD~1", "last commit"
    raise SystemExit("no base found — pass a commit or branch")


def plan(repo, base, cfg, an):
    """Bugs to plant, with the tests for each point · and the points no test reaches at all"""
    changes = ac.diff_ranges(repo, base, [os.path.relpath(r, repo) for r in cfg["_roots"]])
    known = an.known_files()
    items, untested, tests_of = [], {}, {}
    for rel, ranges in sorted(changes.items()):
        if rel not in known or seam.is_test(rel) or not rel.endswith((".py", *mutate.JS)):
            continue
        with open(os.path.join(repo, rel), encoding="utf-8", newline="") as fh:
            src = fh.read()
        lines = {x for a, b in ranges for x in range(a, b + 1)} if ranges else None
        try:
            found = mutate.mutants_of(rel, src, lines)
        except SyntaxError:
            continue
        for m in found:
            seeds = frozenset(an.symbols_at(rel, [(m["line"], m["line"])]))
            if seeds not in tests_of:
                files = []
                for t in an._code_impact(seeds)["tests"]:
                    if ac.file_of(t) not in files:
                        files.append(ac.file_of(t))
                tests_of[seeds] = files
            sym = next((ac.qual_of(s) for s in sorted(seeds) if s.startswith("sym:")), "") or "file-level code"
            m.update(file=rel, symbol=sym, tests=tests_of[seeds])
            if m["tests"]:
                items.append(m)
            else:
                u = untested.setdefault((rel, sym), {"file": rel, "symbol": sym, "line": m["line"], "points": 0})
                u["points"] += 1
                u["line"] = min(u["line"], m["line"])
    return items, list(untested.values())


def show_problems(found, show_all):
    shown = [f for f in found if f["severity"] != "info" or show_all]
    # S4 duplicates part 2, which is more detailed
    shown = [f for f in shown if f["check"] != "S4"]
    print(f"\n1) Newly introduced problems ({len(shown)})" + ("" if shown else " — none found ✓"))
    for f in sorted(shown, key=lambda f: (RANK[f["severity"]], f["check"], f["key"])):
        print(f"  {ICON[f['severity']]} {f['file']}:{f['line']}  {f['message']}")
    hidden = sum(f["severity"] == "info" for f in found)
    if hidden and not show_all:
        print(f"  ℹ️ {hidden} more are informational (where new code touches existing code, etc.) — --all to see them")


def show_tests(repo, res, untested, limit):
    print("\n2) Changed lines: covered by a test?")
    for u in untested[:limit]:
        print(f"  ⚠️ {u['file']}:{u['line']}  {u['symbol']} — no test reaches it")
    for rel, lines in res["not_loaded"].items():
        print(f"  ⚠️ {rel}:{min(lines)}  no test runs this file (breaking the whole file still passes the tests)")
    ran = res["killed"] + len(res["survived"])
    if ran:
        print(f"  planted {ran} bugs in {res['seconds']}s: caught by tests {res['killed']} · undetected {len(res['survived'])}")
    elif res["total"] == 0 and not untested:
        print("  no code in the changed part where a bug can be planted")
    cache = {}

    def code(rel, line):
        if rel not in cache:
            with open(os.path.join(repo, rel), encoding="utf-8", errors="replace") as fh:
                cache[rel] = fh.read().splitlines()
        return cache[rel][line - 1].strip()[:100]

    groups = {}  # function → line → surviving bugs
    for s in res["survived"]:
        if s["strong"]:
            groups.setdefault((s["file"], s["symbol"]), {}).setdefault(s["line"], []).append(s["what"])
    shown = 0
    for (rel, sym), by_line in sorted(groups.items(), key=lambda kv: -sum(map(len, kv[1].values()))):
        n, tried = sum(map(len, by_line.values())), res["tried"][f"{rel}::{sym}"]
        print(f"  ⚠️ {rel}  {sym} — planted {tried} bugs, undetected {n}"
              + (" (tests pass through but never check this part's result)" if n == tried > 2 else ""))
        for line, whats in sorted(by_line.items()):
            if shown < limit:
                print(f"       {line}: {' · '.join(dict.fromkeys(whats))}  ▸ {code(rel, line)}")
            shown += 1
    if shown > limit:
        print(f"  … {shown - limit} more lines (--limit {shown})")
    weak = [s for s in res["survived"] if not s["strong"]]
    if weak:
        print(f"  ℹ️ exact boundary values (< vs <=) not covered by a test, {len(weak)} points: "
              + ", ".join(f"{s['file']}:{s['line']}" for s in weak[:6]) + (" …" if len(weak) > 6 else ""))
    if res["not_run"]:
        print(f"  {res['not_run']} of {res['total']} points not tried yet (time or count limit reached — raise with --budget/--max)"
              " · most of the time goes to calculation code")
    for t, names in res["partly_red"].items():
        print(f"  ❗ {t} has {len(names)} tests already failing (the rest are used to judge): {', '.join(n[:70] for n in names[:3])}")
    if res["red_tests"]:
        print(f"  ❗ tests already failing before any bug was planted, so not used to judge: {', '.join(res['red_tests'][:6])}"
              " (really failing, or relying on files git does not track)")
    if res["unknown_tests"]:
        print(f"  ❗ not used (unknown how to run, too slow, or a helper of another test): {', '.join(res['unknown_tests'][:6])}")
    if res["no_green_test"]:
        print(f"  ❗ {res['no_green_test']} points have no test usable to judge them")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check the work just edited: new problems + lines no test covers")
    ap.add_argument("base", nargs="?")
    ap.add_argument("--no-tests", action="store_true", help="do not run tests")
    ap.add_argument("--budget", type=float, default=45, help="max seconds for the test-running part (45)")
    ap.add_argument("--max", type=int, default=400, help="max number of bugs (400)")
    ap.add_argument("--jobs", type=int, help="parallel runs (default: up to 4)")
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    repo = os.path.realpath(ec.git_toplevel(os.getcwd()))
    base, why = (a.base, "") if a.base else default_base(repo)
    found, cfg, st, an = seam.run(repo, base)
    found, skipped, _ = apply_ignores(found, cfg)
    print(f"graph-review check-change — new files {sum(s == 'new' for s in st.values())} · "
          f"changed files {sum(s == 'changed' for s in st.values())} vs {base[:12]}" + (f" ({why})" if why else ""))
    show_problems(found, a.all)
    items, untested = plan(repo, base, cfg, an)
    res = None
    if a.no_tests:
        print(f"\n2) Test run skipped (--no-tests) · {len(items)} points could be tried")
    else:
        res = mutate.run(repo, ec.tracked_files(repo), items, a.jobs, a.budget, a.max)
        show_tests(repo, res, untested, a.limit)
    ac.write_json(a.json, {"base": base, "findings": found, "skipped": skipped, "untested": untested, "mutation": res})
    return 1 if any(f["severity"] == "error" for f in found) else 0


if __name__ == "__main__":
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # … | head closing the pipe early is not an error
    sys.exit(main())
