"""ค้นบริษัท/กองทุน ดูรายการ filing และดึงไฟล์จาก EDGAR

ผลลัพธ์ที่ได้
  13F รายผู้จัดการ  -> ตารางถือครอง (ส่งเข้า Store.add_holdings ได้ทันที)
  13F ทั้งช่วง       -> zip ชุดข้อมูลของ SEC ที่ถอดด้วย core.ingest.edgar_bulk
  เอกสารข้อความ     -> 10-K, 10-Q, 8-K, 20-F, DEF 14A ฯลฯ เก็บ HTML ต้นฉบับ + ข้อความล้วน
"""
from __future__ import annotations

import re
from html import unescape
from pathlib import Path
from urllib.parse import quote

import pandas as pd

from ..ingest.sec_13f import parse_13f, to_holdings
from .client import SecClient, SecError

WWW = "https://www.sec.gov"
DATA = "https://data.sec.gov"
DATASETS_PAGE = f"{WWW}/data-research/sec-markets-data/form-13f-data-sets"
INDEX_TTL = 6 * 3600  # ไฟล์ดัชนีเปลี่ยนได้ทั้งวัน

FILING_COLS = ["cik", "company", "form", "accession", "filed", "period", "primary_doc", "url"]


def cik10(cik) -> str:
    return f"{int(cik):010d}"


def archive_dir(cik, accession: str) -> str:
    return f"{WWW}/Archives/edgar/data/{int(cik)}/{accession.replace('-', '')}"


# ---- หาว่าใครคือใคร ---------------------------------------------------------
def tickers(client: SecClient) -> pd.DataFrame:
    d = client.get_json(f"{WWW}/files/company_tickers.json", ttl=24 * 3600)
    t = pd.DataFrame(d.values())
    return t.rename(columns={"cik_str": "cik", "title": "name"})[["cik", "ticker", "name"]]


def search(client: SecClient, query: str, limit: int = 10) -> list[dict]:
    """ค้นจากชื่อ ticker หรือ CIK  ครอบคลุมทุกผู้ยื่น รวมกองทุนที่ไม่มี ticker (เช่นผู้ยื่น 13F)"""
    q = (query or "").strip()
    if not q:
        return []
    if q.isdigit():
        sub = submissions(client, q)
        return [{"cik": int(q), "name": sub.get("name", ""), "tickers": ", ".join(sub.get("tickers") or [])}]
    t = tickers(client)
    hit = t[t["ticker"].str.upper() == q.upper().replace(".", "-")]
    out = [{"cik": int(r.cik), "name": r.name, "tickers": r.ticker} for r in hit.itertuples()]
    d = client.get_json(f"https://efts.sec.gov/LATEST/search-index?keysTyped={quote(q)}", ttl=0)
    for h in d.get("hits", {}).get("hits", []):
        cik = int(h["_id"])
        if all(o["cik"] != cik for o in out):
            src = h.get("_source", {})
            out.append({"cik": cik, "name": src.get("entity", ""), "tickers": src.get("tickers", "")})
    return out[:limit]


def resolve(client: SecClient, who: str) -> dict:
    """รับ CIK, ticker หรือชื่อ คืนผลแรกที่ตรงที่สุด"""
    hits = search(client, who, limit=1)
    if not hits:
        raise SecError(f"ไม่พบผู้ยื่นที่ตรงกับ \"{who}\"")
    return hits[0]


# ---- รายการ filing ---------------------------------------------------------
def submissions(client: SecClient, cik) -> dict:
    return client.get_json(f"{DATA}/submissions/CIK{cik10(cik)}.json", ttl=INDEX_TTL)


def _table(block: dict) -> pd.DataFrame:
    return pd.DataFrame({
        "form": block.get("form", []),
        "accession": block.get("accessionNumber", []),
        "filed": block.get("filingDate", []),
        "period": block.get("reportDate", []),
        "primary_doc": block.get("primaryDocument", []),
    })


def list_filings(client: SecClient, cik, forms: list[str] | None = None, limit: int | None = None,
                 since: str | None = None) -> pd.DataFrame:
    """filing ของผู้ยื่นหนึ่งราย ใหม่สุดก่อน

    forms ตรงตัว เช่น ["10-K"] จะไม่รวมฉบับแก้ไข "10-K/A" ถ้าไม่ได้ขอ
    ถ้ารายการล่าสุด (~1,000 ฉบับ) ไม่พอ จะเปิดหน้าเก่าเพิ่มเอง
    """
    sub = submissions(client, cik)
    want = {f.upper() for f in forms} if forms else None

    def keep(t: pd.DataFrame) -> pd.DataFrame:
        if want:
            t = t[t["form"].str.upper().isin(want)]
        if since:
            t = t[t["filed"] >= since]
        return t

    parts = [keep(_table(sub["filings"]["recent"]))]
    for page in sub["filings"].get("files", []):
        if limit is not None and sum(map(len, parts)) >= limit:
            break
        if since and page.get("filingTo", "9999") < since:
            break
        parts.append(keep(_table(client.get_json(f"{DATA}/submissions/{page['name']}", ttl=None))))
    t = pd.concat(parts, ignore_index=True).sort_values("filed", ascending=False)
    if limit is not None:
        t = t.head(limit)
    t.insert(0, "cik", int(cik))
    t.insert(1, "company", sub.get("name", ""))
    t["url"] = [f"{archive_dir(cik, a)}/{a}-index.htm" for a in t["accession"]]
    return t[FILING_COLS].reset_index(drop=True)


# ---- 13F รายผู้จัดการ --------------------------------------------------------
def fetch_13f(client: SecClient, cik, accession: str, company: str = "", report_date: str = "",
              market: str = "us_13f", include_options: bool = False) -> pd.DataFrame:
    """ดึง submission เต็ม (.txt) ของ 13F-HR หนึ่งฉบับ แล้วแปลงเป็นตารางถือครอง"""
    raw = client.get(f"{archive_dir(cik, accession)}/{accession}.txt", ttl=None)
    meta, df = parse_13f(raw, include_options=include_options)
    if df.empty:
        raise SecError(f"{accession} ไม่มีตารางถือครอง (อาจเป็น 13F-NT ที่ให้ผู้อื่นยื่นแทน)")
    meta["holder"] = (meta["holder"] or company).strip().upper()
    meta["period"] = meta["period"] or report_date
    return to_holdings(meta, df, market)


# ---- 13F ทั้งช่วงจากชุดข้อมูลของ SEC -------------------------------------------
_ZIP = re.compile(r'href="([^"]*?([0-9a-z-]+)_form13f\.zip)"', re.I)


def list_13f_datasets(client: SecClient) -> list[dict]:
    """ชุดข้อมูล 13F ที่ SEC เผยแพร่ ใหม่สุดก่อน  name เช่น "01jun2026-31aug2026" (ช่วงวันที่ยื่น)"""
    html = client.get(DATASETS_PAGE, ttl=INDEX_TTL).decode("utf-8", "replace")
    seen, out = set(), []
    for href, name in _ZIP.findall(html):
        if name in seen:
            continue
        seen.add(name)
        out.append({"name": name, "url": href if href.startswith("http") else WWW + href})
    return out


def fetch_13f_dataset(client: SecClient, dataset: dict, dest_dir: Path, progress=None) -> Path:
    return client.download(dataset["url"], Path(dest_dir) / f"{dataset['name']}_form13f.zip", progress)


# ---- เอกสารข้อความ (10-K ฯลฯ) ------------------------------------------------
_HIDDEN = re.compile(r"display\s*:\s*none", re.I)


def html_to_text(html: bytes | str) -> str:
    """HTML ของ filing -> ข้อความล้วน  ตารางเป็นบรรทัดละแถว คั่นช่องด้วย " | " """
    import warnings

    from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning

    warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)  # inline XBRL เป็น XHTML แต่ parser HTML อ่านได้ดีกว่า
    if isinstance(html, bytes):
        html = html.decode("utf-8", "replace")
    soup = BeautifulSoup(html, "lxml")
    for el in soup(["script", "style", "head"]):
        el.decompose()
    for el in soup.find_all(["ix:header", "ix:hidden"]):
        el.decompose()
    for el in soup.find_all(style=_HIDDEN):
        el.decompose()
    for tr in soup.find_all("tr"):
        cells = [c.get_text(" ", strip=True) for c in tr.find_all(["td", "th"])]
        cells = [c for c in cells if c and c not in ("$", "%", ")")]
        tr.replace_with(soup.new_string("\n" + " | ".join(cells) + "\n" if cells else "\n"))
    for br in soup.find_all("br"):
        br.replace_with("\n")
    for blk in soup.find_all(["p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "table"]):
        blk.insert_before("\n")
        blk.insert_after("\n")
    text = unescape(soup.get_text())
    text = text.replace("\xa0", " ")
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in text.splitlines()]
    out, blank = [], False
    for ln in lines:
        if ln:
            out.append(ln)
            blank = False
        elif not blank and out:
            out.append("")
            blank = True
    return "\n".join(out).strip() + "\n"


def fetch_document(client: SecClient, row: dict, dest_root: Path) -> dict:
    """ดึงเอกสารหลักของ filing หนึ่งฉบับ เก็บ HTML ต้นฉบับ + .txt คืนข้อมูลสำหรับบันทึกในคลัง"""
    cik, acc, doc = int(row["cik"]), row["accession"], row["primary_doc"]
    if "/" in doc:  # เอกสารที่ SEC แปลงผ่าน xsl (เช่น xslForm13F_X02/...) ให้ใช้ไฟล์ดิบ
        doc = doc.rsplit("/", 1)[-1]
    body = client.get(f"{archive_dir(cik, acc)}/{doc}", ttl=None, cache=False)
    d = Path(dest_root) / str(cik) / acc
    d.mkdir(parents=True, exist_ok=True)
    (d / doc).write_bytes(body)
    text = html_to_text(body) if doc.lower().endswith((".htm", ".html")) else body.decode("utf-8", "replace")
    (d / "document.txt").write_text(text, encoding="utf-8")
    return {
        "kind": "document", "cik": cik, "company": row.get("company", ""), "form": row["form"],
        "accession": acc, "filed": row["filed"], "period": row.get("period", ""),
        "source": f"{archive_dir(cik, acc)}/{doc}", "path": str(d / "document.txt"), "chars": len(text),
    }
