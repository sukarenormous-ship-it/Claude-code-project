"""ตัวตัดคำ JS/TS แบบเบา ใช้ร่วมกันระหว่าง extract_code (สคริปต์ธรรมดา) และ extract_esm (ES modules)
ไม่ parse เต็ม: ลบ comment/สตริง/regex แบบตำแหน่งไม่เลื่อน แล้วจับรูปแบบด้วย regex ตามระดับการซ้อนวงเล็บ"""

import re

# ไฟล์เทสต์: Python (test_x.py, x_test.py) และ JS/TS (x.test.ts, x.spec.js, tests/…, __tests__/…, e2e/…)
TEST_FILE = re.compile(r"(^|/)(test_[^/]*|[^/]*_test)\.py$"
                       r"|[._](test|spec)\.[cm]?[jt]sx?$|(^|/)(tests?|__tests__|e2e)/.*\.[cm]?[jt]sx?$")

JS_KEYWORDS = set("""break case catch class const continue debugger default delete do else export extends
finally for function if import in instanceof let new return super switch this throw try typeof var void while
with yield async await of null true false undefined""".split())
REGEX_PREV = set("(,=:[!&|?{};+-*%<>~^")
IDENT = r"[A-Za-z_$][\w$]*"


def js_blank(src, keep_strings=False, jsx=False):
    """ลบ comment (และเนื้อสตริง/regex ถ้า keep_strings=False) แทนด้วยช่องว่าง ตำแหน่งไม่เลื่อน
    โค้ดใน ${…} ของ template string ยังอยู่ · คืน (โค้ด, [เนื้อสตริง])
    jsx=True (ไฟล์ .tsx/.jsx): </tag> ไม่ใช่ regex และ ' " ที่ติดตัวอักษร (don't) เป็นข้อความ ไม่ใช่สตริง"""
    out = list(src)
    strings = []
    i, n = 0, len(src)
    stack = []  # ระดับปีกกาของ ${ ที่เปิดอยู่
    depth = 0
    prev = ""

    def wipe(a, b, is_string=True):
        if is_string:
            strings.append(src[a:b])
            if keep_strings:
                return
        for k in range(a, b):
            if out[k] != "\n":
                out[k] = " "

    while i < n:
        c = src[i]
        if src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            wipe(i, j, False)
            i = j
            continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            wipe(i, j, False)
            i = j
            continue
        if c in "'\"" and not (jsx and i and (src[i - 1].isalnum() or src[i - 1] == "_")):
            j = i + 1
            while j < n and src[j] != c and src[j] != "\n":
                j += 2 if src[j] == "\\" else 1
            wipe(i + 1, min(j, n))
            i, prev = j + 1, "a"
            continue
        if c == "/" and prev in REGEX_PREV | {""} and not (jsx and (prev == "<" or src.startswith("/>", i))) \
                and not _ts_non_null(src, i, prev):
            j, in_class = i + 1, False
            while j < n and src[j] != "\n":
                if src[j] == "\\":
                    j += 2
                    continue
                if src[j] == "[":
                    in_class = True
                elif src[j] == "]":
                    in_class = False
                elif src[j] == "/" and not in_class:
                    break
                j += 1
            wipe(i + 1, min(j, n), False)
            i, prev = j + 1, "a"
            continue
        if c == "`" or (c == "}" and stack and stack[-1] == depth):
            if c == "}":
                stack.pop()
            j = i + 1
            while j < n and src[j] != "`" and not src.startswith("${", j):
                j += 2 if src[j] == "\\" else 1
            wipe(i + 1, min(j, n))
            if j < n and src.startswith("${", j):
                stack.append(depth)
                i, prev = j + 2, "{"
            else:
                i, prev = j + 1, "a"
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        if not c.isspace():
            prev = c
        i += 1
    return "".join(out), strings


def _ts_non_null(src, i, prev):
    """x!/y ของ TS (non-null แล้วหาร) ไม่ใช่ regex — ! ที่ตามหลังชื่อหรือวงเล็บปิด"""
    if prev != "!":
        return False
    j = src.rfind("!", 0, i) - 1
    while j >= 0 and src[j].isspace():
        j -= 1
    return j >= 0 and (src[j].isalnum() or src[j] in "_$)]")


def js_depths(code):
    """ระดับการซ้อน {} [] () ก่อนถึงอักขระแต่ละตัว (นับรวมทุกชนิด)"""
    out = [0] * (len(code) + 1)
    d = 0
    for i, c in enumerate(code):
        out[i] = d
        if c in "{[(":
            d += 1
        elif c in "}])":
            d -= 1
    out[len(code)] = d
    return out


def js_close(code, i):
    """ตำแหน่งหลังวงเล็บที่ปิดวงเล็บเปิดที่ i"""
    d = 0
    for j in range(i, len(code)):
        if code[j] in "{[(":
            d += 1
        elif code[j] in "}])":
            d -= 1
            if d == 0:
                return j + 1
    return len(code)


def js_stmt_end(code, start):
    """ท้ายประโยคที่เริ่มที่ start: ; ที่ระดับเดียวกัน หรือขึ้นบรรทัดที่ประโยคจบได้แล้ว"""
    d = 0
    last = ""
    for j in range(start, len(code)):
        c = code[j]
        if c in "{[(":
            d += 1
        elif c in "}])":
            d -= 1
            if d < 0:
                return j
        elif d == 0 and c == ";":
            return j + 1
        elif d == 0 and c == "\n" and last and last not in "=,(+-*/?:&|{[.":
            rest = code[j:].lstrip()
            if not rest[:1] or rest[0] not in ".?:+-*/&|,)]}":
                return j
        if not c.isspace():
            last = c
    return len(code)


JS_DECL = re.compile(rf"(?<![\w$.])(?:(?:async\s+)?function\s*\*?\s*({IDENT})\s*\(|class\s+({IDENT})"
                     rf"|(?:const|let|var)\s+({IDENT})\s*=(?!=))")
TS_RET = r"(?:\s*:\s*[^=;{}]+?)?"   # ชนิดค่าที่คืนของ TS: (a: number): number =>
PARENS = r"\([^()]*(?:\([^()]*\)[^()]*)*\)"   # พารามิเตอร์ที่มีวงเล็บซ้อนได้หนึ่งชั้น: (a = f(), cb: (x) => y)
JS_FN_VALUE = re.compile(rf"\s*(?:async\b\s*)?(?:<[^<>()]*>\s*)?(?:function\b|{PARENS}{TS_RET}\s*=>|{IDENT}\s*=>)")
JS_IIFE = re.compile(r"\s*\(\s*(?:async\b\s*)?(?:function\b[^{]*|\(\s*\)\s*=>\s*)\{")
JS_IDENT = re.compile(rf"(?<![\w$.])({IDENT})")
JS_MEMBER = re.compile(rf"(?<![\w$.])({IDENT})\s*\??\.\s*({IDENT})")


JS_LOCAL_DECL = re.compile(rf"\b(?:const|let|var)\s+({IDENT}|\{{[^}}=]*\}}|\[[^\]=]*\])")
JS_PARAMS = re.compile(rf"\bfunction\b\s*\*?\s*(?:{IDENT})?\s*(?:<[^<>()]*>)?\s*\(([^()]*)\)|\(([^()]*)\){TS_RET}\s*=>"
                       rf"|(?<![\w$.])({IDENT})\s*=>")
JS_NESTED_FN = re.compile(rf"\bfunction\s*\*?\s*({IDENT})\s*\(")


def js_locals(code, start, end, own_name):
    """ชื่อที่ฟังก์ชันผูกเอง: พารามิเตอร์ (ของตัวเองและ callback ข้างใน) const/let/var และฟังก์ชันซ้อน
    ใช้กันไม่ให้ตัวแปรท้องถิ่นชื่อ delta ถูกนับเป็นการเรียกฟังก์ชัน delta ของโมดูล"""
    seg = code[start:end]
    out = set()
    for m in JS_LOCAL_DECL.finditer(seg):
        out.update(re.findall(IDENT, m.group(1)))
    for m in JS_PARAMS.finditer(seg):
        for part in (m.group(1) or m.group(2) or m.group(3) or "").split(","):
            out.update(re.findall(IDENT, part.split("=")[0]))
    out.update(JS_NESTED_FN.findall(seg))
    out.discard(own_name)
    return out - JS_KEYWORDS


def _block_of(code, pos, lo):
    """ช่วง { … } ที่ซ้อนในสุดซึ่งครอบ pos (ไม่ออกนอก lo) — ไม่มีคืน None"""
    d = 0
    for j in range(pos - 1, lo - 1, -1):
        c = code[j]
        if c in "}])":
            d += 1
        elif c in "{[(":
            if d == 0:
                return (j, js_close(code, j)) if c == "{" else None if c == "(" else _block_of(code, j, lo)
            d -= 1
    return None


def _expr_end(code, i):
    d = 0
    for j in range(i, len(code)):
        c = code[j]
        if c in "{[(":
            d += 1
        elif c in "}])":
            d -= 1
            if d < 0:
                return j
        elif d == 0 and c in ",;":
            return j
    return len(code)


def js_scoped_locals(code, start, end, own_name):
    """ตัวแปรท้องถิ่นพร้อมขอบเขต: [(ชื่อ, ต้น, ท้าย)] — const/let/var และฟังก์ชันซ้อนมีผลในบล็อก { } ที่ประกาศ
    พารามิเตอร์มีผลทั้งตัวฟังก์ชัน · ใช้แทน js_locals เมื่อฟังก์ชันใหญ่มีตัวแปรชื่อเดียวกับของระดับบนในบางบล็อก"""
    out = []
    for m in JS_LOCAL_DECL.finditer(code, start, end):
        block = _block_of(code, m.start(), start) or (start, end)
        for name in re.findall(IDENT, m.group(1)):
            out.append((name, block[0], block[1]))
    for m in JS_NESTED_FN.finditer(code, start, end):
        if m.group(1) != own_name:
            block = _block_of(code, m.start(), start) or (start, end)
            out.append((m.group(1), block[0], block[1]))
    for m in JS_PARAMS.finditer(code, start, end):
        body = m.end()
        while body < len(code) and code[body] in " \t\n":
            body += 1
        scope_end = js_close(code, body) if code[body:body + 1] == "{" else _expr_end(code, body)
        for part in (m.group(1) or m.group(2) or m.group(3) or "").split(","):
            for name in re.findall(IDENT, part.split("=")[0]):
                out.append((name, m.start(), scope_end))
    return [(n, a, b) for n, a, b in out if n not in JS_KEYWORDS and n != own_name]
