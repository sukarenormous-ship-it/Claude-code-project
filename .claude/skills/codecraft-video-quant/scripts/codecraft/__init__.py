"""Codecraft video toolkit: timeline.json in, checked video out."""
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
FONTS_DIR = SKILL_DIR / "assets" / "fonts"
ART_DIR = SKILL_DIR / "assets" / "art"              # the channel's mascot and illustrations: "art:<name>" in a timeline
