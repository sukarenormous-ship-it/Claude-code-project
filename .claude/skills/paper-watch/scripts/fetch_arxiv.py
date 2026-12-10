#!/usr/bin/env python3
"""ดึงเปเปอร์ใหม่จาก arXiv ตามหมวดและคำค้น (ใช้เฉพาะไลบรารีมาตรฐานของ Python).

ตัวอย่าง:
  python3 fetch_arxiv.py --since 2026-12-01
  python3 fetch_arxiv.py --since 2026-11-01 --query "pairs trading" "holdings embeddings"
  python3 fetch_arxiv.py --since 2026-12-01 --seen research/papers/seen.json --json

ผลลัพธ์เรียงจากใหม่ไปเก่า รายการที่อยู่ในไฟล์ --seen แล้วจะไม่แสดง ทั้งที่รหัสตรงและที่ชื่องานตรง
สคริปต์นี้อ่านอย่างเดียว ไม่แก้ไฟล์ seen.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime
from pathlib import Path

API = "https://export.arxiv.org/api/query"
ATOM = {"a": "http://www.w3.org/2005/Atom"}
DEFAULT_CATEGORIES = ["q-fin.ST", "q-fin.TR", "q-fin.PM", "q-fin.CP", "q-fin.GN"]
PAGE = 100


def build_query(categories: list[str], phrases: list[str]) -> str:
    cats = " OR ".join(f"cat:{c}" for c in categories)
    if not phrases:
        return cats
    words = " OR ".join(f'all:"{p}"' for p in phrases)
    return f"({cats}) AND ({words})"


def fetch_page(query: str, start: int) -> list[dict]:
    params = urllib.parse.urlencode({"search_query": query, "start": start, "max_results": PAGE,
                                     "sortBy": "submittedDate", "sortOrder": "descending"})
    request = urllib.request.Request(f"{API}?{params}", headers={"User-Agent": "paper-watch/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        root = ET.fromstring(response.read())
    items = []
    for entry in root.findall("a:entry", ATOM):
        text = lambda tag: " ".join((entry.findtext(f"a:{tag}", "", ATOM) or "").split())
        link = text("id")
        items.append({
            "id": "arxiv:" + link.rsplit("/abs/", 1)[-1].split("v")[0],
            "title": text("title"),
            "authors": [" ".join((a.findtext("a:name", "", ATOM) or "").split()) for a in entry.findall("a:author", ATOM)],
            "published": text("published")[:10],
            "categories": [c.get("term") for c in entry.findall("a:category", ATOM)],
            "url": link,
            "abstract": text("summary"),
        })
    return items


def norm_title(title: str) -> str:
    """Lower-case letters and digits only, so preprint and journal titles match."""
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def load_seen(path: Path | None) -> tuple[set[str], set[str]]:
    """Ids and normalised titles already seen. A paper first met through OpenAlex has an
    openalex: key, so matching by title is what stops it coming back from arXiv."""
    if not path or not path.is_file():
        return set(), set()
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("items", {}) if isinstance(data, dict) else {k: {} for k in data}
    return set(items), {norm_title(v.get("title", "")) for v in items.values() if v.get("title")}


def main() -> int:
    p = argparse.ArgumentParser(description="ดึงเปเปอร์ใหม่จาก arXiv")
    p.add_argument("--since", required=True, help="วันที่เริ่ม YYYY-MM-DD (รวมวันนั้น)")
    p.add_argument("--categories", nargs="+", default=DEFAULT_CATEGORIES)
    p.add_argument("--query", nargs="*", default=[], help="วลีที่ต้องมี (อย่างน้อยหนึ่งวลี) เว้นว่าง = ทุกงานในหมวด")
    p.add_argument("--seen", type=Path, help="ไฟล์ seen.json รายการที่อยู่ในนี้จะไม่แสดง")
    p.add_argument("--max", type=int, default=400, help="จำนวนสูงสุดที่จะดึง")
    p.add_argument("--json", action="store_true", help="พิมพ์เป็น JSON แทนข้อความ")
    a = p.parse_args()

    since = datetime.strptime(a.since, "%Y-%m-%d").date()
    if since > date.today():
        p.error("--since อยู่ในอนาคต")
    seen, seen_titles = load_seen(a.seen)
    query = build_query(a.categories, a.query)
    found, start, hit_limit = [], 0, False
    while True:
        page = fetch_page(query, start)
        if not page:
            break
        fresh = [x for x in page if x["published"] >= since.isoformat()]
        found.extend(fresh)
        if len(fresh) < len(page):
            break
        start += PAGE
        if start >= a.max:
            hit_limit = True
            break
        time.sleep(3)  # arXiv ขอให้เว้นระยะระหว่างคำขอ

    new = [x for x in found if x["id"] not in seen and norm_title(x["title"]) not in seen_titles]
    if a.json:
        json.dump(new, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        for x in new:
            names = ", ".join(x["authors"][:4]) + (" et al." if len(x["authors"]) > 4 else "")
            print(f"\n[{x['published']}] {x['title']}\n  {names} | {' '.join(x['categories'][:3])}\n  {x['url']}\n  {x['abstract'][:600]}")
    note = f"พบ {len(found)} รายการตั้งแต่ {since} | ยังไม่เคยดู {len(new)} | ข้ามเพราะเคยดูแล้ว {len(found) - len(new)}"
    if hit_limit:
        note += f" | หยุดที่เพดาน --max {a.max} อาจมีรายการเก่ากว่านี้ที่ยังไม่ได้ดึง"
    print(note, file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ET.ParseError, ValueError) as exc:
        print("ดึงข้อมูลจาก arXiv ไม่สำเร็จ:", exc, file=sys.stderr)
        raise SystemExit(1)
