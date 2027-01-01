"""The six steps: where an episode stands, what comes next, the user's three approvals, and episodes that are closed."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from ..episode import fingerprint, script, timeline as T
from ..episode.manifest import STEP_COMMAND, STEPS, read, timestamp, write
from ..facts import decisions
from ..files import Unreadable
from ..validate import validate
from . import draft, notebook, shelf

STOP_GATES = (2, 3, 5)     # the steps the user approves: the script, the storyboard, the finished clip


class Refused(Exception):
    """An approval that cannot be recorded yet."""


def approve(ep_dir: Path | str, gate: int, note: str) -> None:
    if gate not in STOP_GATES:
        raise ValueError(f"step {gate} needs no approval; the user approves only steps {STOP_GATES}")
    m = read(ep_dir)
    if gate == 2 and not (Path(ep_dir) / "script.md").is_file():
        raise Refused("step 2 approval refused: there is no script.md the user could have read. Write it and finish it "
                      "(references/narrative.md, \"A finished script\"), show it, and record their yes after that")
    if gate == 3:               # the storyboard is approved together with its content check, and after the script
        if "2" not in m["approved_gates"]:
            raise Refused("step 3 approval refused: the script has no yes yet. Show the user script.md first; after their yes: "
                          '`cc gate <episode_dir> approve 2 --note "<their words>"`')
        if why := decisions.refusal(ep_dir, "step 3 approval", approving=True):
            raise Refused(why)
    if gate == 3:
        m["facts_approved"] = decisions.wording(ep_dir)     # the words the user said yes to
    if gate == 2:
        m["script_approved"] = _lay_out(Path(ep_dir))
    m["approved_gates"][str(gate)] = {"note": note, "at": timestamp()}
    if gate == 5:           # approves one exact cut: any later change needs a new look
        m["approved_gates"]["5"]["fingerprint"] = fingerprint.compute(ep_dir)
    write(ep_dir, m)


def _lay_out(ep: Path) -> list[list[str]]:
    """Put every row of the approved script in the timeline as a scene (one already written is left alone; the two
    placeholders of `cc init` go), and give back the words that were said yes to."""
    try:
        rows = script.scenes((ep / "script.md").read_text(encoding="utf-8"))
    except script.ScriptError as e:
        raise Refused(f"step 2 approval refused: {e}") from None
    if not rows:
        raise Refused(f"step 2 approval refused: script.md has no table of scenes (its first row: `{script.HEAD}`), so there are no "
                      "words the user could have said yes to")
    if ids := script.waiting(rows):
        raise Refused(f"step 2 approval refused: still `{script.NO_NUMBER_YET}` in {ids}, where a real number goes")
    tl = T.load(ep, empty=True)
    laid = script.layout(rows, [] if tl["scenes"] == STARTER["scenes"] else tl["scenes"])
    if laid != tl["scenes"]:
        T.save(ep, {**tl, "scenes": laid})
    return script.words(rows)


def close(ep_dir: Path | str, note: str | None) -> None:
    """Mark an episode as not to be worked on (replaced, kept for reference), or with no note, open it again."""
    m = read(ep_dir)
    m.pop("closed", None)
    if note is not None:
        m["closed"] = {"note": note, "at": timestamp()}
    write(ep_dir, m)


def gate_ok(ep_dir: Path | str, gate: int) -> bool:
    """Is this step approved, and for step 5, approved for the current version?"""
    g = read(ep_dir)["approved_gates"].get(str(gate))
    return g is not None and (gate != 5 or g.get("fingerprint") == fingerprint.compute(ep_dir))


def _script(ep: Path) -> str | None:
    """How far script.md is (`script.begun`), or None when there is none."""
    path = ep / "script.md"
    return script.begun(path.read_text(encoding="utf-8")) if path.is_file() else None


def next_step(ep_dir: Path | str) -> str:
    ep_dir = Path(ep_dir)
    m, tl = read(ep_dir), T.load(ep_dir)
    gates = m["approved_gates"]
    if "closed" in m:
        return f"closed: {m['closed']['note']} (to work on it again: `cc gate {ep_dir} reopen`)"
    if not (ep_dir / "manifest.json").is_file():
        return ("manifest.json is missing, so there is no record of what the user approved (a copy of the project can lose it). Do not start "
                f"over: ask the user which steps they already said yes to, and record each with `cc gate {ep_dir} approve <2, 3 or 5> --note ...`")
    if "2" not in gates:
        begun = _script(ep_dir)
        if begun in (None, "sheet"):
            return (f"Step 1: {'finish' if begun else 'start'} script.md with `## รู้อะไรบ้าง` (the whole topic, and what can be tested, tested). "
                    "Then Step 2: `## โครงเรื่อง` in the same file; show the outline to the user, and wait")
        if begun == "outline":
            return ("Step 2: show the user the outline (`## โครงเรื่อง`), and wait. After their yes to it, write the table of scenes in "
                    "script.md and show them that; `approve 2` is for the words, not for the outline")
        return ("Step 2: show script.md to the user, and wait. "
                f"After they say yes: `cc gate {ep_dir} approve 2 --note ...`")
    if open_ := decisions.blockers(ep_dir):
        return f"{'Step 3: ' if '3' not in gates else ''}content check: `cc facts {ep_dir}` ({open_[0].message})"
    if "3" not in gates:
        return ("Step 3: draw the real scenes (`cc tts` with the silent `stub` voice, then `cc probe`); show the user "
                "build/probe/storyboard.jpg and facts.md, ask which voice to use, and wait. "
                f"After they say yes: `cc gate {ep_dir} approve 3 --note ...`")
    if tl["episode"].get("voice", {}).get("backend") == "stub":
        return "Step 4: set voice.backend in timeline.json to the voice the user chose, then `cc tts`"
    if any(p.field in ("audio", "duration", "tts_hash", "heard_at") for p in validate(ep_dir)):
        return "Step 4: `cc tts` (some scenes have no audio, or their narration changed)"
    current = fingerprint.compute(ep_dir)
    for name in STEPS:
        if name == "pack" and not gate_ok(ep_dir, 5):
            return ("Step 5: give the user build/review.html; when they have no more notes, "
                    f"`cc gate {ep_dir} approve 5 --note ...`")
        if name not in m["steps"]:
            return f"`{STEP_COMMAND[name]}`"
        if m["steps"][name].get("fingerprint") != current:
            return f"`{STEP_COMMAND[name]}` (the timeline, data or code changed since this step last ran)"
    return "Step 6 done: hand over deliver/ and stop. The user publishes."


STARTER = {
    "episode": {"id": "", "slug": "", "title": "ชื่อตอน", "format": "T-Q1", "theme": "light_editorial", "look": "lively",
                "subtitle_style": "A", "subtitle_highlight": "accent",
                "voice": {"backend": "stub", "model": "", "name": "", "speed": 1.0, "gender": "male"}},
    "scenes": [
        {"id": "s01", "beat": "hook", "template": "TitleHook",
         "display_text": "คำถามเปิด|ที่คนดูสงสัยอยู่แล้ว", "duration": 3.0,       # a question: the answer is shown later, not announced here
         "props": {"opening": "contrarian", "headline": "เรื่องนี้\nจริงไหม?", "emphasis": "จริงไหม?"}},
        {"id": "s02", "beat": "cta", "template": "EndCard",
         "display_text": "ประโยคปิด | และคำถามชวนคอมเมนต์", "duration": 4.0,
         "props": {"title_lines": ["ชื่อตอนบรรทัดแรก", "ชื่อตอนบรรทัดสอง"], "rule": "Decision Rule หนึ่งบรรทัด",
                   "cta": "ติดตามตอนต่อไป", "question": "คำถามชวนคอมเมนต์?"}},
    ],
}


def init_main(argv: list[str]) -> int:
    """cc init <episode_dir> [--format T-Q1|T-Q2] [--theme light_editorial|dark_blueprint]"""
    ap = argparse.ArgumentParser(prog="cc init", description="Create an episode folder with a starter timeline.")
    ap.add_argument("episode_dir")
    ap.add_argument("--format", default="T-Q1", choices=("T-Q1", "T-Q2"))
    ap.add_argument("--theme", default="light_editorial", choices=("light_editorial", "dark_blueprint"))
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    if (ep / "timeline.json").exists():
        print(f"{ep}/timeline.json already exists; not overwriting it.")
        return 2
    for sub in ("audio_cache", "data", "build"):
        (ep / sub).mkdir(parents=True, exist_ok=True)
    tl = json.loads(json.dumps(STARTER))
    name = ep.name
    tl["episode"].update(id=name.split("-")[0], slug=re.sub(r"^ep\d+-", "", name) or name, format=a.format, theme=a.theme,
                         subtitle_style="A" if a.format == "T-Q1" else "B")
    T.save(ep, tl)
    write(ep, {"episode": name, "created": timestamp(), "approved_gates": {}, "steps": {}})
    print(f"created {ep}/ (timeline.json, manifest.json). next: {next_step(ep)}")
    print("\n".join(shelf.report(ep.parent, skip=ep)))
    return 0


def _listed(ep: Path) -> list[str]:
    """An episode in the channel's list: its next step and what it holds; of a closed one, only the start of why."""
    try:
        closed, has = read(ep).get("closed"), shelf.episode(ep)
        why = " ".join(closed["note"].split()) if closed else ""        # cut at a letter: Thai has few spaces to cut at
        stands = f"closed: {why if len(why) <= 80 else why[:78] + ' …'}" if closed else f"next: {next_step(ep)}"
    except Unreadable as e:
        stands, has = f"next: {e}", ""
    return [f"  {ep}  -- {stands}"] + [f"      has: {has}"] * bool(has)


def status_main(argv: list[str]) -> int:
    """cc status [episode_dir] [--times]: where an episode stands and what to run next."""
    ap = argparse.ArgumentParser(prog="cc status", description=status_main.__doc__)
    ap.add_argument("episode_dir", nargs="?")
    ap.add_argument("--times", action="store_true", help="also list when each scene starts and each #marker falls")
    a = ap.parse_args(argv)
    if not a.episode_dir:
        eps = shelf.episodes(Path("videos"))
        print("\n".join(notebook.report(Path("videos"), eps)))
        print("episodes under videos/:" if eps else "no episodes under videos/ yet; create one with `cc init videos/<epNN-slug>`")
        for ep in eps:
            print("\n".join(_listed(ep)))
        print("\n".join(shelf.channel(Path("videos"))))
        return 0
    ep = Path(a.episode_dir)
    m, tl = read(ep), T.load(ep)
    e = tl["episode"]
    print(f"episode: {e.get('slug')}  format {e.get('format')}  theme {e.get('theme')}  "
          f"subtitles {e.get('subtitle_style')}  voice {e.get('voice', {}).get('backend')}")
    print(f"scenes: {len(tl['scenes'])}  duration {T.total_duration(tl):.1f}s" if tl["scenes"] != STARTER["scenes"]
          else "scenes: none yet (timeline.json is the starter file; the yes to the script fills it)")
    gates = ", ".join(f"{g} ({v['note']})" for g, v in sorted(m["approved_gates"].items(), key=lambda kv: int(kv[0])))
    print(f"approved steps: {gates or 'none'}")
    if "2" not in m["approved_gates"] and not (ep / "facts.json").is_file():
        print("content check: comes at step 3, after the script's yes")
    else:
        print(f"content check: {f'{len(open_)} to fix (`cc facts {ep}`)' if (open_ := decisions.blockers(ep)) else 'clear'}")
    print(f"steps done: {', '.join(n for n in STEPS if n in m['steps']) or 'none'}")
    if (ep / "script.md").is_file() and "2" not in m["approved_gates"]:
        print("\n".join(draft.report(ep)))
    if a.times:
        starts = T.scene_starts(tl)
        print("scene, start in the episode, length; markers in seconds from the scene's start:")
        for s in tl["scenes"]:
            marks = "  ".join(f"#{k} {v:.2f}" for k, v in T.marker_times(s).items())
            print(f"  {s['id']}  {starts[s['id']]:7.2f}  {float(s.get('duration') or 0):5.2f}  {marks}".rstrip())
    print(f"next: {next_step(ep)}")
    return 0


def gate_main(argv: list[str]) -> int:
    """cc gate <episode_dir> approve <step> --note "<what the user approved>"  |  close --note "<why>"  |  reopen"""
    ap = argparse.ArgumentParser(prog="cc gate", description="Record the user's yes to step 2 (script), 3 (storyboard) or 5 (finished clip); "
                                 "or close an episode that will not be worked on, and open it again.")
    ap.add_argument("episode_dir")
    ap.add_argument("action", choices=("approve", "close", "reopen"))
    ap.add_argument("gate", type=int, nargs="?", help="the step, for `approve`")
    ap.add_argument("--note", help="what the user approved, or why the episode is closed, in their words")
    a = ap.parse_args(argv)
    if (a.action == "approve") != (a.gate is not None) or (a.note is None) != (a.action == "reopen"):
        print("use: cc gate <episode_dir> approve <2, 3 or 5> --note ...  |  cc gate <episode_dir> close --note ...  |  cc gate <episode_dir> reopen")
        return 2
    if a.action != "approve":
        close(a.episode_dir, a.note)
        print(f"{'closed' if a.action == 'close' else 'open again'}. next: {next_step(a.episode_dir)}")
        return 0
    try:
        approve(a.episode_dir, a.gate, a.note)
    except ValueError as e:
        print(e)
        return 2
    except Refused as e:
        print(e)
        return 1
    print(f"step {a.gate} approved. next: {next_step(a.episode_dir)}")
    return 0
