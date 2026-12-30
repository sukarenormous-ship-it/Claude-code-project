"""manifest.json: what has been approved and done, so a new session can resume."""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from . import fingerprint
from . import timeline as T

STOP_GATES = (2, 3, 5)     # the steps the user approves: the script, the storyboard, the finished clip
STEPS = ("probe", "smoke", "full", "mix", "subs", "qc", "review", "pack")
STEP_COMMAND = {"probe": "cc probe", "smoke": "cc render --mode smoke", "full": "cc render --mode full",
                "mix": "cc mix", "subs": "cc subs", "qc": "cc qc", "review": "cc review", "pack": "cc pack"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read(ep_dir: Path | str) -> dict:
    path = Path(ep_dir) / "manifest.json"
    m = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    m.setdefault("approved_gates", {})
    m.setdefault("steps", {})
    return m


def write(ep_dir: Path | str, m: dict) -> None:
    path = Path(ep_dir) / "manifest.json"
    tmp = path.with_suffix(".json.part")
    tmp.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def update(ep_dir: Path | str, **fields) -> dict:
    m = read(ep_dir)
    m.update(fields)
    write(ep_dir, m)
    return m


class Refused(Exception):
    """An approval that cannot be recorded yet."""


class ChangedDuringRun(Exception):
    """The episode was edited while a step ran, so its result belongs to neither version."""


def mark_step(ep_dir: Path | str, name: str, started: str | None = None, **info) -> None:
    """Record a finished step. `started` is fingerprint.compute() from before the step read anything."""
    now = fingerprint.compute(ep_dir)
    if started is not None and now != started:
        raise ChangedDuringRun(f"the episode changed while `{STEP_COMMAND[name]}` ran, so the result was not recorded. "
                               "Run it again.")
    m = read(ep_dir)
    m["steps"][name] = {"at": _now(), "fingerprint": now, **info}
    # a step that is redone invalidates everything after it
    for later in STEPS[STEPS.index(name) + 1:]:
        m["steps"].pop(later, None)
    write(ep_dir, m)


def current_output(ep_dir: Path | str, step: str) -> Path | None:
    """The file a finished step made, or None if it is missing or the episode changed since."""
    info = read(ep_dir)["steps"].get(step) or {}
    if not info.get("output") or info.get("fingerprint") != fingerprint.compute(ep_dir):
        return None
    path = Path(ep_dir) / info["output"]
    return path if path.is_file() else None


def approve(ep_dir: Path | str, gate: int, note: str) -> None:
    if gate not in STOP_GATES:
        raise ValueError(f"step {gate} needs no approval; the user approves only steps {STOP_GATES}")
    if gate == 3:               # the storyboard is approved together with its content check
        from . import facts
        if why := facts.refusal(ep_dir, "step 3 approval", approving=True):
            raise Refused(why)
    m = read(ep_dir)
    if gate == 3:
        m["facts_approved"] = facts.wording(ep_dir)     # the words the user said yes to
    m["approved_gates"][str(gate)] = {"note": note, "at": _now()}
    if gate == 5:           # approves one exact cut: any later change needs a new look
        m["approved_gates"]["5"]["fingerprint"] = fingerprint.compute(ep_dir)
    write(ep_dir, m)


def gate_ok(ep_dir: Path | str, gate: int) -> bool:
    """Is this step approved, and for step 5, approved for the current version?"""
    g = read(ep_dir)["approved_gates"].get(str(gate))
    return g is not None and (gate != 5 or g.get("fingerprint") == fingerprint.compute(ep_dir))


def next_step(ep_dir: Path | str) -> str:
    ep_dir = Path(ep_dir)
    m, tl = read(ep_dir), T.load(ep_dir)
    gates = m["approved_gates"]
    from . import facts
    if "2" not in gates:
        return ("Step 2: write script.md, show it to the user, and wait. "
                f"After they say yes: `cc gate {ep_dir} approve 2 --note ...`")
    if open_ := facts.blockers(ep_dir):
        return f"{'Step 3: ' if '3' not in gates else ''}content check: `cc facts {ep_dir}` ({open_[0].message})"
    if "3" not in gates:
        return ("Step 3: draw the real scenes (`cc tts` with the silent `stub` voice, then `cc probe`); show the user "
                "build/probe/contact_sheet.jpg and facts.md, ask which voice to use, and wait. "
                f"After they say yes: `cc gate {ep_dir} approve 3 --note ...`")
    if tl["episode"].get("voice", {}).get("backend") == "stub":
        return "Step 4: set voice.backend in timeline.json to the voice the user chose, then `cc tts`"
    from .validate import validate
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
    "episode": {"id": "", "slug": "", "title": "ชื่อตอน", "format": "T-Q1", "theme": "light_editorial",
                "subtitle_style": "A", "subtitle_highlight": "accent",
                "voice": {"backend": "stub", "model": "", "name": "", "speed": 1.0, "gender": "female"}},
    "scenes": [
        {"id": "s01", "beat": "hook", "template": "TitleHook",
         "display_text": "ประโยคเปิด | ที่หักความเชื่อผิด", "duration": 3.0,
         "props": {"opening": "contrarian", "headline": "ความเชื่อ\n≠ ความจริง", "emphasis": "≠ ความจริง"}},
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
    write(ep, {"episode": name, "created": _now(), "approved_gates": {}, "steps": {}})
    print(f"created {ep}/ (timeline.json, manifest.json). next: {next_step(ep)}")
    return 0


def status_main(argv: list[str]) -> int:
    """cc status [episode_dir] [--times]: where an episode stands and what to run next."""
    ap = argparse.ArgumentParser(prog="cc status", description=status_main.__doc__)
    ap.add_argument("episode_dir", nargs="?")
    ap.add_argument("--times", action="store_true", help="also list when each scene starts and each #marker falls")
    a = ap.parse_args(argv)
    if not a.episode_dir:
        eps = sorted(p.parent for p in Path("videos").glob("*/timeline.json"))
        print("episodes under videos/:" if eps else "no episodes under videos/ yet; create one with `cc init videos/<epNN-slug>`")
        for ep in eps:
            print(f"  {ep}  -- next: {next_step(ep)}")
        return 0
    ep = Path(a.episode_dir)
    m, tl = read(ep), T.load(ep)
    e = tl["episode"]
    print(f"episode: {e.get('slug')}  format {e.get('format')}  theme {e.get('theme')}  "
          f"subtitles {e.get('subtitle_style')}  voice {e.get('voice', {}).get('backend')}")
    print(f"scenes: {len(tl['scenes'])}  duration {T.total_duration(tl):.1f}s")
    gates = ", ".join(f"{g} ({v['note']})" for g, v in sorted(m["approved_gates"].items(), key=lambda kv: int(kv[0])))
    print(f"approved steps: {gates or 'none'}")
    print(f"steps done: {', '.join(n for n in STEPS if n in m['steps']) or 'none'}")
    if a.times:
        starts = T.scene_starts(tl)
        print("scene, start in the episode, length; markers in seconds from the scene's start:")
        for s in tl["scenes"]:
            marks = "  ".join(f"#{k} {v:.2f}" for k, v in T.marker_times(s).items())
            print(f"  {s['id']}  {starts[s['id']]:7.2f}  {float(s.get('duration') or 0):5.2f}  {marks}".rstrip())
    print(f"next: {next_step(ep)}")
    return 0


def gate_main(argv: list[str]) -> int:
    """cc gate <episode_dir> approve <step> --note "<what the user approved>" """
    ap = argparse.ArgumentParser(prog="cc gate", description="Record the user's yes to step 2 (script), 3 (storyboard) or 5 (finished clip).")
    ap.add_argument("episode_dir")
    ap.add_argument("action", choices=("approve",))
    ap.add_argument("gate", type=int)
    ap.add_argument("--note", required=True, help="what the user approved, in their words")
    a = ap.parse_args(argv)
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
