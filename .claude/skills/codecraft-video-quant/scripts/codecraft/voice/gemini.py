"""A paid voice from Google: one request, one take, kept whatever happens next."""
from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

from .wav import to_48k_mono, TTSError

# https://aistudio.google.com/docs/speech-generation (read 2026-12-30)
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_TIMEOUT = 180


def gemini_body(text: str, voice: dict) -> dict:
    item: dict = {"type": "text", "text": text}
    speed = float(voice.get("speed", 1.0))
    style = [voice["style"]] if voice.get("style") else []
    if speed != 1.0:        # the API has no numeric speed: pace is asked for in words
        style.append(f"speaking {'faster' if speed > 1 else 'slower'} than normal, about {speed:g}x pace")
    if style:
        item["annotations"] = [{"type": "speech_metadata", "style": ", ".join(style)}]
    return {"model": voice["model"], "input": [{"type": "user_input", "content": [item]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": voice["name"]}]}}


def _gemini(sid: str, text: str, voice: dict, raw: Path) -> None:
    """Fetch one take and write the bytes as received: they are paid for before anything can reject them."""
    req = urllib.request.Request(GEMINI_URL, method="POST",
                                 data=json.dumps(gemini_body(text, voice), ensure_ascii=False).encode("utf-8"),
                                 headers={"Content-Type": "application/json",
                                          "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try:
        with urllib.request.urlopen(req, timeout=GEMINI_TIMEOUT) as r:
            payload = json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise TTSError(f"[{sid}] Gemini returned HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise TTSError(f"[{sid}] Gemini could not be reached: {e}")
    blocks = [c for s in payload.get("steps", []) if s.get("type") == "model_output"
              for c in s.get("content", []) if c.get("type") == "audio" and c.get("data")]
    if not blocks:
        raise TTSError(f"[{sid}] Gemini returned no audio (response keys: {', '.join(payload)})")
    raw.write_bytes(base64.b64decode(blocks[-1]["data"]))


def buy_take(sid: str, text: str, voice: dict, take: Path) -> None:
    """Make a paid take and keep it whatever happens next; an earlier take of the same words is kept beside it."""
    take.parent.mkdir(exist_ok=True)
    raw = take.with_suffix(".raw")
    _gemini(sid, text, voice, raw)
    fresh = take.with_suffix(".new")
    try:
        to_48k_mono(raw, fresh)
    except TTSError as e:
        fresh.unlink(missing_ok=True)
        raise TTSError(f"[{sid}] the paid audio could not be decoded and is kept as {raw}: {e}")
    if take.is_file():
        n = 1
        while (old := take.with_name(f"{take.stem}-old{n}.wav")).exists():
            n += 1
        os.replace(take, old)
    os.replace(fresh, take)
    raw.unlink()
