#!/usr/bin/env python3
"""Manage the idea notebook (research/ideas.md) and the "ไอเดียต่อยอด" section of paper cards.

    ideas_tool.py add ideas.json   # append ideas from a JSON list, give them IDs, then sync
    ideas_tool.py sync             # rebuild the summary table and every card's idea section

ideas.md is the single source of truth. Card sections and the summary table are derived
from it, so edit an idea's form in ideas.md and run `sync` rather than editing cards.
Standard library only.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT_DEFAULT = Path(__file__).resolve().parents[4]
IDEAS_REL = Path("research/ideas.md")
CARDS_REL = Path("research/papers/cards")
IDX_START, IDX_END = "<!-- index:start -->", "<!-- index:end -->"
IDEAS_HEADING = "## ไอเดีย"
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

ตารางสรุปสร้างจาก `ideas_tool.py sync` ให้แก้ที่แบบฟอร์มของแต่ละไอเดีย แล้วรัน sync

{IDX_START}
{IDX_END}

## งานหาข้อมูล

ไอเดียที่ขาดข้อมูลไม่ถูกลดอันดับ ข้อมูลที่ต้องหามาอยู่ที่นี่

| ข้อมูล | ใช้กับไอเดีย | แหล่งที่น่าจะได้ | ใครดึงได้ |
|---|---|---|---|

{IDEAS_HEADING}
"""


def card_title(root, fn):
    p = root / CARDS_REL / fn
    if not p.exists():
        return fn
    for line in p.read_text().split("\n"):  # skip the YAML frontmatter read by research-graph
        if line.startswith("# "):
            return line[2:].strip()
    return fn


def render(idea_id, d, root):
    sources = [f"[{card_title(root, c)}](papers/cards/{c})" for c in d.get("cards", [])]
    sources += d.get("other_sources", [])
    preds = "\n".join(f"  {i}. {p}" for i, p in enumerate(d["predictions"], 1))
    tq = "\n".join(f"  - {q}" for q in d.get("test_questions", [])) or "  - –"
    day = d.get("date") or datetime.date.today().isoformat()
    return (
        f"### {idea_id}\n\n"
        f"**{d['title']}**\n\n"
        f"- **ที่มา:** {', '.join(sources) or '–'}\n"
        f"- **ตัวช่วยคิดที่ใช้:** {', '.join(d.get('operators', [])) or '–'}\n"
        f"- **คำถาม:** {', '.join(d.get('questions', [])) or '–'}\n"
        f"- **ตลาด:** {', '.join(f'[[{m}]]' for m in d.get('markets', [])) or '–'}\n"
        f"- **กลไกที่สมมติ:** {d['mechanism']}\n"
        f"- **ถ้ากลไกนี้จริง ต้องเห็น:**\n{preds}\n"
        f"- **ทดสอบเล็กสุด:** {d['smallest_test']}\n"
        f"- **ข้อมูลที่ต้องใช้:** {d['data']}\n"
        f"- **คำถามตอนทดสอบ:**\n{tq}\n"
        f"- **สถานะ:** เปิด\n"
        f"- **ประวัติ:** {day} {d.get('origin', 'สร้างในขั้นขยาย')}\n"
        f"- **บทเรียนและไอเดียลูก:** –\n"
    )


def parse_entries(text):
    """Return a list of dicts (id, title, cards, operators, questions, status) from ideas.md."""
    entries = []
    marks = list(re.finditer(r"^### (I-\d{3,})\s*$", text, flags=re.M))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        block = text[m.start():end]

        def field(name):
            f = re.search(rf"^- \*\*{re.escape(name)}:\*\*\s*(.*)$", block, flags=re.M)
            return f.group(1).strip() if f else ""

        title = re.search(r"^\*\*(.+)\*\*\s*$", block, flags=re.M)
        entries.append({
            "id": m.group(1),
            "title": title.group(1).strip() if title else "",
            "cards": re.findall(r"papers/cards/([^)\s]+\.md)", field("ที่มา")),
            "operators": field("ตัวช่วยคิดที่ใช้"),
            "questions": field("คำถาม"),
            "status": field("สถานะ") or "เปิด",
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
    path = root / IDEAS_REL
    text = ensure_notebook(path)
    items = json.loads(Path(args.json).read_text())
    if isinstance(items, dict):
        items = [items]
    existing = [int(e["id"].split("-")[1]) for e in parse_entries(text)]
    nxt = max(existing, default=0) + 1
    blocks, failed = [], 0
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
        blocks.append(render(idea_id, d, root))
        print(f"{idea_id}  {d['title']}")
        nxt += 1
    if failed and not args.allow_partial:
        sys.exit(f"{failed} idea(s) incomplete; nothing written (use --allow-partial to write the rest)")
    if blocks:
        path.write_text(text.rstrip("\n") + "\n\n" + "\n".join(blocks))
    cmd_sync(args, root)


def short_card(fn):
    return fn[:-3] if fn.endswith(".md") else fn


def cmd_sync(args, root):
    path = root / IDEAS_REL
    text = ensure_notebook(path)
    entries = parse_entries(text)

    rows = ["| ID | ไอเดีย | คำถาม | การ์ดที่มา | สถานะ |", "|---|---|---|---|---|"]
    for e in entries:
        cards = ", ".join(f"[{short_card(c)}](papers/cards/{c})" for c in e["cards"]) or "–"
        rows.append(f"| [{e['id']}](#{e['id'].lower()}) | {e['title']} | {e['questions'] or '–'} | {cards} | {e['status']} |")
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
            "(กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ใน[สมุดไอเดีย](../../ideas.md)", "",
        ]
        if ideas:
            for e in ideas:
                ops = f" · {e['operators']}" if e["operators"] else ""
                lines.append(f"- [{e['id']}](../../ideas.md#{e['id'].lower()}) {e['title']}{ops} · สถานะ: {e['status']}")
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
