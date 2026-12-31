#!/usr/bin/env python3
"""Codecraft video toolkit.  Usage: cc.py <command> [episode_dir] [options]

Each command prints what it checked and exits 0 (pass), 1 (a check failed),
or 2 (wrong usage or missing input).  `cc.py <command> --help` for options.
"""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

LIBRARIES = ("PIL", "numpy")        # all this toolkit needs beside Python itself and ffmpeg

# command -> ("module:function", one-line help)
COMMANDS = {
    "preflight": ("codecraft.workflow.preflight:main", "check this machine can render (no episode folder)"),
    "shaping": ("codecraft.drawing.text:shaping_main", "render the Thai glyph test to build/shaping.png"),
    "init": ("codecraft.workflow.steps:init_main", "create an episode folder with a starter timeline"),
    "status": ("codecraft.workflow.steps:status_main", "where an episode stands and what to run next"),
    "gate": ("codecraft.workflow.steps:gate_main", "record the user's yes to step 2, 3 or 5"),
    "validate": ("codecraft.validate:validate_main", "check timeline.json against every rule"),
    "prices": ("codecraft.signals.store:prices_main", "daily prices for a signal test, from those already kept when possible"),
    "tts": ("codecraft.voice.narration:tts_main", "make or import narration and set scene durations"),
    "voice": ("codecraft.voice.local:voice_main", "is the channel's local voice ready; `voice setup` installs it (no episode folder)"),
    "probe": ("codecraft.video.probe:probe_main", "check motion, layout and freezes before the full render"),
    "still": ("codecraft.video.still:still_main", "save one frame as a PNG to look at"),
    "render": ("codecraft.video.render:render_main", "render scenes and join them (--mode smoke|full)"),
    "mix": ("codecraft.video.sound:mix_main", "add narration, effects and music, and set loudness"),
    "subs": ("codecraft.video.subs:subs_main", "burn subtitles into the mixed video"),
    "facts": ("codecraft.facts.report:facts_main", "check every claim and number in the script against its source"),
    "qc": ("codecraft.video.qc:qc_main", "check the finished video against the delivery spec"),
    "review": ("codecraft.workflow.review:review_main", "build the offline review page for the user"),
    "pack": ("codecraft.workflow.pack:pack_main", "write the next delivery version into deliver/"),
    "scene-api": ("codecraft.scenes:scene_api_main", "print the contract for a custom scene (no episode folder)"),
}


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        for name, (_, text) in COMMANDS.items():
            print(f"  {name:<10} {text}")
        return 0 if argv else 2
    name, rest = argv[0], argv[1:]
    if name not in COMMANDS:
        print(f"unknown command {name!r}; choose one of: {', '.join(COMMANDS)}")
        return 2
    module, func = COMMANDS[name][0].split(":")
    from codecraft.episode.manifest import ChangedDuringRun
    from codecraft.files import Unreadable
    try:
        return int(getattr(importlib.import_module(module), func)(rest) or 0)
    except ChangedDuringRun as e:
        print(e)
        return 1
    except Unreadable as e:
        print(e, file=sys.stderr)
        return 2
    except ModuleNotFoundError as e:
        if e.name not in LIBRARIES:
            raise
        print(f"{name}: this Python has no {e.name}; `{sys.executable} -m pip install pillow numpy`, then `cc.py preflight`")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
