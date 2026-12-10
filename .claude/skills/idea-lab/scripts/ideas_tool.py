#!/usr/bin/env python3
"""Manage the idea notebook and the "ไอเดียต่อยอด" section of paper cards.

    ideas_tool.py add ideas.json   # write ideas from a JSON list as research/ideas/I-NNN.md, then sync
    ideas_tool.py sync             # rebuild the index in research/ideas.md and every card's idea section

One file per idea in research/ideas/ is the source of truth. Its frontmatter holds what
scripts read (status, questions, markets, cards, operators); the body holds the form.
The index in ideas.md and the card sections are derived, so edit the idea file and run
`sync` rather than editing them. Standard library only.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT_DEFAULT = Path(__file__).resolve().parents[4]
IDEAS_REL = Path("research/ideas.md")      # index page, generated
IDEAS_DIR = Path("research/ideas")          # one file per idea
CARDS_REL = Path("research/papers/cards")
IDX_START, IDX_END = "<!-- index:start -->", "<!-- index:end -->"
CARD_HEADING = "## ไอเดียต่อยอด"
CARD_INSERT_BEFORE = "## ผลและข้อจำกัด"

OPERATORS = [
    "กลับทิศ", "เปลี่ยนกรอบเวลา", "กลไกเดิม ข้อมูลใหม่", "ข้อมูลเดิม กลไกใหม่",
    "ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม", "ข้อจำกัดเป็นไอเดีย", "ข้อขัดแย้งเป็นการทดสอบ",
    "ใครถูกบังคับ ใครรู้ช้า", "สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้", "รวมสองงาน",
    # Steal & Swap axes (the user's framework): keep a known structure, change one axis.
    "สลับตลาด", "สลับตัวจุดชนวน", "สลับเครื่องมือ",
]
# Phrases that judge an idea before it is tested. Step 2 turns these into test questions.
JUDGING = [
    "น่าจะไม่เวิร์ก", "ไม่น่าเวิร์ก", "ไม่น่าจะเวิร์ก", "ไม่น่าจะได้ผล", "ไม่สมจริง",
    "ไม่คุ้ม", "คงมีคนทำ", "ไม่น่าเชื่อ", "ไม่มีทาง", "ไร้ประโยชน์",
]
REQUIRED = ["title", "markets", "mechanism", "predictions", "smallest_test", "data"]

HEADER = f"""# สมุดไอเดีย

ไอเดียที่รอทดสอบ กำลังทดสอบ และทดสอบแล้ว ขั้นตอนอยู่ในสกิล `.claude/skills/idea-lab/SKILL.md`

ไอเดียในสมุดนี้เขียนแบบเปิดรับก่อน และยังไม่ได้ตรวจ จะถูกตัดสินหลังการทดสอบเท่านั้น ด้วยกฎบัญชีหน้างานและคำทำนายของไอเดียเอง แบบฟอร์มจึงไม่มีช่องคะแนนหรือความเห็นโดยรวม ลำดับในตารางเป็นลำดับที่จดไว้ ไม่ใช่ลำดับความน่าสนใจ

แบบฟอร์มเต็มของแต่ละไอเดียอยู่ใน `research/ideas/I-xxx.md` หน้านี้สร้างด้วยสคริปต์ทั้งหน้า ให้แก้ที่ไฟล์ของไอเดีย แล้วรัน `ideas_tool.py sync` (สารบัญ) และ `vault.py sync` (ตารางข้อมูล)

{IDX_START}
{IDX_END}

## งานหาข้อมูล

ไอเดียที่ขาดข้อมูลไม่ถูกลดอันดับ ข้อมูลที่ต้องหามาอยู่ที่นี่

<!-- data:start -->
<!-- data:end -->
"""


def ylist(items):
    for x in items:
        if any(c in x for c in ",[]#"):
            raise ValueError(f"list item may not contain , [ ] or #: {x!r}")
    return "[" + ", ".join(items) + "]"


def render(idea_id, d, root):
    """The file research/ideas/<idea_id>.md for one idea given as JSON."""
    cards = [c[:-3] if c.endswith(".md") else c for c in d.get("cards", [])]
    preds = "\n".join(f"  {i}. {p}" for i, p in enumerate(d["predictions"], 1))
    tq = "\n".join(f"  - {q}" for q in d.get("test_questions", [])) or "  - –"
    day = d.get("date") or datetime.date.today().isoformat()
    other = ", ".join(d.get("other_sources", []))
    return (
        "---\ntype: idea\nstatus: เปิด\n"
        f"questions: {ylist(d.get('questions', []))}\n"
        f"markets: {ylist(d.get('markets', []))}\n"
        f"cards: {ylist(cards)}\n"
        f"operators: {ylist(d.get('operators', []))}\n"
        + (f"mechanisms: {ylist(d['mechanisms'])}\n" if d.get("mechanisms") else "")
        + "---\n"
        f"# {d['title']}\n\n"
        + (f"- **ที่มาอื่น:** {other}\n" if other else "")
        + f"- **กลไกที่สมมติ:** {d['mechanism']}\n"
        f"- **ถ้ากลไกนี้จริง ต้องเห็น:**\n{preds}\n"
        f"- **ทดสอบเล็กสุด:** {d['smallest_test']}\n"
        f"- **ข้อมูลที่ต้องใช้:** {d['data']}\n"
        f"- **คำถามตอนทดสอบ:**\n{tq}\n"
        f"- **ประวัติ:** {day} {d.get('origin', 'สร้างในขั้นขยาย')}\n"
        f"- **บทเรียนและไอเดียลูก:** –\n"
    )


def frontmatter(text):
    """The flat `key: value` and `key: [a, b]` lines this script writes."""
    if not text.startswith("---\n"):
        return {}, text
    raw, _, body = text[4:].partition("\n---\n")
    data = {}
    for line in raw.split("\n"):
        k, _, v = line.partition(":")
        v = v.split(" #", 1)[0].strip()
        if v.startswith("[") and v.endswith("]"):
            data[k.strip()] = [x.strip() for x in v[1:-1].split(",") if x.strip()]
        elif k.strip():
            data[k.strip()] = v
    return data, body


def parse_entries(root):
    """One dict per idea file (id, title, cards, operators, questions, markets, status), in ID order."""
    entries = []
    for path in sorted((root / IDEAS_DIR).glob("I-*.md"), key=lambda p: int(p.stem.split("-")[1])):
        fm, body = frontmatter(path.read_text())
        title = next((l[2:].strip() for l in body.split("\n") if l.startswith("# ")), "")
        entries.append({
            "id": path.stem,
            "title": title,
            "cards": [c if c.endswith(".md") else c + ".md" for c in fm.get("cards", [])],
            "operators": ", ".join(fm.get("operators", [])),
            "questions": ", ".join(fm.get("questions", [])),
            "markets": fm.get("markets", []),
            "status": fm.get("status") or "เปิด",
        })
    return entries


def check(d, root):
    problems, warnings = [], []
    for k in REQUIRED:
        if not d.get(k):
            problems.append(f"missing '{k}'")
    for c in d.get("cards", []):
        if not (root / CARDS_REL / c).exists():
            warnings.append(f"card not found: {c}")
    for op in d.get("operators", []):
        if op not in OPERATORS:
            warnings.append(f"unknown operator: {op}")
    blob = json.dumps(d, ensure_ascii=False)
    for w in JUDGING:
        if w in blob:
            warnings.append(f"judging phrase '{w}' (step 2 should turn it into a test question)")
    return problems, warnings


def ensure_notebook(path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(HEADER)
    return path.read_text()


def cmd_add(args, root):
    ensure_notebook(root / IDEAS_REL)
    items = json.loads(Path(args.json).read_text())
    if isinstance(items, dict):
        items = [items]
    existing = [int(e["id"].split("-")[1]) for e in parse_entries(root)]
    nxt = max(existing, default=0) + 1
    files, failed = [], 0
    for d in items:
        problems, warnings = check(d, root)
        label = d.get("title", "?")[:60]
        for w in warnings:
            print(f"warning [{label}]: {w}", file=sys.stderr)
        if problems:
            failed += 1
            print(f"skipped [{label}]: {'; '.join(problems)}", file=sys.stderr)
            continue
        idea_id = f"I-{nxt:03d}"
        try:
            files.append((idea_id, render(idea_id, d, root)))
        except ValueError as exc:
            failed += 1
            print(f"skipped [{label}]: {exc}", file=sys.stderr)
            continue
        print(f"{idea_id}  {d['title']}")
        nxt += 1
    if failed and not args.allow_partial:
        sys.exit(f"{failed} idea(s) incomplete; nothing written (use --allow-partial to write the rest)")
    (root / IDEAS_DIR).mkdir(parents=True, exist_ok=True)
    for idea_id, content in files:
        (root / IDEAS_DIR / f"{idea_id}.md").write_text(content)
    cmd_sync(args, root)


def short_card(fn):
    return fn[:-3] if fn.endswith(".md") else fn


def cmd_sync(args, root):
    path = root / IDEAS_REL
    text = ensure_notebook(path)
    entries = parse_entries(root)

    rows = ["| ID | ไอเดีย | คำถาม | ตลาด | การ์ดที่มา | สถานะ |", "|---|---|---|---|---|---|"]
    for e in entries:
        cards = ", ".join(f"[{short_card(c)}](papers/cards/{c})" for c in e["cards"]) or "–"
        rows.append(f"| [{e['id']}](ideas/{e['id']}.md) | {e['title']} | {e['questions'] or '–'} | "
                    f"{', '.join(e['markets']) or '–'} | {cards} | {e['status']} |")
    summary = f"ทั้งหมด {len(entries)} ไอเดีย\n\n" + "\n".join(rows)
    text = re.sub(re.escape(IDX_START) + r".*?" + re.escape(IDX_END),
                  lambda _: f"{IDX_START}\n{summary}\n{IDX_END}", text, flags=re.S)
    path.write_text(text)

    by_card = {}
    for e in entries:
        for c in e["cards"]:
            by_card.setdefault(c, []).append(e)
    cards_dir = root / CARDS_REL
    touched = 0
    for card in sorted(cards_dir.glob("*.md")):
        ideas = by_card.get(card.name, [])
        lines = [
            CARD_HEADING, "",
            "ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม "
            "(กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)", "",
        ]
        if ideas:
            for e in ideas:
                ops = f" · {e['operators']}" if e["operators"] else ""
                lines.append(f"- [{e['id']}](../../ideas/{e['id']}.md) {e['title']}{ops} · สถานะ: {e['status']}")
        else:
            lines.append("- ยังไม่มีไอเดีย รอขั้นขยาย")
        section = "\n".join(lines) + "\n\n"
        body = card.read_text()
        pat = re.compile(rf"^{re.escape(CARD_HEADING)}\n.*?(?=^## |\Z)", flags=re.S | re.M)
        if pat.search(body):
            new = pat.sub(lambda _: section, body, count=1)
        elif f"\n{CARD_INSERT_BEFORE}\n" in body:
            new = body.replace(f"\n{CARD_INSERT_BEFORE}\n", f"\n{section}{CARD_INSERT_BEFORE}\n", 1)
        else:
            new = body.rstrip("\n") + "\n\n" + section
        if new != body:
            card.write_text(new)
            touched += 1
    print(f"sync: {len(entries)} ideas, {touched} card(s) updated", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=ROOT_DEFAULT, help="repository root")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="append ideas from a JSON list")
    a.add_argument("json")
    a.add_argument("--allow-partial", action="store_true", help="write complete ideas even if some are incomplete")
    sub.add_parser("sync", help="rebuild summary table and card sections")
    args = ap.parse_args()
    root = args.root.resolve()
    {"add": cmd_add, "sync": cmd_sync}[args.cmd](args, root)


if __name__ == "__main__":
    main()
