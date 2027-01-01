"""Did a change to the toolkit change any picture?   python3 scripts/same_pictures.py [commit] [--out folder]

Draws every scene of the demo episode and of the episodes under videos/, in both looks, with the toolkit as it was at `commit`
(the last one, when none is named) and as it is now. Names the scenes that look different, and puts before and after side by side.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOOKS = ("calm", "lively")
MOMENTS = (0.1, 0.35, 0.6, 0.98)        # shares of a scene: things arriving, half way, and all on screen
UNTIMED = 8.0                           # seconds, for a scene the voice has not timed yet
FAILED = "not drawn: "                  # how draw() says that it could not


def draw(scripts: str, episode: str, save: dict) -> dict:
    """{"s01|calm": a digest of its frames, or why it cannot be drawn}, with the toolkit in `scripts`. `save`: where to keep some scenes' frames."""
    sys.path.insert(0, scripts)
    from codecraft import scenes
    from codecraft.episode import timeline
    seen, tl = {}, json.loads(Path(episode, "timeline.json").read_text(encoding="utf-8"))
    for look in LOOKS:
        tl["episode"]["look"] = look
        ctx = timeline.make_ctx(tl, episode)
        for s in (s for s in tl["scenes"] if s.get("template") not in (None, "", "External")):
            name, digest = f"{s['id']}|{look}", hashlib.sha256()
            try:
                scene = scenes.build_scene({**s, "duration": s.get("duration") or UNTIMED}, ctx)
                for i, share in enumerate(MOMENTS):
                    frame = scene.frame(round(scene.dur * share, 2)).convert("RGB")
                    digest.update(frame.tobytes())
                    if name in save:
                        frame.reduce(3).save(f"{save[name]}{i}.png")
                seen[name] = digest.hexdigest()
            except Exception as e:      # whatever one version cannot draw and the other can is a difference to report
                seen[name] = f"{FAILED}{type(e).__name__}: {e}"
    return seen


def drawn_by(scripts: Path, episode: Path, save: dict | None = None) -> dict:
    """draw(), in a program of its own: two versions of one toolkit cannot be loaded side by side."""
    r = subprocess.run([sys.executable, __file__, "--draw", str(scripts), str(episode), json.dumps(save or {})], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{episode.name} could not be drawn with {scripts}:\n{r.stderr.strip()[-1500:]}")
    return json.loads(r.stdout.splitlines()[-1])


def side_by_side(episode: Path, names: list[str], versions: list[Path], out: Path, tmp: Path) -> None:
    """One picture a scene: the frames before the change on the left, after it on the right."""
    from PIL import Image
    parts = [{n: str(tmp / f"{episode.name}-{n.replace('|', '-')}-{side}-") for n in names} for side in ("before", "after")]
    for scripts, save in zip(versions, parts):
        drawn_by(scripts, episode, save)
    for n in names:
        frames = [[Image.open(p) for i in range(len(MOMENTS)) if (p := Path(f"{save[n]}{i}.png")).is_file()] for save in parts]
        w, h = next(f.size for side in frames for f in side)
        sheet = Image.new("RGB", (w * 2 + 24, h * len(MOMENTS)), "white")
        for x, side in zip((0, w + 24), frames):
            for i, f in enumerate(side):
                sheet.paste(f, (x, i * h))
        sheet.save(out / f"{episode.name}-{n.replace('|', '-')}.png")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("commit", nargs="?", default="HEAD", help="compare with the toolkit as it was here (default: the last commit)")
    ap.add_argument("--out", type=Path, help="folder for the before-and-after pictures (default: a new temporary one)")
    a = ap.parse_args(argv)
    git = lambda *x: subprocess.run(["git", "-C", str(HERE), *x], capture_output=True)
    top, commit = git("rev-parse", "--show-toplevel"), git("rev-parse", "--short", f"{a.commit}^{{commit}}")
    if top.returncode or commit.returncode:
        print(f"cannot compare: {(top if top.returncode else commit).stderr.decode(errors='replace').strip()}")
        return 2
    top, commit = Path(top.stdout.decode().strip()), commit.stdout.decode().strip()
    skill = HERE.parent.relative_to(top)
    episodes = [HERE / "tests" / "fixtures" / "ep00-demo", *sorted(p.parent for p in top.glob("videos/*/timeline.json"))]
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        old = git("-C", str(top), "archive", commit, str(skill))
        if old.returncode:
            print(f"cannot compare: {old.stderr.decode(errors='replace').strip()}")
            return 2
        subprocess.run(["tar", "-x", "-C", tmp], input=old.stdout, check=True)
        versions = [Path(tmp) / skill / "scripts", HERE]
        jobs = [[pool.submit(drawn_by, scripts, ep) for scripts in versions] for ep in episodes]
        changed, undrawn, total = {}, {}, 0
        for ep, (before, after) in zip(episodes, jobs):
            before, after = before.result(), after.result()
            template = {s["id"]: s.get("template") for s in json.loads((ep / "timeline.json").read_text(encoding="utf-8"))["scenes"]}
            for name, now in after.items():
                was, (sid, look) = before[name], name.split("|")
                if was.startswith(FAILED) and now.startswith(FAILED):
                    undrawn.setdefault(ep, []).append((sid, now.removeprefix(FAILED)))
                    continue
                total += 1
                if was != now:
                    why = [f"{when} {x}" for when, x in (("before:", was), ("now:", now)) if x.startswith(FAILED)]
                    print("  ".join([f"{ep.name} {sid} {template[sid]}, {look}", *why]))
                    changed.setdefault(ep, []).append(name)
        for ep, failed in undrawn.items():
            sids, why = (list(dict.fromkeys(x)) for x in zip(*failed))
            print(f"not compared, neither version draws them: {ep.name} {', '.join(sids)} ({'; '.join(why[:3])})")
        if not changed:
            print(f"{total} pictures look the same as at {commit} (each scene in both looks)" if total else "cannot compare: no scene could be drawn")
            return 0 if total else 2
        out = a.out or Path(tempfile.mkdtemp(prefix="same-pictures-"))
        out.mkdir(parents=True, exist_ok=True)
        for made in [pool.submit(side_by_side, ep, names, versions, out, Path(tmp)) for ep, names in changed.items()]:
            made.result()
    print(f"{sum(map(len, changed.values()))} of {total} pictures look different from {commit}. Before (left) and after (right): {out}")
    return 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["--draw"]:
        print(json.dumps(draw(sys.argv[2], sys.argv[3], json.loads(sys.argv[4]))))
    else:
        sys.exit(main(sys.argv[1:]))
