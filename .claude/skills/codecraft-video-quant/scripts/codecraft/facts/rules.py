"""The checks a machine can make: every claim has a source, and every number matches its data."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from ..episode import shape, timeline as T
from . import evidence, glossary
from .claims import GUIDE, Finding, load, viewer_text
from .numbers import inside, lookup, number_key, numbers_around, numbers_in, safe, same_number, squash

KINDS = ("computed", "sourced", "advice")
UNCONFIRMED = "source not confirmed"
MIN_PASSAGE = evidence.MIN_PASSAGE
NUMBER_WORD = "(?:หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ยี่|เอ็ด|ร้อย|พัน|หมื่น|แสน|ล้าน)"
# Words that claim an amount or a certainty the tool cannot compare with data: the user judges them.
JUDGE_WORDS = ("ครึ่ง", "เท่าตัว", "สองเท่า", "สามเท่า", "หลายเท่า", "ส่วนใหญ่", "เกือบทั้งหมด",
               "การันตี", "แน่นอน", "ทุกครั้ง", "เสมอ", "ไม่มีทางขาดทุน", "ไม่มีวันขาดทุน", "ชัวร์", "รับประกัน")
# An amount written in words cannot be compared with data either: the whole phrase goes to the user.
JUDGE_RE = re.compile(rf"{NUMBER_WORD}+\s*(?:เปอร์เซ็นต์|%|บาท|ดอลลาร์|เท่า)|{NUMBER_WORD}+\s*(?:ใน|ส่วน)\s*{NUMBER_WORD}+|"
                      + "|".join(map(re.escape, JUDGE_WORDS)) + r"|\d\s*เท่า")
SPEC = {"claims": [{"id!": shape.TEXT, "scenes!": [shape.TEXT], "says!": shape.TEXT, "kind!": shape.TEXT,
                    "why": shape.TEXT, "true_only_if": shape.TEXT,
                    "viewer_is_told": {"scene!": shape.TEXT, "words!": shape.TEXT},
                    "evidence": {"script": shape.TEXT, "data": shape.TEXT, "url": shape.TEXT, "passage": shape.TEXT},
                    "numbers": shape.MAP}],
        "no_claims": shape.MAP}


def _backs(ep_dir: Path, claim: dict, written: str, before: str, after: str = "") -> str | None:
    """Why this claim does not back `written`, or None when it does."""
    for key, src in (claim.get("numbers") or {}).items():
        if isinstance(src, dict) and src.get("why"):
            if number_key(key) == number_key(written):
                return None
        elif src == "passage":
            if number_key(written) in map(number_key, numbers_in((claim.get("evidence") or {}).get("passage", ""))):
                return None
        elif isinstance(src, str):
            try:
                value = lookup(ep_dir, src)
            except ValueError:
                continue
            if same_number(written, value, before, after):
                return None
    return "no claim backs it"


def check(ep_dir: Path | str) -> list[Finding]:
    """Everything that can be judged from the episode's own files: no network, nothing run."""
    ep_dir = Path(ep_dir)
    tl, facts = T.load(ep_dir), load(ep_dir)
    out = [Finding("block", "facts.json", path or "facts.json", f"{path}: {msg}") for path, msg in shape.walk(facts, SPEC, "")]
    out += [Finding("block", "facts.json", f"claims[{i}].scenes", f"claims[{i}].scenes: name at least one scene the claim is made in")
            for i, c in enumerate(facts.get("claims") or []) if not c.get("scenes")]
    if out:
        return out
    claims, quiet = facts.get("claims") or [], facts.get("no_claims") or {}
    texts = {s["id"]: viewer_text(s) for s in tl["scenes"]}
    squashed = {sid: [squash(t) for _, t in fields] for sid, fields in texts.items()}
    said_in = lambda words, sid: any(squash(words) in t for t in squashed.get(sid, ()))
    seen: set[str] = set()
    block = lambda scene, cid, msg, thai="": out.append(Finding("block", scene, cid, msg, thai))

    for c in claims:
        cid, where = c["id"], c["scenes"]
        if cid in seen:
            block("facts.json", cid, f"claim id {cid} is used more than once")
        seen.add(cid)
        if unknown := [s for s in where if s not in texts]:
            block("facts.json", cid, f"scene {', '.join(unknown)} is not in the timeline; scenes are: {', '.join(texts)}")
            continue
        if c["kind"] not in KINDS:
            block(where[0], cid, f"kind {c['kind']!r} is not allowed; choose one of: {', '.join(KINDS)}")
            continue
        if not any(said_in(c["says"], s) for s in where):
            block(where[0], cid, f"the words {c['says']!r} are not in {', '.join(where)}; quote the script exactly as the "
                                 "viewer hears or reads it", f"ข้ออ้าง «{c['says']}» ไม่ตรงกับคำในฉาก {', '.join(where)}")
        ev = c.get("evidence") or {}
        if c["kind"] == "computed":
            for key in ("script", "data"):
                if not ev.get(key) or ev[key] == "sim":
                    continue
                if not inside(ep_dir, ev[key]):
                    block(where[0], cid, f"evidence.{key}: {ev[key]} must be inside the episode folder")
                elif not (ep_dir / ev[key]).is_file():
                    block(where[0], cid, f"evidence.{key}: {ev[key]} not found in the episode folder")
                elif key == "script" and (ep_dir / ev[key]).resolve().parent == ep_dir.resolve():
                    block(where[0], cid, f"evidence.script: {ev[key]} sits beside timeline.json; keep a data script in a folder "
                                         "of its own, such as data/ (the check runs it again on a copy of its folder)")
            if not ev.get("script") and not ev.get("data"):
                block(where[0], cid, 'a computed claim needs evidence: {"script": "data/<file>.py"} or {"data": "data/<file>"} '
                                     '(or "sim" for a chart the toolkit simulates)')
        elif c["kind"] == "sourced":
            url, passage = ev.get("url", ""), ev.get("passage", "")
            if not re.match(r"https?://\S+$", url) or len(squash(passage)) < MIN_PASSAGE:
                block(where[0], cid, "a sourced claim needs evidence.url (http or https) and evidence.passage: an exact "
                                     f"quote from that page, at least {MIN_PASSAGE} characters")
        elif not c.get("why"):
            block(where[0], cid, 'an advice claim needs "why": the reasoning the reviewer can test')
        for key, src in (c.get("numbers") or {}).items():
            if isinstance(src, str) and src != "passage":
                try:
                    lookup(ep_dir, src)
                except ValueError as e:
                    block(where[0], cid, f"numbers[{key!r}]: {e}")
            elif not (src == "passage" or (isinstance(src, dict) and src.get("why"))):
                block(where[0], cid, f'numbers[{key!r}]: write "data/<file>.json#key", "passage", or {{"why": "..."}}')
        if c.get("true_only_if"):
            told = c.get("viewer_is_told")
            if not told:
                out.append(Finding("judge", where[0], cid, f"true only if {c['true_only_if']!r}, and the viewer is never told; "
                                   'say it in the scene and quote it in "viewer_is_told", or leave it to the user',
                                   f"«{c['says']}» จริงเฉพาะเมื่อ: {c['true_only_if']} แต่คลิปไม่ได้บอกคนดู"))
            elif not said_in(told["words"], told["scene"]):
                block(where[0], cid, f"viewer_is_told: the words {told['words']!r} are not in {told['scene']}",
                      f"เงื่อนไข «{c['true_only_if']}» ยังไม่ได้บอกคนดูในฉาก {told['scene']}")

    for sid, fields in texts.items():
        mine = [c for c in claims if sid in c["scenes"] and c["kind"] in KINDS]
        if fields and not mine and not str(quiet.get(sid) or "").strip():
            block(sid, f"{sid}:no-claim", f'no claim covers {sid}; add one, or give a reason in "no_claims": {{"{sid}": "..."}}',
                  f"ฉาก {sid} ยังไม่มีข้ออ้างหรือเหตุผลว่าทำไมไม่มี")
        done: set[str] = set()
        for path, text in fields:
            # a label beside a number on screen ("Max Drawdown" above 20.3) says what the number is
            beside = " ".join(t for q, t in fields if q != path and q.rpartition(".")[0] == path.rpartition(".")[0] != "")
            for written, before, after in numbers_around(text):
                if number_key(written) in done:
                    continue
                done.add(number_key(written))
                if any(_backs(ep_dir, {"numbers": {k: v for k, v in (c.get("numbers") or {}).items() if number_key(k) == number_key(written)},
                                       "evidence": c.get("evidence")}, written, f"{beside} {before}", after) is None for c in mine):
                    continue
                refs = [f"{src} is {safe(ep_dir, src)}" for c in mine for k, src in (c.get("numbers") or {}).items()
                        if number_key(k) == number_key(written) and isinstance(src, str)]
                if refs:
                    block(sid, f"{sid}:{written}", f"{path} says {written} but {'; '.join(refs)}",
                          f"ฉาก {sid} บอกว่า {written} แต่ข้อมูลคือ {'; '.join(refs)}")
                else:
                    block(sid, f"{sid}:{written}", f"the number {written} in {path} has no source; add it to the `numbers` "
                                                    f"of a claim for {sid}", f"ตัวเลข {written} ในฉาก {sid} ยังไม่มีที่มา")
            for m in JUDGE_RE.finditer(text):
                if m.group() not in done:
                    done.add(m.group())
                    out.append(Finding("judge", sid, f"{sid}:{m.group()}", f"{path} says {m.group()!r}: an amount or a "
                                       "certainty the tool cannot compare with data", f"ฉาก {sid} ใช้คำว่า «{m.group()}»: {text}"))

    settled = glossary.load(ep_dir)
    for sid, fields in texts.items():
        seen: set[tuple] = set()
        for path, text in fields:
            for kind, word, entry in glossary.problems(settled, text):
                if (kind, word.lower()) in seen:
                    continue
                seen.add((kind, word.lower()))
                if kind == "word":
                    block(sid, f"{sid}:word:{word}", f"{path} says {word!r}; the channel says {entry['use']!r} (glossary). Reword it; "
                          "only the user changes a settled word", f"ฉาก {sid} ใช้คำว่า «{word}» ช่องเราใช้คำว่า «{entry['use']}»")
                else:
                    block(sid, f"{sid}:term:{word}", f"{path} uses the term {word!r}, which the channel has not settled. Find how "
                          "Thai sources write it, show the user the choices with those sources, and after their yes add it to "
                          f"{glossary.project_file(ep_dir).parent.name}/glossary.json ({GUIDE})",
                          f"คำว่า «{word}» ในฉาก {sid} ยังไม่อยู่ในคลังคำศัพท์ของช่อง ต้องให้คุณเลือกก่อนว่าจะใช้คำไหน")

    seo = ep_dir / "seo.json"
    if seo.is_file():
        try:
            fields = json.loads(seo.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            fields = {}
            block("seo.json", "seo:unreadable", f"seo.json is not valid JSON, so its title and description were not checked: {e}",
                  "ไฟล์ seo.json เสีย จึงยังไม่ได้ตรวจชื่อคลิปและคำอธิบาย")
        for name, value in fields.items() if isinstance(fields, dict) else ():
            text = " ".join(map(str, value)) if isinstance(value, list) else str(value)
            for written, before, after in numbers_around(text):
                if all(_backs(ep_dir, c, written, before, after) for c in claims):
                    block("seo.json", f"seo:{written}", f"{name} says {written}, which no claim in facts.json backs; "
                          "use a number the video shows, or add the claim", f"{name} ของคลิปมีตัวเลข {written} ที่ไม่มีข้ออ้างรองรับ")
            for m in JUDGE_RE.finditer(text):
                out.append(Finding("judge", "seo.json", f"seo:{m.group()}", f"{name} says {m.group()!r}",
                                   f"{name} ของคลิปใช้คำว่า «{m.group()}»: {text}"))
            for kind, word, entry in glossary.problems(settled, text):
                if kind == "word":
                    block("seo.json", f"seo:word:{word}", f"{name} says {word!r}; the channel says {entry['use']!r} (glossary)",
                          f"{name} ของคลิปใช้คำว่า «{word}» ช่องเราใช้คำว่า «{entry['use']}»")
    return out


def sources(claim: dict) -> list[str]:
    """The JSON files a claim takes its numbers from."""
    return sorted({src.partition("#")[0] for src in (claim.get("numbers") or {}).values() if isinstance(src, str) and "#" in src})


def check_evidence(ep_dir: Path | str, offline: bool = False, refetch: bool = False) -> list[Finding]:
    """Rerun each data script and open each source page (both remembered in build/facts/)."""
    ep_dir, out = Path(ep_dir), []
    claims = [c for c in load(ep_dir).get("claims") or [] if isinstance(c.get("evidence"), dict) and c.get("scenes")]
    for script in sorted({c["evidence"]["script"] for c in claims if c.get("kind") == "computed" and c["evidence"].get("script")}):
        if not inside(ep_dir, script) or not (ep_dir / script).is_file() or (ep_dir / script).parent == ep_dir:
            continue                                    # check() already reported it
        users = [c for c in claims if c["evidence"].get("script") == script]
        needs = tuple(sorted({name for c in users for name in sources(c) if inside(ep_dir, name)}))
        def again(script=script, needs=needs):
            try:
                return {"diffs": evidence.rerun(ep_dir, script, must_write=needs)}
            except evidence.Unwritten as e:
                return {"unwritten": str(e)}
            except evidence.EvidenceError as e:
                return {"failed": str(e)}
        key = f"rerun:{script}:{evidence.folder_digest((ep_dir / script).parent)}:{','.join(needs)}"
        got = evidence.remembered(ep_dir, key, again, keep=lambda a: "failed" not in a)
        got, scene = ({"diffs": got} if isinstance(got, list) else got), users[0]["scenes"][0]
        if got.get("failed"):
            out.append(Finding("block", scene, f"rerun:{script}", f"{got['failed']}. Numbers nobody can reproduce are not checked",
                               f"สคริปต์ {script} รันไม่สำเร็จ จึงยืนยันตัวเลขไม่ได้: {got['failed']}"))
        if got.get("unwritten"):
            out.append(Finding("block", scene, f"rerun:{script}", got["unwritten"],
                               f"สคริปต์ {script} ไม่ได้เขียนไฟล์ที่ข้ออ้างใช้เป็นที่มาของตัวเลข: {', '.join(needs)}"))
        for diff in got.get("diffs") or []:
            out.append(Finding("block", scene, f"rerun:{script}", f"{script} no longer gives the numbers in the "
                               f"episode: {diff}. Fix the seed or the saved results, then check every number again",
                               f"รัน {script} ซ้ำแล้วได้ตัวเลขไม่ตรงกับในตอน: {diff}"))
    for c in claims:
        ev = c["evidence"]
        if c.get("kind") != "sourced" or not re.match(r"https?://\S+$", str(ev.get("url", ""))) \
                or len(squash(str(ev.get("passage", "")))) < MIN_PASSAGE:
            continue
        cid, scene, state = c["id"], c["scenes"][0], page_state(ep_dir, c, offline, refetch)
        if state == "absent":
            out.append(Finding("block", scene, f"{cid}:passage", f"{ev['url']} does not contain the passage quoted for {cid}; "
                               "quote the page exactly, or find a source that says it. A page that builds its text with "
                               "JavaScript or shows a cookie wall hides it from the tool: then the user opens the page and "
                               f"decides (`cc facts <episode_dir> accept {cid}:passage`)",
                               f"หน้า {ev['url']} ไม่มีข้อความที่อ้างสำหรับ «{c['says']}»"))
        elif state != "found":
            why, thai = {None: ("pages were not opened (--offline)", "ยังไม่ได้เปิดหน้านี้ (รันแบบ --offline)"),
                         "missing": ("the site answers that this page does not exist (HTTP 404 or 410); the source may be invented",
                                     "ไม่พบหน้านี้ เว็บตอบว่าไม่มีหน้านี้อยู่ แหล่งอ้างอิงอาจไม่มีจริง")}.get(
                state, ("the tool could not read the page (blocked, a PDF, or needs a browser)", "โปรแกรมเปิดหน้านี้ไม่ได้"))
            out.append(Finding("judge", scene, cid, f"{UNCONFIRMED}: {why}: {ev['url']}",
                               f"ยังไม่ได้ยืนยันแหล่งอ้างอิงของ «{c['says']}»: {thai}: {ev['url']}"))
    return out


def page_state(ep_dir: Path, claim: dict, offline: bool = False, refetch: bool = False) -> str | None:
    """What is known about a sourced claim's page: found, absent, missing, unreachable, or None when never opened."""
    ev = claim["evidence"]
    key = f"page:{ev['url']}:{hashlib.sha256(ev['passage'].encode()).hexdigest()[:16]}"
    return evidence.remembered(ep_dir, key, None if offline else lambda: evidence.find_passage(ev["url"], ev["passage"]),
                               refetch and not offline, keep=lambda a: a in ("found", "absent"))
