"""Evidence a machine can check: rerun the script that made the numbers, find the quoted passage on its page."""
from __future__ import annotations

import csv
import hashlib
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from ..files import read_json, write_json
from ..paths import SCRIPTS_DIR
from .numbers import RESULTS

RERUN_SECONDS = 120
PAGE_SECONDS = 15
MIN_PASSAGE = 20        # characters of quote, spaces not counted
MIN_PAGE = 500          # less text than this is a login wall or a page that needs JavaScript
MAX_PAGE = 5_000_000    # bytes read from one page
READABLE = ("text/html", "text/plain", "application/xhtml+xml")


class EvidenceError(Exception):
    """The evidence could not be produced at all (the script failed or ran too long)."""


class Unwritten(EvidenceError):
    """The script ran, and did not write a file the claims take their numbers from."""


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
        x, y = float(a), float(b)
    except (TypeError, ValueError):
        return a == b
    return (math.isnan(x) and math.isnan(y)) or math.isclose(x, y, rel_tol=1e-6, abs_tol=1e-6)


def _differs(old: Path, new: Path) -> str | None:
    """The first difference between two data files, or None."""
    if old.suffix == ".json":
        a, b = (dict(_flat(read_json(p, shape=object))) for p in (old, new))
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


def rerun(ep_dir: Path | str, script: str, timeout: float = RERUN_SECONDS, must_write: tuple[str, ...] = ()) -> list[str]:
    """Run an episode's data script on a copy of its folder. Returns what came out different (empty = same).

    `must_write` names files (relative to the episode) the script has to produce: they are removed from the
    copy first, so a script that writes nothing cannot pass by leaving the old file in place. The script is
    run from its own folder, and when that does not produce them, from the episode folder."""
    ep_dir = Path(ep_dir)
    src = ep_dir / script
    rel = src.parent.relative_to(ep_dir)
    missing: list[str] = []
    ran = False
    for cwd in (rel, Path(".")):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "episode"
            shutil.copytree(src.parent, root / rel)
            for name in must_write:
                (root / name).unlink(missing_ok=True)
            try:
                run = subprocess.run([sys.executable, str((root / script).relative_to(root / cwd))], cwd=root / cwd,
                                     env={**os.environ, "PYTHONPATH": str(SCRIPTS_DIR)},
                                     capture_output=True, text=True, timeout=timeout)
            except subprocess.TimeoutExpired:
                raise EvidenceError(f"{script} ran longer than {timeout:g} s; make it faster, or have it read saved results") from None
            missing = [name for name in must_write if not (root / name).is_file()]
            if run.returncode and ran:
                break                                   # it ran well from its own folder: what is wrong is that it does not write the file
            if run.returncode and not (missing and cwd == rel):
                raise EvidenceError(f"{script} failed when run again: {' | '.join(run.stderr.strip().splitlines()[-3:])}")
            if missing:
                ran = ran or not run.returncode
                continue                                # perhaps it writes paths relative to the episode folder
            out = []
            for new in sorted(p for p in (root / rel).rglob("*") if p.suffix in RESULTS):
                old = ep_dir / new.relative_to(root)
                if old.is_file() and (why := _differs(old, new)):
                    out.append(f"{old.relative_to(ep_dir).as_posix()}: {why}")
            return out
    raise Unwritten(f"{script} does not write {', '.join(missing)}, so nothing shows where those numbers come from; "
                    "name the script that writes them, or make this one write them")


def prices_to_get(ep_dir: Path | str) -> str:
    """What to do first when the episode's prices were left on the machine that fetched them; "" when nothing is missing."""
    data = Path(ep_dir) / "data"
    if not (data / "prices.json").is_file() or (data / "prices.npz").is_file():
        return ""
    return f"the prices this episode uses are not on this machine (the repository leaves them out): run `cc prices {ep_dir}` first, it gets the same days as before"


def folder_digest(folder: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(q for q in folder.rglob("*") if q.is_file() and "__pycache__" not in q.parts):
        h.update(p.relative_to(folder).as_posix().encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def _squash(text: str) -> str:
    text = unicodedata.normalize("NFKC", html.unescape(text)).translate(str.maketrans("‘’“”–—", "''\"\"--"))
    return re.sub(r"\[\d+\]|[\s\u00ad\u200b-\u200d\u2060\ufeff]+", "", text).lower()


def read_page(url: str, timeout: float) -> tuple[str | None, str]:
    """(text, state): state is "ok", "cut" (the page is longer than the tool reads), "missing" or "unreachable"."""
    if not re.match(r"https?://", url):
        return None, "unreachable"
    try:
        req = urllib.request.Request(urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~"),
                                     headers={"User-Agent": "Mozilla/5.0 (compatible; fact-check)", "Accept": "text/html,text/plain"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            if r.headers.get_content_type() not in READABLE:
                return None, "unreachable"
            raw, charset = r.read(MAX_PAGE + 1), r.headers.get_content_charset()
    except urllib.error.HTTPError as e:
        return None, "missing" if e.code in (404, 410) else "unreachable"
    except (OSError, ValueError):               # URLError and timeouts are OSError
        return None, "unreachable"
    if not charset and (m := re.search(rb"<meta[^>]+charset\s*=\s*[\"']?\s*([\w.:-]+)", raw[:4096], re.I)):
        charset = m.group(1).decode("ascii", "replace")
    try:
        text = raw[:MAX_PAGE].decode(charset or "utf-8", "replace")
    except LookupError:
        text = raw[:MAX_PAGE].decode("utf-8", "replace")
    text = re.sub(r"(?is)<(script|style|noscript)\b.*?</\1\s*>", " ", text)
    if "<" in text:
        text = re.sub(r"(?i)</(p|div|li|tr|h[1-6]|table|section)\s*>|<br\b[^>]*>", "\n", re.sub(r"\s+", " ", text))
    return re.sub(r"(?s)<[^>]+>", " ", text), "cut" if len(raw) > MAX_PAGE else "ok"


def find_passage(url: str, passage: str, timeout: float = PAGE_SECONDS, read=read_page) -> str:
    """"found"; "absent" (the page was read and does not say it); "missing" (the site says there is no such
    page); or "unreachable" (the tool could not read the page, or not all of it)."""
    want = _squash(passage)
    if len(want) < MIN_PASSAGE:
        raise ValueError(f"the passage must be at least {MIN_PASSAGE} characters to prove anything")
    text, state = read(url, timeout)
    if text is None or len(have := _squash(text)) < MIN_PAGE:
        return state if state == "missing" else "unreachable"
    if want in have:
        return "found"
    return "unreachable" if state == "cut" else "absent"


def keep_page(ep_dir: Path | str, url: str, timeout: float = PAGE_SECONDS) -> tuple[Path | None, str]:
    """The page's text in build/facts/pages/, one line for each of its paragraphs, to read and to copy a passage from."""
    text, state = read_page(url, timeout)
    if text is None or len(_squash(text)) < MIN_PAGE:
        return None, state if state == "missing" else "unreachable"
    lines = (" ".join(x.split()) for x in html.unescape(text).splitlines())
    name = re.sub(r"[^\w.-]+", "-", urllib.parse.unquote(url).split("://", 1)[-1]).strip("-")[:60]
    path = Path(ep_dir) / "build" / "facts" / "pages" / f"{name}-{hashlib.sha256(url.encode()).hexdigest()[:6]}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(url + "\n" + "\n".join(x for x in lines if x) + "\n", encoding="utf-8")
    return path, state


def remembered(ep_dir: Path | str, key: str, make, fresh: bool = False, keep=lambda answer: True):
    """make() once per key; the answer is kept in build/facts/evidence.json. With no make, only what is
    already known. An answer that `keep` turns down is returned, and asked for again next time."""
    path = Path(ep_dir) / "build" / "facts" / "evidence.json"
    try:
        known = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    except (json.JSONDecodeError, UnicodeDecodeError):
        known = {}
    if not isinstance(known, dict):
        known = {}
    if make is None:
        return known.get(key)
    if fresh or key not in known:
        answer = make()
        if not keep(answer):
            return answer
        known[key] = answer
        write_json(path, known, indent=1)
    return known[key]
