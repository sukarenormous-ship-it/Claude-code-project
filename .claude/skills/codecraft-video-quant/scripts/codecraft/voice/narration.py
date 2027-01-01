"""`cc tts`: make or import the narration of every scene, check it, and time the scene from it."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import tempfile
import wave
from pathlib import Path

import numpy as np

from ..drawing.theme import FORMATS
from ..episode import timeline as T
from ..episode.manifest import read
from ..episode.takes import file_digest, heard_words, plan, record_take, remember_words, take_path
from ..facts import decisions
from ..files import write_text
from ..validate import refused, validate
from . import local, transcript, words
from .gemini import buy_take
from .wav import F0_RANGE, SR, f0_median, to_48k_mono, TTSError, write_wav

STUB_CHARS_PER_SECOND = 13           # the channel voice says 13.8 on average; a little slower, so that a picture that stands too long shows at the storyboard
MAX_TAKES = 3                       # readings of one scene by the local voice before a person is asked


class NeedsApproval(Exception):
    """A paid call was needed but not confirmed, or the key is missing."""


# ---- backends: each writes a 48 kHz mono WAV to `out` ----

def _stub(text: str, out: Path, speed: float) -> None:
    write_wav(out, np.zeros(int(SR * max(1.0, len(text) / (STUB_CHARS_PER_SECOND * speed)))))


def _check_pitch(sid: str, wav: Path, gender: str) -> None:
    f0, (lo, hi) = f0_median(wav), F0_RANGE[gender]
    if not lo <= f0 <= hi:
        raise TTSError(f"[{sid}] take rejected: median pitch {f0:.0f} Hz is outside the {gender} range "
                       f"{lo}-{hi} Hz. Check voice.gender and voice.name, or make the take again "
                       f"(record it again, or `cc tts --retake {sid}` for a generated voice)")


def _retime(ep_dir: Path, only: list[str] | None) -> None:
    """Set every narrated scene's duration from its WAV, so a number edited by hand never survives."""
    tl = T.load(ep_dir)
    fps, changed = FORMATS[tl["episode"]["format"]]["fps"], False
    for s in tl["scenes"]:
        wav = ep_dir / "audio_cache" / f"{s['id']}.wav"
        if not s.get("display_text") or not wav.is_file() or (only and s["id"] not in only):
            continue
        with wave.open(str(wav)) as w:
            right = T.snap_up(T.LEAD_IN + w.getnframes() / w.getframerate() + T.HOLD, fps)
        if s.get("duration") != right:
            s["duration"], changed = right, True
    if changed:
        T.save(ep_dir, tl)


# ---- the local voice, and listening back ----

def _judge(s: dict, wav: Path, words: list, gender: str) -> tuple[str, list[str]]:
    """Why this take cannot be used ("" when it can), and the English words that were misread in it."""
    f0, (lo, hi), got = f0_median(wav), F0_RANGE[gender], transcript.match(s["display_text"], words)
    if not lo <= f0 <= hi:
        return f"pitch {f0:.0f} Hz is outside {lo}-{hi} Hz", got["misread"]
    if lost := [a for a in T.markers(s["display_text"]) if a not in got["times"]]:
        return "the words after " + ", ".join(f"[#{a}]" for a in lost) + " were not heard", got["misread"]
    if got["coverage"] < transcript.MIN_COVERAGE:
        return f"only {got['coverage']:.0%} of the words were heard", got["misread"]
    return "", got["misread"]


def _from_the_bank(s: dict, heard: list, gender: str, misread: list[str]) -> tuple[list[tuple], list[str]]:
    """Where recorded words go in this take, and the English words that would still sound wrong in it."""
    places = transcript.where(s["display_text"], heard, words.banked(s["display_text"], gender))
    found = [p for p in places if p[1] is not None]
    lost, done = [p[0] for p in places if p[1] is None], {p[0] for p in found}
    return found, list(dict.fromkeys([w for w in misread if w.lower() not in done] + lost))


def _speak_local(ep_dir: Path, jobs: list[dict], voice: dict, retake: list[str]) -> list[str]:
    """Speak, listen, and speak again what came out wrong. A take with a misread English word or a lost Thai word is a last resort."""
    scenes, takes = {s["id"]: s for s in T.load(ep_dir)["scenes"]}, ep_dir / "audio_cache" / "takes"
    takes.mkdir(parents=True, exist_ok=True)
    first = {j["id"]: len(list(takes.glob(f"{j['key']}-*.wav"))) if j["id"] in retake else 0 for j in jobs}
    best: dict[str, tuple] = {}         # sid -> (what is wrong in it, take, heard, places for recorded words)
    why: dict[str, str] = {}
    todo = list(jobs)

    def keep(j):
        _, take, heard, found = best[j["id"]]
        final = ep_dir / "audio_cache" / f"{j['id']}.wav"
        part = final.with_suffix(".part")
        shutil.copyfile(take, part)
        heard = words.put_in(part, found, heard, voice["gender"])
        os.replace(part, final)
        with wave.open(str(final)) as w:
            record_take(ep_dir, j["id"], j["key"], w.getnframes() / w.getframerate(), "local", None)
        remember_words(ep_dir, j["id"], heard)
    for n in range(1, MAX_TAKES + 1):
        path = {j["id"]: takes / f"{j['key']}-{first[j['id']] + n}.wav" for j in todo}
        if new := [{**j, "out": str(path[j["id"]]), "seed": first[j["id"]] + n, "gender": voice["gender"]} for j in todo if not path[j["id"]].is_file()]:
            local.speak(new)
        heard = local.listen([path[j["id"]] for j in todo]) if todo else {}
        for j in list(todo):
            sid, take = j["id"], path[j["id"]]
            why[sid], misread = _judge(scenes[sid], take, heard[str(take)], voice["gender"])
            found, misread = _from_the_bank(scenes[sid], heard[str(take)], voice["gender"], misread)
            wrong = misread + transcript.match(scenes[sid]["display_text"], heard[str(take)])["dropped"]
            if not why[sid] and (sid not in best or len(wrong) < len(best[sid][0])):
                best[sid] = (wrong, take, heard[str(take)], found)
            if sid in best and not best[sid][0]:
                keep(j)
                todo.remove(j)
    for j in [j for j in todo if j["id"] in best]:
        keep(j)
        todo.remove(j)
    if todo:
        raise TTSError("; ".join(f"[{j['id']}] none of {MAX_TAKES} takes could be used: {why[j['id']]}" for j in todo)
                       + f". Reword the line, or try new takes with `cc tts --retake {','.join(j['id'] for j in todo)}`")
    return [j["id"] for j in jobs]


def _time_markers(ep_dir: Path, only: list[str] | None) -> None:
    """Listen to every real take not heard yet, and fill `heard_at` from it. A time set by hand stays where the word was not heard."""
    tl = T.load(ep_dir)
    scenes = [s for s in tl["scenes"] if s.get("display_text") and (not only or s["id"] in only)
              and (ep_dir / "audio_cache" / f"{s['id']}.wav").is_file()]
    new = [s["id"] for s in scenes if heard_words(ep_dir, s["id"]) is None]
    if new and local.ready():
        heard = local.listen([ep_dir / "audio_cache" / f"{sid}.wav" for sid in new])
        for sid in new:
            remember_words(ep_dir, sid, heard[str(ep_dir / "audio_cache" / f"{sid}.wav")])
    changed = False
    for s in scenes:
        words = heard_words(ep_dir, s["id"])
        times = transcript.match(s["display_text"], words)["times"] if words else {}
        filled = {**s.get("heard_at", {}), **{k: round(v + T.LEAD_IN, 2) for k, v in times.items()}}      # a moved marker follows its new word
        if filled and filled != s.get("heard_at"):
            s["heard_at"], changed = filled, True
    if changed:
        T.save(ep_dir, tl)


def _check_ready(ep_dir: Path, voice: dict, jobs: list[dict], confirm_paid: bool) -> None:
    """Raise when these jobs cannot be done as asked: a cost nobody agreed to, a voice not set up, a recording that would be lost."""
    backend, cache = voice["backend"], ep_dir / "audio_cache"
    if any(j["paid"] for j in jobs):
        if not os.environ.get("GEMINI_API_KEY"):
            raise NeedsApproval("GEMINI_API_KEY is not set. Ask the user to add it in their environment settings; "
                                "never ask for a key in the chat.")
        if not confirm_paid:
            raise NeedsApproval("this run would call a paid API. Show the user `cc tts --dry-run`, and add "
                                "--confirm-paid only after they agree to this run.")
    if backend == "gemini" and jobs and not (voice.get("model") and voice.get("name")):
        raise TTSError("episode.voice.model and episode.voice.name must be set for the gemini backend")
    if backend == "local" and jobs and voice.get("speed", 1.0) != 1.0:
        raise TTSError("the local voice does not change its pace: speeding up finished speech makes it echo. Set episode.voice.speed to 1.0 "
                       "(scenes voiced earlier are then spoken again), and make fewer stops with `|` alone (references/audio.md)")
    if backend == "local" and jobs and not local.ready():
        raise NeedsApproval("the local voice is not set up on this machine. Run `cc voice setup` once (free, about 9 GB to "
                            "download), or set voice.backend to \"file\" and put recordings in vo_in/.")
    made_by = read(ep_dir).get("tts_backends", {})
    if backend == "stub" and (real := [j["id"] for j in jobs if made_by.get(j["id"], "stub") != "stub" and (cache / f"{j['id']}.wav").is_file()]):
        raise TTSError(f"{', '.join(real)} already {'has' if len(real) == 1 else 'have'} a real voice, and the silent `stub` voice would replace it with "
                       "silence. To look at pictures without sound: `cc probe --no-audio`, `cc render --mode smoke --no-audio`. To draft new words "
                       "in silence, first move those recordings out of audio_cache/ (the user decides what is deleted)")


def _make_take(ep_dir: Path, job: dict, voice: dict, out: Path) -> str | None:
    """One scene's sound, written to `out`, from every voice but the local one. Returns the digest of the user's own recording, if it is one."""
    sid, backend = job["id"], voice["backend"]
    if backend == "stub":
        _stub(job["text"], out, float(voice.get("speed") or 1.0))
        return None
    if backend == "file":
        src = ep_dir / "vo_in" / f"{sid}.wav"
        if not src.is_file():
            raise TTSError(f"[{sid}] vo_in/{sid}.wav is missing; record it and put it there")
        to_48k_mono(src, out)
    else:
        take = take_path(ep_dir, job["key"])
        if job["paid"]:
            buy_take(sid, job["text"], voice, take)
        shutil.copyfile(take, out)
    _check_pitch(sid, out, voice["gender"])
    return file_digest(src) if backend == "file" else None


def _keep_silence_out_of_git(ep_dir: Path) -> None:
    """A silent take is made again in a second; only a real recording is worth keeping in the repository."""
    silent = [f"{sid}.wav" for sid, backend in read(ep_dir).get("tts_backends", {}).items() if backend == "stub"]
    ignore = ep_dir / "audio_cache" / ".gitignore"
    if silent:
        write_text(ignore, "\n".join(["# the silent `stub` takes", *silent]) + "\n")
    else:
        ignore.unlink(missing_ok=True)


def synthesize(ep_dir: Path | str, only: list[str] | None = None, confirm_paid: bool = False,
               retake: list[str] | None = None) -> list[str]:
    """Bring audio_cache/ and the durations up to date. Returns the ids of the scenes that were regenerated."""
    ep_dir = Path(ep_dir)
    voice = T.load(ep_dir)["episode"]["voice"]
    backend, cache = voice["backend"], ep_dir / "audio_cache"
    jobs = plan(ep_dir, only, retake)
    _check_ready(ep_dir, voice, jobs, confirm_paid)
    cache.mkdir(parents=True, exist_ok=True)
    try:
        done = _speak_local(ep_dir, jobs, voice, retake or []) if backend == "local" and jobs else []
        for j in jobs if backend != "local" else []:
            with tempfile.TemporaryDirectory(dir=cache) as tmp:
                part = Path(tmp) / "take.wav"
                source = _make_take(ep_dir, j, voice, part)
                with wave.open(str(part)) as w:
                    seconds = w.getnframes() / w.getframerate()
                os.replace(part, cache / f"{j['id']}.wav")
            record_take(ep_dir, j["id"], j["key"], seconds, backend, source)
            done.append(j["id"])
    finally:                            # a run that stops part way has already replaced some silent takes with real ones
        _keep_silence_out_of_git(ep_dir)
    _retime(ep_dir, only)
    if backend != "stub":
        _time_markers(ep_dir, only)
    return done


def tts_main(argv: list[str]) -> int:
    """cc tts <episode_dir> [--scenes s01,s02] [--retake s03] [--dry-run] [--confirm-paid] [--json]"""
    ap = argparse.ArgumentParser(prog="cc tts", description="Make or import the narration, and set every scene's "
                                 "duration from it. Only scenes whose words or voice changed are redone.")
    ap.add_argument("episode_dir")
    ap.add_argument("--scenes", help="comma-separated scene ids; default: every scene that needs it")
    ap.add_argument("--retake", help="comma-separated scene ids to generate again with the same words (a paid voice "
                                     "charges again); earlier takes are kept")
    ap.add_argument("--dry-run", action="store_true", help="list what would be sent and its character count")
    ap.add_argument("--confirm-paid", action="store_true", help="the user agreed to the cost of this run")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    if refused(ep, "no audio made", require_audio=False, retiming=True):
        return 1
    tl = T.load(ep)
    backend, ids = tl["episode"]["voice"]["backend"], [s["id"] for s in tl["scenes"]]
    try:
        only, retake = _chosen(a.scenes, a.retake, ids, backend)
    except ValueError as e:
        print(e)
        return 2
    if a.dry_run:
        _show_plan(backend, plan(ep, only, retake), a.json)
    if backend != "stub":                        # a real voice costs money or the user's time: the script must be checked first
        why = decisions.refusal(ep, "narration", scenes=only) or decisions.unapproved(ep)
        if why and a.dry_run and not a.json:
            print(f"NOTE  the real run would stop here: {why}")
        elif why and not a.dry_run:
            print(why + "\nA new episode still gets its lengths from the silent `stub` voice; one that already has a voice is looked at with `cc probe --no-audio`.")
            return 1
    if a.dry_run:
        return 0
    unchanged = [j["id"] for j in plan(ep, only) if j["same_recording"]]
    try:
        done = synthesize(ep, only, a.confirm_paid, retake)
    except NeedsApproval as e:
        print(e)
        return 2
    except (TTSError, local.VoiceError) as e:
        print(f"tts failed: {e}")
        return 1
    if a.json:
        print(json.dumps({"backend": backend, "generated": done, "duration": T.total_duration(T.load(ep)), "same_recording": unchanged}))
    else:
        _show_done(ep, backend, done, unchanged, only)
    # cue times are only checkable against the new lengths, and markers only once the voice was heard
    if left := validate(ep, require_audio=False) + [p for p in validate(ep) if backend != "stub" and "not heard" in p.message]:
        print(f"audio is done, but {len(left)} problem(s) remain with the new durations:", *left, sep="\n  ")
        return 1
    return 0


def _chosen(scenes: str | None, retakes: str | None, ids: list[str], backend: str) -> tuple[list[str] | None, list[str] | None]:
    """--scenes and --retake as lists; None means every scene that needs it."""
    only, retake = ([s for s in (given or "").split(",") if s] or None for given in (scenes, retakes))
    if retake and backend == "file":
        raise ValueError("--retake is for generated voices. Put the new recording in vo_in/ and run `cc tts`.")
    if unknown := [s for s in [*(only or []), *(retake or [])] if s not in ids]:
        raise ValueError(f"unknown scene id(s): {', '.join(unknown)}; scenes are: {', '.join(ids)}")
    return [*(only or []), *(r for r in retake or [] if r not in (only or []))] or None, retake


def _show_plan(backend: str, jobs: list[dict], as_json: bool) -> None:
    """What `cc tts` would send, and how much of it is charged."""
    chars, paid = sum(len(j["text"]) for j in jobs), sum(len(j["text"]) for j in jobs if j["paid"])
    if as_json:
        print(json.dumps({"backend": backend, "scenes": [{"id": j["id"], "chars": len(j["text"]), "paid": j["paid"]} for j in jobs],
                          "chars": chars, "paid_chars": paid}))
        return
    for j in jobs:           # the local voice is sent its numbers in words: show those, so a misread number is caught before it is spoken
        print(f"  {j['id']}  {len(j['text']):>4} chars  {'PAID' if j['paid'] else 'free'}  {transcript.spoken(j['text']) if backend == 'local' else j['text']}")
    print(f"{len(jobs)} scene(s), {chars} characters, backend {backend}; paid characters: {paid}")


def _show_done(ep: Path, backend: str, done: list[str], unchanged: list[str], only: list[str] | None) -> None:
    """What was made, and what a person should listen to."""
    tl = T.load(ep)
    print(f"{backend}: {len(done)} scene(s) regenerated ({', '.join(done) or 'none'}); episode is {T.total_duration(tl):.1f}s")
    for sid in unchanged:
        print(f"CHECK {sid}: its words changed but vo_in/{sid}.wav is the same recording as before. If scenes "
              "were renumbered, rename the recordings to match; if the words are new, record them again.")
    if backend == "stub":
        print("stub audio is silent: good for layout work, and `cc pack` will refuse it")
    for s in (s for s in tl["scenes"] if s.get("display_text") and (not only or s["id"] in only)):
        got = transcript.match(s["display_text"], heard_words(ep, s["id"]) or [])
        again = f"listen, then `cc tts --retake {s['id']}` if so"
        if got["misread"]:
            print(f"CHECK {s['id']}: {', '.join(got['misread'])} did not sound right; {again}")
        if got["dropped"]:
            print(f"CHECK {s['id']}: words in [ ] seem to be missing: {', '.join(got['dropped'])}; {again}")
