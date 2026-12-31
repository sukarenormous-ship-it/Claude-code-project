"""Numbers in Thai and English text: find them, and compare them with the value they came from."""
from __future__ import annotations

import json
import math
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

THAI_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
# A number starts where no name runs into it ("MA20", "v1.2" and "s04" are names; "x10" is a multiplier).
NUMBER_RE = re.compile(r"(?:(?<![A-Za-z0-9_])(?<![A-Za-z0-9_]\.)|(?<=(?<![A-Za-z0-9_])[xX]))[-−+]?\d+(?:,\d{3})*(?:\.\d+)?%?")
UNITS = {"พัน": 3, "หมื่น": 4, "แสน": 5, "ล้าน": 6, "พันล้าน": 9, "หมื่นล้าน": 10, "แสนล้าน": 11, "ล้านล้าน": 12, "k": 3}
UNIT_RE = re.compile(r"\s*(พันล้าน|หมื่นล้าน|แสนล้าน|ล้านล้าน|พัน|หมื่น|แสน|ล้าน|[kK](?![A-Za-z]))")
APPROX_RE = re.compile(r"ราว|ประมาณ|เกือบ|กว่า|ใกล้|เกิน|about|almost|around|[~≈]", re.I)
LOSS_RE = re.compile(r"ขาดทุน|ติดลบ|ลดลง|ร่วง|ลงเฉลี่ย|หาย|เสีย|drawdown|loss|lose|down", re.I)


def squash(text: str) -> str:
    return re.sub(r"[\s|]+", "", text).lower()


def number_key(written: str) -> str:
    return written.translate(THAI_DIGITS).replace(",", "").replace("−", "-").replace(" ", "").strip("+%")


def numbers_around(text: str) -> list[tuple[str, str, str]]:
    """(number as written, the 20 characters before it, the 12 after it)."""
    text = text.translate(THAI_DIGITS)
    return [(m.group(), text[max(0, m.start() - 20):m.start()], text[m.end():m.end() + 12]) for m in NUMBER_RE.finditer(text)]


def numbers_in(text: str) -> list[str]:
    return [n for n, _, _ in numbers_around(text)]


def same_number(written: str, value: float, before: str = "", after: str = "") -> bool:
    """Is `written` an honest way to state `value`? Rounding is fine; an approximate word allows 5%.
    A unit word after the number ("5 ล้าน", "10k") may scale it."""
    w = written.translate(THAI_DIGITS).replace(",", "").replace("−", "-").rstrip("%").strip()
    said, real = Decimal(w), Decimal(repr(float(value)))
    if not real.is_finite():
        return False
    if w[:1] not in "+-":
        if real < 0 and not LOSS_RE.search(before):
            return False                # a loss stated as a bare number reads as a gain
        real = abs(real)
    unit = UNIT_RE.match(after)
    for power in {0, UNITS[unit.group(1).lower()] if unit else 0}:
        scaled = real.scaleb(-power)
        if scaled.quantize(Decimal(1).scaleb(min(0, said.as_tuple().exponent)), ROUND_HALF_UP) == said:
            return True
        if APPROX_RE.search(before[-12:]) and scaled != 0 and abs(said - scaled) / abs(scaled) <= Decimal("0.05"):
            return True
    return False


def lookup(ep_dir: Path, ref: str) -> float:
    """The number at "file.json#key.path"."""
    name, _, key = ref.partition("#")
    path = ep_dir / name
    if not name.endswith(".json") or not key:
        raise ValueError(f'{ref!r} is not a source; write "data/<file>.json#key", "passage", or {{"why": "..."}}')
    if not inside(ep_dir, name):
        raise ValueError(f"{name} must be inside the episode folder, so that a change to it is noticed")
    if not path.is_file():
        raise ValueError(f"{name} not found in the episode folder")
    try:
        node = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise ValueError(f"{name} is not valid JSON: {e}") from None
    for part in key.split("."):
        try:
            node = node[int(part)] if isinstance(node, list) else node[part]
        except (KeyError, IndexError, ValueError, TypeError):
            keys = ", ".join(map(str, node)) if isinstance(node, dict) else "none"
            raise ValueError(f"{name} has no {key!r}; keys there: {keys}") from None
    if isinstance(node, bool) or not isinstance(node, (int, float)) or not math.isfinite(node):
        raise ValueError(f"{ref} is {node!r}, not a number")
    return node


def inside(ep_dir: Path, name: str) -> bool:
    """Is this a path inside the episode folder?"""
    try:
        return bool(name) and (ep_dir / name).resolve().is_relative_to(ep_dir.resolve())
    except (OSError, ValueError):
        return False


def safe(ep_dir: Path, ref: str):
    try:
        return lookup(ep_dir, ref)
    except ValueError:
        return "unreadable"
