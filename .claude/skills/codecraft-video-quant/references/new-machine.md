# On a new machine

Three things, in this order. Nothing of the channel is left on the old machine: the pictures, the voice, the words, the scripts and the
notebook are all in the repository.

| Do | You should see | If not |
|---|---|---|
| 1. Get the repository, then `cc preflight` | `preflight: PASS`. It checks the programs, then draws three kept pictures again (Thai letters, a chart, the owl) and compares | A missing program: the line says which. A picture that differs: look at both files it names; usually Pillow or RAQM is another version. No clip is made here until they match |
| 2. `cc voice setup` (about 9 GB, no cost) | `sounds like the kept recording`. It installs the voice, says one kept sentence, and compares pitch, length and brightness | `differs`: let the owner hear both files. Until they say it is the same voice, make no narration here |
| 3. `cc status` | The notebook, every episode with its next step, and what the channel has | The notebook is `videos/NOTEBOOK.md`; without it, start from the plan it names in `docs/superpowers/plans/` |

Then let the owner listen once to the sentence said on this machine. The numbers catch another voice, not a small loss of warmth.

## What does not travel

- **Prices.** `prices.npz` is not in the repository; the results made from it (`data/*.json`) are. `cc prices <episode_dir>` downloads the
  prices again (seconds) and ends each market on the same last day as before; `cc facts` asks for it before it checks a number. The source sometimes revises old prices: run the data script again,
  and if `git diff` shows a changed result, tell the owner before going on.
- **Clips and spoken takes.** Video files are not in the repository. A clip can be rendered again from its episode folder; a spoken scene
  is said again, and another machine may say it slightly differently, so finish a clip on the machine that spoke it.
- **Keys.** Only the paid voice needs one. The owner puts it in the machine's or the environment's settings, never in the chat, never in
  a file of the repository.
- **The voice model** comes from its maker's site each time. If it is ever gone from there, so is the voice, unless the owner keeps a copy.

A cloud machine is wiped between sessions, so there step 2 comes again whenever narration is made, and step 1 once a session.
