"""Is timeline.json the right shape? Types, required keys, and misspelt keys, before any rule reads a value."""
from __future__ import annotations

from difflib import get_close_matches

from ..drawing.core import Problem

TIME, NUMBER = "a time", "a number"
TEXT, FLAG, MAP = "text", "true or false", "an object"


def _is(value, kind) -> bool:
    number = isinstance(value, (int, float)) and not isinstance(value, bool)
    return {TEXT: isinstance(value, str), NUMBER: number, TIME: number or isinstance(value, str),
            FLAG: isinstance(value, bool), MAP: isinstance(value, dict)}[kind]


# A spec is a kind, [spec] for a list, {key: spec} for an object ("key!" = required), or a tuple of alternatives.
LABEL = (TEXT, {"source": TEXT, "range": TEXT, "assumptions": TEXT})
CLAIM = {"title!": TEXT, "text!": TEXT, "tone": TEXT, "at": TIME, "text_at": TIME}
LEVEL = {"level!": NUMBER, "name!": TEXT, "sub": TEXT, "tone": TEXT, "at": TIME}
THEN = {"text!": TEXT, "at!": TIME}
CALLOUT = {"text!": TEXT, "tone": TEXT, "at": TIME, "then": THEN}
COLUMN = {"title": TEXT, "tone": TEXT, "items": [TEXT]}
PROPS = {
    "TitleHook": {"opening": TEXT, "kicker": TEXT, "headline": TEXT, "emphasis": TEXT, "emphasis_tone": TEXT},
    "FlowDiagram": {"layout": TEXT, "nodes": [{"id!": TEXT, "label": TEXT, "sub": TEXT}], "edges": [[TEXT]],
                    "steps": [{"at": TIME, "activate": TEXT, "packet": [TEXT],
                               "badge": {"text!": TEXT, "tone": TEXT, "until": TIME}}]},
    "ChartReveal": {"chart": TEXT, "title": TEXT, "source_label": LABEL, "series_tone": TEXT,
                    "data": {"file": TEXT, "x": TEXT, "y": TEXT, "sim": TEXT, "seed": NUMBER,
                             "params": {"mu": NUMBER, "sigma": NUMBER, "n": NUMBER, "s0": NUMBER}},
                    "reveal": {"from": TIME, "to": TIME}, "lines": [{"y!": TEXT, "label!": TEXT, "tone": TEXT}],
                    "annotations": [{"at": TIME, "x": NUMBER, "text!": TEXT, "tone": TEXT}]},
    "SplitCompare": {"left": COLUMN, "right": COLUMN, "reveal": [{"at!": TIME, "side!": TEXT, "items_at": [TIME]}]},
    "MetricCallout": {"metric": TEXT, "value": NUMBER, "prefix": TEXT, "unit": TEXT, "caption": TEXT, "tone": TEXT,
                      "count_up": FLAG, "at": TIME, "source_label": LABEL},
    "EndCard": {"title_lines": [TEXT], "rule": TEXT, "cta": TEXT, "question": TEXT, "picture": TEXT},
    "External": {"file": TEXT},
    "AskHook": {"lines": [{"text!": TEXT, "tone": TEXT, "at": TIME}], "question": TEXT, "question_at": TIME, "picture": TEXT},
    "LevelGauge": {"title": TEXT, "high": LEVEL, "low": LEVEL, "belief": CALLOUT},
    "GuessCards": {"title": TEXT, "title_at": TIME, "source_label": LABEL,
                   "cards": [{"title!": TEXT, "sub": TEXT, "tone": TEXT, "move": TEXT, "at": TIME}],
                   "rule": {"title!": TEXT, "text!": TEXT, "picture": TEXT, "at": TIME, "title_at": TIME, "then": THEN}},
    "SignalBars": {"title": TEXT, "count": TEXT, "unit": TEXT, "level_at": TIME, "source_label": LABEL,
                   "bars": [{"label!": TEXT, "value!": NUMBER, "tone": TEXT, "at": TIME}],
                   "luck": {"text!": TEXT, "value!": NUMBER, "limit!": NUMBER, "unit": TEXT, "at": TIME},
                   "verdict": CALLOUT, "extra": CALLOUT},
    "ResultGrid": {"title": TEXT, "columns": [{"title!": TEXT, "tone": TEXT}], "pass_word": TEXT, "pass_at": TIME, "recount_at": TIME,
                   "rows": [{"name!": TEXT, "sub": TEXT, "results!": [FLAG]}], "fill": {"from": TIME, "to": TIME},
                   "luck": CALLOUT, "source_label": LABEL},
    "CanSay": {"cannot": CLAIM, "can": CLAIM},
}
SCENE = {"id!": TEXT, "beat": TEXT, "template": TEXT, "display_text": TEXT, "tts_text": TEXT, "duration": NUMBER,
         "tts_hash": TEXT, "heard_at": MAP, "props": MAP, "sfx": [{"at!": TIME, "name!": TEXT}]}
EPISODE = {"id": TEXT, "slug": TEXT, "title": TEXT, "format": TEXT, "theme": TEXT, "subtitle_style": TEXT,
           "subtitle_highlight": TEXT, "bgm": {"file": TEXT, "license": TEXT, "source": TEXT, "attribution": TEXT},
           "voice": {"backend": TEXT, "model": TEXT, "name": TEXT, "speed": NUMBER, "gender": TEXT, "style": TEXT}}


def _shown(value) -> str:
    s = repr(value)
    return s if len(s) <= 40 else s[:37] + "..."


def walk(value, spec, path: str):
    """Yield (field path, message) for everything that does not match spec."""
    if value is None:
        return                              # a missing required prop is reported by the template's own rules
    if isinstance(spec, tuple):
        spec = next((s for s in spec if isinstance(s, dict) == isinstance(value, dict)), spec[0])
    if isinstance(spec, str):
        if not _is(value, spec):
            hint = "; write it without quotes" if spec == NUMBER and isinstance(value, str) else \
                   "; put it in quotes" if spec == TEXT and not isinstance(value, (dict, list)) else ""
            yield path, f"must be {spec}, not {_shown(value)}{hint}"
    elif isinstance(spec, list):
        if not isinstance(value, list):
            yield path, f"must be a list, not {_shown(value)}"
        else:
            for i, v in enumerate(value):
                yield from walk(v, spec[0], f"{path}[{i}]")
    elif not isinstance(value, dict):
        yield path, f"must be an object {{...}}, not {_shown(value)}"
    else:
        keys = {k.rstrip("!"): v for k, v in spec.items()}
        dot = f"{path}." if path else ""
        for k in spec:
            if k.endswith("!") and value.get(k[:-1]) in (None, ""):
                yield dot + k[:-1], "required"
        for k, v in value.items():
            if k in keys:
                yield from walk(v, keys[k], dot + k)
            else:
                near = get_close_matches(k, keys, 1)
                yield dot + k, "is not a field here" + (f"; did you mean {near[0]!r}?" if near
                                                        else f"; fields are: {', '.join(keys)}")


def check(tl) -> list[Problem]:
    if not isinstance(tl, dict) or not isinstance(tl.get("episode"), dict):
        return [Problem("episode", "episode", 'timeline.json must be {"episode": {...}, "scenes": [...]}')]
    out = [Problem("episode", f, m) for f, m in walk(tl["episode"], EPISODE, "")]
    scenes = tl.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return out + [Problem("episode", "scenes", "the timeline has no scenes; it must be a list of scenes")]
    for i, s in enumerate(scenes):
        if not isinstance(s, dict):
            out.append(Problem("episode", f"scenes[{i}]", f"must be an object {{...}}, not {_shown(s)}"))
            continue
        sid = s["id"] if isinstance(s.get("id"), str) and s["id"] else f"scene {i + 1}"
        out += [Problem(sid, f, m) for f, m in walk(s, SCENE, "")]
        spec = PROPS.get(s.get("template")) if isinstance(s.get("template"), str) else None
        if spec and isinstance(s.get("props"), dict):
            out += [Problem(sid, f, m) for f, m in walk(s["props"], spec, "props")]
        if isinstance(s.get("duration"), (int, float)) and s["duration"] <= 0:
            out.append(Problem(sid, "duration", "must be more than 0 seconds"))
    return out
