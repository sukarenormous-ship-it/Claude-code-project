"""The pages Claude reads: a long one opens with its contents (Claude may see only the first lines), and no link leads nowhere."""
import re

import pytest
from codecraft.paths import ART_DIR, SKILL_DIR

PAGES = [SKILL_DIR / "SKILL.md", SKILL_DIR / "scripts" / "MAP.md", *sorted((SKILL_DIR / "references").glob("*.md"))]


def headings(page, level="##+ "):
    text = re.sub(r"^```.*?^```", "", page.read_text(encoding="utf-8"), flags=re.M | re.S)
    return [h.strip() for h in re.findall(rf"^{level}(.+)$", text, re.M)]


def anchor(heading):
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
    return "".join(c for c in plain if c.isalnum() or c in " -_" or "\u0e30" <= c <= "\u0e4e").replace(" ", "-")


@pytest.mark.parametrize("page", [p for p in PAGES if p.parent.name == "references"], ids=lambda p: p.stem)
def test_a_page_over_100_lines_opens_with_its_contents(page):
    lines = page.read_text(encoding="utf-8").splitlines()
    if len(lines) > 100:
        missing = [h for h in headings(page, "## ") if h != "Contents" and f"](#{anchor(h)})" not in "\n".join(lines[:30])]
        assert not missing, f"not in the contents of {page.name}: {missing}"


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_every_link_leads_somewhere(page):
    dead = []
    for path, part in re.findall(r"\]\(([^)#\s:]*)(?:#([^)\s]+))?\)", page.read_text(encoding="utf-8")):
        target = (page.parent / path) if path else page
        if not target.exists() or part and target.suffix == ".md" and part not in map(anchor, headings(target, "#+ ")):
            dead.append(f"{path}#{part}")
    assert not dead


def test_every_page_is_named_in_skill_md():
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert [p.name for p in PAGES[1:] if p.name not in text] == []


def test_every_picture_a_page_names_is_kept_and_every_kept_one_is_named():
    kept = {p.stem for p in ART_DIR.glob("*.png")}
    for page in SKILL_DIR.rglob("*.md"):
        named = set(re.findall(r"\bart:([a-z-]*[a-z])\b(?!-)", page.read_text(encoding="utf-8")))
        assert named <= kept, f"{page.name} names {sorted(named - kept)}: not in assets/art"
    told = (SKILL_DIR / "references" / "visual-system.md").read_text(encoding="utf-8")
    assert not [p for p in sorted(kept) if f"`{p}`" not in told]


def test_what_the_example_outline_keeps_for_later_names_the_clip_that_will_tell_it():
    kept = [line for line in (SKILL_DIR / "references" / "example-rsi.md").read_text(encoding="utf-8").splitlines() if line.startswith("- เก็บ")]
    assert kept and all(re.match(r"- เก็บ → คลิป\S* ?.*: \S", line) for line in kept), kept
