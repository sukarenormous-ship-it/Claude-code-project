"""ที่เก็บข้อมูลในเครื่อง: ตารางถือครองเป็น parquet, โมเดลเป็นโฟลเดอร์ (เวกเตอร์ + meta.json)"""
from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path

import pandas as pd
from gensim.models import KeyedVectors

from .corpus import HOLDING_COLS

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "data"


def _safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("_") or "x"


class Store:
    def __init__(self, data_dir: str | os.PathLike | None = None):
        self.root = Path(data_dir or os.environ.get("F2V_DATA_DIR") or DEFAULT_DIR)
        (self.root / "holdings").mkdir(parents=True, exist_ok=True)
        (self.root / "models").mkdir(parents=True, exist_ok=True)

    # ---- holdings -------------------------------------------------------
    def _hpath(self, market: str) -> Path:
        return self.root / "holdings" / f"{_safe(market)}.parquet"

    def markets(self) -> list[str]:
        return sorted(p.stem for p in (self.root / "holdings").glob("*.parquet"))

    def load_holdings(self, market: str) -> pd.DataFrame:
        p = self._hpath(market)
        if not p.exists():
            return pd.DataFrame(columns=HOLDING_COLS)
        return pd.read_parquet(p)

    def add_holdings(self, df: pd.DataFrame) -> int:
        """เพิ่มเข้าคลัง ตะกร้า (holder, period) ที่มีอยู่แล้วจะถูกแทนที่ คืนจำนวนตะกร้าที่เพิ่ม"""
        n = 0
        for market, part in df.groupby("market"):
            old = self.load_holdings(market)
            if len(old):
                new_keys = part[["holder", "period"]].drop_duplicates()
                old = old.merge(new_keys, on=["holder", "period"], how="left", indicator=True)
                old = old[old["_merge"] == "left_only"].drop(columns="_merge")
            merged = pd.concat([old, part[HOLDING_COLS]], ignore_index=True)
            merged.to_parquet(self._hpath(market), index=False)
            n += part[["holder", "period"]].drop_duplicates().shape[0]
        return n

    def delete_market(self, market: str) -> None:
        self._hpath(market).unlink(missing_ok=True)

    # ---- ไฟล์ที่ดึงจาก SEC -----------------------------------------------
    @property
    def sec_cache_dir(self) -> Path:
        return self.root / "sec_cache"

    @property
    def filings_dir(self) -> Path:
        return self.root / "filings"

    @property
    def downloads_dir(self) -> Path:
        return self.root / "downloads"

    def log_fetch(self, record: dict) -> None:
        """บันทึกว่าดึงอะไรไปแล้ว (หนึ่งบรรทัด JSON ต่อรายการ) ให้บอตข้ามของที่มีอยู่"""
        record = {**record, "fetched_at": time.strftime("%Y-%m-%d %H:%M:%S")}
        with open(self.root / "sec_log.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

    def fetch_log(self) -> pd.DataFrame:
        p = self.root / "sec_log.jsonl"
        if not p.exists():
            return pd.DataFrame(columns=["kind", "accession"])
        rows = [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]
        return pd.DataFrame(rows).drop_duplicates(["kind", "accession"], keep="last").reset_index(drop=True)

    def fetched(self, kind: str) -> set[str]:
        log = self.fetch_log()
        return set(log.loc[log["kind"] == kind, "accession"]) if len(log) else set()

    # ---- Item ที่แยกจาก 10-K ---------------------------------------------
    ITEM_COLS = ["cik", "company", "form", "accession", "filed", "period", "item", "title", "chars", "ref", "text"]

    @property
    def _items_path(self) -> Path:
        return self.filings_dir / "items.parquet"

    def load_items(self, with_text: bool = True) -> pd.DataFrame:
        if not self._items_path.exists():
            return pd.DataFrame(columns=self.ITEM_COLS)
        cols = None if with_text else [c for c in self.ITEM_COLS if c != "text"]
        return pd.read_parquet(self._items_path, columns=cols)

    def save_items(self, meta: dict, sections: list[dict]) -> int:
        """แทนที่ Item ทั้งหมดของ filing (accession) นี้ด้วยชุดใหม่ คืนจำนวน Item"""
        old = self.load_items()
        old = old[old["accession"] != meta["accession"]]
        new = pd.DataFrame([{**{k: meta.get(k, "") for k in ("cik", "company", "form", "accession", "filed", "period")},
                             **{k: s[k] for k in ("item", "title", "chars", "ref", "text")}} for s in sections],
                           columns=self.ITEM_COLS)
        out = pd.concat([old, new], ignore_index=True) if len(old) else new
        self.filings_dir.mkdir(parents=True, exist_ok=True)
        out.astype({"cik": "int64", "chars": "int64", "ref": "bool"}).to_parquet(self._items_path, index=False)
        return len(new)

    # ---- models ---------------------------------------------------------
    def save_model(self, name: str, kv: KeyedVectors, meta: dict) -> Path:
        d = self.root / "models" / _safe(name)
        d.mkdir(parents=True, exist_ok=True)
        kv.save(str(d / "vectors.kv"))
        meta = {**meta, "name": _safe(name), "saved_at": time.strftime("%Y-%m-%d %H:%M:%S")}
        (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        return d

    def list_models(self) -> list[dict]:
        out = []
        for m in sorted((self.root / "models").glob("*/meta.json")):
            out.append(json.loads(m.read_text(encoding="utf-8")))
        return out

    def load_model(self, name: str) -> KeyedVectors:
        return KeyedVectors.load(str(self.root / "models" / _safe(name) / "vectors.kv"))
