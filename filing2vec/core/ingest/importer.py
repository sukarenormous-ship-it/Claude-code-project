"""นำเข้าไฟล์ทุกชนิด: ใช้ร่วมกันโดยหน้าอัปโหลด (หลายไฟล์พร้อมกัน) และ command line (ทั้งโฟลเดอร์)

ขั้นตอน  parse_any(ชื่อ, ไบต์) -> [Item]  ->  (ผู้ใช้แก้ชื่อ/งวดที่หาไม่เจอ)  ->  save_items(items, store)

command line:
  python -m core.ingest.importer <โฟลเดอร์หรือไฟล์> [--baskets-market th_fund] [--prices-market crypto]
                                  [--data-dir ...] [--dry-run]
  เดินทุกไฟล์ในโฟลเดอร์ย่อย  ไฟล์ที่ชื่อผู้ถือ/บริษัทหรืองวดหาไม่เจอจะถูกข้ามและแจ้งท้ายรายงาน
"""
from __future__ import annotations

import argparse
import io
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

import pandas as pd

from .detect import KINDS, detect

DEFAULT_MARKET = {
    "13f_single": "us_13f", "13f_zip": "us_13f", "10k": "us_10k", "561": "th_561",
    "baskets_csv": "th_fund", "prices_csv": "crypto", "sectors_csv": "", "benchmark_csv": "",
}
TARGET = {
    "13f_single": "holdings", "13f_zip": "holdings", "baskets_csv": "holdings",
    "10k": "docs", "561": "docs", "prices_csv": "prices", "sectors_csv": "sectors", "benchmark_csv": "benchmark",
}


@dataclass
class Item:
    name: str
    kind: str
    market: str = ""
    entity: str = ""          # ผู้ถือ (13F) / บริษัท (10-K, 56-1) / ชื่อดัชนี (benchmark)
    period: str = ""
    mode: str = "replace"     # merge เมื่อเป็น 13F ฉบับแก้ไขแบบ NEW HOLDINGS
    guessed: list = field(default_factory=list)  # ช่องที่เดามาจากชื่อไฟล์ ควรให้ผู้ใช้ตรวจ
    warnings: list = field(default_factory=list)
    error: str = ""
    raw: object = None        # ผลการถอดก่อนเติมชื่อ/งวด

    @property
    def target(self) -> str:
        return TARGET.get(self.kind, "")

    @property
    def needs(self) -> list[str]:
        """ช่องที่ต้องกรอกก่อนบันทึก"""
        if self.error:
            return []
        if self.kind in ("13f_single", "10k", "561"):
            return [k for k in ("entity", "period") if not str(getattr(self, k)).strip()]
        if self.kind == "benchmark_csv":
            return [] if self.entity.strip() else ["entity"]
        return []

    @property
    def ready(self) -> bool:
        return not self.error and not self.needs and self.kind in TARGET

    def summary(self) -> dict:
        size = ""
        r = self.raw
        if isinstance(r, pd.DataFrame):
            if "holder" in r:
                size = f"{r[['holder', 'period']].drop_duplicates().shape[0]:,} ตะกร้า · {r['asset'].nunique():,} สินทรัพย์"
            elif "close" in r:
                size = f"{r['asset'].nunique():,} สินทรัพย์ · {r['date'].nunique():,} วัน"
            else:
                size = f"{len(r):,} แถว"
        elif isinstance(r, tuple) and isinstance(r[1], dict):
            found = [k for k, v in r[1].items() if v and k != "full"]
            size = f"พบ {len(found)} หัวข้อ" + (f" ({', '.join(found)})" if found else " — ใช้ทั้งฉบับ")
        elif isinstance(r, tuple):
            size = f"{len(r[1]):,} รายการ"
        return {"ไฟล์": self.name, "ชนิด": KINDS.get(self.kind, self.kind), "คลัง": self.market,
                "ผู้ถือ/บริษัท": self.entity, "งวด": self.period, "ขนาด": size,
                "หมายเหตุ": "; ".join(([self.error] if self.error else []) + self.warnings)}


def _from_13f(name: str, data: bytes) -> Item:
    from .sec_13f import is_addition, parse_13f

    meta, raw = parse_13f(data)
    it = Item(name, "13f_single", entity=meta["holder"].strip().upper(), period=meta["period"], raw=(meta, raw))
    if raw.empty:
        it.error = "ไม่พบตารางถือครองในไฟล์ (ต้องเป็น information table ของ 13F)"
    if is_addition(meta):
        it.mode = "merge"
        it.warnings.append("ฉบับแก้ไขแบบเพิ่มรายการ (NEW HOLDINGS): จะเติมเข้าพอร์ตเดิม ไม่แทนที่")
    elif meta.get("amendment") == "RESTATEMENT":
        it.warnings.append("ฉบับแก้ไขทั้งพอร์ต (RESTATEMENT): แทนที่พอร์ตเดิมของงวดนี้")
    return it


def _from_text(name: str, data: bytes, kind: str, progress=None) -> Item:
    if kind == "10k":
        from .sec_10k import parse_10k

        meta, sections = parse_10k(data, name)
        entity = meta.get("ticker") or meta.get("company") or ""
        period = meta.get("period") or ""
        guessed = [{"ticker": "entity", "period": "period"}.get(g, g) for g in meta.get("guessed", [])]
    else:
        from .thai_561 import parse_561

        meta, sections = parse_561(data, name, progress=progress)
        entity = meta.get("symbol") or meta.get("company") or ""
        period = meta.get("period") or meta.get("year") or ""
        guessed = [{"symbol": "entity", "year": "period"}.get(g, g) for g in meta.get("guessed", [])]
    it = Item(name, kind, entity=entity.strip().upper(), period=period, guessed=guessed, raw=(meta, sections))
    if not any(v for k, v in sections.items() if k != "full"):
        it.warnings.append("หาหัวข้อย่อยไม่เจอ จะใช้ข้อความทั้งฉบับ")
    if kind == "561" and meta.get("thai_ratio", 1) < 0.3:
        it.warnings.append("ข้อความส่วนใหญ่เป็นภาษาอังกฤษ")
    return it


def _from_csv(name: str, data: bytes, kind: str) -> Item:
    it = Item(name, kind)
    if kind == "baskets_csv":
        from .baskets_csv import parse_baskets_csv

        it.raw = parse_baskets_csv(data, "_")
        if it.raw.attrs.get("dropped"):
            it.warnings.append(f"ทิ้ง {it.raw.attrs['dropped']:,} แถวที่ไม่มีผู้ถือ/สินทรัพย์ หรือมูลค่าอ่านไม่ได้")
    elif kind == "prices_csv":
        from .prices_csv import parse_prices_csv

        stem = Path(name).stem.upper()
        try:
            it.raw = parse_prices_csv(data)
        except ValueError as e:
            if "ต้องระบุชื่อสินทรัพย์" not in str(e):
                raise
            it.raw = parse_prices_csv(data, asset=stem)  # ไฟล์ราคาตัวเดียว: ใช้ชื่อไฟล์เป็นชื่อสินทรัพย์
            it.warnings.append(f"ไฟล์ราคาตัวเดียว ใช้ชื่อไฟล์ {stem} เป็นชื่อสินทรัพย์")
        a = it.raw.attrs
        if a.get("bad_dates") or a.get("bad_prices"):
            it.warnings.append(f"ทิ้งแถววันที่อ่านไม่ได้ {a.get('bad_dates', 0):,} ราคาไม่เป็นบวก {a.get('bad_prices', 0):,}")
    elif kind in ("sectors_csv", "benchmark_csv"):
        from .csvio import read_table, to_number
        from .detect import _ASSET, _SECTOR, _WEIGHT

        raw = read_table(data)
        norm = {c.strip().lower().replace("_", " "): c for c in raw.columns}
        a = next(norm[c] for c in norm if c in _ASSET)
        if kind == "sectors_csv":
            s = next(norm[c] for c in norm if c in _SECTOR)
            it.raw = pd.DataFrame({"asset": raw[a].astype(str).str.strip().str.upper(),
                                   "sector": raw[s].astype(str).str.strip()})
            it.raw = it.raw[(it.raw["asset"] != "") & (it.raw["sector"] != "")]
        else:
            w = next(norm[c] for c in norm if c in _WEIGHT)
            v = to_number(raw[w].astype(str).str.replace("%", "", regex=False))
            it.raw = pd.DataFrame({"asset": raw[a].astype(str).str.strip().str.upper(), "weight": v})
            it.raw = it.raw[it.raw["weight"] > 0]
            it.entity = Path(name).stem
    return it


def parse_any(name: str, data: bytes, kind: str | None = None, progress=None) -> list[Item]:
    """ถอดไฟล์หนึ่งไฟล์ คืนรายการ Item (zip รวมหลายไฟล์ให้หลายรายการ)  ข้อผิดพลาดอยู่ใน Item.error ไม่ throw"""
    kind = kind or detect(name, data)
    if kind == "zip_bundle":
        out = []
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for info in z.infolist():
                base = info.filename.rsplit("/", 1)[-1]
                if info.is_dir() or base.startswith((".", "__MACOSX")) or "__MACOSX/" in info.filename:
                    continue
                out += parse_any(f"{name}/{info.filename}", z.read(info), progress=progress)
        return out
    try:
        if kind == "13f_single":
            it = _from_13f(name, data)
        elif kind == "13f_zip":
            from .edgar_bulk import parse_dataset_zip

            it = Item(name, kind, raw=parse_dataset_zip(io.BytesIO(data), "_"))
            if it.raw.empty:
                it.error = "ถอดแล้วไม่ได้รายการถือครอง"
        elif kind in ("10k", "561"):
            it = _from_text(name, data, kind, progress)
        elif kind in ("baskets_csv", "prices_csv", "sectors_csv", "benchmark_csv"):
            it = _from_csv(name, data, kind)
        else:
            it = Item(name, "unknown", error="ไม่รู้จักชนิดไฟล์นี้")
    except zipfile.BadZipFile:
        it = Item(name, kind, error="ไฟล์ zip เสียหรือไม่ใช่ zip")
    except (ValueError, KeyError, StopIteration, UnicodeDecodeError) as e:
        it = Item(name, kind, error=str(e) or type(e).__name__)
    it.market = it.market or DEFAULT_MARKET.get(it.kind, "")
    return [it]


def finalize(it: Item) -> pd.DataFrame | pd.Series:
    """ตารางพร้อมบันทึก โดยใช้ชื่อ/งวด/คลังที่ผู้ใช้แก้แล้ว"""
    from ..corpus import normalize_holdings
    from .csvio import iso_period

    if it.kind == "13f_single":
        from .sec_13f import to_holdings

        meta, raw = it.raw
        return to_holdings({**meta, "holder": it.entity.strip().upper(), "period": iso_period(pd.Series([it.period]))[0]},
                           raw, it.market)
    if it.kind in ("13f_zip", "baskets_csv"):
        return normalize_holdings(it.raw, it.market)
    if it.kind in ("10k", "561"):
        meta, sections = it.raw
        period = iso_period(pd.Series([it.period]))[0]
        if it.kind == "10k":
            from .sec_10k import to_docs
        else:
            from .thai_561 import to_docs
        return to_docs({**meta, "period": period, "year": period}, sections, it.market, entity=it.entity.strip().upper())
    if it.kind == "benchmark_csv":
        return it.raw.groupby("asset")["weight"].sum()
    return it.raw


def _amendment_order(it: Item) -> tuple:
    """บันทึกต้นฉบับก่อน แล้วใช้ฉบับแก้ไขตามลำดับการยื่น ไม่อิงลำดับการอัปโหลด"""
    if it.kind != "13f_single" or not it.ready:
        return ()
    meta, _ = it.raw
    if not meta["amendment"] and meta["form"] != "13F-HR/A":
        return ()
    return meta["filed"], meta.get("amendment_no", 0), meta.get("accepted", "")


def save_items(items: list[Item], store) -> list[str]:
    """บันทึกทุกรายการที่พร้อม คืนข้อความสรุปทีละรายการ"""
    log = []
    for it in sorted(items, key=_amendment_order):
        if not it.ready:
            log.append(f"ข้าม {it.name}: {it.error or 'ต้องกรอก ' + ', '.join(it.needs)}")
            continue
        t = finalize(it)
        if it.target == "holdings":
            n = store.add_holdings(t, mode=it.mode)
            log.append(f"{it.name}: {n:,} ตะกร้า → คลัง {it.market}")
        elif it.target == "docs":
            n = store.add_docs(t)
            log.append(f"{it.name}: {len(t)} หัวข้อ → คลังเอกสาร {it.market}")
        elif it.target == "prices":
            n = store.add_prices(it.market, t)
            log.append(f"{it.name}: ราคา {n:,} สินทรัพย์ → คลังราคา {it.market}")
        elif it.target == "sectors":
            store.save_sectors(t)
            log.append(f"{it.name}: sector {len(t):,} สินทรัพย์")
        elif it.target == "benchmark":
            store.save_benchmark(it.entity, t)
            log.append(f"{it.name}: ดัชนี {it.entity} ({len(t):,} สินทรัพย์)")
    return log


def iter_files(path: Path):
    files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
    for p in files:
        if not p.name.startswith("."):
            yield p


def main(argv=None) -> int:
    from ..store import Store

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--baskets-market", default=DEFAULT_MARKET["baskets_csv"])
    ap.add_argument("--prices-market", default=DEFAULT_MARKET["prices_csv"])
    ap.add_argument("--data-dir")
    ap.add_argument("--dry-run", action="store_true", help="ถอดอย่างเดียว ไม่บันทึก")
    a = ap.parse_args(argv)
    files = list(iter_files(Path(a.path)))
    store = None if a.dry_run else Store(a.data_dir)
    skipped = []
    amendments = []
    for i, p in enumerate(files, 1):
        for it in parse_any(p.name, p.read_bytes()):
            if it.kind == "baskets_csv":
                it.market = a.baskets_market
            elif it.kind == "prices_csv":
                it.market = a.prices_market
            s = it.summary()
            print(f"[{i}/{len(files)}] {s['ไฟล์']} · {s['ชนิด']} · {s['ผู้ถือ/บริษัท']} {s['งวด']} · {s['ขนาด']}"
                  + (f" · {s['หมายเหตุ']}" if s["หมายเหตุ"] else ""))
            if not it.ready:
                skipped.append(f"{p}: {it.error or 'หา ' + ', '.join(it.needs) + ' ไม่เจอ'}")
            elif store is not None:
                # เก็บรอเฉพาะฉบับแก้ไข ต้นฉบับอาจอยู่ในไฟล์ถัดไป
                if _amendment_order(it):
                    amendments.append(it)
                else:
                    save_items([it], store)
    if amendments:
        save_items(amendments, store)
    print(f"\nเสร็จ {len(files):,} ไฟล์ · ข้าม {len(skipped):,}")
    for s in skipped:
        print("  ข้าม", s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
