"""Evidence a machine can check: rerun the script that made the numbers, find the quoted passage on its page."""
from __future__ import annotations

import csv
import hashlib
import html
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

RERUN_SECONDS = 120
PAGE_SECONDS = 15
MIN_PASSAGE = 20        # characters of quote, spaces not counted
MIN_PAGE = 500          # less text than this is a login wall or a page that needs JavaScript
READABLE = ("text/html", "text/plain", "application/xhtml+xml")


class EvidenceError(Exception):
    """The evidence could not be produced at all (the script failed or ran too long)."""


def _flat(node, path=""):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from _flat(v, f"{path}.{k}" if path else str(k))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _flat(v, f"{path}.{i}" if path else str(i))
    else:
        yield path, node


def _same(a, b) -> bool:
    try:
        return math.isclose(float(a), float(b), rel_tol=1e-6, abs_tol=1e-6)
    except (TypeError, ValueError):
        return a == b


def _differs(old: Path, new: Path) -> str | None:
    """The first difference between two data files, or None."""
    if old.suffix == ".json":
        a, b = (dict(_flat(json.loads(p.read_text(encoding="utf-8")))) for p in (old, new))
        for key in sorted(set(a) | set(b)):
            if key not in a or key not in b or not _same(a[key], b[key]):
                return f"{key} is {a.get(key, 'missing')} in the episode, and {b.get(key, 'missing')} when the script runs again"
        return None
    with old.open(newline="", encoding="utf-8-sig") as fa, new.open(newline="", encoding="utf-8-sig") as fb:
        a, b = list(csv.reader(fa)), list(csv.reader(fb))
    if len(a) != len(b):
        return f"{len(a)} rows in the episode, and {len(b)} when the script runs again"
    for i, (ra, rb) in enumerate(zip(a, b)):
        for j, (x, y) in enumerate(zip(ra, rb)):
            if not _same(x, y) or len(ra) != len(rb):
                col = a[0][j] if a and j < len(a[0]) else f"column {j + 1}"
                return f"row {i}, {col} is {x} in the episode, and {y} when the script runs again"
    return None


def rerun(ep_dir: Path | str, script: str, timeout: float = RERUN_SECONDS) -> list[str]:
    """Run an episode's data script on a copy of its folder. Returns what came out different (empty = same)."""
    src = Path(ep_dir) / script
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / src.parent.name
        shutil.copytree(src.parent, work)
        try:
            run = subprocess.run([sys.executable, src.name], cwd=work, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            raise EvidenceError(f"{script} ran longer than {timeout:g} s; make it faster, or have it read saved results") from None
        if run.returncode:
            raise EvidenceError(f"{script} failed when run again: {' | '.join(run.stderr.strip().splitlines()[-3:])}")
        out = []
        for new in sorted(p for p in work.rglob("*") if p.suffix in (".json", ".csv")):
            old = src.parent / new.relative_to(work)
            if old.is_file() and (why := _differs(old, new)):
                out.append(f"{old.relative_to(ep_dir).as_posix()}: {why}")
    return out


def folder_digest(folder: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(q for q in folder.rglob("*") if q.is_file() and "__pycache__" not in q.parts):
        h.update(p.relative_to(folder).as_posix().encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def _squash(text: str) -> str:
    text = html.unescape(text).translate(str.maketrans("‘’“”–—", "''\"\"--"))
    return re.sub(r"\[\d+\]|\s+", "", text).lower()


def page_text(url: str, timeout: float = PAGE_SECONDS) -> str | None:
    """The readable text of a web page, or None when the tool cannot read it."""
    if not re.match(r"https?://", url):
        return None
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; fact-check)",
                                               "Accept": "text/html,text/plain"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            if r.headers.get_content_type() not in READABLE:
                return None
            raw, charset = r.read(5_000_000), r.headers.get_content_charset() or "utf-8"
    except (OSError, ValueError):               # URLError, HTTPError and timeouts are all OSError
        return None
    try:
        text = raw.decode(charset, "replace")
    except LookupError:
        text = raw.decode("utf-8", "replace")
    text = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1\s*>", " ", text)
    return re.sub(r"(?s)<[^>]+>", " ", text)


def find_passage(url: str, passage: str, timeout: float = PAGE_SECONDS) -> str:
    """"found", "absent" (the page was read and does not say it), or "unreachable" (the tool could not read the page)."""
    want = _squash(passage)
    if len(want) < MIN_PASSAGE:
        raise ValueError(f"the passage must be at least {MIN_PASSAGE} characters to prove anything")
    text = page_text(url, timeout)
    if text is None or len(have := _squash(text)) < MIN_PAGE:
        return "unreachable"
    return "found" if want in have else "absent"


def remembered(ep_dir: Path | str, key: str, make, fresh: bool = False, forget=()):
    """make() once per key; the answer is kept in build/facts/evidence.json. With no make, only what is
    already known. An answer listed in `forget` is returned but asked for again next time."""
    path = Path(ep_dir) / "build" / "facts" / "evidence.json"
    known = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    if make is None:
        return known.get(key)
    if fresh or key not in known:
        answer = make()
        if answer in forget:
            return answer
        known[key] = answer
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(known, ensure_ascii=False, indent=1), encoding="utf-8")
    return known[key]
