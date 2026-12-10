#!/usr/bin/env python3
"""ค้นงานวิจัยย้อนหลังและไล่สายการอ้างอิงผ่าน OpenAlex (ใช้เฉพาะไลบรารีมาตรฐานของ Python).

คำสั่ง:
  search "asset embeddings holdings" --limit 20 [--from-year 2015]
      ค้นด้วยคำ เรียงตามความเกี่ยวข้อง
  show W4409473215            (หรือใส่ DOI เช่น 10.3386/w33651)
      รายละเอียดของงานหนึ่งชิ้น รวมบทคัดย่อและลิงก์ฉบับเปิด
  cited-by W4409473215 --limit 30
      งานที่อ้างถึงงานนี้ เรียงจากใหม่ไปเก่า (ใครต่อยอดไปแล้ว)
  references W4409473215
      งานที่งานนี้อ้างถึง (ต่อยอดมาจากใคร)

search, cited-by และ references เขียนผลเต็ม (รวมบทคัดย่อ) ลงไฟล์ JSON ใน research/papers/inbox/
(ไม่เข้า git) หรือที่ --out แล้วพิมพ์แค่หนึ่งบรรทัดต่องาน (ปี รหัส ชื่อ แหล่ง) กับจำนวน
ใช้ --abstracts เพื่อพิมพ์บทคัดย่อบนหน้าจอแบบเดิม หรือ --json เพื่อพิมพ์ JSON ทั้งหมด
show พิมพ์ครบเสมอ เพราะเป็นงานชิ้นเดียว
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

API = "https://api.openalex.org/works"
FIELDS = ("id,doi,title,publication_year,publication_date,type,cited_by_count,authorships,"
          "primary_location,best_oa_location,abstract_inverted_index,referenced_works")
ROOT = Path(__file__).resolve().parents[4]
INBOX = ROOT / "research/papers/inbox"
RETRY_WAIT = (5, 20, 60)  # วินาที เมื่อ OpenAlex ตอบ 429 หรือ 503


def call(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "paper-watch/1.0"})
    for wait in (*RETRY_WAIT, None):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503) or wait is None:
                raise
            print(f"OpenAlex ตอบ {exc.code} รอ {wait} วินาทีแล้วลองใหม่", file=sys.stderr)
            time.sleep(wait)
    raise AssertionError("unreachable")


def abstract_of(work: dict) -> str:
    index = work.get("abstract_inverted_index") or {}
    words = sorted((pos, word) for word, positions in index.items() for pos in positions)
    return " ".join(word for _, word in words)


def tidy(work: dict) -> dict:
    source = ((work.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
    open_access = work.get("best_oa_location") or {}
    return {
        "id": (work.get("id") or "").rsplit("/", 1)[-1],
        "title": work.get("title") or "",
        "year": work.get("publication_year"),
        "date": work.get("publication_date"),
        "type": work.get("type"),
        "venue": source,
        "authors": [a["author"]["display_name"] for a in work.get("authorships", []) if a.get("author")],
        "cited_by": work.get("cited_by_count"),
        "doi": work.get("doi"),
        "open_access_url": open_access.get("pdf_url") or open_access.get("landing_page_url"),
        "abstract": abstract_of(work),
        "reference_count": len(work.get("referenced_works") or []),
    }


def listing(params: dict, limit: int) -> list[dict]:
    params = {**params, "select": FIELDS, "per-page": min(limit, 200)}
    return [tidy(w) for w in call(f"{API}?{urllib.parse.urlencode(params)}").get("results", [])][:limit]


def work_key(identifier: str) -> str:
    identifier = identifier.strip()
    if identifier.upper().startswith("W") and identifier[1:].isdigit():
        return identifier.upper()
    if identifier.startswith("http"):
        return identifier if "openalex.org" in identifier else "https://doi.org/" + identifier.split("doi.org/")[-1]
    return "https://doi.org/" + identifier


def show(work: dict, full: bool) -> None:
    names = ", ".join(work["authors"][:4]) + (" et al." if len(work["authors"]) > 4 else "")
    print(f"\n[{work['year']}] {work['title']}  ({work['id']})")
    print(f"  {names} | {work['venue'] or work['type']} | ถูกอ้างถึง {work['cited_by']} ครั้ง")
    if work["doi"]:
        print(f"  {work['doi']}")
    if work["open_access_url"]:
        print(f"  ฉบับเปิด: {work['open_access_url']}")
    if work["abstract"]:
        print("  " + (work["abstract"] if full else work["abstract"][:500]))


def main() -> int:
    p = argparse.ArgumentParser(description="ค้นและไล่สายการอ้างอิงผ่าน OpenAlex")
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--from-year", type=int)
    sh = sub.add_parser("show"); sh.add_argument("work")
    c = sub.add_parser("cited-by"); c.add_argument("work")
    r = sub.add_parser("references"); r.add_argument("work")
    for parser in (s, sh, c, r):
        parser.add_argument("--limit", type=int, default=25)
        parser.add_argument("--json", action="store_true", help="พิมพ์ JSON ทั้งหมดบนหน้าจอ")
        parser.add_argument("--abstracts", action="store_true", help="พิมพ์บทคัดย่อบนหน้าจอแบบเดิม")
        parser.add_argument("--out", type=Path, help="ไฟล์ JSON ปลายทาง (ค่าเริ่มต้นอยู่ใน research/papers/inbox/)")
    a = p.parse_args()

    if a.command == "search":
        params = {"search": a.query}
        if a.from_year:
            params["filter"] = f"from_publication_date:{a.from_year}-01-01"
        works = listing(params, a.limit)
    else:
        base = call(f"{API}/{urllib.parse.quote(work_key(a.work), safe=':/')}?select={FIELDS}")
        if a.command == "show":
            works = [tidy(base)]
        elif a.command == "cited-by":
            key = (base.get("id") or "").rsplit("/", 1)[-1]
            works = listing({"filter": f"cites:{key}", "sort": "publication_date:desc"}, a.limit)
        else:
            ids = [x.rsplit("/", 1)[-1] for x in (base.get("referenced_works") or [])]
            works = []
            for i in range(0, len(ids), 50):  # OpenAlex รับตัวกรองได้ครั้งละไม่เกิน 50 รหัส
                works += listing({"filter": "openalex:" + "|".join(ids[i:i + 50])}, 50)
            works.sort(key=lambda w: (w["year"] or 0), reverse=True)

    if a.json:
        json.dump(works, sys.stdout, ensure_ascii=False, indent=2)
        print()
    elif a.command == "show" or a.abstracts:
        for work in works:
            show(work, full=a.command == "show")
    else:
        slug = re.sub(r"[^A-Za-z0-9]+", "-", a.query if a.command == "search" else a.work).strip("-")[:40]
        out = a.out or INBOX / f"openalex-{a.command}-{slug}-{datetime.now():%Y%m%d-%H%M%S}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(works, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        for w in works:
            print(f"[{w['year']}] {w['id']} | {w['title']} | {w['venue'] or w['type']}")
        print(f"ผลเต็มพร้อมบทคัดย่อ: {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    print(f"{len(works)} รายการ", file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except urllib.error.HTTPError as exc:
        print(f"OpenAlex ตอบ HTTP {exc.code}: ตรวจรหัสงานหรือคำค้น", file=sys.stderr)
        raise SystemExit(1)
    except (OSError, ValueError) as exc:
        print("เรียก OpenAlex ไม่สำเร็จ:", exc, file=sys.stderr)
        raise SystemExit(1)
