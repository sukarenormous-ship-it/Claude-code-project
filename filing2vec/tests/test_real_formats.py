"""เทสต์กันถดถอยจากการลองกับข้อมูลจริง — แต่ละข้อจำลองรูปแบบที่เคยทำให้ผลผิด ด้วยข้อมูลขนาดเล็ก"""
import numpy as np
import pandas as pd

from core import embed
from core.corpus import normalize_holdings
from core.ingest import crypto_fetch


def _weak_holdings(seed: int, n_funds: int = 300, n_sec: int = 6, per: int = 15, strength: float = 3.0) -> pd.DataFrame:
    """กองทุนเอียงเข้ากลุ่มเพียงเล็กน้อย สินทรัพย์น้อย — แบบเดียวกับราคา crypto จริงที่สัญญาณอ่อน"""
    rng = np.random.default_rng(seed)
    n = n_sec * per
    sec = np.repeat(np.arange(n_sec), per)
    rows = []
    for f in range(n_funds):
        tilt = 1 + strength * rng.dirichlet(np.full(n_sec, 0.5))
        w = tilt[sec] * rng.lognormal(0, 0.5, n)
        pick = rng.choice(n, size=int(rng.integers(10, 30)), replace=False, p=w / w.sum())
        rows += [{"holder": f"F{f}", "period": "2025-12-31", "asset": f"S{sec[a]}_{a:03d}", "label": "",
                  "value": float(w[a])} for a in pick]
    return normalize_holdings(pd.DataFrame(rows), "weak")


def _same_group_rate(kv, k: int = 5) -> float:
    hits = [sum(n[:2] == a[:2] for n, _ in kv.most_similar(a, topn=k)) for a in kv.index_to_key]
    return float(np.mean(hits)) / k


def test_weak_signal_small_universe_still_recovers_groups():
    """ราคา crypto จริง: เวกเตอร์ input อย่างเดียวให้เพื่อนบ้านไม่ต่างจากสุ่ม (0.15–0.19 ในข้อมูลนี้ สุ่ม = 0.16)
    ทั้งที่ตะกร้ามีสัญญาณอยู่  เวกเตอร์ input + context ต้องดึงกลุ่มกลับมาได้ (0.36–0.38)"""
    for seed in (0, 1):
        kv = embed.train_asset2vec(_weak_holdings(seed), dim=64, epochs=20, min_holders=5, weighting="equal",
                                   workers=1, seed=seed)
        assert _same_group_rate(kv) > 0.28


def test_asset_vectors_have_no_common_direction():
    kv = embed.train_asset2vec(_weak_holdings(2), dim=32, epochs=5, weighting="equal", workers=1)
    assert np.abs(kv.vectors.mean(axis=0)).max() < 1e-4
    u = kv.vectors / np.linalg.norm(kv.vectors, axis=1, keepdims=True)
    assert abs(float((u @ u.T)[np.triu_indices(len(u), 1)].mean())) < 0.1


def test_crypto_candidates_keep_real_coins_ending_like_leveraged_tokens():
    tickers = [{"symbol": s + "USDT", "quoteVolume": str(v)} for s, v in
               [("BTC", 900), ("ETH", 800), ("USDC", 700), ("BTCUP", 600), ("ETHDOWN", 500), ("SYRUP", 400),
                ("JUP", 300), ("WBTC", 200), ("DEAD", 0)]]
    tickers.append({"symbol": "ETHBTC", "quoteVolume": "9999"})   # ไม่ใช่คู่ USDT
    assert crypto_fetch.top_symbols(10, tickers) == ["BTC", "ETH", "SYRUP", "JUP"]
    assert crypto_fetch.top_symbols(2, tickers) == ["BTC", "ETH"]


def test_klines_to_frame_and_empty_result():
    day = 86_400_000
    k = [[1_700_000_000_000 // day * day + i * day, "1", "2", "0.5", str(10 + i), "0"] for i in range(3)]
    k.append([k[-1][0] + day, "1", "2", "0.5", "0", "0"])          # ราคา 0 = ไม่มีการซื้อขาย ต้องตัด
    t = crypto_fetch.klines_to_frame("BTC", k)
    assert t["close"].tolist() == [10.0, 11.0, 12.0] and t["date"].is_monotonic_increasing
    assert t["date"].dt.hour.eq(0).all() and set(t["asset"]) == {"BTC"}
    empty = crypto_fetch.klines_to_frame("NEW", [])
    assert empty.empty and str(empty["date"].dtype).startswith("datetime")
    both = pd.concat([t, empty], ignore_index=True)
    assert both["date"].dt.strftime("%Y-%m-%d").iloc[0] == "2023-11-14"   # เคยพังตอนเขียน CSV เมื่อมีเหรียญที่ว่าง


def test_fetch_prices_reports_failures(monkeypatch):
    day = 86_400_000

    def fake(path, params=None, **_):
        if params["symbol"] == "GONEUSDT":
            return []
        return [[params["startTime"] + i * day, "1", "1", "1", "5", "0"] for i in range(3)]

    monkeypatch.setattr(crypto_fetch, "_get", fake)
    df, failed = crypto_fetch.fetch_prices(["btc", "GONE"], days=3)
    assert failed == ["GONE"] and set(df["asset"]) == {"BTC"} and len(df) == 3


# ---------- 13F: หน่วยของมูลค่า (พันดอลลาร์ก่อน 3 ม.ค. 2023 ดอลลาร์หลังจากนั้น) ----------

def _zip13f(sub: str, cov: str, info: str):
    import io
    import zipfile
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("SUBMISSION.tsv", "ACCESSION_NUMBER\tFILING_DATE\tSUBMISSIONTYPE\tCIK\tPERIODOFREPORT\n" + sub)
        z.writestr("COVERPAGE.tsv", "ACCESSION_NUMBER\tFILINGMANAGER_NAME\tAMENDMENTTYPE\n" + cov)
        z.writestr("INFOTABLE.tsv", "ACCESSION_NUMBER\tNAMEOFISSUER\tCUSIP\tVALUE\tPUTCALL\n" + info)
    buf.seek(0)
    return buf


def test_13f_zip_values_are_dollars_on_both_sides_of_2023_change():
    from core.ingest.edgar_bulk import parse_dataset_zip
    sub = ("OLD\t14-NOV-2022\t13F-HR\t1\t30-SEP-2022\n"      # ยื่นก่อนวันเปลี่ยน: พันดอลลาร์
           "NEW\t14-FEB-2023\t13F-HR\t1\t31-DEC-2022\n"      # ยื่นหลังวันเปลี่ยน: ดอลลาร์
           "LATE\t10-MAR-2023\t13F-HR/A\t2\t30-SEP-2022\n"   # แก้งวดเก่าแต่ยื่นหลังวันเปลี่ยน: ดอลลาร์
           "NODATE\t\t13F-HR\t3\t30-JUN-2022\n")             # ไม่มีวันยื่น: เดาจากงวด
    cov = "OLD\tAlpha\t\nNEW\tAlpha\t\nLATE\tBeta\tRESTATEMENT\nNODATE\tGamma\t\n"
    info = ("OLD\tAPPLE\t037833100\t150\t\nNEW\tAPPLE\t037833100\t150000\t\n"
            "LATE\tAPPLE\t037833100\t70000\t\nNODATE\tAPPLE\t037833100\t\"2,5\"\t\n".replace('"2,5"', "25"))
    df = parse_dataset_zip(_zip13f(sub, cov, info)).set_index(["holder", "period"])["value"]
    assert df[("ALPHA", "2022-09-30")] == 150_000 and df[("ALPHA", "2022-12-31")] == 150_000
    assert df[("BETA", "2022-09-30")] == 70_000 and df[("GAMMA", "2022-06-30")] == 25_000


def test_13f_single_filing_value_units():
    from core.ingest.sec_13f import parse_13f, to_holdings, value_scale
    info = ('<informationTable xmlns="http://www.sec.gov/edgar/document/thirteenf/informationtable">'
            "<infoTable><nameOfIssuer>APPLE INC</nameOfIssuer><cusip>037833100</cusip><value>1,500</value></infoTable>"
            "</informationTable>")
    primary = ('<edgarSubmission xmlns="http://www.sec.gov/edgar/thirteenffiler"><headerData><filerInfo>'
               "<periodOfReport>{p}</periodOfReport></filerInfo></headerData><formData><coverPage><filingManager>"
               "<name>Example LP</name></filingManager></coverPage><signatureBlock><signatureDate>{s}</signatureDate>"
               "</signatureBlock></formData></edgarSubmission>")
    full = "<SEC-HEADER>\nFILED AS OF DATE:\t\t{f}\n</SEC-HEADER>\n<XML>\n{a}\n</XML>\n<XML>\n" + info + "\n</XML>"
    meta, df = parse_13f(full.format(f="20221114", a=primary.format(p="09-30-2022", s="11-10-2022")))
    assert meta["filed"] == "2022-11-14" and meta["value_scale"] == 1000 and df["value"].tolist() == [1_500_000]
    meta, df = parse_13f(full.format(f="20230214", a=primary.format(p="12-31-2022", s="02-13-2023")))
    assert meta["value_scale"] == 1 and df["value"].tolist() == [1500]
    # ไม่มีส่วนหัวของ SEC: ใช้วันลงนาม
    meta, df = parse_13f("<XML>" + primary.format(p="06-30-2021", s="08-12-2021") + "</XML><XML>" + info + "</XML>")
    assert meta["filed"] == "2021-08-12" and df["value"].tolist() == [1_500_000]
    # information table อย่างเดียว ไม่รู้ทั้งวันยื่นและงวด: ไม่แปลง
    meta, df = parse_13f(info)
    assert meta["value_scale"] == 1 and df["value"].tolist() == [1500]
    assert (value_scale("", "2022-09-30"), value_scale("", "2022-12-31"), value_scale("2023-01-03")) == (1000, 1, 1)
    # ผู้ใช้กรอกงวดเองภายหลัง: งวดเก่าต้องกลายเป็นดอลลาร์ งวดใหม่คงเดิม
    old = to_holdings({**meta, "holder": "X", "period": "2021-06-30"}, df)
    new = to_holdings({**meta, "holder": "X", "period": "2024-06-30"}, df)
    assert old["value"].tolist() == [1_500_000] and new["value"].tolist() == [1500]
