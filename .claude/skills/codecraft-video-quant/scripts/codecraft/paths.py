"""Where the skill keeps its own files."""
from __future__ import annotations

from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = SKILL_DIR / "scripts"
CODE_DIR = SCRIPTS_DIR / "codecraft"
FONTS_DIR = SKILL_DIR / "assets" / "fonts"
ART_DIR = SKILL_DIR / "assets" / "art"              # the channel's mascot and illustrations: "art:<name>" in a timeline
VOICES_DIR = SKILL_DIR / "assets" / "voices"
