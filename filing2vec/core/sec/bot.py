"""บอตดึงข้อมูลจาก SEC EDGAR เข้าคลังของ Filing2Vec

ต้องมี User-Agent ที่มีชื่อและอีเมล: --user-agent "ชื่อ อีเมล" หรือตั้งตัวแปร SEC_USER_AGENT

ตัวอย่าง (รันจากโฟลเดอร์ filing2vec)
  python -m core.sec.bot search bridgewater              ค้น CIK จากชื่อ/ticker
  python -m core.sec.bot filings AAPL --form 10-K         ดูรายการ filing
  python -m core.sec.bot 13f 1067983 --last 4             13F-HR 4 ไตรมาสล่าสุดของผู้จัดการรายนี้ -> คลัง us_13f
  python -m core.sec.bot datasets                         รายชื่อชุดข้อมูล 13F ทั้งตลาด
  python -m core.sec.bot datasets --fetch latest          ดึงชุดล่าสุดเข้าคลัง (ไฟล์ ~100 MB)
  python -m core.sec.bot docs AAPL --form 10-K --last 3   เก็บ 10-K เป็น HTML + ข้อความล้วน แล้วแยก Item
  python -m core.sec.bot split                            แยก Item ใหม่ให้ 10-K ที่เก็บไว้ทั้งหมด
  python -m core.sec.bot update watchlist.toml            ดึงเฉพาะของใหม่ตามรายการเฝ้าดู (ใส่ cron ได้)
"""
from __future__ import annotations

import argparse
import sys
import tomllib
from pathlib import Path

import pandas as pd

from ..ingest.edgar_bulk import parse_dataset_zip
from ..store import Store
from . import edgar, items
from .client import SecClient, SecError

DOC_FORMS = ["10-K"]


def client_for(store: Store, user_agent: str | None = None) -> SecClient:
    return SecClient(user_agent, cache_dir=store.sec_cache_dir)


# ---- งานหนึ่งชิ้น (ใช้ร่วมกับหน้าเว็บ) -------------------------------------------
def save_13f(client: SecClient, store: Store, row: dict, market: str = "us_13f") -> int:
    df = edgar.fetch_13f(client, row["cik"], row["accession"], row.get("company", ""), row.get("period", ""), market)
    store.add_holdings(df)
    store.log_fetch({"kind": "13f", "cik": int(row["cik"]), "company": row.get("company", ""), "form": row["form"],
                     "accession": row["accession"], "filed": row["filed"], "period": df["period"].iloc[0],
                     "market": market, "rows": len(df)})
    return len(df)


def save_dataset(client: SecClient, store: Store, ds: dict, market: str = "us_13f", progress=None,
                 keep_zip: bool = True) -> tuple[int, int]:
    path = edgar.fetch_13f_dataset(client, ds, store.downloads_dir, progress)
    df = parse_dataset_zip(path, market)
    n = store.add_holdings(df)
    store.log_fetch({"kind": "13f_dataset", "accession": ds["name"], "source": ds["url"], "market": market,
                     "baskets": n, "rows": len(df)})
    if not keep_zip:
        path.unlink(missing_ok=True)
    return n, len(df)


def split_items(store: Store, rec: dict) -> dict:
    """แยก Item ของ 10-K ที่เก็บไว้แล้ว บันทึกลงตาราง items คืน rec ที่เติม items/items_status"""
    if rec["form"].upper() not in items.TENK_FORMS:
        return rec
    sections = items.split_10k(Path(rec["path"]).read_text(encoding="utf-8"), rec.get("company", ""))
    n = store.save_items(rec, sections)
    return {**rec, "items": n, "items_status": items.status(sections)}


def save_document(client: SecClient, store: Store, row: dict) -> dict:
    rec = split_items(store, edgar.fetch_document(client, row, store.filings_dir))
    store.log_fetch(rec)
    return rec


def resplit_all(store: Store) -> pd.DataFrame:
    """แยก Item ใหม่ให้ 10-K ทุกฉบับที่เก็บไว้ (ใช้หลังปรับตัวแยก หรือกับไฟล์ที่ดึงก่อนมีตัวแยก)"""
    log = store.fetch_log()
    if not len(log):
        return pd.DataFrame()
    docs = log[(log["kind"] == "document") & log["form"].str.upper().isin(items.TENK_FORMS)]
    out = []
    for rec in docs.to_dict("records"):
        if not Path(rec["path"]).exists():
            continue
        r = split_items(store, rec)
        store.log_fetch(r)
        out.append({k: r.get(k, "") for k in ("company", "form", "period", "accession", "items", "items_status")})
    return pd.DataFrame(out)


# ---- รายการเฝ้าดู --------------------------------------------------------------
def update(client: SecClient, store: Store, watch: dict, echo=print) -> dict:
    """ดึงเฉพาะ filing ที่ยังไม่มีในคลัง  watch มาจากไฟล์ TOML (ดู watchlist.example.toml)"""
    counts = {"13f": 0, "documents": 0, "datasets": 0, "errors": 0}
    have_13f, have_doc = store.fetched("13f"), store.fetched("document")

    for m in watch.get("managers", []):
        who = edgar.resolve(client, str(m["who"]))
        rows = edgar.list_filings(client, who["cik"], ["13F-HR"], limit=int(m.get("last", 1)))
        echo(f"13F  {who['name']} (CIK {who['cik']}): {len(rows)} ฉบับล่าสุด")
        for r in rows.to_dict("records"):
            if r["accession"] in have_13f:
                continue
            try:
                n = save_13f(client, store, r, m.get("market", "us_13f"))
                counts["13f"] += 1
                echo(f"  + {r['period']}  {n:,} หลักทรัพย์  ({r['accession']})")
            except SecError as e:
                counts["errors"] += 1
                echo(f"  ! {r['accession']}: {e}")

    for c in watch.get("companies", []):
        who = edgar.resolve(client, str(c["who"]))
        forms = c.get("forms", DOC_FORMS)
        rows = edgar.list_filings(client, who["cik"], forms, limit=int(c.get("last", 1)))
        echo(f"DOC  {who['name']} {'/'.join(forms)}: {len(rows)} ฉบับล่าสุด")
        for r in rows.to_dict("records"):
            if r["accession"] in have_doc:
                continue
            try:
                rec = save_document(client, store, r)
                counts["documents"] += 1
                echo(f"  + {r['form']} {r['period'] or r['filed']}  {rec['chars']:,} ตัวอักษร" + _items_note(rec))
            except SecError as e:
                counts["errors"] += 1
                echo(f"  ! {r['accession']}: {e}")

    latest = int(watch.get("datasets", {}).get("latest", 0))
    if latest:
        have = store.fetched("13f_dataset")
        for ds in edgar.list_13f_datasets(client)[:latest]:
            if ds["name"] in have:
                continue
            echo(f"SET  ชุดข้อมูล 13F {ds['name']} …")
            n, rows = save_dataset(client, store, ds, keep_zip=bool(watch["datasets"].get("keep_zip", False)))
            counts["datasets"] += 1
            echo(f"  + {n:,} ตะกร้า ({rows:,} แถว)")
    return counts


# ---- command line -------------------------------------------------------------
def _items_note(rec: dict) -> str:
    if "items" not in rec:
        return ""
    return f" · {rec['items']} Item ({items.STATUS_TH[rec['items_status']].split(' (')[0]})"


def _print_table(df: pd.DataFrame) -> None:
    with pd.option_context("display.max_rows", 200, "display.width", 200, "display.max_colwidth", 60):
        print(df.to_string(index=False) if len(df) else "(ไม่มี)")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m core.sec.bot", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--user-agent", help="ชื่อ อีเมล (หรือใช้ตัวแปร SEC_USER_AGENT)")
    ap.add_argument("--data-dir")
    sp = ap.add_subparsers(dest="cmd", required=True)

    p = sp.add_parser("search", help="ค้นผู้ยื่นจากชื่อ ticker หรือ CIK")
    p.add_argument("query")
    p = sp.add_parser("filings", help="รายการ filing ของผู้ยื่น")
    p.add_argument("who")
    p.add_argument("--form", action="append", help="ซ้ำได้ เช่น --form 10-K --form 10-Q")
    p.add_argument("--last", type=int, default=20)
    p = sp.add_parser("13f", help="ดึง 13F-HR ของผู้จัดการเข้าคลัง")
    p.add_argument("who")
    p.add_argument("--last", type=int, default=1)
    p.add_argument("--market", default="us_13f")
    p = sp.add_parser("datasets", help="ชุดข้อมูล 13F ทั้งตลาดจาก SEC")
    p.add_argument("--fetch", help="ชื่อชุด (จากรายการ) หรือ latest")
    p.add_argument("--market", default="us_13f")
    p = sp.add_parser("docs", help="เก็บเอกสาร 10-K / 10-Q / 8-K ฯลฯ เป็นข้อความ")
    p.add_argument("who")
    p.add_argument("--form", action="append")
    p.add_argument("--last", type=int, default=1)
    p = sp.add_parser("split", help="แยก Item ใหม่ให้ 10-K ทุกฉบับที่เก็บไว้ แล้วสรุปผล")
    p = sp.add_parser("update", help="ดึงของใหม่ตามไฟล์รายการเฝ้าดู (TOML)")
    p.add_argument("watchlist")
    a = ap.parse_args(argv)

    store = Store(a.data_dir)
    if a.cmd == "split":  # ไม่ต้องต่อเน็ต
        t = resplit_all(store)
        _print_table(t)
        if len(t):
            print("\n" + " · ".join(f"{items.STATUS_TH[k].split(' (')[0]} {v}" for k, v in t["items_status"].value_counts().items()))
        return 0
    try:
        client = client_for(store, a.user_agent)
        if a.cmd == "search":
            _print_table(pd.DataFrame(edgar.search(client, a.query, limit=20)))
        elif a.cmd == "filings":
            who = edgar.resolve(client, a.who)
            print(f"{who['name']} (CIK {who['cik']})")
            t = edgar.list_filings(client, who["cik"], a.form, limit=a.last)
            _print_table(t[["form", "filed", "period", "accession", "primary_doc"]])
        elif a.cmd == "13f":
            who = edgar.resolve(client, a.who)
            rows = edgar.list_filings(client, who["cik"], ["13F-HR"], limit=a.last)
            if rows.empty:
                print(f"{who['name']} ไม่มี 13F-HR")
                return 1
            for r in rows.to_dict("records"):
                n = save_13f(client, store, r, a.market)
                print(f"+ {r['company']}  {r['period']}  {n:,} หลักทรัพย์")
        elif a.cmd == "datasets":
            sets = edgar.list_13f_datasets(client)
            if not a.fetch:
                have = store.fetched("13f_dataset")
                _print_table(pd.DataFrame([{**s, "ในคลัง": "✓" if s["name"] in have else ""} for s in sets]))
            else:
                ds = sets[0] if a.fetch == "latest" else next((s for s in sets if s["name"] == a.fetch), None)
                if ds is None:
                    print(f"ไม่พบชุด {a.fetch}")
                    return 1
                last = [-1]

                def prog(done, total):
                    pct = int(done * 100 / total) if total else 0
                    if pct // 10 != last[0]:
                        last[0] = pct // 10
                        print(f"  ดาวน์โหลด {done / 1e6:,.0f} MB ({pct}%)", file=sys.stderr)

                n, rows = save_dataset(client, store, ds, a.market, prog)
                print(f"+ {ds['name']}: {n:,} ตะกร้า ({rows:,} แถว) เข้าคลัง {a.market}")
        elif a.cmd == "docs":
            who = edgar.resolve(client, a.who)
            forms = a.form or DOC_FORMS
            rows = edgar.list_filings(client, who["cik"], forms, limit=a.last)
            if rows.empty:
                print(f"{who['name']} (CIK {who['cik']}) ไม่มี {'/'.join(forms)} — ถ้าเป็นบริษัทที่เพิ่งปรับโครงสร้าง "
                      "ลองค้นด้วย `search` แล้วใช้ CIK เดิม")
                return 1
            for r in rows.to_dict("records"):
                rec = save_document(client, store, r)
                print(f"+ {r['company']} {r['form']} {r['period'] or r['filed']}  {rec['chars']:,} ตัวอักษร{_items_note(rec)} -> {rec['path']}")
        elif a.cmd == "update":
            watch = tomllib.loads(Path(a.watchlist).read_text(encoding="utf-8"))
            c = update(client, store, watch)
            print(f"เสร็จ: 13F {c['13f']} ฉบับ · เอกสาร {c['documents']} ฉบับ · ชุดข้อมูล {c['datasets']} ชุด"
                  + (f" · ผิดพลาด {c['errors']}" if c["errors"] else ""))
        print(f"(เรียก SEC {client.requests} ครั้ง)", file=sys.stderr)
    except SecError as e:
        print(f"ผิดพลาด: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
