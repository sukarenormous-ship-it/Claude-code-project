"""Where the skill keeps its own files."""
from __future__ import annotations

from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = SKILL_DIR / "scripts"
CODE_DIR = SCRIPTS_DIR / "codecraft"
FONTS_DIR = SKILL_DIR / "assets" / "fonts"
ART_DIR = SKILL_DIR / "assets" / "art"              # the channel's mascot and illustrations: "art:<name>" in a timeline
VOICES_DIR = SKILL_DIR / "assets" / "voices"
MARKETS = SKILL_DIR / "references" / "markets.json"       # name on screen -> Yahoo symbol: what `cc prices` takes when no market is named
KEPT_PRICES = ".prices"                                   # the folder beside the episode folders where downloaded prices are kept
