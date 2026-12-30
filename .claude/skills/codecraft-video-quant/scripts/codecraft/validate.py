"""Every rule a timeline must satisfy before anything is rendered.

Each failure is a Problem naming the scene, the field, and how to fix it.
"""
from __future__ import annotations

import argparse
import json
import wave
from pathlib import Path

from .drawing import chart_kit, text
from .drawing.core import Problem
from .drawing.theme import FORMATS, ILLUSTRATIVE, THEMES, TONES
from .episode import shape, timeline as T
from .episode.manifest import read
from .episode.subtitle_cues import FONT_PX, cues_for_scene, SubsError
from .episode.takes import stale
from .scenes.base import art_path

SFX_NAMES = ("click", "tick", "pop", "blip")
CHARTS = ("equity", "drawdown", "distribution", "bars")
SIMS = ("gbm", "returns_normal")
OPENINGS = ("contrarian", "broken_chart", "split", "three_line")
BACKENDS = ("local", "file", "gemini", "stub")
TONE_KEYS = ("tone", "series_tone", "emphasis_tone")
REQUIRED_PROPS = {
    "TitleHook": ("headline",),
    "FlowDiagram": ("nodes", "edges", "steps"),
    "ChartReveal": ("chart", "data", "source_label"),
    "SplitCompare": ("left", "right"),
    "MetricCallout": ("metric", "value", "source_label"),
    "EndCard": ("title_lines", "rule", "cta", "question"),
    "External": ("file",),
    "AskHook": ("question",),
    "LevelGauge": ("title", "high", "low"),
    "GuessCards": ("title", "cards"),
    "SignalBars": ("title", "bars", "source_label"),
    "ResultGrid": ("title", "columns", "rows", "source_label"),
    "CanSay": ("cannot", "can"),
}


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
    sid, tpl, props = s["id"], s["template"], s.get("props") or {}
    out: list[Problem] = []
    add = lambda field, msg: out.append(Problem(sid, field, msg))

    for name in REQUIRED_PROPS.get(tpl, ()):
        if props.get(name) in (None, "", [], {}):
            add(f"props.{name}", f"required for template {tpl}")
    for path, value in _walk_tones(props, "props"):
        if value not in TONES:
            add(path, f"{value!r} is not a tone; choose one of: {_choices(TONES)}")

    for path, name in (("props.picture", props.get("picture")), ("props.rule.picture", (props.get("rule") or {}).get("picture")
                       if tpl == "GuessCards" else None)):
        if name and not art_path(ep_dir, name).is_file():
            add(path, f"{name} not found: neither a file in the episode folder nor one of the skill's own pictures (assets/art, \"art:<name>\")")

    if tpl == "TitleHook":
        if props.get("opening", "contrarian") not in OPENINGS:
            add("props.opening", f"choose one of: {_choices(OPENINGS)}")
        if props.get("emphasis") and props["emphasis"] not in (props.get("headline") or ""):
            add("props.emphasis", "must be an exact substring of headline")

    elif tpl == "FlowDiagram":
        ids = [n.get("id") for n in props.get("nodes") or []]
        if len(set(ids)) != len(ids):
            add("props.nodes", "node ids must be unique")
        if props.get("layout", "row") not in ("row", "column", "grid"):
            add("props.layout", "choose one of: row, column, grid")
        for i, edge in enumerate(props.get("edges") or []):
            unknown = [n for n in edge if n not in ids]
            if len(edge) != 2 or unknown:
                add(f"props.edges[{i}]", f"edge {edge} names unknown node(s) {unknown}; nodes are: {_choices(ids)}")
        for i, step in enumerate(props.get("steps") or []):
            if step.get("activate") not in ids:
                add(f"props.steps[{i}].activate",
                    f"{step.get('activate')!r} is not a node; nodes are: {_choices(ids)}")
            pk = step.get("packet")
            if pk is not None and (len(pk) != 2 or any(n not in ids for n in pk)):
                add(f"props.steps[{i}].packet", f"{pk} must be two node ids from: {_choices(ids)}")

    elif tpl == "ChartReveal":
        if props.get("chart") and props["chart"] not in CHARTS:
            add("props.chart", f"choose one of: {_choices(CHARTS)}")
        data, label = props.get("data") or {}, props.get("source_label")
        if "file" in data:
            if not (ep_dir / data["file"]).is_file():
                add("props.data.file", f"{data['file']} not found in the episode folder")
            if label and label != ILLUSTRATIVE and not (isinstance(label, dict) and label.get("range")
                                                        and (label.get("assumptions") or label.get("source"))):
                add("props.source_label",
                    'real data needs {"range": ..., "assumptions": ...} for a backtest, '
                    'or {"source": ..., "range": ...} for other data. For simulated results '
                    f'kept in a file, use "{ILLUSTRATIVE}", alone or as the "source"')
        elif "sim" in data:
            if data["sim"] not in SIMS:
                add("props.data.sim", f"choose one of: {_choices(SIMS)}")
            if label and label != ILLUSTRATIVE:
                add("props.source_label", f'simulated data must be labelled exactly "{ILLUSTRATIVE}"')
        elif data:
            add("props.data", 'needs either "file" or "sim"')
        if data and not any(p.field.startswith("props.data") for p in out):
            try:
                _, y = chart_kit.load_series(data, ep_dir)
                if props.get("chart") == "drawdown":
                    chart_kit.drawdown(y)
            except (chart_kit.ChartDataError, ValueError, OSError) as e:
                add("props.data", str(e))
        for i, line in enumerate(props.get("lines") or []):
            try:
                chart_kit.load_line(data, line["y"], ep_dir)
            except (chart_kit.ChartDataError, OSError) as e:
                add(f"props.lines[{i}].y", str(e))
        for i, a in enumerate(props.get("annotations") or []):
            if not 0 <= a.get("x", 0.5) <= 1:
                add(f"props.annotations[{i}].x", f"is {a['x']}; it must be between 0 (chart start) and 1 (chart end)")

    elif tpl in ("MetricCallout", "SignalBars", "ResultGrid", "GuessCards"):
        label = props.get("source_label")
        if label and label != ILLUSTRATIVE and not (isinstance(label, dict) and label.get("range")
                                                    and (label.get("assumptions") or label.get("source"))):
            add("props.source_label", f'use "{ILLUSTRATIVE}", or {{"source": ..., "range": ...}}, '
                                      'or {"range": ..., "assumptions": ...} for a backtest')

    elif tpl == "SplitCompare":
        for side in ("left", "right"):
            col = props.get(side) or {}
            for key in ("title", "tone", "items") if col else ():
                if not col.get(key):
                    add(f"props.{side}.{key}", "required")
        for i, r in enumerate(props.get("reveal") or []):
            if r["side"] not in ("left", "right"):
                add(f"props.reveal[{i}].side", f"{r['side']!r} is not a side; choose one of: left, right")
                continue
            items = (props.get(r["side"]) or {}).get("items") or []
            if r.get("items_at") and len(r["items_at"]) != len(items):
                add(f"props.reveal[{i}].items_at", f"has {len(r['items_at'])} times for {len(items)} items; "
                                                   "give one time per item")

    elif tpl == "EndCard":
        lines = props.get("title_lines")
        if lines and (not isinstance(lines, list) or len(lines) != 2):
            add("props.title_lines", "must be exactly 2 lines")

    if tpl == "GuessCards" and props.get("cards"):
        if len(props["cards"]) != 2:
            add("props.cards", f"needs exactly 2 cards, found {len(props['cards'])}")
        for i, card in enumerate(props["cards"]):
            if card.get("move", "up") not in ("up", "down"):
                add(f"props.cards[{i}].move", f"{card['move']!r} is not a direction; choose one of: up, down")
    elif tpl == "LevelGauge" and props.get("high") and props.get("low"):
        if not 0 < props["low"]["level"] < props["high"]["level"] < 100:
            add("props.low.level", f"levels must run 0 < low < high < 100, not {props['low']['level']:g} and {props['high']['level']:g}")
    elif tpl == "SignalBars" and props.get("bars"):
        if len(props["bars"]) != 2:
            add("props.bars", f"needs exactly 2 bars (after the signal, ordinary days), found {len(props['bars'])}")
        for key in ("value", "limit") if props.get("luck") else ():
            if not 0 <= props["luck"][key] <= 100:
                add(f"props.luck.{key}", f"is {props['luck'][key]}; it counts random tries out of 100")
    elif tpl == "ResultGrid":
        for i, row in enumerate(props.get("rows") or []):
            if len(row["results"]) != len(props.get("columns") or []):
                add(f"props.rows[{i}].results", f"has {len(row['results'])} results for {len(props.get('columns') or [])} columns")
    elif tpl == "External":
        if props.get("file") and not (ep_dir / props["file"]).is_file():
            add("props.file", f"{props['file']} not found in the episode folder")
    return out


def _check_heard(s: dict) -> list[Problem]:
    defined, heard = T.markers(s.get("display_text") or ""), s.get("heard_at") or {}
    bad = [f"there is no [#{name}] in display_text" for name in heard if name not in defined and not name.startswith("|")]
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


def _check_times(s: dict, in_range: bool = True) -> list[Problem]:
    sid, dur = s["id"], s.get("duration")
    defined = T.markers(s.get("display_text") or "")
    out = _check_heard(s)
    mtimes = T.marker_times({**s, "heard_at": {}} if out else s)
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
    tl = T.load(ep_dir)
    if wrong_shape := shape.check(tl):
        return wrong_shape
    episode, scenes = tl["episode"], tl["scenes"]
    out = _check_episode(episode) + _check_bgm(episode, ep_dir)
    fps = FORMATS.get(episode.get("format"), FORMATS["T-Q1"])["fps"]
    mapping = T.load_pronunciation(ep_dir)
    m = read(ep_dir)
    seen: set[str] = set()
    for s in scenes:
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
        elif tpl not in T.TEMPLATE_NAMES:
            out.append(Problem(sid, "template", f"{tpl!r} is not a template; choose one of: "
                                                f"{_choices(T.TEMPLATE_NAMES)}, or custom:ClassName"))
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
        out += _check_times(s, in_range=not (retiming and s.get("display_text")))
        if not any(p.field == "display_text" for p in words):      # unreadable text cannot be cut into cues
            out += _check_subtitles(s, episode)
        if require_audio:
            out += _check_audio(s, episode, ep_dir, mapping, fps, m)
    if scenes[-1].get("template") != "EndCard":
        out.append(Problem(scenes[-1].get("id", "?"), "template", "the last scene must use template EndCard"))
    return out


def validate_main(argv: list[str]) -> int:
    """cc validate <episode_dir> [--no-audio] [--json]"""
    ap = argparse.ArgumentParser(prog="cc validate", description="Check timeline.json against every rule.")
    ap.add_argument("episode_dir")
    ap.add_argument("--no-audio", action="store_true", help="skip WAV / duration / tts_hash rules (before `cc tts`)")
    ap.add_argument("--json", action="store_true", help="print one JSON line with the result")
    a = ap.parse_args(argv)
    problems = validate(a.episode_dir, require_audio=not a.no_audio)
    tl = T.load(a.episode_dir)
    try:
        total, count = T.total_duration(tl), len(tl["scenes"])
    except (AttributeError, KeyError, TypeError, ValueError):
        total, count = 0, 0
    for p in problems:
        print(p)
    print(f"validate: {'PASS' if not problems else f'{len(problems)} problem(s)'} "
          f"({count} scenes, {f'{total:.1f}s' if total else 'no durations yet'})")
    if a.json:
        print(json.dumps({"ok": not problems, "problems": [p.__dict__ for p in problems]}, ensure_ascii=False))
    return 1 if problems else 0
