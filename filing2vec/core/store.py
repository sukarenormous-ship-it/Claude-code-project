"""ที่เก็บข้อมูลในเครื่อง: ตารางถือครองเป็น parquet, โมเดลเป็นโฟลเดอร์ (เวกเตอร์ + meta.json)"""
from __future__ import annotations

import json
import os
import re
from datetime import datetime
from pathlib import Path

import pandas as pd
from gensim.models import KeyedVectors

from .corpus import HOLDING_COLS, OPTIONAL_COLS, TEXT_COLS

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "data"


def _safe(name: str) -> str:
    """ชื่อไฟล์/โฟลเดอร์ที่ปลอดภัย  เก็บอักษรไทยและอักษรอื่นของ Unicode ไว้ (เดิมกลายเป็น x และทับกัน)"""
    s = re.sub(r'[\s\\/:*?"<>|\x00-\x1f]+', "_", name.strip()).strip("._")
    if not s:
        raise ValueError("ชื่อว่างหรือมีแต่สัญลักษณ์")
    return s


_CIK_TAG = re.compile(r" \[CIK \d+\]$")


def _unify_holders(old: pd.DataFrame, new: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """ผู้ถือที่มี CIK เดียวกันใช้ชื่อเดียวกันทุกงวด (ชื่อในฉบับล่าสุด)  ไม่งั้นกองทุนที่เปลี่ยนชื่อจะกลายเป็นคนละราย
    คนละ CIK ที่ชื่อซ้ำกันต่อท้ายด้วย [CIK n]"""
    if "cik" not in new:
        return old, new
    cols = ["cik", "holder", "period", "filed"]
    seen = pd.concat([d.reindex(columns=cols)[cols].drop_duplicates() for d in (old, new)], ignore_index=True)
    seen = seen.astype(object).fillna("").astype(str)
    seen = seen[seen["cik"] != ""].sort_values(["period", "filed"], kind="stable")
    if seen.empty:
        return old, new
    name = seen.groupby("cik")["holder"].last().str.replace(_CIK_TAG, "", regex=True)
    dup = name.duplicated(keep=False)
    name = pd.Series([f"{n} [CIK {c}]" if d else n for c, n, d in zip(name.index, name, dup)], index=name.index, dtype=str)
    out = []
    for d in (old, new):
        if "cik" in d and len(d):
            d = d.assign(holder=d["cik"].map(name).fillna(d["holder"]))
        out.append(d)
    return out[0], out[1]


def _drop_outdated(old: pd.DataFrame, new: pd.DataFrame) -> pd.DataFrame:
    """ตัดตะกร้าใหม่ที่ยื่นก่อนฉบับที่มีอยู่ในคลัง"""
    if "filed" not in old or "filed" not in new:
        return new
    keys = ["holder", "period"]
    have = old[old["filed"].fillna("") != ""].groupby(keys)["filed"].max().rename("have").reset_index()
    t = new[keys + ["filed"]].drop_duplicates().groupby(keys)["filed"].max().rename("got").reset_index().merge(have, on=keys)
    stale = t.loc[(t["got"] != "") & (t["got"] < t["have"]), keys]
    if stale.empty:
        return new
    m = new.merge(stale, on=keys, how="left", indicator=True)
    return m[m["_merge"] == "left_only"].drop(columns="_merge")


class Store:
    def __init__(self, data_dir: str | os.PathLike | None = None):
        self.root = Path(data_dir or os.environ.get("F2V_DATA_DIR") or DEFAULT_DIR)
        for d in ("holdings", "models", "docs", "prices", "benchmarks", "ref"):
            (self.root / d).mkdir(parents=True, exist_ok=True)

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

    def add_holdings(self, df: pd.DataFrame, mode: str = "replace") -> int:
        """เพิ่มเข้าคลัง คืนจำนวนตะกร้าที่เพิ่ม

        mode="replace"  ตะกร้า (holder, period) ที่มีอยู่แล้วถูกแทนที่ทั้งตะกร้า (รายงานฉบับเต็ม)
                        ยกเว้นตะกร้าเดิมมาจากฉบับที่ยื่นทีหลัง (นำเข้าไฟล์เก่าย้อนหลังต้องไม่ทับฉบับแก้ไข)
        mode="merge"    เติมแถวเข้าตะกร้าเดิม (เช่น 13F ฉบับแก้ไขแบบ NEW HOLDINGS) สินทรัพย์ซ้ำใช้ค่าใหม่
        """
        if mode not in ("replace", "merge"):
            raise ValueError("mode ต้องเป็น replace หรือ merge")
        n = 0
        for market, part in df.groupby("market"):
            old, part = _unify_holders(self.load_holdings(market), part)
            if mode == "merge" and "filed" in part:
                # วันที่ยื่นของตะกร้า = ของฉบับหลัก ไม่ใช่ของฉบับเพิ่มรายการ
                # ไม่งั้นต้นฉบับที่นำเข้าทีหลังจะถูกมองว่าเก่ากว่าและถูกทิ้ง
                base = old.groupby(["holder", "period"])["filed"].max().to_dict() if "filed" in old and len(old) else {}
                part = part.assign(filed=[base.get(k, "") for k in zip(part["holder"], part["period"])])
            if len(old) and mode == "merge":
                keys = part[["holder", "period", "asset"]].drop_duplicates()
                old = old.merge(keys, on=["holder", "period", "asset"], how="left", indicator=True)
                old = old[old["_merge"] == "left_only"].drop(columns="_merge")
            elif len(old):
                part = _drop_outdated(old, part)
                new_keys = part[["holder", "period"]].drop_duplicates()
                old = old.merge(new_keys, on=["holder", "period"], how="left", indicator=True)
                old = old[old["_merge"] == "left_only"].drop(columns="_merge")
            cols = HOLDING_COLS + [c for c in OPTIONAL_COLS if c in part or c in old]
            merged = pd.concat([old, part], ignore_index=True).reindex(columns=cols)
            for c in TEXT_COLS:
                if c in merged:
                    merged[c] = merged[c].fillna("")
            merged.to_parquet(self._hpath(market), index=False)
            n += part[["holder", "period"]].drop_duplicates().shape[0]
        return n

    def delete_market(self, market: str) -> None:
        self._hpath(market).unlink(missing_ok=True)

    # ---- documents (10-K, 56-1) -----------------------------------------
    def _dpath(self, market: str) -> Path:
        return self.root / "docs" / f"{_safe(market)}.parquet"

    def doc_markets(self) -> list[str]:
        return sorted(p.stem for p in (self.root / "docs").glob("*.parquet"))

    def load_docs(self, market: str) -> pd.DataFrame:
        from .text import DOC_COLS

        p = self._dpath(market)
        return pd.read_parquet(p) if p.exists() else pd.DataFrame(columns=DOC_COLS)

    def add_docs(self, df: pd.DataFrame) -> int:
        """เพิ่มเอกสาร (entity, period, section) ที่มีอยู่แล้วถูกแทนที่ คืนจำนวนฉบับ (entity x period) ที่เพิ่ม"""
        from .text import DOC_COLS

        n = 0
        for market, part in df.groupby("market"):
            old = self.load_docs(market)
            merged = pd.concat([old, part[DOC_COLS]], ignore_index=True)
            merged = merged.drop_duplicates(["entity", "period", "section"], keep="last")
            merged.to_parquet(self._dpath(market), index=False)
            n += part[["entity", "period"]].drop_duplicates().shape[0]
        return n

    def delete_docs(self, market: str) -> None:
        self._dpath(market).unlink(missing_ok=True)

    # ---- prices (ใช้สร้างตะกร้า co-movement ตอนฝึก) -----------------------
    def _ppath(self, market: str) -> Path:
        return self.root / "prices" / f"{_safe(market)}.parquet"

    def price_markets(self) -> list[str]:
        return sorted(p.stem for p in (self.root / "prices").glob("*.parquet"))

    def load_prices(self, market: str) -> pd.DataFrame:
        p = self._ppath(market)
        return pd.read_parquet(p) if p.exists() else pd.DataFrame(columns=["date", "asset", "close"])

    def add_prices(self, market: str, df: pd.DataFrame) -> int:
        """รวมราคาใหม่เข้ากับของเดิม (วัน, สินทรัพย์) ซ้ำใช้ค่าใหม่ คืนจำนวนสินทรัพย์ในไฟล์ใหม่"""
        old = self.load_prices(market)
        merged = pd.concat([old, df[["date", "asset", "close"]]], ignore_index=True)
        merged = merged.drop_duplicates(["date", "asset"], keep="last").sort_values(["date", "asset"])
        merged.to_parquet(self._ppath(market), index=False)
        return df["asset"].nunique()

    def delete_prices(self, market: str) -> None:
        self._ppath(market).unlink(missing_ok=True)

    def stamp(self, kind: str, market: str) -> int:
        """เวลาแก้ไขล่าสุดของไฟล์คลัง (ns) ใช้เป็น cache key  kind = holdings / docs / prices"""
        p = {"holdings": self._hpath, "docs": self._dpath, "prices": self._ppath}[kind](market)
        return p.stat().st_mtime_ns if p.exists() else 0

    # ---- benchmarks / sector table / presets ------------------------------
    def save_benchmark(self, name: str, weights: pd.Series) -> None:
        w = weights[weights > 0]
        (w / w.sum()).rename("value").rename_axis("key").reset_index().to_parquet(
            self.root / "benchmarks" / f"{_safe(name)}.parquet", index=False)

    def benchmarks(self) -> list[str]:
        return sorted(p.stem for p in (self.root / "benchmarks").glob("*.parquet"))

    def load_benchmark(self, name: str) -> pd.Series:
        return pd.read_parquet(self.root / "benchmarks" / f"{_safe(name)}.parquet").set_index("key")["value"]

    def delete_benchmark(self, name: str) -> None:
        (self.root / "benchmarks" / f"{_safe(name)}.parquet").unlink(missing_ok=True)

    def clear_sectors(self) -> None:
        (self.root / "ref" / "sectors.parquet").unlink(missing_ok=True)

    def save_sectors(self, df: pd.DataFrame) -> None:
        """ตาราง asset -> sector (รวมกับของเดิม ค่าใหม่ทับค่าเดิม)"""
        old = self.load_sectors()
        t = pd.concat([old, df[["asset", "sector"]]]).drop_duplicates("asset", keep="last")
        t.to_parquet(self.root / "ref" / "sectors.parquet", index=False)

    def load_sectors(self) -> pd.DataFrame:
        p = self.root / "ref" / "sectors.parquet"
        return pd.read_parquet(p) if p.exists() else pd.DataFrame(columns=["asset", "sector"])

    def load_presets(self) -> dict:
        p = self.root / "presets.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

    def save_preset(self, name: str, options: dict) -> None:
        presets = self.load_presets()
        presets[name] = options
        (self.root / "presets.json").write_text(json.dumps(presets, ensure_ascii=False, indent=2), encoding="utf-8")

    def delete_preset(self, name: str) -> None:
        presets = self.load_presets()
        presets.pop(name, None)
        (self.root / "presets.json").write_text(json.dumps(presets, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---- settings (กองทุนที่ติดตาม, ผู้ติดต่อสำหรับ SEC ถ้าผู้ใช้สั่งให้จำ) ---------
    def load_settings(self) -> dict:
        p = self.root / "settings.json"
        try:
            return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        except json.JSONDecodeError:
            return {}

    def save_setting(self, key: str, value) -> None:
        """value = None คือลบค่านั้น"""
        t = self.load_settings()
        t.pop(key, None)
        if value is not None:
            t[key] = value
        p = self.root / "settings.json"
        part = p.with_suffix(".part")
        part.write_text(json.dumps(t, ensure_ascii=False, indent=2), encoding="utf-8")
        part.replace(p)

    # ---- models ---------------------------------------------------------
    def model_exists(self, name: str) -> bool:
        return (self.root / "models" / _safe(name) / "meta.json").exists()

    def save_model(self, name: str, kv: KeyedVectors, meta: dict,
                   extras: dict[str, pd.DataFrame | pd.Series] | None = None) -> Path:
        """extras = ตารางประกอบโมเดล เช่น bench (น้ำหนักตลาด), stability (เพื่อนบ้านของแต่ละ seed)"""
        d = self.root / "models" / _safe(name)
        d.mkdir(parents=True, exist_ok=True)
        kv.save(str(d / "vectors.kv"))
        for p in d.glob("*.parquet"):
            p.unlink()
        for key, t in (extras or {}).items():
            t = t.rename("value").rename_axis("key").reset_index() if isinstance(t, pd.Series) else t
            t.to_parquet(d / f"{_safe(key)}.parquet", index=False)
        meta = {**meta, "name": _safe(name), "saved_at": datetime.now().isoformat(sep=" ", timespec="microseconds")}
        (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        return d

    def list_models(self) -> list[dict]:
        out = []
        for m in sorted((self.root / "models").glob("*/meta.json")):
            out.append(json.loads(m.read_text(encoding="utf-8")))
        return out

    def load_model(self, name: str) -> KeyedVectors:
        return KeyedVectors.load(str(self.root / "models" / _safe(name) / "vectors.kv"))

    def load_extra(self, name: str, key: str) -> pd.DataFrame | None:
        p = self.root / "models" / _safe(name) / f"{_safe(key)}.parquet"
        return pd.read_parquet(p) if p.exists() else None

    def load_bench(self, name: str) -> pd.Series | None:
        t = self.load_extra(name, "bench")
        return None if t is None else t.set_index("key")["value"]

    def delete_model(self, name: str) -> None:
        import shutil

        shutil.rmtree(self.root / "models" / _safe(name), ignore_errors=True)
