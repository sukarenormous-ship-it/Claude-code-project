"""Content checks: every claim the viewer meets has a source, and every number matches its data."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from . import evidence, shape
from . import timeline as T

KINDS = ("computed", "sourced", "advice")
GUIDE = "references/fact-check.md"
MIN_PASSAGE = evidence.MIN_PASSAGE
THAI_DIGITS = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
NUMBER_RE = re.compile(r"(?<![A-Za-z0-9_.,])[-−+]?\d+(?:,\d{3})*(?:\.\d+)?%?")
APPROX_RE = re.compile(r"ราว|ประมาณ|เกือบ|กว่า|ใกล้|เกิน|about|almost|around|[~≈]", re.I)
LOSS_RE = re.compile(r"ขาดทุน|ติดลบ|ลดลง|ร่วง|หาย|เสีย|drawdown|loss|lose|down", re.I)
# Words that claim an amount or a certainty the tool cannot compare with data: the user judges them.
JUDGE_WORDS = ("ครึ่ง", "เท่าตัว", "สองเท่า", "สามเท่า", "หลายเท่า", "ส่วนใหญ่", "เกือบทั้งหมด",
               "การันตี", "แน่นอน", "ทุกครั้ง", "เสมอ", "ไม่มีทางขาดทุน", "ไม่มีวันขาดทุน", "ชัวร์", "รับประกัน")
JUDGE_RE = re.compile("|".join(map(re.escape, JUDGE_WORDS)) + r"|\d\s*เท่า|(?:หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า|สิบ|ร้อย|พัน|หมื่น|แสน|ล้าน)\s*(?:เปอร์เซ็นต์|%)")
# Props that steer the drawing and are never read by the viewer.
NOT_SHOWN = {"at", "from", "to", "until", "id", "tone", "emphasis_tone", "layout", "opening", "chart", "side",
             "items_at", "activate", "packet", "edges", "file", "x", "y", "data", "reveal", "series_tone",
             "emphasis", "count_up"}
SPEC = {"claims": [{"id!": shape.TEXT, "scenes!": [shape.TEXT], "says!": shape.TEXT, "kind!": shape.TEXT,
                    "why": shape.TEXT, "true_only_if": shape.TEXT,
                    "viewer_is_told": {"scene!": shape.TEXT, "words!": shape.TEXT},
                    "evidence": {"script": shape.TEXT, "data": shape.TEXT, "url": shape.TEXT, "passage": shape.TEXT},
                    "numbers": shape.MAP}],
        "no_claims": shape.MAP}


class FactsError(Exception):
    """facts.json is missing or cannot be read; nothing was checked."""


@dataclass(frozen=True)
class Finding:
    level: str          # "block": fix or have the user accept it; "judge": the user decides; "note"
    scene: str
    claim_id: str       # the id `cc facts accept` takes
    message: str        # for the agent: what is wrong and how to fix it
    thai: str = ""      # for the user's report

    def __str__(self) -> str:
        return f"[{self.scene}] {self.claim_id}: {self.message}"


def _squash(text: str) -> str:
    return re.sub(r"[\s|]+", "", text).lower()


def _key(written: str) -> str:
    return written.translate(THAI_DIGITS).replace(",", "").replace("−", "-").replace(" ", "").strip("+%")


def _numbers(text: str) -> list[tuple[str, str]]:
    """(number as written, the 20 characters before it)."""
    text = text.translate(THAI_DIGITS)
    return [(m.group(), text[max(0, m.start() - 20):m.start()]) for m in NUMBER_RE.finditer(text)]


def numbers_in(text: str) -> list[str]:
    return [n for n, _ in _numbers(text)]


def same_number(written: str, value: float, before: str = "") -> bool:
    """Is `written` an honest way to state `value`? Rounding is fine; an approximate word allows 5%."""
    w = written.translate(THAI_DIGITS).replace(",", "").replace("−", "-").rstrip("%").strip()
    said, real = Decimal(w), Decimal(repr(float(value)))
    if w[:1] not in "+-":
        if real < 0 and not LOSS_RE.search(before):
            return False                # a loss stated as a bare number reads as a gain
        real = abs(real)
    if real.quantize(Decimal(1).scaleb(min(0, said.as_tuple().exponent)), ROUND_HALF_UP) == said:
        return True
    return bool(APPROX_RE.search(before[-12:])) and real != 0 and abs(said - real) / abs(real) <= Decimal("0.05")


def viewer_text(scene: dict) -> list[tuple[str, str]]:
    """(field path, text) for everything the viewer hears or reads in a scene."""
    out = []
    if scene.get("display_text"):
        out.append(("display_text", " ".join(T.strip_markers(scene["display_text"]).replace("|", " ").split())))
    if scene.get("tts_text"):
        out.append(("tts_text", " ".join(scene["tts_text"].split())))

    def walk(node, path, key=""):
        if isinstance(node, dict):
            for k, v in node.items():
                if k not in NOT_SHOWN:
                    walk(v, f"{path}.{k}", k)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]", key)
        elif isinstance(node, str) and node.strip():
            out.append((path, " ".join(node.split())))
        elif key == "value" and isinstance(node, (int, float)) and not isinstance(node, bool):
            out.append((path, re.sub(r"\.0$", "", str(node))))
    walk(scene.get("props") or {}, "props")
    return out


def load(ep_dir: Path | str) -> dict:
    path = Path(ep_dir) / "facts.json"
    if not path.is_file():
        raise FactsError(f"{path} not found")
    try:
        facts = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise FactsError(f"{path} is not valid JSON: {e}") from e
    if not isinstance(facts, dict):
        raise FactsError(f"{path} must be an object with \"claims\"")
    return facts


def _lookup(ep_dir: Path, ref: str) -> float:
    """The number at "file.json#key.path"."""
    name, _, key = ref.partition("#")
    path = ep_dir / name
    if not name.endswith(".json") or not key:
        raise ValueError(f'{ref!r} is not a source; write "data/<file>.json#key", "passage", or {{"why": "..."}}')
    if not path.is_file():
        raise ValueError(f"{name} not found in the episode folder")
    node = json.loads(path.read_text(encoding="utf-8"))
    for part in key.split("."):
        try:
            node = node[int(part)] if isinstance(node, list) else node[part]
        except (KeyError, IndexError, ValueError, TypeError):
            keys = ", ".join(map(str, node)) if isinstance(node, dict) else "none"
            raise ValueError(f"{name} has no {key!r}; keys there: {keys}") from None
    if isinstance(node, bool) or not isinstance(node, (int, float)):
        raise ValueError(f"{ref} is {node!r}, not a number")
    return node


def _backs(ep_dir: Path, claim: dict, written: str, before: str) -> str | None:
    """Why this claim does not back `written`, or None when it does."""
    for key, src in (claim.get("numbers") or {}).items():
        if isinstance(src, dict) and src.get("why"):
            if _key(key) == _key(written):
                return None
        elif src == "passage":
            if _key(written) in map(_key, numbers_in((claim.get("evidence") or {}).get("passage", ""))):
                return None
        elif isinstance(src, str):
            try:
                value = _lookup(ep_dir, src)
            except ValueError:
                continue
            if same_number(written, value, before):
                return None
    return "no claim backs it"


def exemptions(ep_dir: Path | str) -> list[tuple[str, str, str]]:
    """(scenes, what, the writer's reason) for everything the writer marked as needing no source."""
    facts, out = load(ep_dir), []
    for c in facts.get("claims") or []:
        where = ", ".join(c.get("scenes") or [])
        for key, src in (c.get("numbers") or {}).items():
            if isinstance(src, dict) and src.get("why"):
                out.append((where, key, src["why"]))
        if c.get("kind") == "advice":
            out.append((where, c.get("says", ""), c.get("why", "")))
    out += [(sid, "ไม่มีข้ออ้าง", str(why)) for sid, why in (facts.get("no_claims") or {}).items()]
    return out


def check(ep_dir: Path | str) -> list[Finding]:
    """Everything that can be judged from the episode's own files: no network, nothing run."""
    ep_dir = Path(ep_dir)
    tl, facts = T.load(ep_dir), load(ep_dir)
    out = [Finding("block", "facts.json", path or "facts.json", f"{path}: {msg}") for path, msg in shape._walk(facts, SPEC, "")]
    if out:
        return out
    claims, quiet = facts.get("claims") or [], facts.get("no_claims") or {}
    texts = {s["id"]: viewer_text(s) for s in tl["scenes"]}
    squashed = {sid: [_squash(t) for _, t in fields] for sid, fields in texts.items()}
    said_in = lambda words, sid: any(_squash(words) in t for t in squashed.get(sid, ()))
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
                if ev.get(key) and ev[key] != "sim" and not (ep_dir / ev[key]).is_file():
                    block(where[0], cid, f"evidence.{key}: {ev[key]} not found in the episode folder")
            if not ev.get("script") and not ev.get("data"):
                block(where[0], cid, 'a computed claim needs evidence: {"script": "data/<file>.py"} or {"data": "data/<file>"} '
                                     '(or "sim" for a chart the toolkit simulates)')
        elif c["kind"] == "sourced":
            url, passage = ev.get("url", ""), ev.get("passage", "")
            if not re.match(r"https?://\S+$", url) or len(_squash(passage)) < MIN_PASSAGE:
                block(where[0], cid, "a sourced claim needs evidence.url (http or https) and evidence.passage: an exact "
                                     f"quote from that page, at least {MIN_PASSAGE} characters")
        elif not c.get("why"):
            block(where[0], cid, 'an advice claim needs "why": the reasoning the reviewer can test')
        for key, src in (c.get("numbers") or {}).items():
            if isinstance(src, str) and src != "passage":
                try:
                    _lookup(ep_dir, src)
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
            for written, before in _numbers(text):
                if _key(written) in done:
                    continue
                done.add(_key(written))
                if _backs(ep_dir, {"numbers": {k: v for c in mine for k, v in (c.get("numbers") or {}).items() if _key(k) == _key(written)},
                                   "evidence": next((c.get("evidence") for c in mine if "passage" in (c.get("numbers") or {}).values()), {})},
                          written, before) is None:
                    continue
                refs = [f"{src} is {_safe(ep_dir, src)}" for c in mine for k, src in (c.get("numbers") or {}).items()
                        if _key(k) == _key(written) and isinstance(src, str)]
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

    seo = ep_dir / "seo.json"
    if seo.is_file():
        try:
            fields = json.loads(seo.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            fields = {}
        for name, value in fields.items() if isinstance(fields, dict) else ():
            text = " ".join(map(str, value)) if isinstance(value, list) else str(value)
            for written, before in _numbers(text):
                if all(_backs(ep_dir, c, written, before) for c in claims):
                    block("seo.json", f"seo:{written}", f"{name} says {written}, which no claim in facts.json backs; "
                          "use a number the video shows, or add the claim", f"{name} ของคลิปมีตัวเลข {written} ที่ไม่มีข้ออ้างรองรับ")
            for m in JUDGE_RE.finditer(text):
                out.append(Finding("judge", "seo.json", f"seo:{m.group()}", f"{name} says {m.group()!r}",
                                   f"{name} ของคลิปใช้คำว่า «{m.group()}»: {text}"))
    return out


def check_evidence(ep_dir: Path | str, offline: bool = False, refetch: bool = False) -> list[Finding]:
    """Rerun each data script and open each source page (both remembered in build/facts/)."""
    ep_dir, out = Path(ep_dir), []
    claims = [c for c in load(ep_dir).get("claims") or [] if isinstance(c.get("evidence"), dict) and c.get("scenes")]
    for script in sorted({c["evidence"]["script"] for c in claims if c.get("kind") == "computed" and c["evidence"].get("script")}):
        if not (ep_dir / script).is_file():
            continue                                    # check() already reported it
        users = [c for c in claims if c["evidence"].get("script") == script]
        def again(script=script):
            try:
                return evidence.rerun(ep_dir, script)
            except evidence.EvidenceError as e:
                return [str(e)]
        key = f"rerun:{script}:{evidence.folder_digest((ep_dir / script).parent)}"
        for diff in evidence.remembered(ep_dir, key, again):
            out.append(Finding("block", users[0]["scenes"][0], f"rerun:{script}", f"{script} no longer gives the numbers in the "
                               f"episode: {diff}. Fix the seed or the saved results, then check every number again",
                               f"รัน {script} ซ้ำแล้วได้ตัวเลขไม่ตรงกับในตอน: {diff}"))
    for c in claims:
        ev = c["evidence"]
        if c.get("kind") != "sourced" or not re.match(r"https?://\S+$", ev.get("url", "")) \
                or len(_squash(ev.get("passage", ""))) < MIN_PASSAGE:
            continue
        cid, scene = c["id"], c["scenes"][0]
        if offline:
            state = "offline"
        else:
            key = f"page:{ev['url']}:{hashlib.sha256(ev['passage'].encode()).hexdigest()[:16]}"
            state = evidence.remembered(ep_dir, key, lambda: evidence.find_passage(ev["url"], ev["passage"]), refetch)
        if state == "absent":
            out.append(Finding("block", scene, f"{cid}:passage", f"{ev['url']} does not contain the passage quoted for {cid}; "
                               "quote the page exactly, or find a source that says it",
                               f"หน้า {ev['url']} ไม่มีข้อความที่อ้างสำหรับ «{c['says']}»"))
        elif state != "found":
            why = "pages were not opened (--offline)" if offline else "the tool could not read the page (blocked, a PDF, or needs a browser)"
            out.append(Finding("judge", scene, cid, f"source not confirmed: {why}: {ev['url']}",
                               f"ยังไม่ได้ยืนยันแหล่งอ้างอิงของ «{c['says']}» เพราะโปรแกรมเปิดหน้านี้ไม่ได้: {ev['url']}"))
    return out


def run(ep_dir: Path | str, offline: bool = False, refetch: bool = False) -> list[Finding]:
    """Every finding: the episode's own files, then its evidence."""
    found = check(ep_dir)
    if any(f.scene == "facts.json" for f in found):
        return found                                    # the file itself is wrong; nothing else can be trusted
    return found + check_evidence(ep_dir, offline, refetch)


def _safe(ep_dir: Path, ref: str):
    try:
        return _lookup(ep_dir, ref)
    except ValueError:
        return "unreadable"


def _starter(ep_dir: Path) -> str:
    lines = [f"No facts.json in {ep_dir}. Write one ({GUIDE} shows how): one claim for each thing the video states,",
             "with where it comes from. These scenes need claims; numbers must each be tied to a source:"]
    for s in T.load(ep_dir)["scenes"]:
        nums = sorted({n for _, t in viewer_text(s) for n in numbers_in(t)})
        lines.append(f"  {s['id']}  numbers: {', '.join(nums) or 'none'}")
    return "\n".join(lines)


def facts_main(argv: list[str]) -> int:
    """cc facts <episode_dir> [--offline] [--json]"""
    ap = argparse.ArgumentParser(prog="cc facts", description="Check the episode's claims: every number against its "
                                 "data, every claim against its source.")
    ap.add_argument("episode_dir")
    ap.add_argument("--offline", action="store_true", help="do not open source pages; they are reported as not confirmed")
    ap.add_argument("--refetch", action="store_true", help="open every source page again instead of using the remembered answer")
    ap.add_argument("--json", action="store_true", help="print one JSON line with the result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    try:
        findings = run(ep, a.offline, a.refetch)
    except FactsError as e:
        print(_starter(ep) if "not found" in str(e) else e)
        return 2
    blocks = [f for f in findings if f.level == "block"]
    for f in findings:
        print(f"{f.level.upper():5} {f}")
    print(f"facts: {'PASS' if not blocks else f'{len(blocks)} to fix'}, {sum(f.level == 'judge' for f in findings)} for the user to judge")
    if a.json:
        print(json.dumps({"ok": not blocks, "findings": [f.__dict__ for f in findings]}, ensure_ascii=False))
    return 1 if blocks else 0
