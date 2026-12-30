#!/usr/bin/env python3
"""ตรวจรอยต่อ: งานใหม่ต่อกับของเดิมตรงไหน และตรงนั้นขาดอะไร

    python3 <skill>/scripts/seam.py BASE [--json out.json] [--keys] [--all]

BASE = commit/branch ก่อนเริ่มงานใหม่ เทียบกับไฟล์ที่อยู่ตอนนี้ · อ่านอย่างเดียว
  S1  ผลของ analyze_code (C/P) ที่เพิ่งเกิดหลัง BASE (ความซับซ้อน C3 เป็น info เสมอ)
  S2  เส้นที่ข้ามระหว่างของใหม่กับของเดิม — นับฟังก์ชันใหม่ในไฟล์เดิมด้วย
  S3  ของที่ใช้ร่วมกันผ่านชื่อ ไม่ผ่าน import: ที่เก็บในเบราว์เซอร์ · /api/… · ไฟล์ข้อมูล · env
  S4  ฟังก์ชันที่ export ในไฟล์ใหม่ และของเดิมที่ถูกแก้ ซึ่งไม่มีเทสต์ไหนเดินถึง
  S5  กฎ CSS ใหม่ที่ขึ้นต้นด้วย class ของเดิม จึงอาจทับหน้าตาเดิม
รายละเอียดและจุดบอด: references/checks-seam.md
"""

import argparse
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analyze_code as ac  # noqa: E402
import extract_code as ec  # noqa: E402
from analyze import ICON, RANK, apply_ignores  # noqa: E402
from jslex import TEST_FILE, js_blank  # noqa: E402

CHECKS = {"S1": "ผลตรวจโค้ดที่เพิ่งเกิด", "S2": "เส้นข้ามระหว่างของใหม่กับของเดิม",
          "S3": "ของที่ใช้ร่วมกันผ่านชื่อ", "S4": "รอยต่อที่ไม่มีเทสต์เดินถึง", "S5": "CSS ใหม่ที่อาจทับของเดิม"}
JS = (".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".mts", ".cts")
TEXT = JS + (".py", ".cmd", ".ps1", ".sh")
ROUTE = re.compile(r"(?:^|/)(?:app/(api/.+)/route|pages/(api/.+?)(?:/index)?)\.[jt]sx?$")
CONST = re.compile(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)(?:\s*:[^=;\n]+)?\s*=\s*([\"'`])([^\"'`\n$]+)\2")
CONST_MORE = re.compile(r",\s*([A-Za-z_$][\w$]*)\s*=\s*([\"'])([^\"'\n]+)\2")
STORE = re.compile(r"\b(localStorage|sessionStorage)\s*\.\s*(?:get|set|remove)Item\(\s*(?:([\"'`])([^\"'`$]+)\2|([A-Za-z_$][\w$]*)\s*[,)])")
IDB = re.compile(r"\bindexedDB\s*\.\s*open\(\s*(?:([\"'`])([^\"'`]+)\1|([A-Za-z_$][\w$]*))")
API = re.compile(r"[\"'`](/api/[\w/-]*)")
DATA = re.compile(r"[\"'`/\\\s=]([\w][\w.-]*\.(?:json|csv|parquet|db|sqlite|zip))\b(?!\s*\()")
ENV = re.compile(r"(?:os\.environ(?:\.get\(|\[)|os\.getenv\(|process\.env\.|process\.env\[)\s*[\"']?([A-Z][A-Z0-9_]+)")
BORING = {"package.json", "tsconfig.json", "package-lock.json"}


def is_test(rel):
    return bool(TEST_FILE.search(rel)) or rel.startswith("tests/") or "/tests/" in rel


def git(repo, *args, text=True):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=text)
    if r.returncode:
        raise SystemExit((r.stderr if text else r.stderr.decode()).strip() or "git " + args[0] + " ล้มเหลว")
    return r.stdout


def status(repo, base):
    """ไฟล์ → 'new' หรือ 'changed' เทียบ BASE รวมที่ยังไม่ commit"""
    out = {}
    for line in git(repo, "diff", "--no-renames", "--name-status", base, "--").splitlines():
        s, f = line.split("\t", 1)
        if s != "D":
            out[f] = "new" if s == "A" else "changed"
    for f in git(repo, "ls-files", "--others", "--exclude-standard").splitlines():
        out.setdefault(f, "new")
    return out


def findings_of(cfg):
    g = ec.build(cfg)
    an = ac.CodeAnalyzer(g, cfg)
    return an, apply_ignores(an.run(), cfg)[0]


def at_base(repo, base):
    """(key ของผลตรวจ, โหนดทั้งหมด) ของโค้ดที่ BASE — แตกลงโฟลเดอร์ชั่วคราว ไม่แตะ working tree"""
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(fileobj=io.BytesIO(git(repo, "archive", base, text=False))) as t:
            t.extractall(tmp, filter="data")
        # ให้เป็น git repo ด้วย จะได้เลือกไฟล์ด้วยกติกาเดียวกับฝั่งปัจจุบัน ไม่อย่างนั้นปัญหาเก่าดูเหมือนเพิ่งเกิด
        git(tmp, "init", "-q")
        git(tmp, "add", "-A", "-f")
        cwd = os.getcwd()
        os.chdir(tmp)
        try:
            cfg = ec.load_code_config()
            an, found = findings_of(cfg)
            return {f["key"] for f in found}, set(an.nodes)
        finally:
            os.chdir(cwd)


def resources(repo, files):
    """(ชนิด, ชื่อ) → ไฟล์ที่ใช้ · ชื่อที่เป็นตัวแปรหาค่าจาก const ที่เป็นสตริงใน repo"""
    src, const = {}, {}
    for rel in files:
        if not rel.endswith(TEXT):
            continue
        try:
            with open(os.path.join(repo, rel), encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            continue
        if rel.endswith(JS):
            text = js_blank(text, keep_strings=True, jsx=rel.endswith("x"))[0]
            for m in list(CONST.finditer(text)) + list(CONST_MORE.finditer(text)):
                const.setdefault(m.group(1), {})[rel] = m.group(3)
        src[rel] = text

    def value(name, rel):
        v = const.get(name, {})
        return v.get(rel) or (next(iter(v.values())) if len(set(v.values())) == 1 else None)

    out = {}

    def add(kind, name, rel):
        if name:
            out.setdefault((kind, name), set()).add(rel)

    for rel, text in src.items():
        if rel.endswith(JS):
            for m in STORE.finditer(text):
                add(m.group(1), m.group(3) or value(m.group(4), rel), rel)
            for m in IDB.finditer(text):
                add("indexedDB", m.group(2) or value(m.group(3), rel), rel)
            for m in API.finditer(text):
                add("api", m.group(1).rstrip("/"), rel)
        for m in ENV.finditer(text):
            add("env", m.group(1), rel)
        for m in DATA.finditer(text):
            if m.group(1) not in BORING:
                add("file", m.group(1), rel)
    return out


def css_classes(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return [(m.start(), m.group(1).strip()) for m in re.finditer(r"([^{}]+)\{", text) if not m.group(1).strip().startswith("@")]


def run(repo, base):
    cwd = os.getcwd()
    os.chdir(repo)
    try:
        cfg = ec.load_code_config()
        an, now = findings_of(cfg)
        st = status(repo, base)
        before, had = at_base(repo, base)
        tracked = [f for f in ec.tracked_files(repo) or [] if "/fixtures/" not in f and "node_modules/" not in f]
    finally:
        os.chdir(cwd)
    new = {f for f, s in st.items() if s == "new"}
    out = []

    def add(check, sev, key, file, line, msg, **ev):
        out.append({"check": check, "severity": sev, "key": f"{check}|{key}", "file": file, "line": line,
                    "message": msg, "evidence": ev})

    for f in now:  # S1
        if f["key"] not in before:
            add("S1", "info" if f["check"] == "C3" else f["severity"], f["key"], f["file"], f["line"],
                f"{f['check']}: {f['message']}")

    def fresh_node(nid):
        return ac.file_of(nid) in new or (nid.startswith("sym:") and nid not in had)

    pairs = {}  # S2
    for e in an.g.edges:
        if e["src"].split(":")[0] not in ("mod", "sym") or e["dst"].split(":")[0] not in ("mod", "sym"):
            continue
        a, b = ac.file_of(e["src"]), ac.file_of(e["dst"])
        fa, fb = fresh_node(e["src"]), fresh_node(e["dst"])
        if a != b and fa != fb and not is_test(a):
            pairs.setdefault((a, b, fa), {}).setdefault(ac.qual_of(e["dst"]), e.get("line", 1))
    for (a, b, fa), names in sorted(pairs.items()):
        way = "ของใหม่ใช้ของเดิม" if fa else "ของเดิมใช้ของใหม่"
        add("S2", "info", f"{a}|{b}" if (a in new) != (b in new) else f"{a}|{b}|{'new' if fa else 'old'}", a, min(names.values()), f"{way}: {a} → {b} ({', '.join(sorted(n for n in names if n)) or 'import'})")

    routes = {}  # S3
    for f in tracked:
        m = ROUTE.search(f)
        if m:
            routes["/" + (m.group(1) or m.group(2))] = f
    res = resources(repo, tracked)
    for (kind, name), users in sorted(res.items()):
        live = {u for u in users if not is_test(u)}
        if kind == "api" and live and name in routes:
            live.add(routes[name])  # ฝั่งที่ตอบ route นี้ก็เป็นผู้ร่วมใช้
        fresh, old = sorted(live & new), sorted(live - new)
        if kind == "api" and live and name not in routes and not any("[" in r for r in routes):
            add("S3", "error", f"api|{name}", sorted(live)[0], 1, f"เรียก {name} แต่ไม่มีไฟล์ route")
        elif fresh and old:
            add("S3", "info", f"{kind}|{name}", fresh[0], 1, f"{kind} “{name}” ใช้ทั้งของใหม่ ({', '.join(fresh)}) และของเดิม ({', '.join(old)})")
        elif fresh and (kind != "file" or len({f.rsplit(".", 1)[-1] == "py" for f in fresh}) > 1):
            add("S3", "info", f"{kind}|{name}", fresh[0], 1, f"{kind} “{name}” เป็นของใหม่ล้วน ({', '.join(fresh)})")
    for name, f in sorted(routes.items()):
        if f in new and not {u for u in res.get(("api", name), ()) if not is_test(u)}:
            add("S3", "warn", f"api|{name}", f, 1, f"route ใหม่ {name} ไม่มีใครเรียก")

    changes = ac.diff_ranges(repo, base, [os.path.relpath(r, repo) for r in cfg["_roots"]])  # S4
    known = an.known_files()
    for it in an.impact({f: r for f, r in changes.items() if f in known and not is_test(f)}):
        f = it["file"]
        for s in it["symbols"]:
            n = an.g.nodes.get(s, {})
            if n.get("kind") not in ("function", "class") or (f in new and not (n.get("exported") or n.get("lang") == "py")):
                continue
            hit = next(iter(an.impact({f: [(n["line"], n["end"])]})), {})
            if not hit.get("tests"):
                add("S4", "warn", ac.short(s), f, n["line"], f"{ac.short(s)} {'ใหม่' if f in new else 'ถูกแก้'} แต่ไม่มีเทสต์ไหนเดินถึง")

    css = {}  # S5
    for f in tracked:
        if f.endswith(".css"):
            with open(os.path.join(repo, f), encoding="utf-8") as fh:
                css[f] = fh.read()
    old_names = set(re.findall(r"\.([A-Za-z_][\w-]*)", " ".join(sel for f, t in css.items() if f not in new for _, sel in css_classes(t))))
    for f in sorted(set(css) & new):
        for pos, rule in css_classes(css[f]):
            for sel in re.split(r",(?![^(]*\))", rule):
                first = re.split(r"[\s>+~]", sel.strip(), maxsplit=1)[0]
                names = set(re.findall(r"\.([A-Za-z_][\w-]*)", sel))
                own = names - old_names
                if not own:
                    add("S5", "warn", f"{f}|{sel.strip()}", f, css[f][:pos].count("\n") + 1, f"กฎ “{sel.strip()}” ไม่มี class ของใหม่กำกับ จึงมีผลกับหน้าเดิมด้วย", first=first)
    return out, cfg, st, an


def main(argv=None):
    ap = argparse.ArgumentParser(description="ตรวจรอยต่อระหว่างงานใหม่กับของเดิม")
    ap.add_argument("base")
    ap.add_argument("--json")
    ap.add_argument("--keys", action="store_true")
    ap.add_argument("--all", action="store_true", help="แสดงระดับ info ด้วย")
    a = ap.parse_args(argv)
    repo = ec.git_toplevel(os.getcwd())
    found, cfg, st, _ = run(repo, a.base)
    found, skipped, _ = apply_ignores(found, cfg)
    ac.write_json(a.json, {"findings": found, "skipped": skipped})
    n = {s: sum(f["severity"] == s for f in found) for s in RANK}
    print(f"graph-review seam — ใหม่ {sum(s == 'new' for s in st.values())} ไฟล์ · แก้ของเดิม {sum(s == 'changed' for s in st.values())} ไฟล์ เทียบ {a.base}\n"
          f"สรุป: ❌ {n['error']} · ⚠️ {n['warn']} · ℹ️ {n['info']}")
    for c in CHECKS:
        items = sorted((f for f in found if f["check"] == c), key=lambda f: (RANK[f["severity"]], f["key"]))
        print(f"\n{c} {CHECKS[c]} ({len(items)})")
        for f in items:
            if f["severity"] != "info" or a.all:
                print(f"  {ICON[f['severity']]} {f['file']}:{f['line']}  {f['message']}" + (f"\n      key: {f['key']}" if a.keys else ""))
        if not a.all and any(f["severity"] == "info" for f in items):
            print("  ใส่ --all เพื่อดูระดับ info")
    return 1 if n["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
