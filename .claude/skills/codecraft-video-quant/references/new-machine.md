# On a new machine

In a claude.ai chat, go straight to [that part](#in-a-claudeai-chat-as-a-skill-of-the-account). A machine whose network is closed: [here](#when-the-network-is-closed).

Three things, in this order. Nothing of the channel is left on the old machine: the pictures, the voice, the words, the scripts and the
notebook are all in the repository.

| Do | You should see | If not |
|---|---|---|
| 1. Get the repository, then `cc preflight` | `preflight: PASS`. It checks the programs, then draws three kept pictures again (Thai letters, a chart, the owl) and compares | A missing program: the line says which. A picture that differs: look at both files it names; usually Pillow or RAQM is another version. No clip is made here until they match |
| 2. `cc voice setup` (about 9 GB to download, 12 GB free to begin; no cost) | `sounds like the kept recording`. It installs the voice, says one kept sentence, and compares pitch, length and brightness | `differs`: let the owner hear both files. Until they say it is the same voice, make no narration here |
| 3. `cc status` | The notebook, every episode with its next step, and what the channel has | The notebook is `videos/NOTEBOOK.md`; without it, start from the plan it names in `docs/superpowers/plans/` |

Then let the owner listen once to the sentence said on this machine. The numbers catch another voice, not a small loss of warmth.

A cloud machine is wiped between sessions, so there step 2 comes again whenever narration is made, and step 1 once a session.

## What does not travel

- **Prices.** `prices.npz` is not in the repository; the results made from it (`data/*.json`) are. `cc prices <episode_dir>` downloads the
  prices again (seconds) and ends each market on the same last day as before; `cc facts` asks for it before it checks a number. The source sometimes revises old prices: run the data script again,
  and if `git diff` shows a changed result, tell the owner before going on.
- **Clips and spare takes.** Video files are not in the repository; a clip can be rendered again from its episode folder. The voice in use travels
  (`audio_cache/sNN.wav`), the takes not chosen do not. A scene with no WAV is said again, and another machine may say it slightly differently, so
  speak all of a clip on one machine.
- **Keys.** Only the paid voice needs one. The owner puts it in the machine's or the environment's settings, never in the chat, never in
  a file of the repository.
- **The voice model** comes from its maker's site each time. If it is ever gone from there, so is the voice, unless the owner keeps a copy.

## In a claude.ai chat, as a skill of the account

The skill travels alone there: no repository, no notebook, no episodes, and nothing in the chat's folder is kept when the chat is over. Run `cc preflight` first; it says what this machine lacks.

| Work | In a chat | What to do |
|---|---|---|
| Topic, outline, script, content check | Yes | The words are what a chat does best. No agent to start for the fresh reading or the review: [the second pass](narrative.md#the-second-pass) and [who reviews](fact-check.md#who-reviews) say what to do then |
| Prices (`cc prices`), pages (`cc facts page`) | Only when the chat may reach `query1.finance.yahoo.com`, and the pages' own sites | The owner allows it once, in Settings > Capabilities, under the network setting of code execution. Until then `could not get` is the network, not the market: never fill a number in from memory, and go on [as below](#when-the-network-is-closed) |
| Pictures, storyboard, a silent clip | Yes, when `cc preflight` passes | Send the storyboard to the user in the chat |
| The channel's voice | No: about 9 GB, new each time | In Claude Code with the channel's repository, or on the owner's own machine |
| Changing the skill | No: the uploaded copy cannot be edited and has no tests | In the repository, then [upload again](#to-upload-or-to-upload-again-after-a-change) |

Make `videos/` in the folder the chat works in. Ask once for what an earlier chat made (the episode folder, `videos/NOTEBOOK.md`), unless this is a new topic. Nobody knows when a chat ends, so at every stop where the user is
asked for a yes, give them `videos/` as one ZIP and say that it belongs in the channel's repository: the next session, wherever it is, begins from it.

### When the network is closed

No price and no page can be had (`could not get`, no page opens). That is no reason to stop: the user asked for a script, and most of it is explanation. If the chat has a web search or a page reader of its own, use it: a sentence read there, with
its address, is as good as `cc facts page`. If not:

1. Write the whole sheet from what you know, each line `[จำได้]`. Work out by hand, or simulate, what can be (`[ทำเอง]`): a shop with small round numbers explains the idea without any market.
2. Show the outline as always, all six moves. For move 4 and 5 say what will be tested and what would be told for each answer; name no result.
3. Under it, in two or three lines: what is still from memory, what needs real prices, and the ways on: the owner opens the network (Settings > Capabilities), pastes a source, or goes on in Claude Code with the repository. A new
   English term that no source could be looked up for stays English until the owner chooses.
4. After the yes to the outline the script may be written with `[รอเลข]` where a real number goes. It is not finished, and gets no yes to step 2, until those are filled and no line of it rests on `[จำได้]`.

### To upload, or to upload again after a change

From the repository: `python3 scripts/bundle.py <a folder>` in the skill's folder writes `codecraft-video-quant.zip` and refuses what the site would (over 200 files
and folders, over 30 MB, a dead link, a description that is too long). The tests stay behind; the repository is where the skill is changed. The old copy on the site is deleted before the new one goes up. In Claude Code with the repository open, the
repository's copy answers to `/codecraft-video-quant` and the account's to `/anthropic-skills:codecraft-video-quant`: when both are listed, use the repository's, it is never older.
