"""The checks a machine can make: every claim has a source, and every number matches its data."""
from __future__ import annotations

import hashlib
import json
import re
from functools import cache
from pathlib import Path

from ..episode import shape, timeline as T
from . import evidence, glossary
from .claims import GUIDE, Finding, load, sources, viewer_text
from .numbers import in_unit, inside, labelled, lookup, numbers_around, safe, same_label, same_number, squash, unit_of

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
    said = labelled(written, after)
    for key, src in (claim.get("numbers") or {}).items():
        if isinstance(src, dict) and src.get("why"):
            if same_label(key, said):
                return None
        elif src == "passage":
            if any(same_label(said, labelled(n, rest)) for n, _, rest in numbers_around((claim.get("evidence") or {}).get("passage", ""))):
                return None
        elif isinstance(src, str):
            try:
                value = lookup(ep_dir, src)
            except ValueError:
                continue
            if same_number(written, in_unit(value, src.partition("#")[2], unit_of(written, after)), before, after):
                return None
    return "no claim backs it"


def check(ep_dir: Path | str) -> list[Finding]:
    """Everything that can be judged from the episode's own files: no network, nothing run."""
    ep_dir = Path(ep_dir)
    tl, facts = T.load(ep_dir), load(ep_dir)
    if wrong := list(_wrong_form(facts)):
        return wrong
    claims, settled = facts.get("claims") or [], glossary.load(ep_dir)
    texts = {s["id"]: viewer_text(s) for s in tl["scenes"]}
    out, ids = [], [c["id"] for c in claims]
    for i, claim in enumerate(claims):
        if claim["id"] in ids[:i]:
            out.append(_block("facts.json", claim["id"], f"claim id {claim['id']} is used more than once"))
        out += _claim(ep_dir, claim, texts)
    for sid, fields in texts.items():
        mine = [c for c in claims if sid in c["scenes"] and c["kind"] in KINDS]
        out += _covered(sid, fields, mine, facts.get("no_claims") or {})
        out += _amounts(ep_dir, sid, fields, mine)
    for sid, fields in texts.items():
        out += _wording(ep_dir, sid, fields, settled)
    return out + list(_seo(ep_dir, claims, settled))


def _block(scene: str, cid: str, message: str, thai: str = "") -> Finding:
    return Finding("block", scene, cid, message, thai)


def _wrong_form(facts: dict):
    """Is facts.json itself written the way the other checks can read?"""
    for path, msg in shape.walk(facts, SPEC, ""):
        yield _block("facts.json", path or "facts.json", f"{path}: {msg}")
    for i, c in enumerate(facts.get("claims") or []):
        if not c.get("scenes"):
            yield _block("facts.json", f"claims[{i}].scenes", f"claims[{i}].scenes: name at least one scene the claim is made in")


def _said_in(texts: dict, words: str, sid: str) -> bool:
    return any(squash(words) in squash(t) for _, t in texts.get(sid, ()))


def _claim(ep_dir: Path, c: dict, texts: dict):
    """Does the viewer meet this claim, and does it say where it comes from?"""
    cid, where = c["id"], c["scenes"]
    if unknown := [s for s in where if s not in texts]:
        yield _block("facts.json", cid, f"scene {', '.join(unknown)} is not in the timeline; scenes are: {', '.join(texts)}")
        return
    if c["kind"] not in KINDS:
        yield _block(where[0], cid, f"kind {c['kind']!r} is not allowed; choose one of: {', '.join(KINDS)}")
        return
    if not any(_said_in(texts, c["says"], s) for s in where):
        yield _block(where[0], cid, f"the words {c['says']!r} are not in {', '.join(where)}; quote the script exactly as the "
                                    "viewer hears or reads it", f"ข้ออ้าง «{c['says']}» ไม่ตรงกับคำในฉาก {', '.join(where)}")
    for message in {"computed": _computed, "sourced": _sourced, "advice": _advice}[c["kind"]](ep_dir, c):
        yield _block(where[0], cid, message)
    for key, src in (c.get("numbers") or {}).items():
        if isinstance(src, str) and src != "passage":
            try:
                lookup(ep_dir, src)
            except ValueError as e:
                yield _block(where[0], cid, f"numbers[{key!r}]: {e}")
        elif not (src == "passage" or (isinstance(src, dict) and src.get("why"))):
            yield _block(where[0], cid, f'numbers[{key!r}]: write "data/<file>.json#key", "passage", or {{"why": "..."}}')
    if c.get("true_only_if"):
        yield from _condition(c, texts)


def _computed(ep_dir: Path, c: dict):
    ev = c.get("evidence") or {}
    for key in ("script", "data"):
        if not ev.get(key) or ev[key] == "sim":
            continue
        if not inside(ep_dir, ev[key]):
            yield f"evidence.{key}: {ev[key]} must be inside the episode folder"
        elif not (ep_dir / ev[key]).is_file():
            yield f"evidence.{key}: {ev[key]} not found in the episode folder"
        elif key == "script" and (ep_dir / ev[key]).resolve().parent == ep_dir.resolve():
            yield (f"evidence.script: {ev[key]} sits beside timeline.json; keep a data script in a folder "
                   "of its own, such as data/ (the check runs it again on a copy of its folder)")
    if not ev.get("script") and not ev.get("data"):
        yield ('a computed claim needs evidence: {"script": "data/<file>.py"} or {"data": "data/<file>"} '
               '(or "sim" for a chart the toolkit simulates)')


def _sourced(ep_dir: Path, c: dict):
    ev = c.get("evidence") or {}
    if not re.match(r"https?://\S+$", ev.get("url", "")) or len(squash(ev.get("passage", ""))) < MIN_PASSAGE:
        yield ("a sourced claim needs evidence.url (http or https) and evidence.passage: an exact "
               f"quote from that page, at least {MIN_PASSAGE} characters")


def _advice(ep_dir: Path, c: dict):
    if not c.get("why"):
        yield 'an advice claim needs "why": the reasoning the reviewer can test'


def _condition(c: dict, texts: dict):
    """A claim that is true only under a condition: is the viewer told?"""
    cid, scene, told = c["id"], c["scenes"][0], c.get("viewer_is_told")
    if not told:
        yield Finding("judge", scene, cid, f"true only if {c['true_only_if']!r}, and the viewer is never told; "
                      'say it in the scene and quote it in "viewer_is_told", or leave it to the user',
                      f"«{c['says']}» จริงเฉพาะเมื่อ: {c['true_only_if']} แต่คลิปไม่ได้บอกคนดู")
    elif not _said_in(texts, told["words"], told["scene"]):
        yield _block(scene, cid, f"viewer_is_told: the words {told['words']!r} are not in {told['scene']}",
                     f"เงื่อนไข «{c['true_only_if']}» ยังไม่ได้บอกคนดูในฉาก {told['scene']}")


def _covered(sid: str, fields: list, mine: list[dict], quiet: dict):
    """Every scene with words has a claim, or a reason why it has none."""
    if fields and not mine and not str(quiet.get(sid) or "").strip():
        yield _block(sid, f"{sid}:no-claim", f'no claim covers {sid}; add one, or give a reason in "no_claims": {{"{sid}": "..."}}',
                     f"ฉาก {sid} ยังไม่มีข้ออ้างหรือเหตุผลว่าทำไมไม่มี")


def _amounts(ep_dir: Path, sid: str, fields: list, mine: list[dict]):
    """Every number the viewer meets matches its data; an amount or a certainty in words goes to the user. Each is reported once a scene."""
    met = [(path, *n) for path, text in fields for n in numbers_around(text)]
    labels: list[str] = []
    for path, written, before, after in sorted(met, key=lambda n: not unit_of(n[1], n[3])):         # "5" beside "5%" is that same 5
        if not any(same_label(labelled(written, after), known) for known in labels):
            labels.append(labelled(written, after))
            # a label beside a number on screen ("Max Drawdown" above 20.3) says what the number is
            beside = " ".join(t for q, t in fields if q != path and q.rpartition(".")[0] == path.rpartition(".")[0] != "")
            yield from _number(ep_dir, sid, path, mine, written, f"{beside} {before}", after)
    done: set[str] = set()
    for path, text in fields:
        for word in (m.group() for m in JUDGE_RE.finditer(text)):
            if word not in done:
                done.add(word)
                yield Finding("judge", sid, f"{sid}:{word}", f"{path} says {word!r}: an amount or a "
                              "certainty the tool cannot compare with data", f"ฉาก {sid} ใช้คำว่า «{word}»: {text}")


def _number(ep_dir: Path, sid: str, path: str, mine: list[dict], written: str, before: str, after: str):
    said = labelled(written, after)
    keys = {k for c in mine for k in c.get("numbers") or {} if same_label(k, said)}
    keys = {k for k in keys if unit_of(k) == unit_of(said)} or keys                      # a line for "5%" speaks for 5%, before one for "5"
    same = [{"evidence": c.get("evidence"), "numbers": {k: v for k, v in (c.get("numbers") or {}).items() if k in keys}} for c in mine]
    if any(_backs(ep_dir, c, written, before, after) is None for c in same):
        return
    refs = [f"{src} is {safe(ep_dir, src)}" for c in same for src in c["numbers"].values() if isinstance(src, str)]
    if refs:
        yield _block(sid, f"{sid}:{said}", f"{path} says {said} but {'; '.join(refs)}",
                     f"ฉาก {sid} บอกว่า {said} แต่ข้อมูลคือ {'; '.join(refs)}")
    else:
        yield _block(sid, f"{sid}:{said}", f"the number {said} in {path} has no source; add it to the `numbers` "
                                           f"of a claim for {sid}", f"ตัวเลข {said} ในฉาก {sid} ยังไม่มีที่มา")


def _wording(ep_dir: Path, sid: str, fields: list, settled: dict):
    """Words the channel does not use, and English terms it has not settled."""
    seen: set[tuple] = set()
    for path, text in fields:
        for kind, word, entry in glossary.problems(settled, text):
            if (kind, word.lower()) in seen:
                continue
            seen.add((kind, word.lower()))
            if kind == "word":
                yield _block(sid, f"{sid}:word:{word}", f"{path} says {word!r}; the channel says {entry['use']!r} (glossary). Reword it; "
                             + ("only the user changes a settled word" if entry.get("approved") else
                                "that wording is proposed, the user has not approved it yet, so show it to them"), f"ฉาก {sid} ใช้คำว่า «{word}» ช่องเราใช้คำว่า «{entry['use']}»")
            else:
                yield _block(sid, f"{sid}:term:{word}", f"{path} uses the term {word!r}, which the channel has not settled. Find how "
                             "Thai sources write it, show the user the choices with those sources, and after their yes add it to "
                             f"{glossary.project_file(ep_dir).parent.name}/glossary.json ({GUIDE})",
                             f"คำว่า «{word}» ในฉาก {sid} ยังไม่อยู่ในคลังคำศัพท์ของช่อง ต้องให้คุณเลือกก่อนว่าจะใช้คำไหน")


def _seo(ep_dir: Path, claims: list[dict], settled: dict):
    """The title and description promise nothing the video does not show."""
    seo = ep_dir / "seo.json"
    if not seo.is_file():
        return
    try:
        fields = json.loads(seo.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        yield _block("seo.json", "seo:unreadable", f"seo.json is not valid JSON, so its title and description were not checked: {e}",
                     "ไฟล์ seo.json เสีย จึงยังไม่ได้ตรวจชื่อคลิปและคำอธิบาย")
        return
    for name, value in fields.items() if isinstance(fields, dict) else ():
        text = " ".join(map(str, value)) if isinstance(value, list) else str(value)
        for written, before, after in numbers_around(text):
            if all(_backs(ep_dir, c, written, before, after) for c in claims):
                yield _block("seo.json", f"seo:{written}", f"{name} says {written}, which no claim in facts.json backs; "
                             "use a number the video shows, or add the claim", f"{name} ของคลิปมีตัวเลข {written} ที่ไม่มีข้ออ้างรองรับ")
        for m in JUDGE_RE.finditer(text):
            yield Finding("judge", "seo.json", f"seo:{m.group()}", f"{name} says {m.group()!r}",
                          f"{name} ของคลิปใช้คำว่า «{m.group()}»: {text}")
        for kind, word, entry in glossary.problems(settled, text):
            if kind == "word":
                yield _block("seo.json", f"seo:word:{word}", f"{name} says {word!r}; the channel says {entry['use']!r} (glossary)",
                             f"{name} ของคลิปใช้คำว่า «{word}» ช่องเราใช้คำว่า «{entry['use']}»")


def check_evidence(ep_dir: Path | str, offline: bool = False, refetch: bool = False) -> list[Finding]:
    """Rerun each data script and open each source page (both remembered in build/facts/)."""
    ep_dir = Path(ep_dir)
    claims = [c for c in load(ep_dir).get("claims") or [] if isinstance(c.get("evidence"), dict) and c.get("scenes")]
    return [*_check_scripts(ep_dir, claims), *_check_pages(ep_dir, claims, offline, refetch)]


def _run_again(ep_dir: Path, script: str, must_write: tuple[str, ...]) -> dict:
    try:
        return {"diffs": evidence.rerun(ep_dir, script, must_write=must_write)}
    except evidence.Unwritten as e:
        return {"unwritten": str(e)}
    except evidence.EvidenceError as e:
        return {"failed": str(e)}


def _check_scripts(ep_dir: Path, claims: list[dict]):
    """Does each data script still give the numbers the episode shows?"""
    for script in sorted({c["evidence"]["script"] for c in claims if c.get("kind") == "computed" and c["evidence"].get("script")}):
        if not inside(ep_dir, script) or not (ep_dir / script).is_file() or (ep_dir / script).parent == ep_dir:
            continue                                    # check() already reported it
        users = [c for c in claims if c["evidence"].get("script") == script]
        needs = tuple(sorted({name for c in users for name in sources(c) if inside(ep_dir, name)}))
        key = f"rerun:{script}:{evidence.folder_digest((ep_dir / script).parent)}:{','.join(needs)}"
        got = evidence.remembered(ep_dir, key, lambda: _run_again(ep_dir, script, needs), keep=lambda a: "failed" not in a)
        got, scene = ({"diffs": got} if isinstance(got, list) else got), users[0]["scenes"][0]
        if got.get("failed"):
            yield _block(scene, f"rerun:{script}", f"{got['failed']}. Numbers nobody can reproduce are not checked",
                         f"สคริปต์ {script} รันไม่สำเร็จ จึงยืนยันตัวเลขไม่ได้: {got['failed']}")
        if got.get("unwritten"):
            yield _block(scene, f"rerun:{script}", got["unwritten"],
                         f"สคริปต์ {script} ไม่ได้เขียนไฟล์ที่ข้ออ้างใช้เป็นที่มาของตัวเลข: {', '.join(needs)}")
        for diff in got.get("diffs") or []:
            yield _block(scene, f"rerun:{script}", f"{script} no longer gives the numbers in the episode: {diff}. "
                         "Fix the seed or the saved results, then check every number again",
                         f"รัน {script} ซ้ำแล้วได้ตัวเลขไม่ตรงกับในตอน: {diff}")


def _check_pages(ep_dir: Path, claims: list[dict], offline: bool, refetch: bool):
    """Does each source page say what is quoted from it?"""
    read = cache(evidence.read_page)                    # several claims quote one page: it is downloaded once
    for c in claims:
        ev = c["evidence"]
        if c.get("kind") != "sourced" or not re.match(r"https?://\S+$", str(ev.get("url", ""))) \
                or len(squash(str(ev.get("passage", "")))) < MIN_PASSAGE:
            continue
        cid, scene = c["id"], c["scenes"][0]
        state = evidence.remembered(ep_dir, f"page:{ev['url']}:{hashlib.sha256(ev['passage'].encode()).hexdigest()[:16]}",
                                    None if offline else lambda: evidence.find_passage(ev["url"], ev["passage"], read=read),
                                    refetch and not offline, keep=lambda a: a in ("found", "absent"))
        if state == "absent":
            yield _block(scene, f"{cid}:passage", f"{ev['url']} does not contain the passage quoted for {cid}; "
                         "quote the page exactly, or find a source that says it. A page that builds its text with "
                         "JavaScript or shows a cookie wall hides it from the tool: then the user opens the page and "
                         f"decides (`cc facts <episode_dir> accept {cid}:passage`)",
                         f"หน้า {ev['url']} ไม่มีข้อความที่อ้างสำหรับ «{c['says']}»")
        elif state != "found":
            why, thai = {None: ("pages were not opened (--offline)", "ยังไม่ได้เปิดหน้านี้ (รันแบบ --offline)"),
                         "missing": ("the site answers that this page does not exist (HTTP 404 or 410); the source may be invented",
                                     "ไม่พบหน้านี้ เว็บตอบว่าไม่มีหน้านี้อยู่ แหล่งอ้างอิงอาจไม่มีจริง")}.get(
                state, ("the tool could not read the page (blocked, a PDF, or needs a browser)", "โปรแกรมเปิดหน้านี้ไม่ได้"))
            yield Finding("judge", scene, cid, f"{UNCONFIRMED}: {why}: {ev['url']}",
                          f"ยังไม่ได้ยืนยันแหล่งอ้างอิงของ «{c['says']}»: {thai}: {ev['url']}")
