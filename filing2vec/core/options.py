"""ตัวเลือกการฝึกทั้งหมด: ค่าเริ่มต้นตามชนิดโมเดล และชุดสำเร็จ (preset)

ชนิดโมเดล (kind)
  basket      ตะกร้าถือครอง (13F, พอร์ตกองทุน, wallet)
  comovement  ตะกร้าเคลื่อนไหวร่วมที่สร้างจากราคา (crypto, หุ้นไทย)
  text        ข้อความรายงานประจำปี (10-K, 56-1)
ค่าที่ใช้จริงทุกตัวถูกบันทึกใน meta ของโมเดล
"""
from __future__ import annotations

KINDS = {"basket": "ตะกร้าถือครอง", "comovement": "เคลื่อนไหวร่วมจากราคา", "text": "ข้อความรายงาน"}

DEFAULTS = {
    "basket": {
        # คัดข้อมูล
        "min_size": 10, "max_size": 1000, "min_value": 0.0, "equity_only": True, "min_holders": 5,
        # การถ่วงน้ำหนัก
        "weighting": "active", "alpha": 0.5, "benchmark": "exclude_large",
        # โมเดล
        "dim": 64, "epochs": 30, "max_len": 40, "window": 0, "negative": 10, "sample": 0.0, "seed": 0, "runs": 1,
    },
    "comovement": {
        "top_frac": 0.1, "horizon": 1, "demean": True, "beta_adjust": True, "vol_scale": True, "winsor": 5.0,
        "min_obs": 60, "min_assets": 20, "period": "year",
        "min_holders": 5, "weighting": "weight", "alpha": 0.5,
        "dim": 32, "epochs": 20, "max_len": 40, "window": 0, "negative": 10, "sample": 0.0, "seed": 0, "runs": 1,
    },
    "text": {
        "sections": ["item1", "item1a", "item7", "business", "risk", "mda", "full"],
        "min_count": 5, "stopwords": False, "phrases": True, "phrase_threshold": 0.6,
        "window": 5, "dim": 100, "epochs": 10, "negative": 10, "sample": 1e-3, "doc_weighting": "tfidf", "seed": 0,
    },
}

PRESETS = {
    "13F มาตรฐาน": ("basket", {}),
    "ไทย ข้อมูลน้อย": ("basket", {"min_size": 3, "max_size": 0, "min_holders": 2, "equity_only": False,
                                  "benchmark": "all", "dim": 32, "epochs": 60, "runs": 3}),
    "crypto co-movement": ("comovement", {"top_frac": 0.2, "min_assets": 10, "period": "year", "runs": 3}),
    "รายงานประจำปี มาตรฐาน": ("text", {}),
}

# ตัวเลือกพื้นฐาน (แสดงตลอด) — ที่เหลืออยู่ในส่วนขั้นสูง
BASIC = {
    "basket": ["max_size", "min_holders", "weighting", "benchmark", "runs"],
    "comovement": ["top_frac", "horizon", "period", "runs"],
    "text": ["sections", "min_count", "stopwords", "phrases"],
}


def resolve(kind: str, overrides: dict | None = None) -> dict:
    """ค่าเริ่มต้นของชนิดนั้น ทับด้วย overrides (เก็บเฉพาะคีย์ที่รู้จัก)"""
    if kind not in DEFAULTS:
        raise ValueError(f"ไม่รู้จักชนิดโมเดล {kind}")
    base = dict(DEFAULTS[kind])
    base.update({k: v for k, v in (overrides or {}).items() if k in base})
    return base


def preset(name: str, user_presets: dict | None = None) -> tuple[str, dict]:
    """คืน (kind, ตัวเลือกครบทุกคีย์) ของชุดสำเร็จหรือชุดที่ผู้ใช้บันทึกไว้"""
    if name in PRESETS:
        kind, over = PRESETS[name]
    else:
        p = (user_presets or {})[name]
        kind, over = p["kind"], p["options"]
    return kind, resolve(kind, over)
