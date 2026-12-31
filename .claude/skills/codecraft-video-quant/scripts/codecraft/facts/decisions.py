"""What the user has decided: findings accepted, words approved, and what still blocks the episode."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from ..episode import timeline as T
from ..episode.manifest import read
from . import evidence, glossary
from .claims import GUIDE, FactsError, Finding, load, sources, viewer_text, viewer_words
from .numbers import inside
from .reviewer import saved_review, scene_digests

# Props that steer the drawing and are never read by the viewer.
STATE = ("build", "facts", "state.json")


def inputs_digest(ep_dir: Path | str) -> str:
    """Everything a content check reads. Timing, audio and layout are not part of it."""
    ep_dir, h = Path(ep_dir), hashlib.sha256()
    h.update(json.dumps([[s["id"], viewer_text(s)] for s in T.load(ep_dir)["scenes"]], ensure_ascii=False).encode())
    files, folders = set(), {"data"}
    for name, path in [*((n, ep_dir / n) for n in ("facts.json", "facts-review.json", "seo.json")),
                       *((f"glossary{i}", p) for i, p in enumerate(glossary.files(ep_dir)))]:
        h.update(name.encode() + b"\0" + (path.read_bytes() if path.is_file() else b"-") + b"\0")
    try:
        for c in load(ep_dir).get("claims") or []:
            ev = c.get("evidence") or {}
            files |= {str(ev[k]) for k in ("script", "data") if ev.get(k)} | set(sources(c))
            folders |= {Path(str(ev["script"])).parent.as_posix()} if ev.get("script") else set()
    except FactsError:
        pass
    for name in sorted(files):                              # wherever a claim points, a change there is noticed
        if inside(ep_dir, name) and (ep_dir / name).is_file():
            h.update(name.encode() + b"\0" + (ep_dir / name).read_bytes() + b"\0")
    for name in sorted(folders):
        if inside(ep_dir, name) and (ep_dir / name).is_dir() and (ep_dir / name).resolve() != ep_dir.resolve():
            h.update(name.encode() + evidence.folder_digest(ep_dir / name).encode())
    return h.hexdigest()


def last_check(ep_dir: Path) -> dict | None:
    """The last stored result, or None when there is none that can be read."""
    try:
        state = json.loads(ep_dir.joinpath(*STATE).read_text(encoding="utf-8"))
        return state if isinstance(state.get("findings"), list) and all(Finding(**f) for f in state["findings"]) else None
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def wording(ep_dir: Path | str) -> dict[str, str]:
    """A mark for each scene's words, heard and shown. Timing, voice and layout are not in it."""
    return {s["id"]: hashlib.sha256(json.dumps(viewer_words(s), ensure_ascii=False).encode()).hexdigest()[:16]
            for s in T.load(Path(ep_dir))["scenes"]}


def reapproval(ep_dir: Path | str) -> list[Finding]:
    """The user approved the storyboard at step 3. Words changed after that have to go back to them."""
    m = read(ep_dir)
    was = m.get("facts_approved")
    if "3" not in m.get("approved_gates", {}) or not isinstance(was, dict):
        return []
    now = wording(ep_dir)
    return [Finding("block", sid, "approval", f"the words of {sid} changed after the user approved step 3. "
                    "Tell them exactly what changed, show the new frames and facts.md, and after their yes: "
                    '`cc gate <episode_dir> approve 3 --note "<their words>"`',
                    f"คำในฉาก {sid} เปลี่ยนไปหลังจากคุณอนุมัติ storyboard แล้ว ต้องให้คุณดูและอนุมัติอีกครั้ง")
            for sid in sorted(s for s in {*was, *now} if was.get(s) != now.get(s))]       # one a scene: the others can go on


def tie(ep_dir: Path, f: Finding) -> str:
    """An acceptance holds only for this finding about this wording."""
    try:
        scene = scene_digests(ep_dir).get(f.scene) or ""
    except FactsError:
        scene = ""
    if f.scene == "seo.json" and (ep_dir / "seo.json").is_file():
        scene = hashlib.sha256((ep_dir / "seo.json").read_bytes()).hexdigest()
    return hashlib.sha256((scene + "\0" + f.message).encode()).hexdigest()[:16]


def accepted(ep_dir: Path) -> dict:
    return read(ep_dir).get("facts_accepted") or {}


def unapproved(ep_dir: Path | str) -> str | None:
    """A real voice takes the user's time or money, so it waits for their yes to the words: the step 3 approval. None once they gave it."""
    m = read(ep_dir)
    if "3" in m.get("approved_gates", {}) and isinstance(m.get("facts_approved"), dict):
        return None
    return ("narration refused: the user has not said yes to these words yet (step 3). Show them build/probe/storyboard.jpg and "
            'facts.md; after their yes: `cc gate <episode_dir> approve 3 --note "<their words>"`')


def unaccepted(ep_dir: Path | str, findings: list[Finding]) -> list[Finding]:
    """Blocking findings the user has not accepted in their current form."""
    ep_dir, ok = Path(ep_dir), accepted(Path(ep_dir))
    return [f for f in findings if f.level == "block" and (ok.get(f.claim_id) or {}).get("tie") != tie(ep_dir, f)]


def blockers(ep_dir: Path | str) -> list[Finding]:
    """What stops step 3, a real voice, the full render and the delivery pack. Reads the last `cc facts` run."""
    ep_dir = Path(ep_dir)
    if not (ep_dir / "facts.json").is_file():
        return [Finding("block", "episode", "no-facts", f"the script has had no content check: `cc facts <episode_dir>` writes the first "
                        f"facts.json; finish it ({GUIDE}) and run it again")]
    state = last_check(ep_dir)
    if not state or state.get("inputs") != inputs_digest(ep_dir):
        why = evidence.prices_to_get(ep_dir) or "no content check has been run on this script on this machine" if not state else \
            "the script, its claims, its data, its title text or its review changed since the last content check"
        return [Finding("block", "episode", "stale", f"{why}; run `cc facts <episode_dir>`")]
    return unaccepted(ep_dir, [Finding(**f) for f in state["findings"]]) + reapproval(ep_dir)


def refusal(ep_dir: Path | str, what: str, approving: bool = False, scenes: list[str] | None = None) -> str | None:
    """The message for a step that must not run while the content check is open, or None.
    `approving`: this step is the user's yes to the storyboard, which is what a changed wording waits for.
    `scenes`: the step touches only these, so what is open in another scene does not stop it."""
    if not (found := [f for f in blockers(ep_dir) if not (approving and f.claim_id == "approval")
                      and (not scenes or f.scene in (*scenes, "episode"))]):
        return None
    lines = [f"{what} refused: the content check has {len(found)} open finding(s):", *[f"  {f}" for f in found[:5]]]
    if all(f.claim_id == "approval" for f in found):             # nothing to fix or to accept: it waits for the user's look
        return "\n".join(lines)
    return "\n".join(lines + ["Fix them and run `cc facts <episode_dir>`. Only the user can accept one as it is "
                              "(`cc facts <episode_dir> accept <id> --note \"<their words>\"`)."])


def record(ep_dir: Path | str) -> dict:
    """What the delivery log keeps: the claims, who reviewed them, and what the user accepted."""
    ep_dir = Path(ep_dir)
    if not (ep_dir / "facts.json").is_file():
        return {}
    review = saved_review(ep_dir) or {}
    return {**load(ep_dir), "review": review.get("scenes", {}), "notes": review.get("notes") or [], "accepted": accepted(ep_dir)}
