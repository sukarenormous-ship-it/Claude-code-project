import importlib.util
import io
import os
import subprocess
import sys
import warnings
from pathlib import Path

import pytest

from core.ingest import thai_561
from core.ingest.thai_561 import find_sections, heading_key, iter_pages, parse_561, to_docs
from core.tokenize_th import normalize_th, thai_ratio, tokenize_th, tokens_th

ROOT = Path(__file__).resolve().parent.parent


# ---- ตัดคำ ----------------------------------------------------------------
def test_tokenize_mixed_thai_english_numbers():
    text = ("บริษัท ปตท. จำกัด (มหาชน) หรือ PTT มีรายได้รวม 3,144,551 ล้านบาท ในปี 2566 "
            "เพิ่มขึ้นร้อยละ ๑๒.๕ จากปีก่อน และลงทุนใน Data Center ร่วมกับ CPALL")
    sents = tokenize_th(text)
    assert sents == [["บริษัท", "ปตท", "จำกัด", "มหาชน", "หรือ", "ptt", "มี", "รายได้", "รวม", "ล้าน", "บาท",
                      "ใน", "ปี", "เพิ่มขึ้น", "ร้อยละ", "จาก", "ปีก่อน", "และ", "ลงทุน", "ใน", "data", "center",
                      "ร่วมกับ", "cpall"]]
    flat = [t for s in sents for t in s]
    assert not any(any(c.isdigit() for c in t) for t in flat)  # ตัวเลขอารบิกและไทยหายหมด
    assert all(len(t) > 1 for t in flat)


def test_tokenize_abbreviations_and_latin_terms():
    toks = tokens_th("ตามประกาศของ ก.ล.ต. และ ตลท. ผลกระทบจาก COVID-19 อธิบายไว้ใน MD&A รวมถึงเครือข่าย 5G "
                     "ของ บมจ. ตัวอย่าง ฯลฯ และธุรกิจต่างๆ (ดูหมายเหตุ ข้อ 7)")
    for want in ("กลต", "ตลท", "covid-19", "md&a", "5g", "บมจ", "ต่าง", "ธุรกิจ", "หมายเหตุ"):
        assert want in toks
    for drop in ("ๆ", "ฯลฯ", "7", "(", ".", "&"):
        assert drop not in toks


@pytest.mark.parametrize("damaged, clean", [
    ("ก าไรสุทธิเพิ่มขึ้นจากการด าเนินงานที่ส าคัญ", "กำไรสุทธิเพิ่มขึ้นจากการดำเนินงานที่สำคัญ"),  # นิคหิตหาย เหลือช่องว่าง + า
    ("ราคาน ้ามันดิบต ่ากว่าปีก่อน", "ราคาน้ำมันดิบต่ำกว่าปีก่อน"),  # สระอำมีวรรณยุกต์
    ("กําไรจากการดําเนินงานและราคานํ้ามัน", "กำไรจากการดำเนินงานและราคาน้ำมัน"),  # นิคหิต + สระอา
    ("เป ็นไปตามเป ้าหมายท ี่ก าหนดไว ้", "เป็นไปตามเป้าหมายที่กำหนดไว้"),  # สระบนและวรรณยุกต์ลอย
    ("เ พื่อผู ้ถือหุ ้นแ ละพนักงาน", "เพื่อผู้ถือหุ้นและพนักงาน"),  # ช่องว่างหลังสระหน้า
    ("ก า ร ป ร ะ ก อ บ ธุ ร กิ จ ของบริษัท", "การประกอบธุรกิจ ของบริษัท"),  # ตัวอักษรถ่างทีละตัว
    ("ผู\uf70bถือหุ\uf70bนและที\uf70aดินของบริษัท", "ผู้ถือหุ้นและที่ดินของบริษัท"),  # PUA ของฟอนต์ Windows
    ("บริษัท\u200bมี\u200bความเสี่ยง\u200bด้าน\u200bสภาพคล่อง", "บริษัทมีความเสี่ยงด้านสภาพคล่อง"),  # zero-width space
    ("รายได้เเละค่าใช้จ่ายเพิ่มขึ้น", "รายได้และค่าใช้จ่ายเพิ่มขึ้น"),  # สระเอสองตัวแทนสระแอ
    ("อัตราดอกเบี้ย\xa0และ\tอัตราแลกเปลี่ยน", "อัตราดอกเบี้ย และ อัตราแลกเปลี่ยน"),  # ช่องว่างชนิดอื่น
])
def test_damaged_pdf_text_is_repaired(damaged, clean):
    assert normalize_th(damaged) == clean
    assert tokenize_th(damaged) == tokenize_th(clean)


def test_sara_am_repair_is_ambiguity_aware():
    # ไม่มีวรรณยุกต์: บรรทัดที่มี ำ อยู่แล้ว = นิคหิตไม่ได้หาย ช่องว่างหน้าสระอาจึงถูกลบเฉย ๆ (ตัดสินรายบรรทัด)
    assert normalize_th("กำไรจากก ารขาย") == "กำไรจากการขาย"
    assert normalize_th("ก าไรจากการขาย\nกำไรจากก ารขาย") == "กำไรจากการขาย\nกำไรจากการขาย"
    # มีวรรณยุกต์: เติมสระอำเฉพาะพยางค์ที่ไม่มีคู่สับสน นอกนั้นถือเป็นวรรณยุกต์ลอย
    for damaged, clean in [("ราคาน ้ามันและน้ าตาล", "ราคาน้ำมันและน้ำตาล"), ("ต ่ากว่า", "ต่ำกว่า"), ("ต ่างประเทศ", "ต่างประเทศ"),
                           ("หน ้า 5", "หน้า 5"), ("การค ้าปลีก", "การค้าปลีก"), ("ภาระค ้าประกัน", "ภาระค้ำประกัน"),
                           ("ซื้อซ ้า", "ซื้อซ้ำ"), ("ด้านซ ้าย", "ด้านซ้าย"), ("ค่ าใช้จ่าย 5 ล ้านบาท", "ค่าใช้จ่าย 5 ล้านบาท")]:
        assert normalize_th(damaged) == clean
    assert normalize_th("น้าและหน้า") == "น้าและหน้า"  # ไม่มีช่องว่าง = ไม่เสีย ไม่แตะ


def test_normalize_keeps_lines_and_double_spaces():
    text = "\nรายได้รวม  กำไรสุทธิ\n\n\nสินทรัพย์ \n"
    out = normalize_th(text)
    assert out == "\nรายได้รวม  กำไรสุทธิ\n\n\nสินทรัพย์\n"
    assert out.count("\n") == text.count("\n")
    assert normalize_th("") == "" and normalize_th("\n\n") == "\n\n"


def test_sentence_split_and_min_len():
    text = ("บริษัทมีความเสี่ยงจากอัตราแลกเปลี่ยน ทั้งนี้ บริษัทได้ป้องกันความเสี่ยงไว้แล้ว "
            "อย่างไรก็ตาม ราคาน้ำมันยังผันผวน\nรายได้จากการขายเพิ่มขึ้น  ต้นทุนขายลดลง\nหน้า 12\nPTT")
    sents = tokenize_th(text)
    assert [s[0] for s in sents] == ["บริษัท", "ทั้งนี้", "อย่างไรก็ตาม", "รายได้", "ต้นทุน"]
    assert tokenize_th(text, min_len=1)[-1] == ["ptt"]
    assert tokens_th("") == [] and tokenize_th(" \n ๑๒๓ 456 ") == []


def test_stopwords_optional():
    text = "บริษัทมีความเสี่ยงจากการเปลี่ยนแปลงของอัตราดอกเบี้ยและอัตราแลกเปลี่ยน"
    with_stop, without = tokens_th(text), tokens_th(text, stopwords=True)
    assert {"ของ", "และ", "มี"} <= set(with_stop)
    assert not {"ของ", "และ", "มี", "การ", "จาก"} & set(without)
    assert {"ความเสี่ยง", "อัตราดอกเบี้ย", "อัตราแลกเปลี่ยน"} <= set(without)


def test_sent_engine_falls_back_to_rules():
    text = "บริษัทมีความเสี่ยงจากอัตราแลกเปลี่ยน ทั้งนี้ บริษัทได้ป้องกันความเสี่ยงไว้แล้ว"
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        out = tokenize_th(text, sent_engine="ไม่มีengineนี้")
    assert out == tokenize_th(text)
    assert any("ใช้กฎแบ่งประโยค" in str(w.message) for w in caught)
    # thaisum เป็นกฎล้วน ทำงานได้โดยไม่ต้องลงอะไรเพิ่ม: คำต้องครบเท่ากัน ต่างได้แค่ขอบประโยค
    assert [t for s in tokenize_th(text, sent_engine="thaisum", min_len=1) for t in s] == tokens_th(text)


def test_thai_ratio():
    assert thai_ratio("กำไรสุทธิ") == 1.0 and thai_ratio("net profit") == 0.0 and thai_ratio("123 ()") == 0.0
    assert 0.3 < thai_ratio("กำไร profit") < 0.7


def test_tokenizer_needs_no_network():
    """รันในโปรเซสใหม่โดยปิด socket ทั้งหมด: ถ้า pythainlp พยายามดาวน์โหลดอะไรจะล้มทันที"""
    code = (
        "import socket\n"
        "def _blocked(*a, **k): raise RuntimeError('network blocked')\n"
        "socket.socket.connect = _blocked\nsocket.create_connection = _blocked\nsocket.getaddrinfo = _blocked\n"
        "from core.tokenize_th import tokenize_th\n"
        "out = tokenize_th('ก าไรสุทธิของ PTT เพิ่มขึ้น ทั้งนี้ ก.ล.ต. ได้อนุมัติแล้ว', stopwords=True)\n"
        "assert out == [['กำไรสุทธิ', 'ptt', 'เพิ่มขึ้น'], ['กลต', 'อนุมัติ']], out\n"
    )
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]


# ---- หัวข้อของแบบ 56-1 ----------------------------------------------------
@pytest.mark.parametrize("line, key", [
    ("ส่วนที่ 1 การประกอบธุรกิจและผลการดำเนินงาน", "business"),
    ("1. โครงสร้างและการดำเนินงานของกลุ่มบริษัท ........ 12", "business"),
    ("1.1 นโยบายและภาพรวมการประกอบธุรกิจ", "business"),
    ("2. การบริหารจัดการความเสี่ยง", "risk"),
    ("๒.๒ ปัจจัยความเสี่ยงต่อการดำเนินธุรกิจของบริษัท", "risk"),
    ("ปัจจัยความเสี่ยง", "risk"),
    ("4. การวิเคราะห์และคำอธิบายของฝ่ายจัดการ (MD&A)", "mda"),
    ("การวิเคราะห์และคาอธิบายของฝ่ายจัดการ : MD&A", "mda"),  # สระอำเสียเป็นสระอา
    ("คำอธิบายและการวิเคราะห์ของฝ่ายจัดการ (Management Discussion and Analysis : MD&A) 88", "mda"),
    ("Management’s Discussion and Analysis", "mda"),
    ("3. การขับเคลื่อนธุรกิจเพื่อความยั่งยืน", "other"),
    ("ส่วนที่ 2 การกำกับดูแลกิจการ", "other"),
    ("ส่วนที่ 3 งบการเงิน", "other"),
    ("เอกสารแนบ 1 รายละเอียดเกี่ยวกับกรรมการ ผู้บริหาร", "other"),
    ("บริษัทมีปัจจัยความเสี่ยงหลายด้าน ดังนี้", ""),
    ("คณะกรรมการบริหารความเสี่ยง", ""),
    ("ดูรายละเอียดในหัวข้อการบริหารจัดการความเสี่ยง", ""),
    ("12", ""),
])
def test_heading_key(line, key):
    assert heading_key(line) == key


BUSINESS = [
    "บริษัทประกอบธุรกิจค้าปลีกและศูนย์การค้าในประเทศไทย โดยมีรายได้หลักจากการขายสินค้าอุปโภคบริโภคผ่านสาขากว่า 1,250 แห่ง "
    "ทั่วประเทศ และมีช่องทาง E-Commerce รองรับพฤติกรรมผู้บริโภคที่เปลี่ยนไป ทั้งนี้ บริษัทมุ่งขยายสาขาในจังหวัดหัวเมืองอย่างต่อเนื่อง",
    "กลุ่มบริษัทมีบริษัทย่อย 12 แห่ง ดำเนินธุรกิจศูนย์กระจายสินค้า ธุรกิจอาหารและเครื่องดื่ม และธุรกิจให้เช่าพื้นที่ "
    "โดยบริษัทถือหุ้นร้อยละ 99.99 ในบริษัทย่อยหลัก วิสัยทัศน์ของบริษัทคือการเป็นผู้นำธุรกิจค้าปลีกของภูมิภาค "
    "ตามที่กล่าวในหัวข้อการบริหารจัดการความเสี่ยง บริษัทให้ความสำคัญกับห่วงโซ่อุปทานของสินค้าทุกประเภท",
]
RISK = [
    "บริษัทมีความเสี่ยงจากความผันผวนของอัตราแลกเปลี่ยนเงินตราต่างประเทศ เนื่องจากนำเข้าสินค้าบางส่วนเป็นสกุลเงินดอลลาร์สหรัฐ "
    "ทั้งนี้ บริษัทได้ทำสัญญาซื้อขายเงินตราต่างประเทศล่วงหน้าเพื่อป้องกันความเสี่ยงดังกล่าว นอกจากนี้ ความเสี่ยงด้านอัตราดอกเบี้ย"
    "เกิดจากเงินกู้ยืมระยะยาวจากสถาบันการเงินที่มีอัตราดอกเบี้ยลอยตัว",
    "ความเสี่ยงด้านภัยคุกคามทางไซเบอร์และการรั่วไหลของข้อมูลส่วนบุคคลของลูกค้าอาจกระทบต่อชื่อเสียงของบริษัท "
    "บริษัทจึงลงทุนในระบบรักษาความปลอดภัยสารสนเทศตามมาตรฐาน ISO 27001 และจัดอบรมพนักงานเป็นประจำทุกปี "
    "อย่างไรก็ตาม ความเสี่ยงจากการแข่งขันที่รุนแรงในธุรกิจค้าปลีกยังคงเป็นปัจจัยความเสี่ยงสำคัญต่อการดำเนินธุรกิจ",
]
MDA = [
    "ในปี 2566 บริษัทมีรายได้รวม 85,420 ล้านบาท เพิ่มขึ้นร้อยละ 8.4 จากปีก่อน จากยอดขายสาขาเดิมที่เติบโตและการเปิดสาขาใหม่ "
    "อัตรากำไรขั้นต้นอยู่ที่ร้อยละ 22.1 ใกล้เคียงกับปีก่อน ขณะที่ค่าใช้จ่ายในการขายและบริหารเพิ่มขึ้นตามค่าไฟฟ้าและค่าแรง",
    "กำไรสุทธิส่วนที่เป็นของบริษัทใหญ่เท่ากับ 3,210 ล้านบาท ลดลงร้อยละ 2.5 กระแสเงินสดจากกิจกรรมดำเนินงานยังคงแข็งแกร่ง "
    "อัตราส่วนหนี้สินต่อส่วนของผู้ถือหุ้นเท่ากับ 1.2 เท่า และบริษัทมีสภาพคล่องเพียงพอสำหรับแผนการลงทุนในปีถัดไป "
    "โดยมีเงินสดและรายการเทียบเท่าเงินสด ณ สิ้นปีจำนวน 9,870 ล้านบาท",
]
HEADER = "ส่วนที่ 1 การประกอบธุรกิจและผลการดำเนินงาน"
PAGES = [  # (หัวกระดาษ, [บรรทัดหรือย่อหน้า])
    ("", ["แบบ 56-1 One Report ประจำปี 2566", "บริษัท สยามตัวอย่าง จำกัด (มหาชน)",
          "สำหรับรอบระยะเวลาบัญชีสิ้นสุดวันที่ 31 ธันวาคม 2566"]),
    ("", ["สารบัญ", "ส่วนที่ 1 การประกอบธุรกิจและผลการดำเนินงาน",
          "1. โครงสร้างและการดำเนินงานของกลุ่มบริษัท ........ 3", "2. การบริหารจัดการความเสี่ยง ........ 4",
          "3. การขับเคลื่อนธุรกิจเพื่อความยั่งยืน ........ 6", "4. การวิเคราะห์และคำอธิบายของฝ่ายจัดการ (MD&A) ........ 7",
          "5. ข้อมูลทั่วไปและข้อมูลสำคัญอื่น ........ 8", "ส่วนที่ 2 การกำกับดูแลกิจการ ........ 9", "ส่วนที่ 3 งบการเงิน ........ 9"]),
    (HEADER, ["1. โครงสร้างและการดำเนินงานของกลุ่มบริษัท", "1.1 นโยบายและภาพรวมการประกอบธุรกิจ", *BUSINESS]),
    (HEADER, ["2. การบริหารจัดการความเสี่ยง", "2.1 นโยบายและแผนการบริหารความเสี่ยง", RISK[0]]),
    (HEADER, ["2.2 ปัจจัยความเสี่ยงต่อการดำเนินธุรกิจของบริษัท", RISK[1]]),
    (HEADER, ["3. การขับเคลื่อนธุรกิจเพื่อความยั่งยืน",
              "บริษัทกำหนดเป้าหมายลดการปล่อยก๊าซเรือนกระจกและดูแลชุมชนรอบสาขาอย่างสม่ำเสมอ"]),
    (HEADER, ["4. การวิเคราะห์และคำอธิบายของฝ่ายจัดการ (MD&A)", *MDA]),
    (HEADER, ["5. ข้อมูลทั่วไปและข้อมูลสำคัญอื่น", "ชื่อย่อหลักทรัพย์ : SYAM",
              "ที่ตั้งสำนักงานใหญ่ กรุงเทพมหานคร นายทะเบียนหลักทรัพย์ บริษัท ศูนย์รับฝากหลักทรัพย์ (ประเทศไทย) จำกัด"]),
    ("", ["ส่วนที่ 2 การกำกับดูแลกิจการ", "คณะกรรมการบริษัทประกอบด้วยกรรมการ 11 ท่าน",
          "ส่วนที่ 3 งบการเงิน", "รายงานของผู้สอบบัญชีรับอนุญาต"]),
]


def _text_report() -> str:
    pages = []
    for no, (header, body) in enumerate(PAGES, 1):
        pages.append("\n".join(([header] if header else []) + body + [f"หน้า {no}"]))
    return "\f".join(pages)


def _check_report(meta: dict, sections: dict[str, str]) -> None:
    """ข้อกำหนดร่วมของเส้นทางข้อความและเส้นทาง PDF"""
    squeeze = thai_561._squeeze
    for name, paras, other in (("business", BUSINESS, RISK[0]), ("risk", RISK, MDA[0]), ("mda", MDA, BUSINESS[0])):
        body = squeeze(sections[name])
        assert all(squeeze(p) in body for p in paras), name
        assert squeeze(other) not in body, name
        assert "...." not in sections[name] and "หน้า" not in sections[name].split()  # ไม่ใช่สารบัญ ไม่มีท้ายกระดาษ
    assert squeeze(HEADER) not in squeeze(sections["risk"])  # หัวกระดาษของหน้า 5 ไม่ตัดหัวข้อ risk ออกเป็นสองท่อน
    assert squeeze("2.2 ปัจจัยความเสี่ยงต่อการดำเนินธุรกิจของบริษัท") in squeeze(sections["risk"])
    assert squeeze(sections["full"]).count(squeeze(HEADER)) == 2  # สารบัญ + หัวกระดาษครั้งแรก
    assert "SYAM" in sections["full"] and "ก๊าซเรือนกระจก" in sections["full"]
    assert meta["company"] == "บริษัท สยามตัวอย่าง จำกัด (มหาชน)"
    assert (meta["symbol"], meta["year"], meta["period"], meta["guessed"]) == ("SYAM", "2023", "2023-12-31", [])
    assert meta["pages"] == len(PAGES) and meta["thai_ratio"] > 0.9


def test_sections_from_text_with_toc_and_running_headers():
    meta, sections = parse_561(_text_report().encode("utf-8"), "syam_onereport.txt")
    _check_report(meta, sections)
    assert meta["source"] == "text"
    assert sections["risk"].split("\n")[0] == "2.1 นโยบายและแผนการบริหารความเสี่ยง"
    # ข้อความที่ถอดได้เข้าตัวตัดคำได้ตรง ๆ
    toks = tokens_th(sections["risk"])
    assert {"ความเสี่ยง", "อัตราแลกเปลี่ยน", "อัตราดอกเบี้ย", "ไซเบอร์", "iso"} <= set(toks)


def test_old_form_headings_and_damaged_text():
    # แบบ 56-1 เดิม: "ปัจจัยความเสี่ยง" และ "คำอธิบายและการวิเคราะห์ของฝ่ายจัดการ" ข้อความเสียแบบ PDF (นิคหิตหาย วรรณยุกต์ลอย)
    text = "\n".join([
        "1. นโยบายและภาพรวมการประกอบธุรกิจ", *BUSINESS, "3. ป ัจจัยความเส ี่ยง", *RISK,
        "4. ทรัพย์สินที่ใช้ในการประกอบธุรกิจ", "ที่ดิน อาคาร และอุปกรณ์",
        "14. ค าอธิบายและการวิเคราะห์ของฝ่ายจัดการ", *(p.replace("ำ", " า") for p in MDA),
    ])
    meta, sections = parse_561(text, "56-1_2562.txt")
    assert sections["risk"] == "\n".join(RISK)
    assert sections["mda"] == "\n".join(MDA)
    assert sections["business"] == "\n".join(BUSINESS)
    assert (meta["year"], meta["guessed"], meta["symbol"]) == ("2019", ["year"], "")  # ปีเดาจากชื่อไฟล์ (พ.ศ. 2562)


def test_no_headings_gives_full_only():
    text = "\n".join(BUSINESS + RISK)
    meta, sections = parse_561(text)
    assert (sections["business"], sections["risk"], sections["mda"]) == ("", "", "")
    assert sections["full"] == text
    assert find_sections(text)["full"] == text
    assert {k: meta[k] for k in thai_561.META_KEYS} == {"company": "", "symbol": "", "year": "", "period": "",
                                                        "source": "text"}
    with pytest.raises(ValueError, match="ว่างเปล่า"):
        parse_561(b" \n\n ", "empty.txt")


def test_txt_in_tis620_and_filename_guess():
    meta, sections = parse_561(_text_report().replace("SYAM", "").encode("cp874"), "SYAM_56-1_๒๕๖๖.txt")
    assert "ค้าปลีก" in sections["business"]
    assert meta["symbol"] == "SYAM" and meta["guessed"] == ["symbol"] and meta["year"] == "2023"


def test_to_docs():
    pytest.importorskip("core.text")
    meta, sections = parse_561(_text_report(), "x.txt")
    docs = to_docs(meta, sections)
    assert list(docs["section"]) == ["business", "risk", "mda"]
    assert set(docs["entity"]) == {"SYAM"} and set(docs["period"]) == {"2023-12-31"} and set(docs["market"]) == {"th_561"}
    assert list(to_docs(meta, sections, include_full=True)["section"])[-1] == "full"
    only_full = to_docs(*parse_561("\n".join(BUSINESS)), entity="TEST")
    assert list(only_full["section"]) == ["full"] and list(only_full["entity"]) == ["TEST"]


# ---- PDF ------------------------------------------------------------------
def _thai_ttf() -> str | None:
    """ฟอนต์ TrueType ที่มีอักษรไทย (reportlab ฝังฟอนต์ .otf แบบ CFF ไม่ได้)"""
    known = ["/usr/share/fonts/truetype/freefont/FreeSerif.ttf", "/usr/share/fonts/truetype/tlwg/Loma.ttf",
             "/usr/share/fonts/truetype/thai-tlwg/Loma.ttf", "/usr/share/fonts/truetype/tlwg/Garuda.ttf",
             "/Library/Fonts/Arial Unicode.ttf", "C:/Windows/Fonts/tahoma.ttf"]
    try:
        listed = subprocess.run(["fc-list", ":lang=th", "file"], capture_output=True, text=True, timeout=20).stdout
        known += [ln.split(":")[0].strip() for ln in listed.splitlines()]
    except (OSError, subprocess.SubprocessError):
        pass
    return next((p for p in known if p.lower().endswith(".ttf") and os.path.exists(p)), None)


def _wrap(text: str, font: str, size: float, width: float) -> list[str]:
    """ตัดบรรทัดเต็มความกว้างแบบไม่สนขอบคำ (เลวร้ายกว่า PDF จริง) แต่ไม่ตัดกลางคำละติน ตัวเลข หรือหน้าอักขระเกาะ"""
    from reportlab.pdfbase.pdfmetrics import stringWidth

    def breakable(i: int) -> bool:
        a, b = text[i - 1], text[i]
        return b == " " or ("ก" <= a <= "๎" and "ก" <= b <= "ฮ" and not "เ" <= a <= "ไ")

    lines, start = [], 0
    while start < len(text):
        end = len(text)
        while stringWidth(text[start:end], font, size) > width:
            end = max(i for i in range(start + 1, end) if breakable(i))
        lines.append(text[start:end].strip())
        start = end
    return lines


@pytest.fixture(scope="module")
def thai_pdf() -> bytes:
    if importlib.util.find_spec("reportlab") is None:
        pytest.skip("ไม่มี reportlab จึงสร้าง PDF ทดสอบไม่ได้")
    font_path = _thai_ttf()
    if font_path is None:
        pytest.skip("ไม่พบฟอนต์ TrueType ที่มีอักษรไทยในเครื่อง")
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas

    pdfmetrics.registerFont(TTFont("ThaiTest", font_path))
    size, left, width = 12, 60, 475
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(595, 842))
    for no, (header, body) in enumerate(PAGES, 1):
        c.setFont("ThaiTest", size)
        if header:
            c.drawString(left, 800, header)
        y = 765
        for para in body:
            for line in _wrap(para, "ThaiTest", size, width):
                c.drawString(left, y, line)
                y -= 20
            y -= 6
        c.drawCentredString(297, 30, f"หน้า {no}")
        c.showPage()
    c.save()
    return buf.getvalue()


def test_pdf_end_to_end(thai_pdf):
    calls = []
    meta, sections = parse_561(thai_pdf, "syam.pdf", progress=lambda i, n: calls.append((i, n)))
    assert calls == [(i, len(PAGES)) for i in range(1, len(PAGES) + 1)]
    assert meta["source"] == "pdf"
    _check_report(meta, sections)
    # ย่อหน้าที่ถูกตัดบรรทัดกลางคำใน PDF ต้องถูกต่อกลับจนตัดคำได้เหมือนต้นฉบับทุกคำ
    assert tokens_th(sections["mda"]) == tokens_th("\n".join(MDA))
    assert tokens_th(sections["risk"]) == tokens_th("\n".join(
        ["2.1 นโยบายและแผนการบริหารความเสี่ยง", RISK[0], "2.2 ปัจจัยความเสี่ยงต่อการดำเนินธุรกิจของบริษัท", RISK[1]]))
    assert [len(ln) > 200 for ln in sections["mda"].split("\n")] == [True, True]  # สองย่อหน้า ไม่ใช่บรรทัดตามความกว้างกระดาษ
    # ถ้าไม่ต่อบรรทัด คำที่ถูกตัดกลางคำจะหายไป (ยืนยันว่าไฟล์ทดสอบมีบรรทัดที่ตัดกลางคำจริง)
    raw = "\n".join(t for no, _, lines in iter_pages(thai_pdf) if no == 7 for t, _ in lines[2:-1])
    assert thai_561._squeeze(raw) == thai_561._squeeze("".join(MDA)) and tokens_th(raw) != tokens_th("\n".join(MDA))


def test_pdf_scanned_or_broken_raises():
    reportlab = pytest.importorskip("reportlab.pdfgen.canvas")
    buf = io.BytesIO()
    c = reportlab.Canvas(buf, pagesize=(595, 842))
    for _ in range(4):  # หน้าที่มีแต่ภาพ/เส้น ไม่มีชั้นข้อความ
        c.rect(50, 50, 400, 600, fill=1)
        c.showPage()
    c.save()
    with pytest.raises(ValueError, match="ภาพสแกน"):
        parse_561(buf.getvalue(), "scan.pdf")
    with pytest.raises(ValueError, match="เปิดไฟล์ PDF ไม่ได้"):
        parse_561(b"%PDF-1.4\nnot really a pdf", "broken.pdf")
