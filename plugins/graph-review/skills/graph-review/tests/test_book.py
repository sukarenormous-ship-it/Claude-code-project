"""Tests graph building and checks B1–B8 on a mock book with planted faults (fixtures/book)

Every planted fault must be caught "exactly" and no other finding may appear — if you change a checker and the findings change,
decide whether the new finding is right or wrong before editing EXPECTED

    python3 -m unittest discover -s <skill>/tests
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import analyze  # noqa: E402
import extract_book as eb  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "book", "graph-review.json")

EXPECTED = {
    # key: severity
    "B1|bk-part1|bk-part9": "error",          # <code> refers to a chapter with no file
    "B1|bk-part1|missing.html": "error",      # <a href> to a file that does not exist
    "B1|bk-part1|bk-part2#nope": "warn",      # anchor the target page lacks
    "B2|orphan": "warn",                      # orphan↔orphan2 cycle has no way in — one entrance reported
    "B2|book:bk": "warn",                     # nothing links to bk-part4
    "B3|bk-part1|Beta Term": "warn",          # used before the chapter that defines it
    "B3|bk-part1|Gamma Term": "info",         # used early, but "เจอกันใน" points forward
    "B4|Alpha Term": "warn",                  # defined twice in the same book
    "B5|bk-part2|Delta Term": "info",         # in the glossary box but not in the chapter body
    "B6|bk-part2|bk-part3": "warn",           # no link to the next chapter
    "B6|bk-part3|bk-part4": "warn",
    "B6|toc|bk-part4": "info",                # not in the table of contents
    "B7|bk-part4": "info",                    # no glossary box
}


def run_fixture(ignore=None):
    cfg = eb.load_config(FIXTURE)
    if ignore is not None:
        cfg["ignore"] = ignore
    graph = eb.build(cfg)
    an = analyze.Analyzer(graph)
    findings, skipped, stale = analyze.apply_ignores(an.run(), cfg)
    return graph, an, findings, skipped, stale


class PlantedFaults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph, cls.an, cls.findings, _, _ = run_fixture()
        cls.by_key = {f["key"]: f for f in cls.findings}

    def test_exactly_the_planted_faults(self):
        got = {f["key"]: f["severity"] for f in self.findings}
        self.assertEqual(got, EXPECTED)

    def test_forward_use_points_to_the_right_line(self):
        f = self.by_key["B3|bk-part1|Beta Term"]
        with open(os.path.join(os.path.dirname(FIXTURE), "bk-part1.html"), encoding="utf-8") as fh:
            line = fh.read().split("\n")[f["line"] - 1]
        self.assertIn("Beta Term", line)
        self.assertEqual(f["evidence"]["defined_in"], "bk-part3")

    def test_unreachable_cycle_reports_what_it_opens(self):
        self.assertEqual(self.by_key["B2|orphan"]["evidence"]["opens"], ["orphan2"])

    def test_impact_of_changing_a_chapter(self):
        impact = self.an.impact(["bk-part3.html"])["bk-part3"]
        self.assertEqual(list(impact["refers"]), ["index"])                       # the contents page links to this page
        self.assertEqual(impact["terms"], {"bk-part1": ["Beta Term", "Gamma Term"]})  # uses this page's terms


class GlossaryParsing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graph = eb.build(eb.load_config(FIXTURE))

    def defined_in(self, stem):
        return sorted(t["label"] for t in self.graph.terms.values()
                      if any(s == stem for s, *_ in t["defined_at"]))

    def test_dots_inside_a_definition_are_not_terms(self):
        # "Alpha Term = นิยาม · มีจุดคั่น · ในนิยาม" must yield a single term
        self.assertEqual(self.defined_in("bk-part1"), ["Alpha Term", "คำไทยยาวพอ"])

    def test_red_and_white_tier_format(self):
        self.assertEqual(self.defined_in("bk-part3"), ["Beta Term", "Epsilon Term", "Gamma Term", "Zeta Term"])
        tiers = {t["label"]: d[2] for t in self.graph.terms.values() for d in t["defined_at"] if d[0] == "bk-part3"}
        self.assertEqual(tiers["Beta Term"], "core")
        self.assertEqual(tiers["Epsilon Term"], "reference")

    def test_external_and_non_reference_code(self):
        kinds = {n: k for n, k in self.graph.nodes_extra.items()}
        self.assertEqual(kinds.get("ext:ext-part1"), "external")
        self.assertNotIn("missing:not-a-ref", kinds)


class Aliases(unittest.TestCase):
    def test_paren_abbreviation_and_translation(self):
        self.assertIn("IV", eb.split_aliases("Implied vol (IV)", True))
        self.assertIn("base rate", eb.split_aliases("ฐาน (base rate)", True))

    def test_mixed_qualifier_in_paren_is_not_an_alias(self):
        self.assertNotIn("ของ edge", eb.split_aliases("half-life (ของ edge)", True))

    def test_shared_suffix_slash(self):
        al = eb.split_aliases("Local/Stochastic Vol", False)
        self.assertIn("Local Vol", al)
        self.assertNotIn("Local", al)

    def test_three_way_slash_is_a_list(self):
        self.assertEqual(eb.split_aliases("level/slope/curvature", False), ["level/slope/curvature"])


class Matching(unittest.TestCase):
    def test_nested_terms_both_count(self):
        m = eb.Matcher({"copula": "t:copula", "Gaussian copula": "t:gauss"})
        self.assertEqual({tid for _, _, tid in m.find("a Gaussian copula b")}, {"t:copula", "t:gauss"})

    def test_prefix_term_at_same_start(self):
        m = eb.Matcher({"Delta": "t:d", "Delta-Gamma approximation": "t:dg"})
        self.assertEqual({tid for _, _, tid in m.find("use Delta-Gamma approximation")}, {"t:d", "t:dg"})

    def test_word_boundary_and_case(self):
        m = eb.Matcher({"carry": "t:c", "VaR": "t:v"})
        self.assertEqual(m.find("carryover var"), [])
        self.assertEqual([tid for _, _, tid in m.find("Carry and VaR")], ["t:c", "t:v"])

    def test_thai_word_split_by_inline_tag(self):
        body = eb.BodyText("<p>คำไทย<strong>ยาวพอ</strong> &amp; ต่อ</p>", [])
        self.assertIn("คำไทยยาวพอ & ต่อ", body.text)
        self.assertTrue(body.text.startswith("\n"))  # <p> becomes a paragraph edge
        i = body.text.index("&")
        self.assertEqual(body.orig(i), "<p>คำไทย<strong>ยาวพอ</strong> ".__len__())


class Ignores(unittest.TestCase):
    def test_ignore_with_glob_and_stale_rule(self):
        rules = [{"key": "B7|*", "reason": "test"}, {"key": "B9|none", "reason": "stale"}]
        _, _, findings, skipped, stale = run_fixture(ignore=rules)
        self.assertNotIn("B7|bk-part4", {f["key"] for f in findings})
        self.assertEqual([f["key"] for f in skipped], ["B7|bk-part4"])
        self.assertEqual([r["key"] for r in stale], ["B9|none"])


if __name__ == "__main__":
    unittest.main()
