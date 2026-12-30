#!/usr/bin/env python3
"""Check a book with a graph — dangling references · unreachable pages · terms used before defined · duplicate definitions, etc.

    python3 <skill>/scripts/analyze.py                 # report on the whole repo
    python3 .../analyze.py --changed docs/theory-part2.html               # which pages editing this page affects
    python3 .../analyze.py --where "Sharpe ratio"                         # where this term is defined/used
    python3 .../analyze.py --json findings.json --graph graph.json        # export for Claude to triage

Exits with code 1 if any error-level finding is not ignored (usable in pre-commit/CI)
Details of each check: references/checks-book.md
"""

import argparse
import fnmatch
import json
import os
import signal
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import extract_book as eb  # noqa: E402
import graphcore as gc  # noqa: E402

CHECKS = {
    "B1": "Dangling reference",
    "B2": "Page unreachable by links from the first page",
    "B3": "Term used before the chapter that defines it",
    "B4": "Term defined in more than one chapter",
    "B5": "Glossary-box term not found in the chapter body",
    "B6": "Reading order cannot be followed",
    "B7": "Chapter without a glossary box",
}
ICON = {"error": "❌", "warn": "⚠️", "info": "ℹ️"}
RANK = {"error": 0, "warn": 1, "info": 2}


def stem_of(nid):
    return nid.split(":", 1)[1]


class Analyzer:
    def __init__(self, graph):
        self.g = graph
        self.pages = graph.pages
        self.findings = []
        self.by_kind = {}
        for e in graph.edges:
            self.by_kind.setdefault(e["kind"], []).append(e)

    def add(self, check, severity, key, stem, line, message, **evidence):
        page = self.pages.get(stem)
        self.findings.append({
            "check": check, "severity": severity, "key": key,
            "file": page.rel if page else stem, "line": line,
            "message": message, "evidence": evidence,
        })

    def label(self, stem):
        p = self.pages[stem]
        return f"{stem} (chapter {p.order + 1})" if p.order is not None else stem

    # ── B1 ──
    def b1_dangling(self):
        grouped = {}
        for e in self.by_kind.get("links_to", []) + self.by_kind.get("refers_to", []):
            src = stem_of(e["src"])
            if e["dst"].startswith("missing:"):
                target = e.get("text") or stem_of(e["dst"])
                if e["kind"] == "refers_to":
                    msg = f"refers to <code>{target}</code> but no such file exists and it is not a listed external book (external in config)"
                else:
                    msg = f'links to "{target}", which does not exist'
                key, sev = f"B1|{src}|{target}", "error"
            elif e.get("anchor_ok") is False:
                target = f'{stem_of(e["dst"])}#{e["anchor"]}'
                msg = f'links to {target} but that page has no id="{e["anchor"]}"'
                key, sev = f"B1|{src}|{target}", "warn"
            else:
                continue
            g = grouped.setdefault(key, {"sev": sev, "src": src, "msg": msg, "lines": []})
            g["lines"].append(e["line"])
        for key, g in grouped.items():
            extra = f" ({len(g['lines'])} occurrences)" if len(g["lines"]) > 1 else ""
            self.add("B1", g["sev"], key, g["src"], g["lines"][0], g["msg"] + extra, lines=g["lines"])

    # ── B2 ──
    def b2_unreachable(self):
        adj = {"page:" + s: [] for s in self.pages}
        for e in self.by_kind.get("links_to", []):
            if e["dst"].startswith("page:") and e["dst"] != e["src"]:
                adj[e["src"]].append(e["dst"])
        roots = ["page:" + r.removesuffix(".html") for r in self.g.cfg["roots"]]
        missing = [stem_of(r) for r in roots if r not in adj]
        if missing:
            raise SystemExit(f"config: roots lists {', '.join(missing)}, which is not in docs")
        lost = set(adj) - gc.reachable(adj, roots)
        roots_txt = ", ".join(self.g.cfg["roots"])
        by_book = {}
        for stem, opened in self._lost_entrances(adj, lost):
            book = self.pages[stem].book
            if book and not opened:
                by_book.setdefault(book, []).append(stem)  # lone chapters of one book — merged into one finding
                continue
            msg = f"no link path from {roots_txt} reaches this page"
            if opened:
                preview = ", ".join(opened[:6]) + (" …" if len(opened) > 6 else "")
                msg += f" — a link to this one page would also open the way to {len(opened)} more: {preview}"
            self.add("B2", "warn", f"B2|{stem}", stem, 1, msg, opens=opened)
        for book, stems in by_book.items():
            stems.sort(key=lambda s: self.pages[s].order)
            total = len(next(b for b in self.g.books if b["id"] == book)["order"])
            msg = (f"[{book}] {len(stems)} of {total} chapters have no link path from {roots_txt} "
                   f"and do not link to each other: {', '.join(stems)} — the book should have a contents page that the first page links to")
            self.add("B2", "warn", f"B2|book:{book}", stems[0], 1, msg, pages=stems)

    @staticmethod
    def _lost_entrances(adj, lost):
        """Entrances of the unreachable pages: SCCs that no other unreachable page links into — linking one page opens the whole group
        Returns (entrance page, [pages that open along with it])"""
        sub = {u: [v for v in adj[u] if v in lost] for u in lost}
        comps = gc.strongly_connected_components(sub)
        comp_of = {n: i for i, c in enumerate(comps) for n in c}
        has_in = {comp_of[v] for u in sub for v in sub[u] if comp_of[u] != comp_of[v]}
        for i, comp in enumerate(comps):
            if i in has_in:
                continue
            entry = sorted(comp, key=lambda n: eb.natural_key(stem_of(n)))[0]
            opened = sorted((stem_of(n) for n in gc.reachable(sub, [entry]) if n != entry), key=eb.natural_key)
            yield stem_of(entry), opened

    # ── B3 ──
    def b3_forward_use(self):
        for book in self.g.books:
            members = set(book["order"])
            preview = set(book.get("preview", []))  # intro/map chapters that deliberately preview the whole book
            first_def = {}
            for tid, t in self.g.terms.items():
                orders = [self.pages[s].order for s, *_ in t["defined_at"] if s in members]
                if orders:
                    first_def[tid] = min(orders)
            for e in self.by_kind.get("mentions", []):
                src = stem_of(e["src"])
                tid = e["dst"]
                if src not in members or src in preview or tid not in first_def:
                    continue
                k = first_def[tid]
                j = self.pages[src].order
                if j >= k:
                    continue
                term = self.g.terms[tid]
                def_stem = book["order"][k]
                said = " / ".join(f'"{a}"' for a in e["as"])
                msg = (f'[{book["id"]}] uses {said} ({e["count"]}×) but this term is defined in '
                       f'{self.label(def_stem)} — this page is {self.label(src)}')
                # the reader's first encounter with the term has a forward pointer ("unfolds fully in Part III") = deliberate forward reference → info
                sev = "info" if e.get("first_pointed") else "warn"
                if sev == "info":
                    msg += " · the first use has a pointer to a later chapter nearby"
                self.add("B3", sev, f"B3|{src}|{term['label']}", src, e["line"], msg,
                         term=term["label"], defined_in=def_stem, lines=e["lines"])

    # ── B4 ──
    def b4_duplicate_definition(self):
        for tid, t in self.g.terms.items():
            stems = []
            for s, *_ in t["defined_at"]:
                if s not in stems:
                    stems.append(s)
            if len(stems) < 2:
                continue
            books = {self.pages[s].book for s in stems}
            sev = "warn" if len(books) == 1 else "info"
            where = ", ".join(f"{s}:{ln}" for s, ln, _ in t["defined_at"])
            scope = "in the same book" if sev == "warn" else "across books"
            msg = f'"{t["label"]}" is defined in {len(stems)} places {scope}: {where} (merged via aliases: {", ".join(t["aliases"])})'
            s0, l0, _ = t["defined_at"][0]
            self.add("B4", sev, f"B4|{t['label']}", s0, l0, msg, pages=stems, aliases=t["aliases"])

    # ── B5 ──
    def b5_glossary_not_in_body(self):
        mentioned = {(stem_of(e["src"]), e["dst"]) for e in self.by_kind.get("mentions", [])}
        for tid, t in self.g.terms.items():
            if not t["matchable"]:
                continue  # name too short to match reliably — cannot judge
            for s, line, tier in t["defined_at"]:
                if tier == "reference":
                    continue  # ⚪ reference-tier items are not promised to be taught in the chapter
                if (s, tid) not in mentioned:
                    msg = f'"{t["label"]}" is in the glossary box but was not found in the chapter body (searched for: {", ".join(t["matchable"])})'
                    self.add("B5", "info", f"B5|{s}|{t['label']}", s, line, msg)

    # ── B6 ──
    def b6_reading_order(self):
        linked = {(stem_of(e["src"]), stem_of(e["dst"])) for e in self.by_kind.get("links_to", [])
                  if e["dst"].startswith("page:")}
        for book in self.g.books:
            order = book["order"]
            gaps = [(a, b) for a, b in zip(order, order[1:]) if (a, b) not in linked]
            if gaps and len(gaps) == len(order) - 1:
                msg = (f"[{book['id']}] no chapter in the book links to the next chapter ({len(gaps)} pairs) — "
                       f"a reader who finishes a chapter has to find the next one themselves")
                self.add("B6", "warn", f"B6|book:{book['id']}", order[0], 1, msg, pairs=gaps)
                gaps = []
            for a, b in gaps:
                msg = f"[{book['id']}] {self.label(a)} has no link to the next chapter in the reading order, {self.label(b)}"
                self.add("B6", "warn", f"B6|{a}|{b}", a, 1, msg)
            for s in book["not_in_toc"]:
                msg = f"[{book['id']}] this chapter is not in the table of contents {book['order_from']} — appended to the reading order for now"
                self.add("B6", "info", f"B6|toc|{s}", s, 1, msg)

    # ── B7 ──
    def b7_no_glossary(self):
        for s in self.g.no_glossary:
            msg = f"[{self.pages[s].book}] no \"{self.g.cfg['glossary']['box_title']}\" box — B3–B5 cannot check this chapter"
            self.add("B7", "info", f"B7|{s}", s, 1, msg)

    def run(self, only=None):
        steps = [("B1", self.b1_dangling), ("B2", self.b2_unreachable), ("B3", self.b3_forward_use),
                 ("B4", self.b4_duplicate_definition), ("B5", self.b5_glossary_not_in_body),
                 ("B6", self.b6_reading_order), ("B7", self.b7_no_glossary)]
        for code, fn in steps:
            if not only or code in only:
                fn()
        self.findings.sort(key=lambda f: (f["check"], RANK[f["severity"]], eb.natural_key(f["file"]), f["line"]))
        return self.findings

    # ── B8 ──
    def impact(self, changed):
        """Which pages to re-check after editing these pages — two kinds

        refers: pages that link to or <code>-reference this page directly  {stem: [lines]}
        terms:  pages that use terms this page defines  {stem: [term names]} sorted by most terms used
        """
        out = {}
        for path in changed:
            stem = os.path.basename(path).removesuffix(".html")
            if stem not in self.pages:
                raise SystemExit(f"--changed: {path} not found in {os.path.relpath(self.g.cfg['_docs'])}")
            refers = {}
            for e in self.by_kind.get("links_to", []) + self.by_kind.get("refers_to", []):
                if e["dst"] == "page:" + stem and e["src"] != "page:" + stem:
                    refers.setdefault(stem_of(e["src"]), []).append(e["line"])
            defined_here = {tid for tid, t in self.g.terms.items() if any(s == stem for s, *_ in t["defined_at"])}
            terms = {}
            for e in self.by_kind.get("mentions", []):
                src = stem_of(e["src"])
                if e["dst"] in defined_here and src != stem:
                    terms.setdefault(src, []).append(self.g.terms[e["dst"]]["label"])
            order = sorted(terms, key=lambda s: (-len(terms[s]), eb.natural_key(s)))
            out[stem] = {"refers": {s: refers[s] for s in sorted(refers, key=eb.natural_key)},
                         "terms": {s: sorted(terms[s]) for s in order}}
        return out


# ───────────────────────── ignores and report ─────────────────────────

def apply_ignores(findings, cfg, ran=None):
    """Split out findings that match an ignore rule · stale rules (matching no finding) are counted only for the checks actually run (ran)"""
    rules = cfg.get("ignore", [])
    used = [0] * len(rules)
    kept, skipped = [], []
    for f in findings:
        hit = None
        for i, r in enumerate(rules):
            if fnmatch.fnmatchcase(f["key"], r["key"]):
                hit = i
                break
        if hit is None:
            kept.append(f)
        else:
            used[hit] += 1
            f["ignored_because"] = rules[hit].get("reason", "")
            skipped.append(f)
    stale = [r for r, n in zip(rules, used) if n == 0 and (ran is None or r["key"].split("|")[0] in ran)]
    return kept, skipped, stale


def where(graph, query):
    q = eb.norm(query, ci=True)
    hits = [tid for tid, t in graph.terms.items()
            if any(eb.norm(a, ci=True) == q for a in t["aliases"]) or q in eb.norm(t["label"], ci=True)]
    if not hits:
        print(f'no term "{query}" found in any glossary box')
        return
    for tid in hits:
        t = graph.terms[tid]
        print(f'■ {t["label"]}  aliases: {", ".join(t["aliases"])}  searched for: {", ".join(t["matchable"]) or "—"}')
        for s, ln, tier in t["defined_at"]:
            p = graph.pages[s]
            print(f"  defined  {p.rel}:{ln}  [{p.book} chapter {p.order + 1}]" + ("  (reference tier)" if tier == "reference" else ""))
        rows = [e for e in graph.edges if e["kind"] == "mentions" and e["dst"] == tid]
        rows.sort(key=lambda e: (graph.pages[stem_of(e["src"])].book or "~",
                                 graph.pages[stem_of(e["src"])].order or 0))
        for e in rows:
            p = graph.pages[stem_of(e["src"])]
            pos = f"[{p.book} chapter {p.order + 1}]" if p.book else ""
            lines = ", ".join(map(str, e["lines"][:8])) + (" …" if e["count"] > 8 else "")
            print(f"  used     {p.rel}  ×{e['count']} lines {lines}  {pos}  as {' / '.join(e['as'])}")


def print_report(graph, findings, skipped, stale, show_all, show_keys):
    n_terms = len(graph.terms)
    print(f"graph-review — {os.path.relpath(graph.cfg['_docs'])} · {len(graph.pages)} pages · "
          f"{len(graph.books)} books · {n_terms} terms · {len(graph.edges)} edges")
    count = {s: sum(1 for f in findings if f["severity"] == s) for s in RANK}
    print(f"Summary: ❌ {count['error']} · ⚠️ {count['warn']} · ℹ️ {count['info']}"
          + (f" · skipped by ignore rules {len(skipped)}" if skipped else ""))
    groups = {}
    for f in findings:
        groups.setdefault((f["check"], f["severity"]), []).append(f)
    for (check, sev), items in sorted(groups.items(), key=lambda kv: (RANK[kv[0][1]], kv[0][0])):
        print(f"\n{ICON[sev]} {check} {CHECKS[check]} ({len(items)})")
        if sev == "info" and not show_all:
            print("   pass --all to list them")
            continue
        for f in items:
            print(f"  {f['file']}:{f['line']}  {f['message']}")
            if show_keys:
                print(f"      key: {f['key']}")
    for r in stale:
        print(f"\nℹ️ ignore rule that no longer matches any finding (can be removed from config): {r['key']}\n   original reason: {r.get('reason', '')}")
    if not findings:
        print("\nAll checks passed ✓")


def print_impact(impact, show_all):
    for stem, rows in impact.items():
        refers, terms = rows["refers"], rows["terms"]
        total = len(set(refers) | set(terms))
        print(f"\n🔁 B8 after editing {stem}, re-check {total} pages")
        print(f"  refer to this page directly ({len(refers)}) — if you rename or move a heading, these pages must be fixed")
        for s, lines in refers.items():
            print(f"    {s}  lines {', '.join(map(str, lines[:6]))}")
        print(f"  use terms this page defines ({len(terms)}) — if a meaning changes, these pages must be re-read")
        shown = list(terms.items()) if show_all else list(terms.items())[:12]
        for s, labels in shown:
            more = f" +{len(labels) - 4}" if len(labels) > 4 else ""
            print(f"    {s}  ({len(labels)} terms: {', '.join(labels[:4])}{more})")
        if len(shown) < len(terms):
            print(f"    … {len(terms) - len(shown)} more pages (pass --all to see all)")


def main(argv=None):
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # can pipe into head without a traceback
    ap = argparse.ArgumentParser(description="Check an HTML book with graph theory")
    ap.add_argument("--config", help="default: tools/graph-review.json (searched upward from the current folder)")
    ap.add_argument("--only", help="only these checks, e.g. B1,B3")
    ap.add_argument("--all", action="store_true", help="also list info-level findings")
    ap.add_argument("--keys", action="store_true", help="show each finding's key (for writing ignore rules)")
    ap.add_argument("--changed", nargs="+", metavar="FILE", help="B8: which pages editing these files affects")
    ap.add_argument("--where", metavar="TERM", help="where this term is defined and used")
    ap.add_argument("--json", metavar="PATH", help="write all findings as JSON")
    ap.add_argument("--graph", metavar="PATH", help="write the graph as JSON")
    args = ap.parse_args(argv)

    cfg = eb.load_config(args.config)
    graph = eb.build(cfg)
    if args.graph:
        with open(args.graph, "w", encoding="utf-8") as fh:
            json.dump(graph.to_json(), fh, ensure_ascii=False, indent=1)
    if args.where:
        where(graph, args.where)
        return 0

    an = Analyzer(graph)
    only = set(args.only.upper().split(",")) if args.only else None
    findings, skipped, stale = apply_ignores(an.run(only), cfg, ran=only)
    impact = an.impact(args.changed) if args.changed else {}

    if args.changed:
        print_impact(impact, args.all)
    else:
        print_report(graph, findings, skipped, stale, args.all, args.keys)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"findings": findings, "ignored": skipped, "stale_ignores": stale,
                       "impact": impact}, fh, ensure_ascii=False, indent=1)
    return 1 if any(f["severity"] == "error" for f in findings) and not args.changed else 0


if __name__ == "__main__":
    sys.exit(main())
