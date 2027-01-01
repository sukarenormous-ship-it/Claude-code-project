#!/usr/bin/env python3
"""The skill as one ZIP to upload to claude.ai: `python3 bundle.py <folder to write it in>`. It names what the site would refuse, and then writes nothing.
What is only of use when the toolkit itself is changed stays behind: that is done in the repository, then the ZIP is made again."""
import re
import sys
import zipfile
from pathlib import Path

STAYS = {"tests", "run_tests.sh", "same_pictures.py", "graph-review.json", "bundle.py"}     # in scripts/
MOST_ENTRIES, MOST_BYTES, MOST_DESCRIPTION = 200, 30_000_000, 1024       # references/new-machine.md says where these come from


def files(skill: Path) -> list[Path]:
    """What goes in, as paths below the skill's folder."""
    found = (p.relative_to(skill) for p in sorted(skill.rglob("*")) if p.is_file())
    return [p for p in found if not any(x.startswith(".") or x == "__pycache__" for x in p.parts)
            and not (p.parts[0] == "scripts" and p.parts[1] in STAYS)]


def _front(skill: Path, key: str) -> str:
    front = (skill / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
    value = re.search(rf"^{key}:(.*(?:\n[ ]+.*)*)", front, re.M)
    return " ".join(value.group(1).replace(">-", "").split()) if value else ""


def problems(skill: Path, chosen: list[Path]) -> list[str]:
    wrong = []
    entries = len(set(chosen) | {parent for p in chosen for parent in p.parents})
    size = sum((skill / p).stat().st_size for p in chosen)
    if entries > MOST_ENTRIES:
        wrong.append(f"{entries} files and folders; the site takes {MOST_ENTRIES}")
    if size > MOST_BYTES:
        wrong.append(f"{size / 1e6:.1f} MB; the site takes {MOST_BYTES / 1e6:.0f} MB")
    if sum(p.name.lower() == "skill.md" for p in chosen) != 1:
        wrong.append("there must be one SKILL.md, at the top")
    wrong += [f"{p}: a zip inside the zip is refused" for p in chosen if p.suffix in (".zip", ".skill")]
    if _front(skill, "name") != skill.name:
        wrong.append(f"SKILL.md is named {_front(skill, 'name')}, its folder {skill.name}")
    said = _front(skill, "description")
    if not 0 < len(said) <= MOST_DESCRIPTION or "<" in said or ">" in said:
        wrong.append(f"the description has {len(said)} characters: 1 to {MOST_DESCRIPTION}, without < or >")
    for page in (p for p in chosen if p.suffix == ".md"):
        for link in re.findall(r"\]\(([^)#\s:]+)(?:#[^)]*)?\)", (skill / page).read_text(encoding="utf-8")):
            target = (skill / page.parent / link).resolve()
            if not any(target == (skill / p).resolve() or target in (skill / p).resolve().parents for p in chosen):
                wrong.append(f"{page} links to {link}, which is not in the ZIP")
    return wrong


def main(argv: list[str], skill: Path = Path(__file__).resolve().parents[1]) -> int:
    if len(argv) != 1 or not Path(argv[0]).is_dir():
        print("usage: python3 bundle.py <an existing folder to write the ZIP in>")
        return 2
    chosen = files(skill)
    if wrong := problems(skill, chosen):
        print("not written:\n  " + "\n  ".join(wrong))
        return 1
    out = Path(argv[0]) / f"{skill.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in chosen:
            z.write(skill / p, f"{skill.name}/{p.as_posix()}")
    print(f"{out}: {len(chosen)} files, {out.stat().st_size / 1e6:.1f} MB, version {re.search(r'version: *(\S+)', (skill / 'SKILL.md').read_text(encoding='utf-8')).group(1)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
