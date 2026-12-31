"""Probe: look at an episode before the full render.

Writes build/probe/{storyboard.jpg, contact_sheet.jpg, peak.jpg, lint.json, probe.json}: every scene with its
words, start / mid / end frames, motion scores against the thresholds, layout lint, and freezes
found in a smoke render.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from .. import scenes
from ..episode import fingerprint, manifest, timeline as T
from ..validate import validate
from . import ffmpeg, lint, render, sheets

CHANGED_THRESH = 12                 # a pixel "changed" if any channel moved more than this (0-255)
ROI_MAD_MIN, ROI_CHANGED_MIN = 8.0, 3.0          # light theme: either one passes
FULL_MAD_MIN = 5.0                               # dark theme: full frame, or the ROI rule
HERO_MAD_MIN, HERO_CHANGED_MIN = 10.0, 25.0      # both required, inside the hero element's box
HERO_MIN_AREA = 0.02                             # ...and that box must cover at least 2% of the frame
FREEZE_NOISE, FREEZE_SECONDS = 0.001, 3.5
QUIET_SECONDS, QUIET_STEP = 4.0, 0.2             # the same question, asked with the mascot left out
_SPLIT = "Or move part of the narration into another scene."
ADVICE = {                          # what can be done depends on what the template can animate
    "TitleHook": "A TitleHook holds about 6 s: shorten its narration, or move part of it into another scene.",
    "EndCard": "An EndCard holds about 10 s: shorten its narration, or move part of it into another scene.",
    "FlowDiagram": f"Add a step or badge tied to the narration. {_SPLIT}",
    "ChartReveal": f"Add an annotation, or let the reveal run longer. {_SPLIT}",
    "SplitCompare": f"Give each item its own time with items_at, or reveal the second side later. {_SPLIT}",
    "MetricCallout": f"Add a caption, or start the number later with \"at\". {_SPLIT}",
    "External": "Use a clip that keeps moving, or a shorter scene.",
}


def _advice(template: str) -> str:
    return ADVICE.get(template, f"Add a step, reveal or annotation tied to the narration. {_SPLIT}")


def _crop(img: Image.Image, roi) -> np.ndarray:
    x0, y0, x1, y1 = (int(v) for v in roi)
    return np.asarray(img.convert("RGB"), dtype=np.int16)[y0:y1, x0:x1]


def roi_mad(a: Image.Image, b: Image.Image, roi) -> float:
    """Mean absolute pixel difference (0-255) inside roi."""
    d = np.abs(_crop(a, roi) - _crop(b, roi))
    return float(d.mean()) if d.size else 0.0


def changed_pct(a: Image.Image, b: Image.Image, roi, thresh: int = CHANGED_THRESH) -> float:
    """Percentage of pixels inside roi where any channel changed by more than thresh."""
    d = np.abs(_crop(a, roi) - _crop(b, roi))
    return float((d.max(axis=2) > thresh).mean() * 100) if d.size else 0.0


def sample_times(sc) -> list[float]:
    return [0.0, round(sc.dur / 2, 3), round(sc.dur - 1 / sc.ctx.fps, 3)]


def motion(sc, ctx, frames: list[Image.Image] | None = None) -> dict:
    """Does the scene change between its start, mid and end frames, where it is meant to?"""
    frames = frames or [sc.frame(t) for t in sample_times(sc)]
    roi, full = sc.roi(), (0, 0, ctx.W, ctx.H)
    pairs = [(frames[0], frames[1]), (frames[1], frames[2]), (frames[0], frames[2])]
    r_mad = max(roi_mad(a, b, roi) for a, b in pairs)
    r_chg = max(changed_pct(a, b, roi) for a, b in pairs)
    f_mad = max(roi_mad(a, b, full) for a, b in pairs)
    roi_ok = r_mad >= ROI_MAD_MIN or r_chg >= ROI_CHANGED_MIN
    dark = ctx.theme["grid_style"] == "line"
    return {"roi": list(roi), "roi_mad": round(r_mad, 2), "changed_pct": round(r_chg, 2),
            "full_mad": round(f_mad, 2), "pass": bool(roi_ok or (dark and f_mad >= FULL_MAD_MIN))}


def hero_control(sc, ctx) -> dict:
    """Toggle the hero element off at the same instant: it must be a prominent part of the picture.

    Measured inside the bounding box of what the hero element changes, at the best of five
    moments. A hero whose box is under 2% of the frame fails however strongly it changes.
    """
    best = {"t": None, "box": None, "area_pct": 0.0, "mad": 0.0, "changed_pct": 0.0, "pass": False}
    d = sc.dur - 1 / ctx.fps
    for t in (d * 0.25, d * 0.5, d * 0.75, d * 0.9, d):
        on, off = sc.frame(t), sc.frame(t, hero=False)
        diff = np.abs(np.asarray(on, dtype=np.int16) - np.asarray(off, dtype=np.int16)).max(axis=2) > CHANGED_THRESH
        if not diff.any():
            continue
        ys, xs = np.flatnonzero(diff.any(axis=1)), np.flatnonzero(diff.any(axis=0))
        box = (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1)
        mad, chg = roi_mad(on, off, box), changed_pct(on, off, box)
        area = (box[2] - box[0]) * (box[3] - box[1]) / (ctx.W * ctx.H)
        big = area >= HERO_MIN_AREA
        ok = big and mad >= HERO_MAD_MIN and chg >= HERO_CHANGED_MIN
        if (ok, min(mad / HERO_MAD_MIN, chg / HERO_CHANGED_MIN)) > \
           (best["pass"], min(best["mad"] / HERO_MAD_MIN, best["changed_pct"] / HERO_CHANGED_MIN)):
            best = {"t": round(t, 3), "box": list(box), "area_pct": round(area * 100, 1), "mad": round(mad, 2), "changed_pct": round(chg, 2), "pass": ok}
    return best


def freezes(video: Path) -> list[dict]:
    """Stretches of at least FREEZE_SECONDS with no change, from ffmpeg freezedetect."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-nostdin", "-i", str(video), "-map", "0:v:0",
                        "-vf", f"freezedetect=n={FREEZE_NOISE}:d={FREEZE_SECONDS}", "-f", "null", "-"],
                       capture_output=True, text=True)
    out: list[dict] = []
    for key, value in re.findall(r"lavfi\.freezedetect\.freeze_(start|duration|end): ([\d.]+)", r.stderr):
        if key == "start":
            out.append({"start": round(float(value), 3), "duration": None})
        elif key == "duration" and out:
            out[-1]["duration"] = round(float(value), 3)
    return out


def quiet(sc) -> dict | None:
    """The longest stretch with nothing new beside a mascot that moves with the voice; None for a scene without one.

    Its swaying keeps `freezes` from seeing that the page itself has stopped, so it is left out of the picture here.
    """
    if not sc.figures:
        return None
    kept, sc.figures = sc.figures, []
    try:
        last, best, since = None, {"start": 0.0, "duration": 0.0}, 0.0
        for i in range(int(sc.dur / QUIET_STEP) + 1):
            t = i * QUIET_STEP
            now = np.asarray(sc.frame(t), dtype=np.int16)
            if last is None or np.abs(now - last).mean() / 255 > FREEZE_NOISE:
                last, since = now, t
            if t - since > best["duration"]:
                best = {"start": round(since, 1), "duration": round(t - since, 1)}
    finally:
        sc.figures = kept
    return best


def _save(img: Image.Image, path: Path, **kw) -> None:
    part = ffmpeg.part_path(path)
    img.save(part, "JPEG", **kw)
    ffmpeg.publish(part, path)


def _write_json(path: Path, data) -> None:
    part = ffmpeg.part_path(path)
    part.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ffmpeg.publish(part, path)


def run(ep_dir: Path | str) -> dict:
    """Probe every scene and a smoke render. Writes build/probe/ and returns the probe.json content."""
    ep_dir = Path(ep_dir)
    tl = T.load(ep_dir)
    ctx = T.make_ctx(tl, ep_dir, 1.0)
    bg = np.asarray(Image.new("RGB", (1, 1), ctx.theme["bg"]), dtype=np.int16)[0, 0]
    out_dir = ep_dir / "build" / "probe"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows, board, results, lint_rows, failures = [], [], [], [], []
    peak = (-1.0, None, None)
    starts = T.scene_starts(tl)
    for spec in tl["scenes"]:
        sc = scenes.build_scene(spec, ctx)
        times = sample_times(sc)
        frames = [sc.frame(t) for t in times]
        rows.append((spec["id"], f"{spec['template']} {sc.dur:.1f}s", frames))
        board.append((spec["id"], sc.dur, spec.get("display_text", ""), frames[2]))
        entry = {"id": spec["id"], "template": spec["template"], "start": starts[spec["id"]],
                 "duration": sc.dur, "times": times, "motion": motion(sc, ctx, frames), "hero": None}
        if not entry["motion"]["pass"]:
            m = entry["motion"]
            failures.append(f"[{spec['id']}] motion: ROI MAD {m['roi_mad']} (need {ROI_MAD_MIN:g}) and changed "
                            f"{m['changed_pct']}% (need {ROI_CHANGED_MIN:g}%); the scene barely changes. "
                            f"{_advice(spec['template'])}")
        if sc.HAS_HERO:
            entry["hero"] = h = hero_control(sc, ctx)
            if not h["pass"]:
                why = []
                if h["area_pct"] < HERO_MIN_AREA * 100:
                    why.append(f"it covers {h['area_pct']}% of the frame (need {HERO_MIN_AREA * 100:g}%), so it is too small")
                if h["mad"] < HERO_MAD_MIN or h["changed_pct"] < HERO_CHANGED_MIN:
                    why.append(f"with it off, MAD is {h['mad']} (need {HERO_MAD_MIN:g}) and {h['changed_pct']}% changes "
                               f"(need {HERO_CHANGED_MIN:g}%), so it is too faint")
                failures.append(f"[{spec['id']}] hero: the scene's main element: {'; '.join(why)}")
        if (still := quiet(sc)) and still["duration"] > QUIET_SECONDS:
            failures.append(f"[{spec['id']}] nothing new for {still['duration']}s from {still['start']}s into the scene (the moving mascot does not count): "
                            f"give something its own time inside that stretch. {_advice(spec['template'])}")
        seen = set()
        for t in times:
            for p in lint.check(sc.boxes(t), ctx, spec["id"]):
                if (p.field, p.message) not in seen:
                    seen.add((p.field, p.message))
                    lint_rows.append({"scene": spec["id"], "t": t, "rule": p.field, "message": p.message})
                    failures.append(f"[{spec['id']}] lint {p.field}: {p.message}")
        ink = float((np.abs(np.asarray(frames[2], dtype=np.int16) - bg).max(axis=2) > CHANGED_THRESH).mean())
        if ink > peak[0]:
            peak = (ink, frames[2], {"scene": spec["id"], "t": times[2]})
        results.append(entry)

    smoke = render.render_episode(ep_dir, "smoke")
    found = freezes(smoke)
    for f in found:
        spec, inside = T.scene_at(tl, f["start"] + 0.01)
        f["scene"], f["scene_t"] = spec["id"], round(inside - 0.01, 3)
        failures.append(f"[{f['scene']}] freeze: too little changes for {f['duration'] or FREEZE_SECONDS}s from "
                        f"{f['scene_t']}s into the scene ({f['start']}s in the episode). {_advice(spec['template'])}")

    names = {"storyboard": [], "contact_sheet": []}
    for kind, made in (("storyboard", sheets.storyboard(board, ctx)), ("contact_sheet", sheets.contact_sheets(rows, ctx))):
        for i, sheet in enumerate(made):
            names[kind].append(f"{kind}.jpg" if i == 0 else f"{kind}_{i + 1}.jpg")
            _save(sheet, out_dir / names[kind][-1], quality=88)
    _save(peak[1], out_dir / "peak.jpg", quality=92)
    _write_json(out_dir / "lint.json", lint_rows)
    result = {"fingerprint": fingerprint.compute(ep_dir), "pass": not failures, "failures": failures,
              "theme": tl["episode"]["theme"], "format": tl["episode"]["format"],
              "duration": T.total_duration(tl), "scenes": results, "freezes": found,
              "lint_problems": len(lint_rows), "storyboards": names["storyboard"], "contact_sheets": names["contact_sheet"], "peak": peak[2],
              "smoke": str(smoke.relative_to(ep_dir))}
    _write_json(out_dir / "probe.json", result)
    return result


def probe_main(argv: list[str]) -> int:
    """cc probe <episode_dir> [--no-audio] [--json]"""
    ap = argparse.ArgumentParser(prog="cc probe", description="Check motion, layout and freezes before the full "
                                 "render. Runs `cc validate` first. Writes build/probe/.")
    ap.add_argument("episode_dir")
    ap.add_argument("--no-audio", action="store_true",
                    help="preview the visuals before `cc tts`; the result is not recorded as the probe step")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    started = fingerprint.compute(ep) if (ep / "timeline.json").is_file() else ""
    problems = validate(ep, require_audio=not a.no_audio)
    if problems:
        print(f"timeline has {len(problems)} problem(s); probe not run:")
        for p in problems:
            print(f"  {p}")
        return 1
    try:
        result = run(ep)
    except (scenes.SceneError, ffmpeg.RenderError) as e:
        print(f"probe failed: {e}")
        return 1
    if result["pass"] and not a.no_audio:
        manifest.mark_step(ep, "probe", started)
        manifest.mark_step(ep, "smoke", started, output=result["smoke"])
    out_dir, look = ep / "build" / "probe", [*result["storyboards"], *result["contact_sheets"], "peak.jpg"]
    if a.json:
        print(json.dumps({"pass": result["pass"], "failures": result["failures"],
                          "look_at": [str(out_dir / n) for n in look]},
                         ensure_ascii=False))
    else:
        for s in result["scenes"]:
            m, h = s["motion"], s["hero"]
            hero = f"hero MAD {h['mad']:>5} changed {h['changed_pct']:>5}%" if h else "hero n/a"
            print(f"  {s['id']:<5} {s['template']:<14} ROI MAD {m['roi_mad']:>5} changed {m['changed_pct']:>5}%  {hero}")
        print(f"freezes: {len(result['freezes'])}   lint problems: {result['lint_problems']}")
        for f in result["failures"]:
            print(f"FAIL {f}")
        print(f"{'PASS' if result['pass'] else 'FAIL'}. Look at: "
              + ", ".join(str(out_dir / n) for n in look)
              + ("  (preview: not recorded; run again without --no-audio after `cc tts`)" if a.no_audio else ""))
    return 0 if result["pass"] else 1
