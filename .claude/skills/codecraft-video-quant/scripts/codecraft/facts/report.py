"""`cc facts`: run every check and write facts.md, the report the user reads."""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from ..episode import manifest, timeline as T
from . import decisions, evidence, glossary
from .claims import GUIDE, exemptions, FactsError, Finding, load, viewer_text
from .decisions import STATE, accepted, inputs_digest, last_check, reapproval, tie, unaccepted
from .numbers import numbers_in
from .reviewer import brief, check_review, import_review, ReviewError, saved_review
from .rules import UNCONFIRMED, check, check_evidence, sources


def run(ep_dir: Path | str, offline: bool = False, refetch: bool = False) -> list[Finding]:
    """Every finding: the episode's own files, its evidence, then the reviewer. Stores the result and writes facts.md."""
    ep_dir = Path(ep_dir)
    found = check(ep_dir)
    if not any(f.scene == "facts.json" for f in found):         # if the file itself is wrong, nothing else can be trusted
        found = found + check_evidence(ep_dir, offline, refetch) + check_review(ep_dir)
    evidence.write_json(ep_dir.joinpath(*STATE), {"inputs": inputs_digest(ep_dir), "findings": [f.__dict__ for f in found]})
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
    ok, still = accepted(ep_dir), unaccepted(ep_dir, findings)
    taken = [f for f in findings if f.level == "block" and f not in still]
    judge = [f for f in findings if f.level == "judge"]
    one = lambda text: " ".join(str(text).split())           # a reviewer's words never start a line of their own
    line = lambda f: f"- **{f.scene}** {one(f.thai or f.message)}"
    try:
        facts = load(ep_dir)
    except FactsError:
        facts = {}
    unopened = {f.claim_id for f in judge if f.message.startswith(UNCONFIRMED)}
    out = [f"# ผลตรวจเนื้อหา: {T.load(ep_dir)['episode'].get('title', '')}", "",
           f"ต้องแก้ {len(still)} ข้อ · ให้คุณตัดสิน {len(judge)} ข้อ"
           + (f" · ยังไม่ได้ยืนยันแหล่งอ้างอิง {len(unopened)} ข้อ" if unopened else ""), "",
           "การตรวจนี้ลดข้อผิดพลาด แต่ไม่รับประกันว่าเนื้อหาถูกทั้งหมด ผู้ตรวจเป็น AI และพลาดได้", "",
           f"## ต้องแก้ก่อนไปต่อ ({len(still)})", "", *(map(line, still) if still else ["ไม่มี"]), ""]
    if taken:
        out += ["### ข้อที่คุณยอมรับไว้แล้ว", "", *[f"{line(f)} (คุณบอกว่า: {one(ok[f.claim_id]['note'])})" for f in taken], ""]
    out += [f"## ให้คุณตัดสิน ({len(judge)})", ""]
    for scene in dict.fromkeys(sorted((f.scene for f in judge), key=lambda s: (not re.fullmatch(r"s\d+", s), s))):
        out += [f"### {scene}", "", *[f"- {one(f.thai or f.message)}" for f in judge if f.scene == scene], ""]
    out += [*([] if judge else ["ไม่มี", ""]), "## ผู้เขียนระบุว่าไม่ต้องมีแหล่งอ้างอิง", ""]
    free = exemptions(ep_dir) if facts else []
    out += [f"- **{where}** «{one(what)}» เหตุผลของผู้เขียน: {one(why)}" for where, what, why in free] or ["ไม่มี"]
    out += ["", "## ผ่านแล้ว", ""]
    flagged = {i for f in findings if f.level == "block" for i in (f.claim_id, f.claim_id.split(":")[0])}
    noted = {f.claim_id for f in judge}
    wrong_in = {f.scene for f in findings if f.level == "block" and not f.claim_id.endswith("unreviewed")}
    passed = []
    for c in facts.get("claims") or []:
        ev = c.get("evidence") or {}
        src = ev.get("url") or " และ ".join(ev[k] for k in ("script", "data") if ev.get(k))
        bad_script = ev.get("script") and f"rerun:{ev['script']}" in flagged
        if c.get("kind") in ("computed", "sourced") and c.get("id") not in flagged and not bad_script \
                and not wrong_in & set(c.get("scenes") or []) and c.get("id") not in unopened:
            if c["kind"] == "sourced":
                how = "พบข้อความที่อ้างในหน้านี้"
            else:
                how = ("ตัวเลขตรงกับข้อมูล" if sources(c) else "มาจากข้อมูลของตอน ไม่มีตัวเลขให้เทียบ") + \
                      (" และรันซ้ำได้ผลเดิม" if ev.get("script") else "")
            how += " · มีข้อสังเกตด้านบน" if c.get("id") in noted else ""
            passed.append(f"- **{', '.join(c.get('scenes') or [])}** «{one(c.get('says'))}» ที่มา: {one(src)} ({how})")
    out += passed or ["ไม่มี"]
    out += ["", "## ใครตรวจ", ""]
    who: dict[tuple, list[str]] = {}
    try:
        seen = (saved_review(ep_dir) or {}).get("scenes", {})
    except ReviewError:
        seen = {}
    for sid, e in seen.items():
        who.setdefault((e.get("by"), bool(e.get("independent"))), []).append(sid)
    for (by, independent), ids in who.items():
        kind = "ผู้ตรวจอิสระ ไม่ได้เขียนบทนี้" if independent else "ผู้เขียนบทตรวจงานตัวเอง น่าเชื่อถือน้อยกว่าผู้ตรวจอิสระ"
        out.append(f"- {one(by)} ({kind}): ฉาก {', '.join(ids)}")
    out += [] if who else ["ยังไม่มีผู้ตรวจ"]
    path = ep_dir / "facts.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return path


def _starter(ep_dir: Path) -> str:
    lines = [f"No facts.json in {ep_dir}. Write one ({GUIDE} shows how): one claim for each thing the video states,",
             "with where it comes from. These scenes need claims; numbers must each be tied to a source:"]
    for s in T.load(ep_dir)["scenes"]:
        nums = sorted({n for _, t in viewer_text(s) for n in numbers_in(t)})
        lines.append(f"  {s['id']}  numbers: {', '.join(nums) or 'none'}")
    return "\n".join(lines)


def _print(ep: Path, findings: list[Finding], as_json: bool) -> int:
    still = unaccepted(ep, findings)
    for f in findings:
        label = "FIX" if f in still else "ok'd" if f.level == "block" else f.level.upper()
        print(f"{label:5} {f}")
    print(f"facts: {'PASS' if not still else f'{len(still)} to fix'}, {sum(f.level == 'judge' for f in findings)} for the user to judge")
    if as_json:
        print(json.dumps({"ok": not still, "findings": [f.__dict__ for f in findings]}, ensure_ascii=False))
    return 1 if still else 0


def facts_main(argv: list[str]) -> int:
    """cc facts <episode_dir> [brief | import <answer> --by <name> (--independent | --self) | accept <id> --note "..."]"""
    ap = argparse.ArgumentParser(prog="cc facts", description="Check the episode's claims: every number against its "
                                 "data, every claim against its source, and the script by an independent reviewer.",
                                 epilog="brief: write the reviewer's work order. import: store the reviewer's answer. "
                                 "accept: record that the user accepts one finding as it stands.")
    ap.add_argument("episode_dir")
    ap.add_argument("action", nargs="?", default="check", choices=("check", "brief", "import", "accept"))
    ap.add_argument("target", nargs="?", help="import: the file holding the reviewer's answer. accept: the finding's id")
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
        if not a.json:
            print(f"report for the user: {ep / 'facts.md'}")
        return _print(ep, run(ep, a.offline, a.refetch), a.json)
    except (ReviewError, glossary.GlossaryError) as e:
        print(e)
        return 2
    except FactsError as e:
        print(_starter(ep) if "not found" in str(e) else e)
        return 2
