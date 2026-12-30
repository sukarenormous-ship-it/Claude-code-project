"""Subtitles: cut narration into cues, time them (Tier 2), write an .ass file, burn it in.

Timing here is an estimate: the voiced span of a scene is shared out by sounded characters.
`timing_source` in the manifest says so; a word-aligned source can replace `word_times` later.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from . import FONTS_DIR, fingerprint, manifest, render, text
from . import timeline as T
from .theme import FORMATS, rgb, tone
from .validate import validate

FONT_PX = {"A": 62, "B": 48}            # at full frame size
MAX_WORDS = {"A": 4, "B": 99}
FAMILY = {"main": "Kanit", "fallback": "DejaVu Sans"}
# libass sizes a font by its OS/2 winAscent + winDescent, PIL by its em square
ASS_PER_EM = {"main": 1.580, "fallback": 1.164}
FORBIDDEN = "{}\\"                      # .ass control characters


class SubsError(Exception):
    """Subtitles that cannot be shown as written. The message names the scene and text."""


@dataclass(frozen=True)
class Cue:
    start: float                        # scene-relative seconds
    end: float
    text: str
    words: list                         # [(start, end, word)]


def word_times(scene: dict) -> list[tuple[float, float, str]]:
    """Tier 2: every word of the scene with an estimated start and end."""
    words = T.cue_parts(scene["display_text"])
    weights = [max(1, T._sounded(w)) for w in words]
    t0, span = T.LEAD_IN, max(0.1, float(scene["duration"]) - T.HOLD - T.LEAD_IN)
    total, acc, out = sum(weights), 0, []
    for w, k in zip(words, weights):
        out.append((t0 + span * acc / total, t0 + span * (acc + k) / total, w))
        acc += k
    return out


def _split(widths_ok, n: int, max_words: int, cost) -> list[tuple[int, int]]:
    """The cheapest way to cut n words into cues that fit: [(first, last + 1)].

    `cost(i, j)` is a tuple compared in order; costs add up over the cues.
    """
    best: list = [((0, 0, 0.0), None)] + [None] * n
    for j in range(1, n + 1):
        for i in range(max(0, j - max_words), j):
            if best[i] is None or not widths_ok(i, j):
                continue
            cand = (tuple(a + b for a, b in zip(best[i][0], cost(i, j))), i)
            if best[j] is None or cand[0] < best[j][0]:
                best[j] = cand
    out, j = [], n
    while j > 0:
        out.append((best[j][1], j))
        j = best[j][1]
    return out[::-1]


def cues_for_scene(scene: dict, sub_max_w: int, style: str) -> list[Cue]:
    sid, px = scene["id"], FONT_PX[style]
    timed = word_times(scene)
    words = [w for _, _, w in timed]
    for w in words:
        if bad := [c for c in FORBIDDEN if c in w]:
            raise SubsError(f"[{sid}] display_text: {w!r} contains {bad[0]!r}, which subtitles cannot show")
        width = text.measure(w, px, "bold")[0]
        if width > sub_max_w:
            raise SubsError(f"[{sid}] display_text: {w!r} is {width}px wide and the limit is {sub_max_w}px; "
                            "add a space or | where the line may break")

    def width(i, j):
        return text.measure(" ".join(words[i:j]), px, "bold")[0]
    written, n = set(), 0               # word counts after which the author put a "|"
    for chunk in scene["display_text"].split("|"):
        n += len(T.cue_parts(chunk))
        written.add(n)

    def break_cost(j):
        """Cutting at a plain space splits a phrase; after a number or before a repeat mark is worse."""
        if j in written:
            return 0
        return 100 if words[j].startswith("ๆ") else 3 if words[j - 1][-1].isdigit() else 1
    # first the fewest cuts inside a phrase, then the fewest cues, then the most even ones
    spans = _split(lambda i, j: width(i, j) <= sub_max_w, len(words), MAX_WORDS[style],
                   lambda i, j: (break_cost(j), 1, (width(i, j) / sub_max_w) ** 2))
    return [Cue(timed[i][0], timed[j - 1][1], " ".join(words[i:j]), timed[i:j]) for i, j in spans]


# ---- .ass ----

def _bgr(c) -> str:
    return f"&H{c[2]:02X}{c[1]:02X}{c[0]:02X}&"


def _ts(t: float) -> str:
    cs = round(t * 100)
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def _runs(s: str, px: int) -> str:
    """Text with a font switch around glyphs Kanit lacks."""
    out = []
    for kind, run in text.split_runs(s, "bold"):
        if kind == "main":
            out.append(run)
        else:
            out.append(f"{{\\fn{FAMILY[kind]}\\fs{px * ASS_PER_EM[kind]:.1f}}}{run}"
                       f"{{\\fn{FAMILY['main']}\\fs{px * ASS_PER_EM['main']:.1f}}}")
    return "".join(out)


def build_ass(tl: dict) -> str:
    ep = tl["episode"]
    f, style = FORMATS[ep["format"]], ep["subtitle_style"]
    ctx = T.make_ctx(tl, ".")
    px = FONT_PX[style]
    ink, paper = rgb(ctx.theme["text"]), rgb(ctx.theme["bg"])
    hi = tone(ctx.theme, ep.get("subtitle_highlight") or "accent")
    # near the top of the reserved band on Shorts, where the app's own buttons do not cover it
    y = f["H"] - f["band"] + (100 if f["H"] > f["W"] else f["band"] // 2)
    # A: outlined words. B: libass border style 4, one box per line, padded by the shadow size
    border, outline, shadow = (1, 6, 0) if style == "A" else (4, 0, 18)
    fill, edge = (ink, paper) if style == "A" else (paper, ink)
    head = (
        "[Script Info]\nScriptType: v4.00+\n"
        f"PlayResX: {f['W']}\nPlayResY: {f['H']}\nWrapStyle: 2\nScaledBorderAndShadow: yes\nYCbCr Matrix: TV.709\n\n"
        "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Sub,{FAMILY['main']},{px * ASS_PER_EM['main']:.1f},{_bgr(fill)[:-1]},{_bgr(fill)[:-1]},"
        f"{_bgr(edge)[:-1]},{_bgr(edge)[:-1]},-1,0,0,0,100,100,0,0,{border},{outline},{shadow},5,0,0,0,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    pos, lines = f"{{\\an5\\pos({f['W'] // 2},{y})}}", []

    def line(a, b, body):
        lines.append(f"Dialogue: 0,{_ts(a)},{_ts(b)},Sub,,0,0,0,,{pos}{body}")
    starts = T.scene_starts(tl)
    for s in tl["scenes"]:
        if not s.get("display_text"):
            continue
        off = starts[s["id"]]
        for c in cues_for_scene(s, f["sub_max_w"], style):
            if style == "B":
                line(off + c.start, off + c.end, _runs(c.text, px))
                continue
            for k, (a, b, _) in enumerate(c.words):
                body = " ".join(f"{{\\1c{_bgr(hi)}}}{_runs(w, px)}{{\\1c{_bgr(fill)}}}" if i == k else _runs(w, px)
                                for i, (_, _, w) in enumerate(c.words))
                line(off + a, off + b, body)
    return head + "\n".join(lines) + "\n"


def write_ass(ep_dir: Path | str) -> Path:
    """build/subs.ass for the whole episode."""
    ep_dir = Path(ep_dir)
    tl = T.load(ep_dir)
    out = ep_dir / "build" / "subs.ass"
    body = build_ass(tl)
    out.parent.mkdir(parents=True, exist_ok=True)
    part = render.part_path(out)
    part.write_text(body, encoding="utf-8")
    render.publish(part, out)
    manifest.update(ep_dir, subtitles={"style": tl["episode"]["subtitle_style"], "tier": 2,
                                       "timing_source": "character weight within each scene's narration"})
    return out


# ---- burning in ----

def filter_arg(value: Path | str) -> str:
    """Escape a path for use inside an ffmpeg filter option (option level, then graph level)."""
    s = str(value)
    for ch in "\\':":
        s = s.replace(ch, "\\" + ch)
    return "".join("\\" + ch if ch in "\\'[],;" else ch for ch in s)


def burn(ep_dir: Path | str, video: Path) -> Path:
    """Draw build/subs.ass onto a mixed video. Picture is re-encoded, audio is copied untouched."""
    ep_dir, video = Path(ep_dir), Path(video)
    ass = (ep_dir / "build" / "subs.ass").resolve()
    tl = T.load(ep_dir)
    size = render.probe_size(video)
    mode = "full" if size == (FORMATS[tl["episode"]["format"]]["W"], FORMATS[tl["episode"]["format"]]["H"]) else "smoke"
    tag = hashlib.sha256(ass.read_bytes() + video.name.encode() + str(video.stat().st_size).encode()).hexdigest()[:8]
    out = ep_dir / "build" / f"{tl['episode']['slug']}-{mode}-subbed-{tag}.mp4"
    frames = render.frame_count(video)
    if render.frame_count(out) == frames:
        return out
    vf = f"ass={filter_arg(ass)}:shaping=complex:fontsdir={filter_arg(FONTS_DIR)},{render.VF}"
    part = render.part_path(out)
    render._run_ffmpeg(["-y", "-i", str(video), "-vf", vf, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "libx264",
                        *render.MODES[mode]["x264"], *render.ENCODE, "-c:a", "copy", "-f", "mp4", str(part)])
    if render.frame_count(part) != frames:
        raise render.RenderError(f"subtitled video has {render.frame_count(part)} frames, expected {frames}")
    render.publish(part, out)
    return out


def latest_video(ep_dir: Path | str) -> Path:
    """The subtitled video of the current version; before `cc subs` has been recorded, the newest preview."""
    if done := manifest.current_output(ep_dir, "subs"):
        return done
    vids = sorted((Path(ep_dir) / "build").glob("*-subbed-*.mp4"), key=lambda p: p.stat().st_mtime_ns)
    if not vids:
        raise FileNotFoundError("no subtitled video yet; run `cc subs` first")
    return vids[-1]


def video_still(ep_dir: Path | str, at: float) -> Path:
    """A frame of the current subtitled video, as a PNG in build/stills/."""
    video = latest_video(ep_dir)
    out = Path(ep_dir) / "build" / "stills" / f"video-{video.stem[-8:]}-t{round(at * 1000):06d}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    render._run_ffmpeg(["-y", "-ss", f"{max(0.0, at):.3f}", "-i", str(video), "-frames:v", "1", "-update", "1", str(out)])
    if not out.is_file():
        raise FileNotFoundError(f"{at}s is past the end of {video.name}")
    return out


def subs_main(argv: list[str]) -> int:
    """cc subs <episode_dir> [--mode full|smoke] [--json]"""
    ap = argparse.ArgumentParser(prog="cc subs", description="Write build/subs.ass and burn it into the mixed video.")
    ap.add_argument("episode_dir")
    ap.add_argument("--mode", choices=("full", "smoke"), default="full",
                    help="smoke: a quick half-size preview with sound, not recorded as the step")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    started = fingerprint.compute(ep) if (ep / "timeline.json").is_file() else ""
    if problems := validate(ep):
        print(f"timeline has {len(problems)} problem(s); no subtitles made:")
        for p in problems:
            print(f"  {p}")
        return 1
    from . import sound
    try:
        if a.mode == "smoke":
            mixed = sound.mix(ep, render.render_episode(ep, "smoke"))
        else:
            mixed = manifest.current_output(ep, "mix")
        if mixed is None:
            print("no mixed video matches the current timeline. Run `cc mix` first.")
            return 1
        write_ass(ep)
        out = burn(ep, mixed)
    except (SubsError, sound.SoundError, render.RenderError, ValueError) as e:
        print(f"subs failed: {e}")
        return 1
    if a.mode == "full":
        manifest.mark_step(ep, "subs", started, output=str(out.relative_to(ep)))
    tl = T.load(ep)
    style = tl["episode"]["subtitle_style"]
    look = [str(video_still(ep, T.scene_starts(tl)[s["id"]] + s["duration"] / 2))
            for s in [x for x in tl["scenes"] if x.get("display_text")][:3]]
    if a.json:
        print(json.dumps({"output": str(out), "style": style, "tier": 2, "look_at": look}, ensure_ascii=False))
    else:
        print(f"style {style}, timing tier 2 (estimated from character weight)")
        print(f"output: {out}\nLook at the Thai vowels and tone marks in: {', '.join(look)}")
    return 0
