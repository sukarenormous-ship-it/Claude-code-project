#!/usr/bin/env python3
"""Copy only the descriptive sections of paper cards, for step 2 (ขยาย) of idea-lab.

    extract_descriptive.py research/papers/cards OUT_DIR [card.md ...]

For each card, OUT_DIR/<card>.md keeps the title, authors, year, type, watchlist
questions and the sections ทำอะไร / ทำที่ไหน / ทำอย่างไร / ต่างจากวิธีทั่วไปตรงไหน.
Limitations, lineage and trading notes are left out on purpose: what is read first
shapes what is thought next, so ideas are generated before critiques are read.
OUT_DIR/_all_cards_what.md holds the ทำอะไร section of every card, for "รวมสองงาน" ideas.
Standard library only.
"""
import re
import sys
from pathlib import Path

KEEP = ["ทำอะไร", "ทำที่ไหน", "ทำอย่างไร", "ต่างจากวิธีทั่วไปตรงไหน"]
META_KEEP = ["ผู้เขียน", "ปีและที่เผยแพร่", "ประเภท", "ตอบคำถามใน watchlist"]


def sections(text):
    out = {}
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, body = part.partition("\n")
        out[head.strip()] = body.strip()
    return out


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cards_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    only = set(sys.argv[3:])
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = []
    for f in sorted(cards_dir.glob("*.md")):
        text = f.read_text()
        if text.startswith("---\n"):  # drop YAML frontmatter (research-graph metadata)
            text = text.split("\n---\n", 1)[1].lstrip("\n")
        title = text.split("\n", 1)[0]
        header = text.split("\n## ", 1)[0].split("\n")
        meta = [l for l in header if l.startswith("- **") and any(k in l for k in META_KEEP)]
        secs = sections(text)
        summary.append(f"### {f.name}\n{title.lstrip('#').strip()}\n\n{secs.get('ทำอะไร', '')}\n")
        if only and f.name not in only:
            continue
        body = [title, "", *meta, ""]
        for k in KEEP:
            if k in secs:
                body += [f"## {k}", "", secs[k], ""]
        (out_dir / f.name).write_text("\n".join(body))
    (out_dir / "_all_cards_what.md").write_text("\n".join(summary))
    print(f"{len(summary)} cards read, extracts in {out_dir}")


if __name__ == "__main__":
    main()
