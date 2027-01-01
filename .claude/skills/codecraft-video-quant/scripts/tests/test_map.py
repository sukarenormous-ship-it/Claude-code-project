"""MAP.md is what a person reads before changing the toolkit: the code has to be laid out as it says."""
import ast
import re
from pathlib import Path

from codecraft.episode import fingerprint
from codecraft.paths import CODE_DIR

MAP = (Path(__file__).parents[1] / "MAP.md").read_text(encoding="utf-8")
CODE = sorted(p.relative_to(CODE_DIR) for p in CODE_DIR.rglob("*.py") if p.name != "__init__.py")


def used_by(file: Path) -> set[str]:
    """The folders, and the files beside them, that this file imports from."""
    out = set()
    for node in ast.walk(ast.parse((CODE_DIR / file).read_text(encoding="utf-8"))):
        if isinstance(node, ast.ImportFrom) and node.level:
            place = [*file.parts[:-1][:len(file.parts) - node.level], *(node.module or "").split(".")]
            out |= {place[0]} if place[0] else {a.name for a in node.names}
    return out - {file.parts[0]}


def test_a_folder_uses_only_the_ones_before_it():
    line = next(x for x in MAP.splitlines() if x.startswith("`paths`") and "\u2192" in x)
    levels = [re.findall(r"`([\w.]+)`", part) for part in line.split("\u2192")]
    level = {name: i for i, names in enumerate(levels) for name in names}
    assert {f.parts[0].removesuffix(".py") for f in CODE} <= {*level, "signals"}
    wrong = {str(f): sorted(late) for f in CODE if f.parts[0] != "signals"
             if (late := {u for u in used_by(f) if level.get(u, 99) > level[f.parts[0].removesuffix(".py")]})}
    assert not wrong
    assert {u for f in CODE if f.parts[0] == "signals" for u in used_by(f)} <= {"paths", "files"}


def test_a_name_that_starts_with_a_line_is_used_in_its_own_file_only():
    taken = [(str(f), a.name) for f in CODE for n in ast.walk(ast.parse((CODE_DIR / f).read_text(encoding="utf-8")))
             if isinstance(n, ast.ImportFrom) for a in n.names if a.name.startswith("_")]
    assert not taken


def test_every_code_file_is_on_the_map():
    templates = {f for f in CODE if f.parts[0] == "scenes"}                   # one row covers them: `scenes/<template>.py`
    assert not [str(f) for f in CODE if f not in templates and f.as_posix() not in MAP]


def test_the_files_that_draw_are_there():
    assert all((CODE_DIR / name).exists() for name in fingerprint.DRAWS)
