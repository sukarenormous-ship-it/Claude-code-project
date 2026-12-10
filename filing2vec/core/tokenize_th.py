"""ตัดคำภาษาไทยสำหรับท่อข้อความ (แบบ 56-1 One Report): ข้อความ -> รายการประโยค แต่ละประโยคเป็นรายการคำ

ขนานกับ sentences() / tokens() ใน text.py ซึ่งรับเฉพาะภาษาอังกฤษ
ใช้ pythainlp เฉพาะส่วนที่ทำงานได้โดยไม่ต่อเน็ต: ตัดคำ newmm (พจนานุกรมมากับแพ็กเกจ), util.normalize และ thai_stopwords

ขั้นตอน
  1. normalize_th  ซ่อมความเสียหายที่พบบ่อยจากการถอด PDF แล้วจัดรูปด้วย pythainlp.util.normalize
  2. แบ่งประโยค    ภาษาไทยไม่มีเครื่องหมายจบประโยค จึงแบ่งแบบหยาบที่ขึ้นบรรทัดใหม่ ช่องว่างซ้อน
                    และช่องว่างที่ตามด้วยคำขึ้นต้นประโยค (ทั้งนี้ อย่างไรก็ตาม นอกจากนี้ ...) หรือตามหลังคำลงท้าย (ตามลำดับ เท่านั้น ...)
                    ตัวแบ่งประโยค crfcut ของ pythainlp ต้องใช้ python-crfsuite ซึ่งไม่ได้อยู่ใน requirements
                    ส่งชื่อ engine ผ่าน sent_engine ได้ ถ้าใช้ไม่ได้จะถอยมาใช้กฎข้างต้นพร้อม warning
  3. ตัดคำ          ช่วงอักษรไทยส่งให้ newmm  คำละติน (ticker, ศัพท์อังกฤษ) เป็นตัวพิมพ์เล็ก  อักษรย่อมีจุด (ก.ล.ต.) รวมเป็นคำเดียวไม่มีจุด
                    ทิ้งตัวเลข (อารบิกและไทย) เครื่องหมาย ๆ ฯ และเศษที่ยาว 1 ตัวอักษร

ข้อจำกัด: การซ่อมสระอำเป็นการคาดคะเน (ดู _fix_am) และ newmm ตัดชื่อเฉพาะที่ไม่อยู่ในพจนานุกรม
เป็นพยางค์ย่อย (ชิโนไทย -> ชิ, โน, ไทย) ซึ่งจะกลายเป็นคำขยะความถี่ต่ำ — ใช้ min_count ตอนฝึกโมเดลช่วยกรอง
"""
from __future__ import annotations

import re
import unicodedata
import warnings
from functools import lru_cache

from pythainlp.tokenize import word_tokenize
from pythainlp.util import normalize as _pythainlp_normalize

# อักขระเกาะและอักขระที่มองไม่เห็นเขียนเป็นรหัส \uXXXX ทั้งหมด เพื่อให้อ่านและตรวจซอร์สได้
_CONS = "ก-ฮ"
_MARK = "\u0e31\u0e34-\u0e3a\u0e47-\u0e4e"  # สระบน/ล่าง วรรณยุกต์ ทัณฑฆาต นิคหิต (ต้องเกาะพยัญชนะ)
_LEAD = "เ-ไ"  # สระหน้า
_WORD = "ก-ฮะ-\u0e3aเ-ๅ\u0e47-\u0e4e"  # อักษรไทยที่ประกอบเป็นคำ (ไม่รวม ฯ ๆ ฿ และเลขไทย)
_THAI_CHAR = re.compile(f"[{_WORD}]")
_LATIN_CHAR = re.compile(r"[A-Za-z]")

# ฟอนต์ไทยบน Windows/Mac เก็บสระและวรรณยุกต์รูปหลบหางไว้ในช่อง Private Use Area (ตารางเดียวกับ HarfBuzz)
# PDF ที่ฝังฟอนต์พวกนี้จึงถอดออกมาเป็น U+F7xx / U+F88x แทนอักขระไทยจริง   รูปแบบ: อักขระจริง -> รหัส PUA
_PUA = {
    "\u0e48": "\uf70a\uf705\uf713\uf88b\uf88c\uf88a", "\u0e49": "\uf70b\uf706\uf714\uf88e\uf88f\uf88d",
    "\u0e4a": "\uf70c\uf707\uf715\uf891\uf892\uf890", "\u0e4b": "\uf70d\uf708\uf716\uf894\uf895\uf893",
    "\u0e4c": "\uf70e\uf709\uf717\uf897\uf898\uf896", "\u0e38": "\uf718\uf89b", "\u0e39": "\uf719\uf89c",
    "\u0e3a": "\uf71a\uf89d", "\u0e31": "\uf710\uf884", "\u0e34": "\uf701\uf885", "\u0e35": "\uf702\uf886",
    "\u0e36": "\uf703\uf887", "\u0e37": "\uf704\uf888", "\u0e47": "\uf712\uf889", "\u0e4d": "\uf711\uf899",
    "ญ": "\uf70f\uf89a", "ฐ": "\uf700\uf89e",
}
_TRANSLATE: dict = {ord(p): real for real, pua in _PUA.items() for p in pua}
_TRANSLATE.update(dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff\u00ad"), None))  # กว้างศูนย์ และ soft hyphen
_TRANSLATE.update(dict.fromkeys(map(ord, "\t\u00a0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009"
                                         "\u200a\u202f\u205f\u3000"), " "))
_TRANSLATE.update(dict.fromkeys(map(ord, "\r\f\v\u0085\u2028\u2029"), "\n"))

_SP_MARK = re.compile(f"(?<=[{_CONS}{_MARK}]) +(?=[{_MARK}])")  # "เป ็น" "ท ี่": สระ/วรรณยุกต์ลอยหลังช่องว่าง
_SP_LEAD = re.compile(f"(?<=[{_LEAD}]) +(?=[{_CONS}])")  # "เ ป็น": ช่องว่างหลังสระหน้า
_SP_FOLLOW = re.compile(f"(?<=[{_CONS}{_MARK}]) +(?=[ะาำๅ])")  # "จ ะ" "ค่ า": คำไทยไม่ขึ้นต้นด้วยสระพวกนี้
# ตัวอักษรถูกถ่างทีละตัว ("ก า ร ป ร ะ ก อ บ"): ตั้งแต่ 3 หน่วยติดกัน โดยหน่วย = อักษรฐาน 1 ตัว + อักขระเกาะ
_UNIT = f"(?:[{_CONS}ะาำๅ{_LEAD}][{_MARK}]*|[{_MARK}]+)"
_SPACED = re.compile(f"(?<![{_WORD}])(?:{_UNIT} ){{2,}}{_UNIT}(?![{_WORD}])")
_SP_AA = re.compile(f"(?<=[{_CONS}]) +า")  # "ก าไร"
_HAS_AM = re.compile("ำ|\u0e4d[\u0e48-\u0e4b]?า")
# สระอำที่มีวรรณยุกต์ ("น ้ามัน") รูปเดียวกับวรรณยุกต์ลอยหน้าสระอา ("การค ้า") จึงเติมเฉพาะพยางค์ที่แทบไม่มีคู่สับสน:
# น้ำ (ไม่ใช่ หน้า)  ต่ำ (ไม่ใช่ ต่าง)  ซ้ำ ย้ำ (ไม่ใช่ ซ้าย ย้าย)  ค้ำประกัน/ค้ำจุน
_GAP_TONE = "(?: +{t} *|{t} +)"
_AM_TONED = re.compile("|".join(lead + _GAP_TONE.format(t=tone) + "า" + follow for lead, tone, follow in (
    ("(?<=น)(?<!หน)", "\u0e49", ""), ("(?<=ต)", "\u0e48", "(?!ง)"), ("(?<=[ซย])", "\u0e49", "(?!ย)"),
    ("(?<=ค)", "\u0e49", "(?=ประกัน|จุน)"))))
_MULTI_SPACE = re.compile(" {2,}")
_NL, _GAP = "\x01", "\x02"  # ตัวแทนขึ้นบรรทัดและช่องว่างซ้อน ระหว่างเรียก pythainlp ซึ่งจะยุบทั้งสองอย่างทิ้ง

_STARTERS = ("ทั้งนี้|อย่างไรก็ตาม|อย่างไรก็ดี|นอกจากนี้|นอกจากนั้น|ดังนั้น|อนึ่ง|อีกทั้ง|ในขณะที่|ขณะเดียวกัน"
             "|ด้วยเหตุนี้|เพราะฉะนั้น|โดยสรุป")
_ENDERS = ("ตามลำดับ", "เท่านั้น", "อีกด้วย", "เป็นต้น", "ไว้แล้ว", "ต่อไป")
_BREAK = re.compile(
    r"\n+| {2,}|(?<=[.!?;]) +(?=[\"“‘(]?[A-Z])"
    rf"| +(?=(?:{_STARTERS})(?![{_MARK}]))|(?:{'|'.join(f'(?<={e})' for e in _ENDERS)}) +"
)
# ลำดับสำคัญ: อักษรย่อไทยมีจุด (ก.ล.ต. บมจ.) ก่อนช่วงอักษรไทย  แล้วจึงคำละติน/ตัวเลข (MD&A, COVID-19, PTT-W1)
_PIECE = re.compile(
    rf"(?<![{_WORD}])(?:[{_CONS}]{{1,4}}\.)+|[{_WORD}]+|[A-Za-z0-9]+(?:[&\-'’.][A-Za-z0-9]+)*"
)


def _fix_am(line: str) -> str:
    """ซ่อมสระอำที่นิคหิตหายตอนถอด PDF เหลือเป็นช่องว่าง + สระอา ("ก าไร", "น ้ามัน") ในหนึ่งบรรทัด

    รูปเดียวกันนี้เกิดจากช่องว่างที่แทรกเฉย ๆ ได้ด้วย ("ก าร") และแยกจากรูปคำไม่ได้  บรรทัดที่นิคหิตหายจะไม่มี "ำ"
    เหลืออยู่เลย จึงใช้เป็นตัวตัดสิน: ไม่มี ำ ในบรรทัด -> เติมเป็น ำ   มี ำ อยู่แล้ว -> ปล่อยให้ขั้นถัดไปลบช่องว่างอย่างเดียว
    กรณีมีวรรณยุกต์ใช้รายการพยางค์ใน _AM_TONED แทน
    """
    if " " not in line:
        return line
    lost = not _HAS_AM.search(line)
    line = _AM_TONED.sub(lambda m: m.group().strip(" ")[0] + "ำ", line)
    return _SP_AA.sub("ำ", line) if lost else line


def normalize_th(text: str) -> str:
    """ซ่อมและจัดรูปข้อความไทย คงจำนวนบรรทัดและช่องว่างซ้อนไว้ (ใช้เป็นขอบประโยค)

    แปลงอักขระ PUA ของฟอนต์ไทยกลับเป็นอักขระจริง ลบอักขระกว้างศูนย์ ลบช่องว่างที่แทรกกลางคำเฉพาะกรณีที่
    ไม่มีทางเป็นช่องว่างจริง (หน้าสระ/วรรณยุกต์ หลังสระหน้า ตัวอักษรถ่างทีละตัว) รวมนิคหิต + สระอา เป็นสระอำ
    แล้วเรียก pythainlp.util.normalize (เรียงลำดับสระ/วรรณยุกต์ ลบตัวซ้ำ)
    """
    text = unicodedata.normalize("NFC", text.replace("\r\n", "\n")).translate(_TRANSLATE)
    text = _SPACED.sub(lambda m: m.group().replace(" ", ""), text)
    text = "\n".join(_fix_am(ln) for ln in text.split("\n"))  # ต้องมาก่อน _SP_MARK ไม่เช่นนั้น "น ้า" จะถูกต่อเป็น "น้า"
    text = _SP_FOLLOW.sub("", _SP_LEAD.sub("", _SP_MARK.sub("", text)))
    lines = text.split("\n")
    head = len(lines) - len(text.lstrip("\n").split("\n"))  # pythainlp ตัดช่องว่างหัวท้ายทิ้ง จึงจำบรรทัดว่างไว้เติมคืน
    tail = len(lines) - len(text.rstrip("\n").split("\n"))
    body = _MULTI_SPACE.sub(_GAP, "\n".join(ln.strip(" ") for ln in lines).strip("\n")).replace("\n", _NL)
    body = _pythainlp_normalize(body).replace(_NL, "\n").replace(_GAP, "  ")
    return "\n" * head + body + "\n" * tail if body else "\n" * (len(lines) - 1)


def thai_ratio(text: str) -> float:
    """สัดส่วนอักษรไทยต่ออักษรไทย + ละติน (0 เมื่อไม่มีตัวอักษรเลย) ใช้เลือกตัวตัดคำและตรวจคุณภาพข้อความที่ถอดได้"""
    thai = len(_THAI_CHAR.findall(text))
    total = thai + len(_LATIN_CHAR.findall(text))
    return thai / total if total else 0.0


@lru_cache(maxsize=1)
def _stopwords() -> frozenset[str]:
    from pythainlp.corpus import thai_stopwords

    return frozenset(thai_stopwords())


def _split_sentences(text: str, sent_engine: str | None) -> list[str]:
    if sent_engine:
        try:
            from pythainlp.tokenize import sent_tokenize

            return [s for par in re.split(r"\n+| {2,}", text) if par.strip()
                    for s in sent_tokenize(par, engine=sent_engine, keep_whitespace=False)]
        except Exception as e:  # engine ที่ต้องลงแพ็กเกจเพิ่มหรือโหลดโมเดลจากเน็ต
            warnings.warn(f"ใช้ตัวแบ่งประโยค {sent_engine!r} ไม่ได้ ({type(e).__name__}: {e}) — ใช้กฎแบ่งประโยคแบบหยาบแทน")
    return _BREAK.split(text)


def _words(sentence: str, engine: str) -> list[str]:
    out = []
    for m in _PIECE.finditer(sentence):
        piece = m.group()
        if piece.endswith(".") and _THAI_CHAR.match(piece):
            out.append(piece.replace(".", ""))
        elif _THAI_CHAR.match(piece):
            out.extend(word_tokenize(piece, engine=engine, keep_whitespace=False))
        elif _LATIN_CHAR.search(piece):
            out.append(piece.lower())
    return out


def tokenize_th(text: str, stopwords: bool = False, min_len: int = 2, sent_engine: str | None = None,
                engine: str = "newmm") -> list[list[str]]:
    """ข้อความไทย (ปนอังกฤษได้) -> รายการประโยค แต่ละประโยคเป็นรายการคำ

    stopwords=True ตัดคำหยุดไทยของ pythainlp (และ, ของ, ที่, การ ...) ออก
    ประโยคที่เหลือคำน้อยกว่า min_len ถูกทิ้ง  sent_engine คือ engine ของ pythainlp.sent_tokenize (None = ใช้กฎในโมดูลนี้)
    """
    drop = _stopwords() if stopwords else frozenset()
    out = []
    for sent in _split_sentences(normalize_th(text), sent_engine):
        toks = [t for t in _words(sent, engine) if len(t) > 1 and t not in drop]
        if len(toks) >= min_len:
            out.append(toks)
    return out


def tokens_th(text: str, stopwords: bool = False) -> list[str]:
    """คำทั้งหมดของข้อความเรียงตามลำดับ (ไม่แบ่งประโยค) สำหรับตัววัดเชิงคำ เช่น ความถี่คำของเอกสาร"""
    return [t for s in tokenize_th(text, stopwords=stopwords, min_len=1) for t in s]
