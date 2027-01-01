"""`cc facts`: run every check and write facts.md, the report the user reads."""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from ..episode import manifest, timeline as T
from ..files import write_json, write_text
from . import decisions, evidence, glossary
from .claims import GUIDE, exemptions, FactsError, Finding, load, sources, starter
from .decisions import STATE, accepted, inputs_digest, last_check, reapproval, tie, unaccepted
from .numbers import NAMED_UNIT, unit_of
from .reviewer import brief, check_review, import_review, ReviewError, saved_review, scene_digests
from .rules import UNCONFIRMED, check, check_evidence


def run(ep_dir: Path | str, offline: bool = False, refetch: bool = False) -> list[Finding]:
    """Every finding: the episode's own files, its evidence, then the reviewer. Stores the result and writes facts.md."""
    ep_dir = Path(ep_dir)
    found = check(ep_dir)
    if why := evidence.prices_to_get(ep_dir):                   # its numbers are not wrong: they cannot be made here yet
        raise FactsError(f"{why}. Nothing was checked and facts.md is as it was")
    if not any(f.scene == "facts.json" for f in found):         # if the file itself is wrong, nothing else can be trusted
        found = found + check_evidence(ep_dir, offline, refetch) + check_review(ep_dir)
    write_json(ep_dir.joinpath(*STATE), {"inputs": inputs_digest(ep_dir), "findings": [f.__dict__ for f in found]}, indent=1)
    found = found + reapproval(ep_dir)          # not stored: it is cleared by the user's yes, not by a new check
    report(ep_dir, found)
    return found


def accept(ep_dir: Path | str, finding_id: str, note: str) -> None:
    """Record that the user accepts one blocking finding as it stands."""
    ep_dir = Path(ep_dir)
    found = decisions.blockers(ep_dir)
    if any(f.claim_id in ("stale", "no-facts") for f in found):
        raise ReviewError(found[0].message)
    if finding_id == "approval":
        raise ReviewError("this cannot be accepted: the words changed after step 3, so the user approves the storyboard again "
                          '(`cc gate <episode_dir> approve 3 --note "<their words>"`)')
    if finding_id.endswith("unreviewed") or any(f.claim_id == finding_id and f.scene == "facts.json" for f in found):
        raise ReviewError("this cannot be accepted: it is missing work, not a judgement. An unreviewed scene needs a reviewer "
                          "(`cc facts <episode_dir> brief`); the user may be that reviewer and answer the brief themselves")
    match = [f for f in found if f.claim_id == finding_id]
    if not match:
        raise ReviewError(f"{finding_id!r} is not an open finding; open ones are: {', '.join(f.claim_id for f in found) or 'none'}")
    ok = accepted(ep_dir)
    ok[finding_id] = {"note": note, "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      "tie": tie(ep_dir, match[0]), "finding": match[0].message}
    manifest.update(ep_dir, facts_accepted=ok)
    report(ep_dir, [Finding(**f) for f in last_check(ep_dir)["findings"]] + reapproval(ep_dir))


def report(ep_dir: Path | str, findings: list[Finding]) -> Path:
    """facts.md: one page in Thai for the user to read beside the storyboard."""
    ep_dir = Path(ep_dir)
    try:
        claims, free = load(ep_dir).get("claims") or [], exemptions(ep_dir)
    except FactsError:
        claims, free = [], []
    still, judge = unaccepted(ep_dir, findings), [f for f in findings if f.level == "judge"]
    unopened = {f.claim_id for f in judge if f.message.startswith(UNCONFIRMED)}
    out = [f"# ผลตรวจเนื้อหา: {T.load(ep_dir)['episode'].get('title', '')}", "",
           f"ต้องแก้ {len(still)} ข้อ · ให้คุณตัดสิน {len(judge)} ข้อ"
           + (f" · ยังไม่ได้ยืนยันแหล่งอ้างอิง {len(unopened)} ข้อ" if unopened else ""), "",
           "การตรวจนี้ลดข้อผิดพลาด แต่ไม่รับประกันว่าเนื้อหาถูกทั้งหมด ผู้ตรวจเป็น AI และพลาดได้", "",
           "## ตรวจอะไรแล้ว ยังไม่ได้ตรวจอะไร", "", *_looked_at(ep_dir, claims, findings, unopened), "",
           *_to_fix(ep_dir, findings, still), *_to_judge(judge),
           "## ผู้เขียนระบุว่าไม่ต้องมีแหล่งอ้างอิง", "",
           *([f"- **{where}** «{_one(what)}» เหตุผลของผู้เขียน: {_one(why)}" for where, what, why in free] or ["ไม่มี"]), "",
           "## ผ่านแล้ว", "", *(_passed(claims, findings, unopened) or ["ไม่มี"]), "",
           "## ใครตรวจ", "", *(_who(ep_dir) or ["ยังไม่มีผู้ตรวจ"])]
    path = ep_dir / "facts.md"
    write_text(path, "\n".join(out) + "\n")
    return path


def _one(text) -> str:
    """On one line: a reviewer's words never start a line of their own."""
    return " ".join(str(text).split())


def _looked_at(ep_dir: Path, claims: list[dict], findings: list[Finding], unopened: set[str]) -> list[str]:
    """What each check covered, and what it left out: a clean page must not look as if everything had been looked at."""
    if any(f.scene == "facts.json" for f in findings):
        return ["- ยังไม่ได้ตรวจแหล่งอ้างอิง สคริปต์ข้อมูล และผู้ตรวจ: ต้องแก้ไฟล์ facts.json ให้ถูกรูปแบบก่อน"]
    flagged = _flagged(findings)
    tied = [(said, src) for c in claims if c["id"] not in flagged for said, src in (c.get("numbers") or {}).items()]
    stored = [(said, src.partition("#")[2]) for said, src in tied if isinstance(src, str) and "#" in src]
    excused = sum(isinstance(src, dict) for _, src in tied)
    out = [f"ตัวเลข: เทียบกับข้อมูลของตอนแล้ว {len(stored)} ตัว" + (f" · ผู้เขียนให้เหตุผลแทนที่มา {excused} ตัว" if excused else "")]
    if shares := [(said, name) for said, name in stored if unit_of(said)]:
        unnamed = list(dict.fromkeys(said for said, name in shares if not NAMED_UNIT.search(name)))
        out.append(f"หน่วย: เขียนเป็น % หรือ bps {len(shares)} ตัว " + (
            f"ชื่อข้อมูลไม่บอกหน่วย {len(unnamed)} ตัว ({', '.join(unnamed)}) ต้องดูเอง" if unnamed else "ชื่อข้อมูลบอกหน่วยครบ"))
    if scripts := {c["evidence"]["script"] for c in claims if (c.get("evidence") or {}).get("script")}:
        out.append(f"สคริปต์ข้อมูล: รันซ้ำแล้วได้ผลเดิม {sum((ep_dir / s).is_file() and f'rerun:{s}' not in flagged for s in scripts)} จาก {len(scripts)} ไฟล์")
    if pages := {c["id"] for c in claims if c.get("kind") == "sourced"}:
        out.append(f"แหล่งอ้างอิง: เปิดหน้าแล้วพบข้อความที่อ้าง {len(pages - unopened - flagged)} จาก {len(pages)} ข้อ"
                   + (f" · ยังไม่ได้เปิดหน้าอ้างอิง {len(pages & unopened)} ข้อ" if pages & unopened else ""))
    out += [_read_by(ep_dir), "ยังไม่ได้ตรวจในหน้านี้: ภาพอ่านออกไหม (ดูจาก storyboard) เสียงอ่านถูกไหม (ฟังตอนลงเสียง)"]
    return [f"- {line}" for line in out]


def _read_by(ep_dir: Path) -> str:
    """How many scenes a reviewer has read as they are now: these words, resting on these results."""
    try:
        now, seen = scene_digests(ep_dir), (saved_review(ep_dir) or {}).get("scenes", {})
    except (FactsError, ReviewError):
        return "ข้อสรุป: ยังไม่ได้ตรวจ"
    current = [seen[sid] for sid, digest in now.items() if (seen.get(sid) or {}).get("digest") == digest]
    fresh = sum(bool(entry.get("independent")) for entry in current)
    return (f"ข้อสรุป: ผู้ตรวจอิสระอ่านแล้ว {fresh} จาก {len(now)} ฉาก (คำและข้อมูลชุดปัจจุบัน)"
            + (f" · ผู้เขียนตรวจเอง {len(current) - fresh} ฉาก" if len(current) > fresh else ""))


def _to_fix(ep_dir: Path, findings: list[Finding], still: list[Finding]) -> list[str]:
    line = lambda f: f"- **{f.scene}** {_one(f.thai or f.message)}"
    out = [f"## ต้องแก้ก่อนไปต่อ ({len(still)})", "", *(map(line, still) if still else ["ไม่มี"]), ""]
    ok = accepted(ep_dir)
    if taken := [f for f in findings if f.level == "block" and f not in still]:
        out += ["### ข้อที่คุณยอมรับไว้แล้ว", "", *[f"{line(f)} (คุณบอกว่า: {_one(ok[f.claim_id]['note'])})" for f in taken], ""]
    return out


def _to_judge(judge: list[Finding]) -> list[str]:
    out = [f"## ให้คุณตัดสิน ({len(judge)})", "", *([] if judge else ["ไม่มี", ""])]
    for scene in dict.fromkeys(sorted((f.scene for f in judge), key=lambda s: (not re.fullmatch(r"s\d+", s), s))):
        out += [f"### {scene}", "", *[f"- {_one(f.thai or f.message)}" for f in judge if f.scene == scene], ""]
    return out


def _flagged(findings: list[Finding]) -> set[str]:
    """The claims (and scenes, and scripts) with something left to fix."""
    return {i for f in findings if f.level == "block" for i in (f.claim_id, f.claim_id.split(":")[0])}


def _passed(claims: list[dict], findings: list[Finding], unopened: set[str]) -> list[str]:
    """Claims tied to data or to a page, with nothing left to fix in them, their script or their scenes. None, while facts.json itself is wrong."""
    if any(f.scene == "facts.json" for f in findings):
        return []
    flagged = _flagged(findings)
    noted = {f.claim_id for f in findings if f.level == "judge"}
    wrong_in = {f.scene for f in findings if f.level == "block" and not f.claim_id.endswith("unreviewed")}
    out = []
    for c in claims:
        ev, where = c.get("evidence") or {}, c.get("scenes") or []
        if c.get("kind") not in ("computed", "sourced") or {c.get("id"), f"rerun:{ev.get('script')}"} & flagged \
                or wrong_in & set(where) or c.get("id") in unopened:
            continue
        src = ev.get("url") or " และ ".join(ev[k] for k in ("script", "data") if ev.get(k))
        out.append(f"- **{', '.join(where)}** «{_one(c.get('says'))}» ที่มา: {_one(src)} "
                   f"({_how(c)}{' · มีข้อสังเกตด้านบน' if c.get('id') in noted else ''})")
    return out


def _how(c: dict) -> str:
    if c["kind"] == "sourced":
        return "พบข้อความที่อ้างในหน้านี้"
    return ("ตัวเลขตรงกับข้อมูล" if sources(c) else "มาจากข้อมูลของตอน ไม่มีตัวเลขให้เทียบ") + \
        (" และรันซ้ำได้ผลเดิม" if (c.get("evidence") or {}).get("script") else "")


def _who(ep_dir: Path) -> list[str]:
    try:
        seen = (saved_review(ep_dir) or {}).get("scenes", {})
    except ReviewError:
        seen = {}
    who: dict[tuple, list[str]] = {}
    for sid, e in seen.items():
        who.setdefault((e.get("by"), bool(e.get("independent"))), []).append(sid)
    kind = {True: "ผู้ตรวจอิสระ ไม่ได้เขียนบทนี้", False: "ผู้เขียนบทตรวจงานตัวเอง น่าเชื่อถือน้อยกว่าผู้ตรวจอิสระ"}
    return [f"- {_one(by)} ({kind[independent]}): ฉาก {', '.join(ids)}" for (by, independent), ids in who.items()]


def _starter(ep_dir: Path) -> str:
    """Write the first facts.json and say what is left to do in it."""
    facts = starter(ep_dir)
    write_json(ep_dir / "facts.json", facts, indent=1)
    brought = sum(bool(c["kind"]) for c in facts["claims"])
    return (f"wrote {ep_dir / 'facts.json'}: {len(facts['claims'])} claims to finish, one a scene, each with the scene's words and every "
            "number the viewer meets there" + (f" ({brought} with the source their numbers have on the sheet in script.md)" if brought else "")
            + f".\nFinish it ({GUIDE}): `kind`, `evidence` and the source of each number; one claim for each statement, so a scene that "
            'makes two gets two; a scene that states nothing goes to "no_claims" with the reason. Nothing is checked yet: `cc facts` again.')


def _print(ep: Path, findings: list[Finding], as_json: bool) -> int:
    still = unaccepted(ep, findings)
    for f in findings:
        label = "FIX" if f in still else "ok'd" if f.level == "block" else f.level.upper()
        print(f"{label:5} {f}")
    print(f"facts: {'PASS' if not still else f'{len(still)} to fix'}, {sum(f.level == 'judge' for f in findings)} for the user to judge")
    if as_json:
        print(json.dumps({"ok": not still, "findings": [f.__dict__ for f in findings]}, ensure_ascii=False))
    return 1 if still else 0


def _page(ep: Path, url: str | None) -> int:
    if not url:
        print("usage: cc facts <episode_dir> page <url>")
        return 2
    path, state = evidence.keep_page(ep, url)
    if path is None:
        print(f"{url}: " + ("no such page" if state == "missing" else "the tool cannot read it (blocked, a PDF, or it needs JavaScript); find another source. When no page opens at all, this machine's network is closed: references/new-machine.md"))
        return 1
    print(f"{path} ({path.stat().st_size // 1000} kB)" + ("; only the start of a very long page" if state == "cut" else "")
          + "\nCopy the passage for facts.json from this file: the check looks for it in the same text.")
    return 0


def facts_main(argv: list[str]) -> int:
    """cc facts <episode_dir> [brief | import <answer> --by <name> (--independent | --self) | accept <id> --note "..."]"""
    ap = argparse.ArgumentParser(prog="cc facts", description="Check the episode's claims: every number against its "
                                 "data, every claim against its source, and the script by an independent reviewer.",
                                 epilog="page: keep a web page's text to read and quote from. brief: write the reviewer's work order. import: store the reviewer's answer. "
                                 "accept: record that the user accepts one finding as it stands.")
    ap.add_argument("episode_dir")
    ap.add_argument("action", nargs="?", default="check", choices=("check", "page", "brief", "import", "accept"))
    ap.add_argument("target", nargs="?", help="page: the address. import: the file holding the reviewer's answer. accept: the finding's id")
    ap.add_argument("--scenes", help="brief: comma-separated scene ids, to re-check only what changed")
    ap.add_argument("--by", help="import: who reviewed (a model or a person)")
    who = ap.add_mutually_exclusive_group()
    who.add_argument("--independent", action="store_true", help="import: the reviewer did not write the script and did not see the writing session")
    who.add_argument("--self", action="store_true", dest="own", help="import: the writer checked their own work (shown to the user as weaker)")
    ap.add_argument("--note", help="accept: what the user said, in their words")
    ap.add_argument("--offline", action="store_true", help="do not open source pages; they are reported as not confirmed")
    ap.add_argument("--refetch", action="store_true", help="open every source page again instead of using the remembered answer")
    ap.add_argument("--json", action="store_true", help="print one JSON line with the result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    try:
        if a.action == "page":
            return _page(ep, a.target)
        if a.action == "brief":
            out = brief(ep, [s for s in a.scenes.split(",") if s] if a.scenes else None)
            print(f"brief: {out}\nGive it to a reviewer that did not write the script and cannot see this session, then:\n"
                  f"  cc facts {ep} import <their answer> --by <who> --independent")
            return 0
        if a.action == "import":
            if not a.target or not a.by or not (a.independent or a.own):
                print("usage: cc facts <episode_dir> import <answer file> --by <who reviewed> (--independent | --self)")
                return 2
            if not Path(a.target).is_file():
                print(f"{a.target} not found: save the reviewer's whole answer to a file and give its path")
                return 2
            for sid in import_review(ep, Path(a.target).read_text(encoding="utf-8", errors="replace"), a.by, a.independent):
                print(f"not stored: {sid} changed after that brief was written; `cc facts {ep} brief --scenes {sid}`")
        if a.action == "accept":
            if not a.target or not (a.note or "").strip():
                print('usage: cc facts <episode_dir> accept <finding id> --note "<what the user said>"\n'
                      "Only the user accepts a finding. Ask them; never accept on their behalf.")
                return 2
            accept(ep, a.target, a.note)
            print(f"accepted {a.target}. facts.md updated.")
            return 0
        found = run(ep, a.offline, a.refetch)
        if not a.json:
            print(f"report for the user: {ep / 'facts.md'}")
        return _print(ep, found, a.json)
    except (ReviewError, glossary.GlossaryError) as e:
        print(e)
        return 2
    except FactsError as e:
        print(_starter(ep) if "not found" in str(e) else e)
        return 2
