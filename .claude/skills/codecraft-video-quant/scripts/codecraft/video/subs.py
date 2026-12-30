"""`cc subs`: write the subtitles as an .ass file and burn them into the video."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from ..drawing import text
from ..drawing.theme import FORMATS, rgb, tone
from ..episode import fingerprint, manifest, timeline as T
from ..episode.subtitle_cues import FONT_PX, cues_for_scene, SubsError
from ..paths import FONTS_DIR
from ..validate import validate
from . import ffmpeg, render, sound
from .still import video_still

FAMILY = {"main": "Kanit", "fallback": "DejaVu Sans"}
# libass sizes a font by its OS/2 winAscent + winDescent, PIL by its em square
ASS_PER_EM = {"main": 1.580, "fallback": 1.164}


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
    part = ffmpeg.part_path(out)
    part.write_text(body, encoding="utf-8")
    ffmpeg.publish(part, out)
    manifest.update(ep_dir, subtitles={"style": tl["episode"]["subtitle_style"],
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
    size = ffmpeg.probe_size(video)
    mode = "full" if size == (FORMATS[tl["episode"]["format"]]["W"], FORMATS[tl["episode"]["format"]]["H"]) else "smoke"
    tag = hashlib.sha256(ass.read_bytes() + video.name.encode() + str(video.stat().st_size).encode()).hexdigest()[:8]
    out = ep_dir / "build" / f"{tl['episode']['slug']}-{mode}-subbed-{tag}.mp4"
    frames = ffmpeg.frame_count(video)
    if ffmpeg.frame_count(out) == frames:
        return out
    vf = f"ass={filter_arg(ass)}:shaping=complex:fontsdir={filter_arg(FONTS_DIR)},{ffmpeg.VF}"
    part = ffmpeg.part_path(out)
    ffmpeg.run_ffmpeg(["-y", "-i", str(video), "-vf", vf, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "libx264",
                        *render.MODES[mode]["x264"], *ffmpeg.ENCODE, "-c:a", "copy", "-f", "mp4", str(part)])
    if ffmpeg.frame_count(part) != frames:
        raise ffmpeg.RenderError(f"subtitled video has {ffmpeg.frame_count(part)} frames, expected {frames}")
    ffmpeg.publish(part, out)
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
    except (SubsError, sound.SoundError, ffmpeg.RenderError, ValueError) as e:
        print(f"subs failed: {e}")
        return 1
    if a.mode == "full":
        manifest.mark_step(ep, "subs", started, output=str(out.relative_to(ep)))
    tl = T.load(ep)
    style = tl["episode"]["subtitle_style"]
    look = [str(video_still(ep, T.scene_starts(tl)[s["id"]] + s["duration"] / 2))
            for s in [x for x in tl["scenes"] if x.get("display_text")][:3]]
    if a.json:
        print(json.dumps({"output": str(out), "style": style, "look_at": look}, ensure_ascii=False))
    else:
        print(f"style {style}")
        print(f"output: {out}\nLook at the Thai vowels and tone marks in: {', '.join(look)}")
    return 0
