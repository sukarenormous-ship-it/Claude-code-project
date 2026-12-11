"""ที่เก็บข้อมูลในเครื่อง: ตารางถือครองเป็น parquet, โมเดลเป็นโฟลเดอร์ (เวกเตอร์ + meta.json)"""
from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path

import pandas as pd
from gensim.models import KeyedVectors

from .corpus import HOLDING_COLS, OPTIONAL_COLS

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "data"


def _safe(name: str) -> str:
    """ชื่อไฟล์/โฟลเดอร์ที่ปลอดภัย  เก็บอักษรไทยและอักษรอื่นของ Unicode ไว้ (เดิมกลายเป็น x และทับกัน)"""
    s = re.sub(r'[\s\\/:*?"<>|\x00-\x1f]+', "_", name.strip()).strip("._")
    if not s:
        raise ValueError("ชื่อว่างหรือมีแต่สัญลักษณ์")
    return s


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

    def add_holdings(self, df: pd.DataFrame, mode: str = "replace") -> int:
        """เพิ่มเข้าคลัง คืนจำนวนตะกร้าที่เพิ่ม

        mode="replace"  ตะกร้า (holder, period) ที่มีอยู่แล้วถูกแทนที่ทั้งตะกร้า (รายงานฉบับเต็ม)
        mode="merge"    เติมแถวเข้าตะกร้าเดิม (เช่น 13F ฉบับแก้ไขแบบ NEW HOLDINGS) สินทรัพย์ซ้ำใช้ค่าใหม่
        """
        if mode not in ("replace", "merge"):
            raise ValueError("mode ต้องเป็น replace หรือ merge")
        n = 0
        for market, part in df.groupby("market"):
            old = self.load_holdings(market)
            if len(old) and mode == "merge":
                keys = part[["holder", "period", "asset"]].drop_duplicates()
                old = old.merge(keys, on=["holder", "period", "asset"], how="left", indicator=True)
                old = old[old["_merge"] == "left_only"].drop(columns="_merge")
            elif len(old):
                new_keys = part[["holder", "period"]].drop_duplicates()
                old = old.merge(new_keys, on=["holder", "period"], how="left", indicator=True)
                old = old[old["_merge"] == "left_only"].drop(columns="_merge")
            cols = HOLDING_COLS + [c for c in OPTIONAL_COLS if c in part or c in old]
            merged = pd.concat([old, part], ignore_index=True).reindex(columns=cols)
            merged.to_parquet(self._hpath(market), index=False)
            n += part[["holder", "period"]].drop_duplicates().shape[0]
        return n

    def delete_market(self, market: str) -> None:
        self._hpath(market).unlink(missing_ok=True)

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

    def load_extra(self, name: str, key: str) -> pd.DataFrame | None:
        p = self.root / "models" / _safe(name) / f"{_safe(key)}.parquet"
        return pd.read_parquet(p) if p.exists() else None

    def load_bench(self, name: str) -> pd.Series | None:
        t = self.load_extra(name, "bench")
        return None if t is None else t.set_index("key")["value"]

    def delete_model(self, name: str) -> None:
        import shutil

        shutil.rmtree(self.root / "models" / _safe(name), ignore_errors=True)
