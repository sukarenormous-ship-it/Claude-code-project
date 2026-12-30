#!/usr/bin/env python3
"""Codecraft video toolkit.  Usage: cc.py <command> [episode_dir] [options]

Each command prints what it checked and exits 0 (pass), 1 (a check failed),
or 2 (wrong usage or missing input).  `cc.py <command> --help` for options.
"""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

# command -> ("module:function", one-line help)
COMMANDS = {
    "preflight": ("codecraft.preflight:main", "check this machine can render (no episode folder)"),
    "shaping": ("codecraft.text:shaping_main", "render the Thai glyph test to build/shaping.png"),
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
    return int(getattr(importlib.import_module(module), func)(rest) or 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
