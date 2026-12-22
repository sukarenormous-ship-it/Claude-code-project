"""ดาวน์โหลดไฟล์จาก EDGAR ของ SEC ลงโฟลเดอร์ เพื่อนำเข้าด้วย core.ingest.importer ต่อ

SEC กำหนดให้ทุกคำขอระบุ User-Agent ที่มีชื่อและอีเมลติดต่อจริง (คำขอที่ไม่ระบุถูกปฏิเสธด้วย 403)
โปรแกรมไม่ฝังค่านี้ไว้ ต้องส่งเองทาง --user-agent หรือตั้งตัวแปรแวดล้อม SEC_USER_AGENT
เช่น  export SEC_USER_AGENT="ชื่อ นามสกุล you@example.com"

command line:
  python -m core.ingest.edgar_fetch 10k --tickers AAPL,MSFT,JPM --years 3 --out ~/filings/10k
  python -m core.ingest.edgar_fetch 13f --ciks 1067983,1350694 --last 2 --out ~/filings/13f
  python -m core.ingest.edgar_fetch 13f-datasets --last 2 --out ~/filings/13f_zip

จากนั้น:  python -m core.ingest.importer ~/filings
โปรแกรมเว้นช่วงระหว่างคำขอ (ค่าเริ่มต้น 0.5 วินาที — SEC อนุญาตไม่เกิน 10 คำขอต่อวินาที)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time
import urllib.error
from datetime import datetime
from pathlib import Path

from .edgar_bulk import download

TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik:010d}.json"
ARCHIVE_URL = "https://www.sec.gov/Archives/edgar/data/{cik}/{folder}/{name}"
DATASETS_PAGE = "https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets"
_ZIP_LINK = re.compile(r"""href=["']([^"']+_form13f\.zip)["']""", re.I)


class SecError(RuntimeError):
    """ดาวน์โหลดจาก SEC ไม่ได้ ด้วยเหตุที่ผู้ใช้แก้เองได้ ข้อความใช้แสดงได้ตรง ๆ"""


def user_agent(arg: str = "") -> str:
    ua = (arg or os.environ.get("SEC_USER_AGENT", "")).strip()
    if not ua:
        raise SecError("ต้องกรอกชื่อและอีเมลผู้ติดต่อสำหรับ SEC "
                       "(command line: --user-agent \"Name you@example.com\" หรือตัวแปรแวดล้อม SEC_USER_AGENT)")
    if not ua.isascii():
        raise SecError("ชื่อผู้ติดต่อต้องเป็นอักษรอังกฤษ (ส่งอักษรไทยในหัวคำขอไม่ได้)")
    if not re.search(r"\S+@\S+\.\S+", ua):
        raise SecError("ผู้ติดต่อสำหรับ SEC ต้องมีอีเมล เช่น \"Somchai Jaidee you@example.com\"")
    return ua


def resolve_tickers(table: dict, tickers: list[str]) -> tuple[dict[str, int], list[str]]:
    """table = เนื้อหา company_tickers.json  คืน ({ticker: cik}, รายชื่อที่หาไม่เจอ)"""
    by = {str(r["ticker"]).upper(): int(r["cik_str"]) for r in table.values()}
    want = [t.strip().upper() for t in tickers if t.strip()]
    return {t: by[t] for t in want if t in by}, [t for t in want if t not in by]


def pick_filings(sub: dict, forms: tuple[str, ...], last: int) -> list[dict]:
    """sub = เนื้อหา submissions/CIK##########.json  คืนฉบับล่าสุด last ฉบับของแบบฟอร์มที่ระบุ

    13F เลือก last งวดล่าสุดแล้วเก็บทุก accession ในงวดนั้น เพราะฉบับแก้ไขอาจเพิ่มรายการคนละชุด
    แบบฟอร์มอื่นเก็บฉบับเดียวต่อแบบฟอร์มและงวด โดยนับฉบับแก้ไขแยกจากฉบับแรก
    """
    r = sub.get("filings", {}).get("recent", {})
    out, seen = [], set()
    for i, form in enumerate(r.get("form", [])):
        if form not in forms:
            continue
        is_13f = form in ("13F-HR", "13F-HR/A")
        key = (form, r["accessionNumber"][i] if is_13f else r["reportDate"][i])
        if key in seen:
            continue
        seen.add(key)
        out.append({"form": form, "accession": r["accessionNumber"][i], "document": r["primaryDocument"][i],
                    "period": r["reportDate"][i], "filed": r["filingDate"][i]})
    out.sort(key=lambda f: (f["period"], f["filed"]), reverse=True)
    kept, per_form = [], {}
    periods_13f = set()
    for f in out:
        if f["form"] in ("13F-HR", "13F-HR/A"):
            if f["period"] and (f["period"] in periods_13f or len(periods_13f) < last):
                periods_13f.add(f["period"])
                kept.append(f)
            continue
        n = per_form.get(f["form"], 0)
        if n < last:
            per_form[f["form"]] = n + 1
            kept.append(f)
    return kept


def document_url(cik: int, accession: str, name: str = "") -> str:
    """name ว่าง = ไฟล์ submission เต็ม (.txt) ที่รวมทุกเอกสารของฉบับนั้น"""
    return ARCHIVE_URL.format(cik=int(cik), folder=accession.replace("-", ""), name=name or f"{accession}.txt")


def _dataset_end(name: str) -> str:
    """วันสุดท้ายของชุดข้อมูลจากชื่อไฟล์: 01jun2025-31aug2025_form13f.zip หรือ 2023q4_form13f.zip  อ่านไม่ได้ = ''"""
    base = str(name).rsplit("/", 1)[-1].lower()
    if m := re.search(r"(\d{2}[a-z]{3}\d{4})_form13f", base):
        try:
            return datetime.strptime(m.group(1), "%d%b%Y").strftime("%Y-%m-%d")
        except ValueError:
            return ""
    if m := re.search(r"(\d{4})q([1-4])", base):
        return f"{m.group(1)}-{int(m.group(2)) * 3:02d}-31"
    return ""


def dataset_links(html: str, last: int = 2) -> list[str]:
    """ลิงก์ zip ของ Form 13F Data Sets ล่าสุดก่อน  ชื่อไฟล์เปลี่ยนรูปแบบในปี 2024 จึงอ่านจากหน้าเว็บ ไม่เดา"""
    links = []
    for href in _ZIP_LINK.findall(html):
        url = href if href.startswith("http") else "https://www.sec.gov" + (href if href.startswith("/") else "/" + href)
        if url not in links:
            links.append(url)
    return sorted(links, key=_dataset_end, reverse=True)[:last]   # sorted คงลำดับบนหน้าเมื่ออ่านวันที่จากชื่อไม่ได้


class Fetcher:
    def __init__(self, ua: str, pause: float = 0.5, retries: int = 3):
        self.ua, self.pause, self.retries, self._last = ua, pause, retries, 0.0

    def get(self, url: str) -> bytes:
        for attempt in range(self.retries):
            wait = self.pause - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                return download(url, self.ua).getvalue()
            except urllib.error.HTTPError as e:
                if e.code in (429, 503) and attempt < self.retries - 1:   # ถูกจำกัดความถี่: รอแล้วลองใหม่
                    time.sleep(10 * (attempt + 1))
                    continue
                if e.code == 403:
                    raise SecError("SEC ปฏิเสธคำขอ (403) — User-Agent ต้องมีชื่อและอีเมลติดต่อจริง") from e
                raise
        raise RuntimeError(url)

    def save(self, url: str, path: Path) -> bool:
        """คืน False ถ้ามีไฟล์อยู่แล้ว (ไม่โหลดซ้ำ)"""
        if path.exists() and path.stat().st_size > 0:
            return False
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_name(path.name + ".part")   # เขียนไม่จบต้องไม่เหลือไฟล์ที่ดูเหมือนสมบูรณ์
        part.write_bytes(self.get(url))
        part.replace(path)
        return True


def fetch_10k(f: Fetcher, tickers: list[str], years: int, out: Path, full_text: bool = False, log=print) -> list[Path]:
    ciks, missing = resolve_tickers(json.loads(f.get(TICKERS_URL)), tickers)
    if missing:
        log(f"ไม่พบ ticker: {', '.join(missing)}")
    saved = []
    for t, cik in ciks.items():
        sub = json.loads(f.get(SUBMISSIONS_URL.format(cik=cik)))
        for fl in [x for x in pick_filings(sub, ("10-K", "10-K/A"), years) if x["form"] == "10-K"]:
            name = "" if full_text else fl["document"]
            path = out / t / (name or f"{fl['accession']}.txt")
            new = f.save(document_url(cik, fl["accession"], name), path)
            saved.append(path)
            log(f"{t} {fl['period']} {'โหลดแล้ว' if new else 'มีอยู่แล้ว'} {path.name}")
    return saved


def fetch_13f(f: Fetcher, ciks: list[int], last: int, out: Path, log=print) -> list[Path]:
    saved = []
    for cik in ciks:
        sub = json.loads(f.get(SUBMISSIONS_URL.format(cik=int(cik))))
        for fl in pick_filings(sub, ("13F-HR", "13F-HR/A"), last):
            path = out / str(int(cik)) / f"{fl['accession']}.txt"
            new = f.save(document_url(cik, fl["accession"]), path)
            saved.append(path)
            log(f"CIK {cik} {fl['form']} {fl['period']} {'โหลดแล้ว' if new else 'มีอยู่แล้ว'} {path.name}")
    return saved


def fetch_13f_datasets(f: Fetcher, last: int, out: Path, log=print) -> list[Path]:
    links = dataset_links(f.get(DATASETS_PAGE).decode("utf-8", errors="replace"), last)
    if not links:
        raise SecError("ไม่พบลิงก์ zip บนหน้า Form 13F Data Sets — หน้าเว็บอาจเปลี่ยนรูปแบบ ดาวน์โหลดเองแล้วใช้ edgar_bulk --zip")
    saved = []
    for url in links:
        path = out / url.rsplit("/", 1)[-1]
        new = f.save(url, path)
        saved.append(path)
        log(f"{'โหลดแล้ว' if new else 'มีอยู่แล้ว'} {path.name}")
    return saved


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["10k", "13f", "13f-datasets"])
    ap.add_argument("--tickers", help="10k: รายชื่อ ticker คั่นด้วย ,")
    ap.add_argument("--years", type=int, default=3, help="10k: จำนวนปีล่าสุดต่อบริษัท")
    ap.add_argument("--full-text", action="store_true", help="10k: โหลดไฟล์ submission เต็ม (.txt) แทนเอกสารหลัก (.htm)")
    ap.add_argument("--ciks", help="13f: รายชื่อ CIK ของผู้จัดการ คั่นด้วย ,")
    ap.add_argument("--last", type=int, default=2, help="13f: จำนวนงวดล่าสุด · 13f-datasets: จำนวน zip ล่าสุด")
    ap.add_argument("--out", required=True)
    ap.add_argument("--user-agent", default="")
    ap.add_argument("--pause", type=float, default=0.5, help="วินาทีระหว่างคำขอ")
    a = ap.parse_args()
    f = Fetcher(user_agent(a.user_agent), a.pause)
    out = Path(a.out).expanduser()
    if a.what == "10k":
        if not a.tickers:
            ap.error("ต้องระบุ --tickers")
        saved = fetch_10k(f, a.tickers.split(","), a.years, out, a.full_text)
    elif a.what == "13f":
        if not a.ciks:
            ap.error("ต้องระบุ --ciks")
        saved = fetch_13f(f, [int(c) for c in a.ciks.split(",") if c.strip()], a.last, out)
    else:
        saved = fetch_13f_datasets(f, a.last, out)
    print(f"{len(saved)} ไฟล์ใน {out}")


if __name__ == "__main__":
    try:
        main()
    except SecError as e:
        raise SystemExit(str(e)) from None
