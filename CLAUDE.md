# Claude-code-project

Reply to the owner in Thai. Code, JSON keys, commit messages and logs stay in English.

| Work | Where | Start with |
|---|---|---|
| Thai explainer videos made from code | `videos/`, skill `.claude/skills/codecraft-video-quant/` | `python3 .claude/skills/codecraft-video-quant/scripts/cc.py status` |
| The Thai knowledge books (HTML chapters, PDFs) | `docs/*.html`, skill `.claude/skills/knowledge-book/` | that skill's `SKILL.md` |
| Who calls what, before code is changed | skill `.claude/skills/graph-review/` | that skill's `SKILL.md` |

## Video work: before anything else

1. Read what the status command above prints. A hook (`.claude/settings.json`) runs it when a session starts; run it yourself when its whole answer
   is not in front of you. It prints the channel's notebook (`videos/NOTEBOOK.md`: what is going on, what waits for the owner,
   what comes next) and the next step of every episode. Trust it over memory, and over what an earlier chat seems to say.
2. Do what the owner asks, or else what the notebook says is next. Before making anything new (a data script, a scene, a picture, a term),
   look for it: the episode folders, the skill's `assets/` and `references/`, `docs/superpowers/trials/`.
3. Keep the notebook true in the same turn as the work. When to write in it: the skill's `SKILL.md`, "The notebook".

Always:

- An approval is the owner's own words in the conversation, recorded with `cc gate`. Nothing else counts as a yes.
- Confirm before anything that costs money. Never ask for a key in chat. Never publish or upload a clip.
- Not in this repository: price files (`prices.npz`), video files, other people's clips, keys, anything personal about the owner.
- The plan in force is named in the notebook; plans and their history are in `docs/superpowers/plans/`.
