"""Delivery pack: versioned final video, clean video, thumbnail, SEO text, and a production log."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from .. import scenes
from ..episode import fingerprint, manifest, timeline as T
from ..facts import decisions
from ..video import ffmpeg, sound
from . import shelf, steps


class PackRefused(Exception):
    """The episode is not ready to deliver. The message says what is missing."""


def load_seo(ep_dir: Path) -> dict:
    need = ('write seo.json in the episode folder with Thai text: '
            '{"title": "...", "description": "...", "tags": ["...", "..."]}')
    path = ep_dir / "seo.json"
    if not path.is_file():
        raise PackRefused(f"seo.json is missing; {need}")
    try:
        seo = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise PackRefused(f"seo.json is not valid JSON ({e}); {need}")
    if empty := [k for k in ("title", "description", "tags") if not seo.get(k)]:
        raise PackRefused(f"seo.json has no {', '.join(empty)}; {need}")
    if not isinstance(seo["tags"], list) or not all(isinstance(t, str) for t in seo["tags"]):
        raise PackRefused(f"seo.json: tags must be a list of words; {need}")
    return seo


def seo_text(seo: dict, bgm: dict | None) -> str:
    parts = [seo["title"], seo["description"], " ".join("#" + re.sub(r"\s+", "", t.lstrip("#")) for t in seo["tags"])]
    if bgm and bgm.get("license") == "cc-by":       # the licence requires the credit
        parts.insert(2, f"Music: {bgm['attribution']} {bgm['source']}")
    return "\n\n".join(parts) + "\n"


def check(ep_dir: Path) -> dict:
    """Everything that must be true before packing. Returns the files to pack, or raises PackRefused."""
    if why := decisions.refusal(ep_dir, "pack"):
        raise PackRefused(why)
    m = manifest.read(ep_dir)
    if m.get("tts_backend", "stub") == "stub":
        raise PackRefused("some narration is silent stub audio; make the real voice with `cc tts`")
    files = {step: manifest.current_output(ep_dir, step) for step in ("full", "mix", "qc")}
    if files["qc"] is None:
        raise PackRefused("no video that passed QC matches the current timeline; run `cc qc`")
    if missing := [s for s in ("full", "mix") if files[s] is None]:
        raise PackRefused(f"the {' and '.join(missing)} output is missing or out of date; run `cc status` for the next step")
    for gate in steps.STOP_GATES:
        if not steps.gate_ok(ep_dir, gate):
            raise PackRefused(f"Step {gate} is not approved for this version; ask the user, then record it with "
                              f"`cc gate <episode_dir> approve {gate} --note ...`")
    return files


def _clean(ep_dir: Path, video: Path, mixed: Path, out: Path, tmp: Path) -> None:
    """Picture without subtitles; effects and music at their level in the final mix, no narration."""
    track = sound.build_sfx_track(ep_dir) + sound.build_bgm_track(ep_dir)
    wav = tmp / "clean.wav"
    sound.write_stereo(wav, sound.limit(track * 10 ** (sound.mix_report(mixed)["gain_db"] / 20), 0.7))
    ffmpeg.run_ffmpeg(["-y", "-i", str(video), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "256k", "-ar", str(sound.SR), "-movflags", "+faststart", str(out)])


def run(ep_dir: Path | str) -> Path:
    """Write the next version into deliver/ and return that folder. Earlier versions are never touched."""
    ep_dir = Path(ep_dir)
    started = fingerprint.compute(ep_dir)
    files, seo = check(ep_dir), load_seo(ep_dir)
    tl, m = T.load(ep_dir), manifest.read(ep_dir)
    slug = tl["episode"]["slug"]
    deliver = ep_dir / "deliver"
    deliver.mkdir(exist_ok=True)
    found = [re.fullmatch(re.escape(slug) + r"-v(\d+).*", p.name) for p in deliver.iterdir()]
    base = f"{slug}-v{max([int(x.group(1)) for x in found if x], default=0) + 1}"
    with tempfile.TemporaryDirectory(dir=ep_dir / "build") as tmp:      # nothing appears in deliver/ until all is made
        tmp = Path(tmp)
        out = tmp / "out"
        out.mkdir()
        shutil.copyfile(files["qc"], out / f"{base}.mp4")
        _clean(ep_dir, files["full"], files["mix"], out / f"{base}-clean.mp4", tmp)
        first = scenes.build_scene(tl["scenes"][0], T.make_ctx(tl, ep_dir))
        first.frame(first.dur - 1 / first.ctx.fps).save(out / f"{base}-thumb.jpg", "JPEG", quality=92)
        (out / f"{base}-seo.txt").write_text(seo_text(seo, tl["episode"].get("bgm")), encoding="utf-8")
        log = {"version": base, "packed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "fingerprint": fingerprint.compute(ep_dir), "duration": T.total_duration(tl),
               "approved_gates": m["approved_gates"], "steps": m["steps"], "tts_backend": m.get("tts_backend"),
               "subtitles": m.get("subtitles"),
               "sources": json.loads((ep_dir / "sources.json").read_text(encoding="utf-8")),
               "facts": decisions.record(ep_dir),
               "files": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.iterdir())}}
        (out / f"{base}-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for p in sorted(out.iterdir()):
            ffmpeg.publish(p, deliver / p.name)
    manifest.mark_step(ep_dir, "pack", started, output=f"deliver/{base}.mp4")
    return deliver


def pack_main(argv: list[str]) -> int:
    """cc pack <episode_dir> [--json]"""
    ap = argparse.ArgumentParser(prog="cc pack", description="Write the next delivery version into deliver/. "
                                 "Refuses unless QC passed, the voice is real, and steps 2, 3 and 5 are approved.")
    ap.add_argument("episode_dir")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    try:
        deliver = run(ep)
    except (PackRefused, ffmpeg.RenderError) as e:
        print(f"pack refused: {e}")
        return 1
    video = ep / manifest.read(ep)["steps"]["pack"]["output"]
    names, made = sorted(str(p) for p in deliver.glob(video.stem + "*")), shelf.new(ep)
    if a.json:
        print(json.dumps({"files": names, "new": made}, ensure_ascii=False))
    else:
        print("\n".join(names + made))
        print("Hand these to the user and stop. Publishing is the user's action.")
    return 0
