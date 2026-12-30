#!/usr/bin/env python3
"""วัดว่า Claude เรียก skill นี้เองไหม เมื่อผู้ใช้ไม่ได้เอ่ยชื่อ — รันทุกครั้งที่แก้ description

    python3 run.py --repo ~/my-app --func matchLevels --file lib/levels.ts --other lib/plans.ts [--models sonnet,opus] [--reps 2]

ใช้คำสั่ง `claude -p` (มีค่าใช้จ่ายตามการใช้งานจริง) กับ **สำเนา** ของ repo ในโฟลเดอร์ชั่วคราว
หยุดแต่ละรอบทันทีที่เรียก skill หรือเรียกเครื่องมืออื่นครบ 6 ครั้ง · ไม่อยู่ใน unit test เพราะผลไม่แน่นอนทุกครั้ง
"""

import argparse
import json
import os
import shutil
import signal
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.realpath(os.path.join(HERE, "..", "..", "..", ".."))
MAX_CALLS, MAX_SECONDS = 6, 75


def one(job):
    prompt, model, rep, repo, plugin = job
    argv = ["claude", "-p", prompt["text"], "--output-format", "stream-json", "--verbose", "--model", model,
            "--plugin-dir", plugin]
    p = subprocess.Popen(argv, cwd=repo, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                         text=True, start_new_session=True)
    began, calls, hit = time.time(), [], False
    for line in p.stdout:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "assistant" and not d.get("parent_tool_use_id"):
            for c in d["message"]["content"]:
                if c.get("type") == "tool_use":
                    calls.append(c["name"])
                    hit |= c["name"] == "Skill" and "graph-review" in str(c["input"].get("skill"))
        if hit or len(calls) >= MAX_CALLS or d.get("type") == "result" or time.time() - began > MAX_SECONDS:
            break
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except OSError:
        pass
    p.wait()
    return {"id": prompt["id"], "want": prompt["want"], "model": model, "rep": rep, "hit": hit, "calls": calls}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", required=True)
    for name in ("func", "file", "other"):
        ap.add_argument(f"--{name}", required=True)
    ap.add_argument("--models", default="sonnet")
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--plugin", default=PLUGIN)
    a = ap.parse_args()
    with open(os.path.join(HERE, "prompts.json"), encoding="utf-8") as fh:
        prompts = json.load(fh)["prompts"]
    for p in prompts:
        p["text"] = p["text"].format(func=a.func, file=a.file, other=a.other)
    with tempfile.TemporaryDirectory(prefix="graph-review-triggers-") as tmp:
        repo = shutil.copytree(a.repo, os.path.join(tmp, "repo"), ignore=shutil.ignore_patterns("node_modules"))
        jobs = [(p, m, r, repo, a.plugin) for m in a.models.split(",") for r in range(a.reps) for p in prompts]
        with ThreadPoolExecutor(a.jobs) as ex:
            got = list(ex.map(one, jobs))
    for g in got:
        print(f"{'✓' if g['hit'] == g['want'] else '✗'} {g['model']:7} {g['id']:16} "
              f"{'เรียก skill' if g['hit'] else 'ไม่เรียก'}  {','.join(g['calls'])}")
    for want, name in ((True, "ควรเรียกและเรียก"), (False, "ไม่ควรเรียกแต่เรียก")):
        part = [g for g in got if g["want"] is want]
        print(f"{name}: {sum(g['hit'] for g in part)}/{len(part)}")


if __name__ == "__main__":
    main()
