"""Every rule a timeline must satisfy before anything is rendered.

Each failure is a Problem naming the scene, the field, and how to fix it.
"""
from __future__ import annotations

import argparse
import json
import wave
from pathlib import Path

from . import scenes
from .drawing import text
from .drawing.core import Problem
from .drawing.lively import LOOKS
from .drawing.theme import FORMATS, THEMES, TONES
from .episode import script, shape, timeline as T
from .episode.manifest import read
from .episode.subtitle_cues import FONT_PX, cues_for_scene, SubsError
from .episode.takes import stale
from .scenes.base import picture_problems

SFX_NAMES = ("click", "tick", "pop", "blip")
BACKENDS = ("local", "file", "gemini", "stub")
AS_THE_SCENE_OPENS = 1.0            # seconds: a cue this early belongs to the scene's opening, not to a word
TONE_KEYS = ("tone", "series_tone", "emphasis_tone")


def _choices(values) -> str:
    return ", ".join(values)


def _walk_tones(node, path):
    if isinstance(node, dict):
        for k, v in node.items():
            if k in TONE_KEYS:
                yield f"{path}.{k}", v
            else:
                yield from _walk_tones(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _walk_tones(v, f"{path}[{i}]")


def _words(node, path):
    """Every string in props with its path: any of them may end up on screen."""
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from _words(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _words(v, f"{path}[{i}]")


def _check_text(s: dict) -> list[Problem]:
    """Text that would be spoken, cut or drawn wrongly."""
    out = []
    for field in ("display_text", "tts_text"):
        raw = s.get(field) or ""
        if "[#" in (T.MARKER_RE.sub("", raw) if field == "display_text" else raw):
            out.append(Problem(s["id"], field, "a marker is written [#name] with only A-Z, a-z, 0-9 and _ in the name"
                               if field == "display_text" else "markers belong in display_text only; here they would be spoken"))
        if raw and not raw.strip():
            out.append(Problem(s["id"], field, "is blank; write the words, or remove the field"))
        if "\n" in raw:
            out.append(Problem(s["id"], field, "must be one line; use | where a subtitle may break"))
    for path, words in [("display_text", T.strip_markers(s.get("display_text") or "")), *_words(s.get("props") or {}, "props")]:
        try:
            text.split_runs(words)
        except ValueError as e:
            out.append(Problem(s["id"], path, str(e)))
    return out


def _wav_seconds(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()


def _check_episode(ep: dict) -> list[Problem]:
    out = []
    def bad(field, value, choices):
        out.append(Problem("episode", field, f"{value!r} is not allowed; choose one of: {_choices(choices)}"))
    if ep.get("format") not in FORMATS:
        bad("format", ep.get("format"), FORMATS)
    if ep.get("theme") not in THEMES:
        bad("theme", ep.get("theme"), THEMES)
    if ep.get("look") not in (None, *LOOKS):
        bad("look", ep["look"], LOOKS)
    if ep.get("subtitle_style") not in ("A", "B"):
        bad("subtitle_style", ep.get("subtitle_style"), ("A", "B"))
    if "subtitle_highlight" in ep and ep["subtitle_highlight"] not in ("accent", "warn"):
        bad("subtitle_highlight", ep["subtitle_highlight"], ("accent", "warn"))
    voice = ep.get("voice") or {}
    if voice.get("backend") not in BACKENDS:
        bad("voice.backend", voice.get("backend"), BACKENDS)
    if voice.get("gender") not in ("male", "female"):
        bad("voice.gender", voice.get("gender"), ("male", "female"))
    for key in ("id", "slug", "title"):
        if not ep.get(key):
            out.append(Problem("episode", key, "required"))
    return out


def _check_props(s: dict, ep_dir: Path) -> list[Problem]:
    """The rules every scene shares, then the template's own (its `problems`)."""
    template, props = scenes.TEMPLATES.get(s["template"], scenes.Scene), s.get("props") or {}
    found = [(f"props.{name}", f"required for template {s['template']}") for name in template.REQUIRED if props.get(name) in (None, "", [], {})]
    found += [(path, f"{value!r} is not a tone; choose one of: {_choices(TONES)}") for path, value in _walk_tones(props, "props") if value not in TONES]
    found += picture_problems(ep_dir, "props.picture", props.get("picture"))
    return [Problem(s["id"], *p) for p in [*found, *template.problems(props, ep_dir)]]


def _check_heard(s: dict) -> list[Problem]:
    defined, heard = T.markers(s.get("display_text") or ""), s.get("heard_at") or {}
    bad = [f"there is no [#{name}] in display_text; the words changed, so run `cc tts`" for name in heard if name not in defined and not name.startswith("|")]
    last = 0.0
    for name in [n for n in T.anchors(s.get("display_text") or "") if n in heard]:
        t = heard[name]
        if isinstance(t, bool) or not isinstance(t, (int, float)) or not 0 <= t <= float(s.get("duration") or 0):
            bad.append(f"{name}: {t!r} is not a time inside the scene")
        elif t < last:
            bad.append(f"{name}: times must be in the order the markers are spoken")
        else:
            last = t
    return [Problem(s["id"], "heard_at", m) for m in bad]


def _check_times(s: dict, in_range: bool = True, voiced: bool = True) -> list[Problem]:
    sid, dur = s["id"], s.get("duration")
    defined = T.markers(s.get("display_text") or "")
    out = _check_heard(s)
    mtimes = T.marker_times({**s, "heard_at": {}} if out else s)
    out = out if voiced else []             # before the new take these times are the old one's; `cc tts` writes new ones
    for path, at in T.iter_times(s):
        if isinstance(at, str) and at.startswith("#"):
            if at[1:] not in defined:
                out.append(Problem(sid, path, f"marker {at} is not in display_text; "
                                              f"defined markers: {_choices('#' + m for m in defined) or 'none'}"))
            continue
        if dur is None:
            continue
        try:
            t = T.resolve_at(at, dur, mtimes)
        except ValueError as e:
            out.append(Problem(sid, path, str(e)))
            continue
        if in_range and not 0 <= t <= dur:
            out.append(Problem(sid, path, f"time {t:g}s is outside the scene, which is {dur:g}s long"))
        elif s.get("display_text") and not isinstance(at, str) and at > AS_THE_SCENE_OPENS:
            out.append(Problem(sid, path, f"{at:g} is a typed second, which does not move with the voice: put a [#name] before the word it "
                                          f'belongs to in display_text and write "#name" here (up to {AS_THE_SCENE_OPENS:g} s is fine)'))
    for i, fx in enumerate(s.get("sfx") or []):
        if fx.get("name") not in SFX_NAMES:
            out.append(Problem(sid, f"sfx[{i}].name", f"{fx.get('name')!r} is not a sound; "
                                                      f"choose one of: {_choices(SFX_NAMES)}"))
    return out


def _check_audio(s: dict, episode: dict, ep_dir: Path, mapping: dict, fps: int, m: dict) -> list[Problem]:
    sid = s["id"]
    if not s.get("display_text"):
        return []
    if why := stale(ep_dir, s, episode, mapping, m):
        return [Problem(sid, *why)]
    expected = T.snap_up(T.LEAD_IN + _wav_seconds(ep_dir / "audio_cache" / f"{sid}.wav") + T.HOLD, fps)
    if s.get("duration") is None or abs(s["duration"] - expected) > 1 / fps + 1e-9:
        return [Problem(sid, "duration", f"is {s.get('duration')} but the audio needs {expected:.3f}s; "
                                         "run `cc tts` (durations come from the WAV, never by hand)")]
    if (episode.get("voice") or {}).get("backend") == "stub":
        return []
    lost = [n for n in dict.fromkeys(T.markers(s["display_text"])) if n not in (s.get("heard_at") or {})]
    return [Problem(sid, "heard_at", f"not heard yet: {', '.join('#' + n for n in lost)}. Run `cc tts` where `cc voice` is ready; "
                                     "without it, listen and write {\"marker\": seconds from the start of the scene} (WAV time + "
                                     f"{T.LEAD_IN})")] if lost else []


def _check_subtitles(s: dict, episode: dict) -> list[Problem]:
    """Can the narration be cut into subtitle cues? Fixing it later would change the paid narration."""
    f, style = FORMATS.get(episode.get("format")), episode.get("subtitle_style")
    if not s.get("display_text") or f is None or style not in FONT_PX:
        return []
    try:
        cues_for_scene({**s, "duration": s.get("duration") or 5.0}, f["sub_max_w"], style)
    except (SubsError, ValueError) as e:
        return [Problem(s["id"], "display_text", str(e).split("display_text: ")[-1])]
    return []


def _check_bgm(ep: dict, ep_dir: Path) -> list[Problem]:
    bgm = ep.get("bgm")
    if not bgm:
        return []
    out = []
    if not bgm.get("file") or not (ep_dir / bgm["file"]).is_file():
        out.append(Problem("episode", "bgm.file", f"{bgm.get('file')!r} not found in the episode folder"))
    if bgm.get("license") not in ("cc0", "cc-by"):
        out.append(Problem("episode", "bgm.license", f"{bgm.get('license')!r} is not usable; choose one of: cc0, cc-by"))
    if not bgm.get("source"):
        out.append(Problem("episode", "bgm.source", "missing; give the source URL of the track"))
    if bgm.get("license") == "cc-by" and not bgm.get("attribution"):
        out.append(Problem("episode", "bgm.attribution", "a cc-by track needs an attribution line"))
    return out


def validate(ep_dir: Path | str, require_audio: bool = True, retiming: bool = False) -> list[Problem]:
    """Every problem in the timeline. retiming: narrated scenes are about to get new lengths, so do not
    judge their cue times against the old ones."""
    ep_dir = Path(ep_dir)
    tl = T.read(ep_dir)
    if wrong_shape := shape.check(tl, {name: c.PROPS for name, c in scenes.TEMPLATES.items()}):
        return wrong_shape
    episode = tl["episode"]
    out = _check_episode(episode) + _check_bgm(episode, ep_dir)
    fps = FORMATS.get(episode.get("format"), FORMATS["T-Q1"])["fps"]
    mapping = T.load_pronunciation(ep_dir)
    m = read(ep_dir)
    seen: set[str] = set()
    for s in tl["scenes"]:
        sid = s["id"]
        if sid in seen:
            out.append(Problem(sid, "id", "appears more than once; scene ids must be unique"))
        seen.add(sid)
        if s.get("beat") not in T.BEATS:
            out.append(Problem(sid, "beat", f"{s.get('beat')!r} is not a beat; choose one of: {_choices(T.BEATS)}"))
        tpl = s.get("template") or ""
        if tpl.startswith("custom:"):
            if not (ep_dir / "custom_scenes.py").is_file():
                out.append(Problem(sid, "template", "custom_scenes.py not found in the episode folder"))
        elif tpl not in scenes.TEMPLATES:
            out.append(Problem(sid, "template", f"{tpl!r} is not a template; choose one of: "
                                                f"{_choices(scenes.TEMPLATES)}, or custom:ClassName"))
            continue
        if not s.get("display_text") and s.get("duration") is None:
            out.append(Problem(sid, "duration", "a scene with no display_text needs a duration set by hand"))
        elif not s.get("display_text") and abs(s["duration"] * fps - round(s["duration"] * fps)) > 0.02:
            out.append(Problem(sid, "duration", f"{s['duration']}s is not a whole number of frames; "
                                                f"use {T.snap_up(s['duration'], fps):.6f}"))
        words = _check_text(s)
        out += words
        names = T.markers(s.get("display_text") or "")
        for dup in sorted({m for m in names if names.count(m) > 1}):
            out.append(Problem(sid, "display_text", f"marker #{dup} is defined more than once"))
        out += _check_props(s, ep_dir)
        out += _check_times(s, in_range=not (retiming and s.get("display_text")), voiced=require_audio)
        if not any(p.field == "display_text" for p in words):      # unreadable text cannot be cut into cues
            out += _check_subtitles(s, episode)
        if require_audio:
            out += _check_audio(s, episode, ep_dir, mapping, fps, m)
    out += [Problem(sid, "display_text", f"{what}. Approved words change only with the user's yes: put the new words in script.md, show "
                    'them, and after the yes `cc gate <episode_dir> approve 2 --note "<their words>"`')
            for sid, what in script.changed(m.get("script_approved") or [], tl["scenes"])]
    last = tl["scenes"][-1]
    if last.get("template") != "EndCard":
        out.append(Problem(last.get("id", "?"), "template", "the last scene must use template EndCard"))
    return out


def refused(ep_dir: Path | str, not_done: str, **rules) -> bool:
    """For a command that needs a timeline with nothing wrong in it: print what is wrong and what was not done because of it."""
    problems = validate(ep_dir, **rules)
    if problems:
        print(f"timeline has {len(problems)} problem(s); {not_done}:", *problems, sep="\n  ")
    return bool(problems)


def validate_main(argv: list[str]) -> int:
    """cc validate <episode_dir> [--no-audio] [--json]"""
    ap = argparse.ArgumentParser(prog="cc validate", description="Check timeline.json against every rule.")
    ap.add_argument("episode_dir")
    ap.add_argument("--no-audio", action="store_true", help="skip WAV / duration / tts_hash rules (before `cc tts`)")
    ap.add_argument("--json", action="store_true", help="print one JSON line with the result")
    a = ap.parse_args(argv)
    problems = validate(a.episode_dir, require_audio=not a.no_audio)
    tl = T.read(a.episode_dir)
    try:
        total, count = T.total_duration(tl), len(tl["scenes"])
    except (AttributeError, KeyError, TypeError, ValueError):
        total, count = 0, 0
    for p in problems:
        print(p)
    print(f"validate: {'PASS' if not problems else f'{len(problems)} problem(s)'} "
          f"({count} scenes, {f'{total:.1f}s' if total else 'no durations yet'})")
    aim = FORMATS.get((tl.get("episode") or {}).get("format"), {}).get("aim_s") if total else None
    if aim and total > aim:
        print(f"NOTE  {total:.0f} s is over the {aim} s this format aims at: cut what is said twice, then see whether it is two clips or one with less in it "
              '(references/narrative.md, "One clip, or several?"); if neither, tell the user what the extra time buys and let them decide')
    if a.json:
        print(json.dumps({"ok": not problems, "problems": [p.__dict__ for p in problems]}, ensure_ascii=False))
    return 1 if problems else 0
