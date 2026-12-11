import io
import zipfile

import numpy as np
import pandas as pd
import pytest

from core import analyze, embed
from core.corpus import add_sampling_weights, add_weights, filter_baskets, labels, market_weights
from core.demo import make_demo
from core.ingest.baskets_csv import parse_baskets_csv
from core.ingest.edgar_bulk import parse_dataset_zip
from core.ingest.sec_13f import parse_13f, to_holdings
from core.store import Store

INFO = """<?xml version="1.0"?>
<informationTable xmlns="http://www.sec.gov/edgar/document/thirteenf/informationtable">
 <infoTable><nameOfIssuer>APPLE INC</nameOfIssuer><titleOfClass>COM</titleOfClass><cusip>037833100</cusip>
  <value>3000</value><shrsOrPrnAmt><sshPrnamt>10</sshPrnamt><sshPrnamtType>SH</sshPrnamtType></shrsOrPrnAmt></infoTable>
 <infoTable><nameOfIssuer>APPLE INC</nameOfIssuer><cusip>037833100</cusip><value>1,000</value></infoTable>
 <infoTable><nameOfIssuer>MICROSOFT CORP</nameOfIssuer><cusip>594918104</cusip><value>4000</value></infoTable>
 <infoTable><nameOfIssuer>TESLA INC</nameOfIssuer><cusip>88160R101</cusip><value>9999</value><putCall>Put</putCall></infoTable>
</informationTable>"""

PRIMARY = """<edgarSubmission xmlns="http://www.sec.gov/edgar/thirteenffiler"><headerData><filerInfo>
<periodOfReport>12-31-2024</periodOfReport></filerInfo></headerData><formData><coverPage>
<filingManager><name>Example Capital LP</name></filingManager></coverPage></formData></edgarSubmission>"""


def test_13f_info_table_only():
    meta, df = parse_13f(INFO.encode())
    assert (meta["holder"], meta["period"]) == ("", "")
    assert len(df) == 3  # ตัด put ออก
    h = to_holdings({"holder": "X", "period": "2024-12-31"}, df)
    assert len(h) == 2  # รวม Apple สองแถว
    assert h.set_index("asset").loc["037833100", "value"] == 4000


def test_13f_full_submission():
    txt = f"<SEC-DOCUMENT>\n<DOCUMENT>\n<XML>\n{PRIMARY}\n</XML>\n</DOCUMENT>\n<DOCUMENT>\n<XML>\n{INFO}\n</XML>\n</DOCUMENT>"
    meta, df = parse_13f(txt)
    assert (meta["holder"], meta["period"]) == ("Example Capital LP", "2024-12-31")
    assert len(parse_13f(txt, include_options=True)[1]) == 4


def test_dataset_zip():
    sub = ("ACCESSION_NUMBER\tFILING_DATE\tSUBMISSIONTYPE\tCIK\tPERIODOFREPORT\n"
           "A1\t10-FEB-2025\t13F-HR\t1\t31-DEC-2024\n"
           "A2\t14-FEB-2025\t13F-HR\t1\t31-DEC-2024\n"   # ยื่นซ้ำ: ใช้ฉบับหลัง
           "A3\t20-FEB-2025\t13F-HR/A\t1\t31-DEC-2024\n"  # ฉบับแก้ไข: ไม่ใช้
           "B1\t12-FEB-2025\t13F-HR\t2\t31-DEC-2024\n")
    cov = "ACCESSION_NUMBER\tFILINGMANAGER_NAME\nA1\tAlpha\nA2\tAlpha\nA3\tAlpha\nB1\tBeta\n"
    info = ("ACCESSION_NUMBER\tNAMEOFISSUER\tCUSIP\tVALUE\tPUTCALL\n"
            "A1\tOLD\t000000001\t1\t\nA2\tAPPLE\t037833100\t5\t\nA2\tMSFT\t594918104\t5\tCall\n"
            "A3\tAMEND\t000000002\t7\t\nB1\tAPPLE\t037833100\t9\t\n")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("SUBMISSION.tsv", sub)
        z.writestr("COVERPAGE.tsv", cov)
        z.writestr("INFOTABLE.tsv", info)
    buf.seek(0)
    df = parse_dataset_zip(buf)
    assert sorted(zip(df["holder"], df["asset"], df["value"])) == [
        ("ALPHA", "037833100", 5.0), ("BETA", "037833100", 9.0)]
    assert set(df["period"]) == {"2024-12-31"}


def test_baskets_csv_thai_and_crypto():
    df = parse_baskets_csv("กองทุน,หุ้น,สัดส่วน,งวด\nK-EQ,PTT,12.5%,2025-06\nK-EQ,KBANK,7%,2025-06\n".encode("utf-8-sig"), "th_fund")
    assert list(df["asset"]) == ["PTT", "KBANK"] and df["value"].sum() == 19.5
    df = parse_baskets_csv("wallet,token\nw1,BTC\nw1,ETH\n", "crypto")
    assert list(df["value"]) == [1.0, 1.0] and set(df["period"]) == {""}


def test_store_replaces_same_basket(tmp_path):
    s = Store(tmp_path)
    a = parse_baskets_csv("holder,asset,value,period\nf,A,1,p1\nf,B,1,p1\n", "m")
    b = parse_baskets_csv("holder,asset,value,period\nf,C,1,p1\ng,A,1,p1\n", "m")
    s.add_holdings(a)
    s.add_holdings(b)
    got = s.load_holdings("m")
    assert sorted(zip(got["holder"], got["asset"])) == [("f", "C"), ("g", "A")]
    assert s.markets() == ["m"]


def test_embedding_recovers_planted_sectors(tmp_path):
    df = make_demo(n_funds=300, seed=1)
    kv = embed.train_asset2vec(df, dim=32, epochs=20, min_holders=5, workers=1, seed=1)
    hits = total = 0
    for a in kv.index_to_key:
        for b, _ in kv.most_similar(a, topn=5):
            hits += a[:-2] == b[:-2]
            total += 1
    assert hits / total > 0.8, hits / total  # สุ่มเดาจะได้ราว 0.16

    idx, mat = embed.holder_vectors(df, kv)
    assert len(idx) == len(mat) == df[["holder", "period"]].drop_duplicates().shape[0]
    assert idx["coverage"].between(0.9, 1 + 1e-9).all()  # สินทรัพย์ที่ผู้ถือน้อยถูกตัด
    # พอร์ตของกองทุนเดียวกันในสองงวดควรคล้ายกันมากกว่ากองทุนอื่นโดยเฉลี่ย
    d = analyze.drift(idx, mat, "DEMO FUND 000")
    u = mat / np.linalg.norm(mat, axis=1, keepdims=True)
    assert d["similarity"].iloc[0] > float((u @ u[0]).mean())

    s = Store(tmp_path)
    s.save_model("demo v1", kv, {"market": "demo"})
    assert s.list_models()[0]["name"] == "demo_v1"
    assert len(s.load_model("demo v1")) == len(kv)

    xy = analyze.project_2d(kv.vectors)
    assert xy.shape == (len(kv), 2)
    assert len(set(analyze.cluster(kv.vectors, 6))) == 6
    assert len(analyze.neighbors(kv, "BANK00", 5, labels(df))) == 5


def test_overlap_and_crowding():
    df = parse_baskets_csv("holder,asset,value\na,X,50\na,Y,50\nb,X,25\nb,Z,75\n", "m")
    ov, t = analyze.overlap(df[df.holder == "a"], df[df.holder == "b"])
    assert abs(ov - 0.25) < 1e-9 and t.iloc[0]["asset"] == "X"
    c = analyze.crowding(df).set_index("asset")
    assert c.loc["X", "holders"] == 2 and abs(add_weights(df)["weight"].sum() - 2) < 1e-9


def test_active_tilt_weighting():
    # BIG ถูกทุกคนถือหนัก ๆ; a เอียงไป X, b เอียงไป Y, idx ถือเท่าตลาดพอดี
    df = parse_baskets_csv("holder,asset,value\na,BIG,50\na,X,50\nb,BIG,50\nb,Y,50\n"
                           "idx,BIG,50\nidx,X,25\nidx,Y,25\n", "m")
    t = add_sampling_weights(df, "active").set_index(["holder", "asset"])["sw"]
    assert t["a", "BIG"] == 0 and abs(t["a", "X"] - 0.25) < 1e-9 and t["b", "X" if False else "Y"] > 0
    # idx ไม่มีส่วนเกินตลาดเลย จึงถอยไปใช้น้ำหนักพอร์ต
    assert abs(t["idx", "BIG"] - 0.5) < 1e-9
    assert (add_sampling_weights(df, "equal")["sw"] == 1).all()


def test_all_weightings_train():
    df = make_demo(n_funds=120, seed=2)
    for w in ("active", "weight", "equal"):
        kv = embed.train_asset2vec(df, dim=16, epochs=5, workers=1, weighting=w)
        idx, mat = embed.holder_vectors(df, kv, w)
        assert np.isfinite(mat).all() and len(idx) == 240


def _zip(sub, cov, info):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("SUBMISSION.tsv", sub)
        z.writestr("COVERPAGE.tsv", cov)
        z.writestr("INFOTABLE.tsv", info)
    buf.seek(0)
    return buf


SUB_HDR = "ACCESSION_NUMBER\tFILING_DATE\tSUBMISSIONTYPE\tCIK\tPERIODOFREPORT\n"
COV_HDR = "ACCESSION_NUMBER\tFILINGMANAGER_NAME\tAMENDMENTTYPE\n"
INFO_HDR = "ACCESSION_NUMBER\tNAMEOFISSUER\tCUSIP\tVALUE\tPUTCALL\n"


def test_dataset_zip_quotes_and_bad_bytes():
    sub = SUB_HDR + "A1\t10-FEB-2025\t13F-HR\t1\t31-DEC-2024\n"
    cov = COV_HDR + "A1\t\"FOO\" PARTNERS\t\n"
    info = (INFO_HDR + 'A1\t"ALPHA\t222222222\t100\t\nA1\tMSFT\t594918104\t200\t\n'
            'A1\t"BETA" CO\t333333333\t100\t\nA1\tNA\t444444444\t50\t\n')
    buf = _zip(sub, cov, info.encode("utf-8") + "A1\tNESTL\xc9\t555555555\t10\t\n".encode("latin-1"))
    df = parse_dataset_zip(buf)
    assert sorted(df["asset"]) == ["222222222", "333333333", "444444444", "555555555", "594918104"]
    assert set(df["holder"]) == {'"FOO" PARTNERS'}
    assert df.set_index("asset").loc["444444444", "label"] == "NA"


def test_dataset_zip_amendments_and_name_collisions():
    sub = SUB_HDR + ("A1\t10-FEB-2025\t13F-HR\t1\t31-DEC-2024\n"
                     "A2\t01-MAR-2025\t13F-HR/A\t1\t31-DEC-2024\n"    # restatement: แทนที่ A1
                     "A3\t02-MAR-2025\t13F-HR/A\t1\t31-DEC-2024\n"    # new holdings: เติมเข้า A2
                     "B1\t10-FEB-2025\t13F-HR\t2\t2024-12-31\n"       # วันที่คนละรูปแบบ
                     "C1\t10-FEB-2025\t13F-HR\t3\t31-DEC-2024\n")     # ชื่อซ้ำกับ CIK 2
    cov = COV_HDR + ("A1\tAlpha\t\nA2\tAlpha\tRESTATEMENT\nA3\tAlpha\tNEW HOLDINGS\n"
                     "B1\tSame Name\t\nC1\tSame Name\t\n")
    info = INFO_HDR + ("A1\tOLD\t000000001\t1\t\nA2\tNEW\t000000002\t2\t\nA3\tADD\t000000003\t3\t\n"
                       "B1\tX\t000000004\t4\t\nC1\tY\t000000005\t5\t\n")
    df = parse_dataset_zip(_zip(sub, cov, info))
    got = sorted(zip(df["holder"], df["asset"]))
    assert got == [("ALPHA", "000000002"), ("ALPHA", "000000003"),
                   ("SAME NAME [CIK 2]", "000000004"), ("SAME NAME [CIK 3]", "000000005")]
    assert set(df["period"]) == {"2024-12-31"}


def test_small_corpus_still_learns():
    """ข้อมูลน้อย (60 กองทุน) ต้องยังจับกลุ่มได้ — เดิม sample=1e-4 ทำให้ผลใกล้การสุ่ม"""
    df = make_demo(n_funds=60, seed=4)
    kv = embed.train_asset2vec(df, dim=32, epochs=20, min_holders=3, workers=1, seed=4)
    hits = total = 0
    for a in kv.index_to_key:
        for b, _ in kv.most_similar(a, topn=5):
            hits += a[:-2] == b[:-2]
            total += 1
    assert hits / total > 0.6, hits / total


# ---------------------------------------------------------------- ผลรีวิวรอบ 2

def test_vocab_covers_every_eligible_asset():
    """เดิมคำศัพท์มาจากการสุ่มรอบแรก ตัวที่ไม่ถูกสุ่มรอบนั้นไม่มีเวกเตอร์"""
    rows = []
    for h in range(30):
        rows.append({"holder": f"h{h}", "asset": "BIG", "value": 1000.0})
        for a in range(60):
            rows.append({"holder": f"h{h}", "asset": f"S{a}", "value": 1.0})
    df = parse_baskets_csv(pd.DataFrame(rows).to_csv(index=False), "m")
    kv = embed.train_asset2vec(df, dim=8, epochs=1, max_len=5, alpha=1, weighting="weight", min_holders=1, workers=1)
    assert len(kv) == 61


def test_active_tilt_comparable_across_periods():
    """พอร์ตที่ไม่เปลี่ยนต้องได้เวกเตอร์เดิม แม้จำนวนผู้ถือในแต่ละงวดต่างกัน"""
    df = make_demo(n_funds=120, seed=3, periods=("2025-06-30",))
    same = df[df["holder"] == "DEMO FUND 000"].assign(period="2025-09-30")
    other = df[df["holder"].isin(["DEMO FUND 001", "DEMO FUND 002"])].assign(period="2025-09-30")
    df2 = pd.concat([df, same, other], ignore_index=True)
    kv = embed.train_asset2vec(df, dim=16, epochs=5, workers=1)
    bench = market_weights(df2)
    idx, mat = embed.holder_vectors(df2, kv, "active", bench)
    a = idx.index[(idx.holder == "DEMO FUND 000")].to_numpy()
    u = mat[a] / np.linalg.norm(mat[a], axis=1, keepdims=True)
    assert float(u[0] @ u[1]) > 0.999


def test_market_proportional_basket_falls_back_despite_float_noise():
    """สองพอร์ตที่สัดส่วนเท่าตลาดพอดี: tilt จริงเป็นศูนย์ แต่การลบทศนิยมเหลือเศษราว 1e-16
    เดิมเศษนี้ทำให้ไม่ถอยไปใช้น้ำหนักพอร์ต และกลายเป็นน้ำหนักสุ่มที่ไม่มีความหมาย"""
    base = np.array([26.97867137638703, 4.0973523936194685, 1.6527635528529094, 81.32702392002724,
                     91.27555772777217, 60.663577576717984, 72.94965609839984])
    df = pd.DataFrame({"market": "m", "holder": ["a"] * 7 + ["b"] * 7, "period": "p",
                       "asset": [f"A{i}" for i in range(7)] * 2, "label": "",
                       "value": np.r_[base, base * 5.5362499146542286]})
    t = add_sampling_weights(df, "active")
    assert abs(t.groupby("holder")["sw"].sum() - 1).max() < 1e-9


def test_weights_matter_for_small_baskets():
    df = parse_baskets_csv("holder,asset,value\nh,A,98\nh,B,1\nh,C,1\n", "m")
    s = embed.BasketSentences(df, max_len=3, alpha=1, weighting="weight")
    counts = {"A": 0, "B": 0}
    for _ in range(200):
        for sent in s:
            for a in sent:
                if a in counts:
                    counts[a] += 1
    assert counts["A"] == 200 and counts["B"] < 60


def test_demo_small_universe():
    assert len(make_demo(n_funds=5, per_sector=2)) > 0


def test_csv_thai_excel_encodings_and_separators():
    body = "กองทุน;หุ้น;สัดส่วน;งวด\nกองทุนเอ;ptt;5.5%;31/12/2567\nกองทุนเอ;NA;1,234;31/12/2567\n"
    for enc in ("cp874", "utf-16", "utf-8-sig"):
        df = parse_baskets_csv(body.encode(enc), "th_fund")
        assert sorted(df["asset"]) == ["NA", "PTT"], enc
        assert set(df["period"]) == {"2024-12-31"}
        assert df.set_index("asset").loc["NA", "value"] == 1234


def test_csv_reports_dropped_rows():
    df = parse_baskets_csv("holder,asset,value\nh,A,1\nh,B,abc\n,C,1\n", "m")
    assert list(df["asset"]) == ["A"] and df.attrs["dropped"] == 2


def test_cusip_canonical():
    from core.ingest.sec_13f import canon_cusip
    got = canon_cusip(pd.Series(["37833100", "037833 100", "g5960l103", "000000000", "12"])).tolist()
    assert got == ["037833100", "037833100", "G5960L103", "", ""]


def test_13f_new_holdings_amendment_merges(tmp_path):
    from core.ingest.sec_13f import is_addition
    primary = PRIMARY.replace("<periodOfReport>", "<submissionType>13F-HR/A</submissionType><amendmentType>NEW HOLDINGS"
                              "</amendmentType><periodOfReport>")
    txt = f"<XML>{primary}</XML><XML>{INFO}</XML>"
    meta, raw = parse_13f(txt)
    assert is_addition(meta) and set(raw["asset_class"]) >= {"COM"}
    s = Store(tmp_path)
    s.add_holdings(parse_baskets_csv("holder,asset,value,period\nEXAMPLE CAPITAL LP,X,5,2024-12-31\n", "us_13f"))
    meta["holder"] = meta["holder"].upper()
    s.add_holdings(to_holdings(meta, raw), mode="merge")
    assert sorted(s.load_holdings("us_13f")["asset"]) == ["037833100", "594918104", "X"]


def test_store_unicode_model_names(tmp_path):
    s = Store(tmp_path)
    df = make_demo(n_funds=40)
    kv = embed.train_asset2vec(df, dim=8, epochs=1, workers=1)
    s.save_model("โมเดลไทย", kv, {"market": "demo"}, {"bench": market_weights(df)})
    s.save_model("โมเดลอื่น", kv, {"market": "demo"})
    assert sorted(m["name"] for m in s.list_models()) == ["โมเดลอื่น", "โมเดลไทย"]
    assert s.model_exists("โมเดลไทย") and abs(s.load_bench("โมเดลไทย").sum() - 1) < 1e-9
    with pytest.raises(ValueError):
        s.save_model("///", kv, {})


def test_filter_baskets():
    df = parse_baskets_csv("holder,asset,value\na,X,1\na,Y,1\nb,X,1\nc,X,100\nc,Y,1\nc,Z,1\n", "m")
    assert set(filter_baskets(df, min_size=2)["holder"]) == {"a", "c"}
    assert set(filter_baskets(df, max_size=2)["holder"]) == {"a", "b"}
    assert set(filter_baskets(df, min_value=50)["holder"]) == {"c"}
    eq = df.assign(asset_class=["COM", "PUT", "COM", "CL A", "NOTE 2.5% 2030", ""])
    assert len(filter_baskets(eq, equity_only=True)) == 4
