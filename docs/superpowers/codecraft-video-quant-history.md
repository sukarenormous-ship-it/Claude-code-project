# History of the codecraft-video-quant skill

Why the skill is the way it is, newest first. The skill itself does not read this file; what holds today is in its `references/`.

## Changes in 2026-12-30.25

"ผมอยากให้ skill มีการจัดการเรื่องการเขียนบทให้เรียบร้อย สมบูรณ์ก่อนจะผ่านไปถึงขั้นลงเสียงพากย์ เพราะมันจะได้ไม่สิ้นเปลือง token หากบทผิด" and
"คุณครูต้องมีความเป็น quant โดยไม่ต้องประกาศคำว่า quant ออกมา … ทุกอย่างต้องมีที่มาที่ไป หรือชั่งตวงวัดหรือพิสูจน์ได้ … และใช้ให้ถูกระดับลึกตื้นหนาบาง" (the user).
The RSI Short had been voiced three times, 15 to 25 minutes each, while its words were still changing. Two fresh agents then read the whole
skill, one the guides and one the code, from the first idea to the voice.

- **Nothing asked whether the user had said yes before a real voice ran.** `cc tts` only looked at the content check. It now waits for the
  step 3 approval, `approve 3` waits for the script's yes, and `approve 2` waits for `script.md`.
- **Step 2 never said what a finished script is.** `narrative.md` has the list now ("A finished script"): ten lines answered at the end of
  `script.md` before the user is asked.
- **Who is speaking** was spread over the guides as rules. It is one section now, from the user's own words: a kind teacher with a researcher's
  habits, the left column how it is told and the right what is told, and how deep a Short and a Long go.
- **The user first heard a script after the whole clip was voiced.** Step 4 speaks the hardest scenes first (a year, a decimal, a new English
  term), the user listens, then the rest. This is what the user asked for by hand on the RSI clip ("ผมขอฟังตัวอย่างที่เสร็จก่อนได้ไหม").
- **A moved pause cost a new review and a new yes.** A space in the narration was part of the mark a review and an approval are tied to. It is
  not any more, except between two numbers or two English words, where it parts them ("70 30"). Reviews stored before this version are tied
  to the old mark: such an episode is reviewed once more.
- **Going back to `stub` wiped finished narration**: every scene's real WAV became silence. `stub` now refuses a scene that has a real voice.
- **"RSI 70" went to the voice as digits.** A number after any English word was left as written, to keep "S&P 500". Only a name with `&` keeps
  its digits now, and `cc tts --dry-run` prints the words as the local voice gets them.
- One reworded scene stopped `cc tts --scenes` for every other scene, and the refusal offered an acceptance that is always refused. The
  finding is one a scene now, and the message asks only for the user's look.
- `--scenes s01 --retake s03` spoke s01 and dropped the retake without a word.
- A picture beside `timeline.json` was in no fingerprint, so a new file under the same name was not drawn again. `cc validate` asks for `external/`.
- `audio.md` still said that audio comes before any picture, that a voice slightly too high is lowered (no such code), and gave Thai
  respellings of English terms as the example for the pronunciation map, which is what the user turned down ("ต้องอ่านเป็นสำเนียงปกติ").
- The starter episode of `cc init` opened with a verdict (`ประโยคเปิดที่หักความเชื่อผิด`, `ความเชื่อ ≠ ความจริง`). It opens with a question now.
- **Tried for English words inside Thai sentences** ("มันมีวิธีแก้ที่ดีกว่านี้ไหม", the user), each judged by a listener that writes sounds:
  (1) the model's own phoneme spelling (`{OW1 V ER0 S OW1 L D}`): the last sounds were still missing; (2) the word as a sentence of its own:
  worse; (3) the recorded words spliced into the reference recording, with the Latin spelling in its text, so the model hears the word
  once before it speaks: the taught words came out with an English r and a last consonant in a new sentence, inside the melody and with no
  cut, but that last sound changed between t and d from take to take (overbought: t, t, d, d; oversold: d, d, t, d), and words that were
  not taught (`backtest`, `drawdown`) were no better. The user heard scene 2 all three ways and chose the recorded word: "เรื่องเสียง ผมชอบแบบ1".
- Left as they are, with the reason: an approval of step 3 does not check that `cc probe` ran on this exact version, and one of step 5 not that
  `cc review` did. Both would stop only an approval the user never gave, which the note rule already forbids.

## Changes in 2026-12-30.24

"ผมว่าน้ำเสียงไม่นุ่ม เท่าตอนฟังเสียง9 และยังมีเสียงสะท้อนหรือเสียงรบกวนแทรก" and "คำว่า oversold มันสะดุด" (the user, about the whole clip).

- **Cause of the noise:** the reference recording itself. It carried a steady whistle at 1,050 Hz and a room tail, the voice model copies whatever is in its
  reference, and the filters of .21 brought it up. With a clean reference it is gone (about -80 dB in the gaps), so there is nothing left to filter.
- **Cause of "not soft":** the speaker. No filter made that speaker soft. Three new speakers, made from a description and saying the
  same line with nothing done to them, settled it in one round: "ผมชอบเสียง A".
- `voice/soften.py` became `voice/trim.py`: it shortens long stops and sets the level, and does nothing else. RNNoise is no longer installed.
- **Cause of the bad "oversold":** in a Thai sentence the voice drops the last sounds of English words, and the old recordings had lost them too. In an
  English sentence it keeps them (checked with a listener that writes sounds, not words: `b ɔː t`, `s oʊ l d`). The user chose version 1 of two.
  A recorded word is now set against the speech before it, not against the badly said word it replaces: that was 4 to 5 dB too loud.
- A new reference recording now makes `cc tts` speak every scene again. Before, scenes whose words had not changed kept the old speaker.
- The listener writes "0 ถึง 100" as "0-100", which was reported as a lost `ถึง` and cost two more takes.
- **The sample was nearly lost again.** The line the user chose was first used as its own reference. The first scenes then measured 6 dB more at
  4 to 8 kHz and 3 to 4 dB sharper s sounds than the chosen line, on the same words too. With the recording that line was spoken FROM, the same
  words measure like the sample. That recording is the reference now. (Seen before the user heard it: the earlier "not as soft as voice 9" had
  the same shape, a clip that differed from its sample.)
- **The first word of a scene ran into the reference.** The voice model reads the words of the reference and the words of the scene as one text,
  joined with nothing between (`voxcpm/model/voxcpm2.py`, `text = prompt_text + target_text`). The sample the user chose opened with "คราวหน้า"
  and was heard as "ข้าวหน้า". The reference's words now end with a space.
- Found by a second reading of the model's code, not yet built: its own guard against a take that never stops cannot fire on Thai text (Thai is about
  two tokens a letter), `cc voice word` listens in Thai to an English sentence, and the pitch of a take moves by 20 Hz with the loudness gate.
- **"oversold" was heard as "oversolt".** In the recorded word the puff of air after the d was as loud as the vowel (27 to 30 dB in
  the high band, the same as the t of `overbought`). It is now 14 dB lower and 30 ms long; the sound listener still hears a d.
- The earlier voice and its words are in `assets/voices/earlier/`.

## Changes in 2026-12-30.23

"อ่านผิด คำว่า ปี1970 อ่านเป็น ปีพันเก้าร้อยเจ็ดสุบ" (the user, by ear).

- **Cause:** years were the one number sent to the voice as digits, on the belief that it reads them well. The listening tool writes "1970" whatever it
  hears, so the check could not see it. Years are now written out in Thai like every other number.
- `เลข 0 ถึง 100` and `เห็น 70 ปุ๊บ` are said in one breath: the space after the number is dropped for the voice, not on screen.

## Changes in 2026-12-30.22

"คำพูดมันยังแปลกๆ ไม่เหมือนมนุษย์คนไทยคุยกัน" (the user, about a script that had passed three rounds of polishing and an outside reader).

- **Cause:** the script was written as a table (signal, result, ordinary day) and then smoothed. Words were squeezed to save seconds, so `ถ้า`, `ก็`,
  `มัน` were the first to go. The fill-in template of the guide had the same shape, so the Golden Cross trial came out in the same voice.
- **What worked:** closing the script and telling the story from the facts. The user chose that wording, asked for a kinder teacher, and said of
  the result "ผมชอบบทคุณครูใจดีนะ เข้าใจง่ายขึ้นมาก". The speaker now says `ผม`; a complete piece comes before the number of seconds.
- The guide holds this as "Talk like a kind teacher"; the template names ideas instead of half sentences; the example Short is the new script.
- A listener who knew nothing stumbled on the 100 people in all three versions, and asked for "สุ่ม" or "มั่วๆ" each time. Both are untrue, so the coins
  explain luck first, and the 100 people come after.
- **Pace, measured on the 12 spoken scenes** (2 min 18 s): 13.8 characters a second. The silent draft voice uses 13, a little slower, so that a picture that
  stands still too long is seen at the storyboard.

## Changes in 2026-12-30.21

The voice of the RSI draft echoed, hissed, and hit too hard (the user, by ear). What was found, and the sound the user chose from nine versions:

- **Echo:** the finished speech was sped up 1.1 and lowered in pitch. The local voice no longer does either, and `cc tts` refuses a `speed` for it.
  Takes made earlier stay as they are.
- **Hiss:** the model leaves it in the gaps, at 1 to 3 kHz (-65 dB). RNNoise takes it to about -87 dB; 25 steps instead of 10 make the speech cleaner.
  A machine set up earlier runs `cc voice setup` once more and gets only the missing part.
- **Hard hits:** syllables start gently, loud and soft lie closer together, the low part is fuller (`voice/soften.py`).
- **Chopped:** a stop is at most 0.2 s, and the script decides where: ` |` is a breath, `|` alone is not (86 of 102 against 5 of 24).
- Tried and left out: cleaning the reference hard (less clear), new reference readings in a soft manner (no softer), a lower guidance value (no
  difference), new voices from a description (too high for a man).

## Changes in 2026-12-30.20

From the finished Golden Cross trial (a Short from nothing to a clip that passes `cc qc`, by an AI that had never seen the project):

- A take that loses a Thai word is spoken again, and named when no take is right. 97% of the letters were heard, so "ไม่ได้แปลว่า" said as
  "ไม่แปลว่า" passed without a word. Tried on all 18 spoken scenes of two clips: 3 were named, all 3 real; one is "เกิน" in "RSI เกิน 70".
- A count out of a total stays on one subtitle line ("25 จาก 28 ครั้ง"): digits used up the four-word limit.
- A second voice run waits for the first. Two at once were stopped by the system for lack of memory, three times.

## Changes in 2026-12-30.19

- A number and what it counts are said in one breath: "100 คน" was sent to the voice as "หนึ่งร้อย คน", with a pause in the middle. Only a few
  words (วัน, ปี, แบบ, ...) were known as units; the list now covers people, papers, steps, money and time. Takes already spoken still count
  as valid; they get the smoother reading the next time that scene is spoken.

## Changes in 2026-12-30.17

- `signals.rsi` gave 50 for the days before it can be worked out, so a first real value under 30 counted as a fall below 30 that nobody
  saw. It is now empty (NaN), like every other indicator. An independent content reviewer found it by recounting. S&P 500, RSI below
  30: 151 signals became 150, +1.15% became +1.17%, 18 in 100 became 17. No test in the RSI episode changed from pass to fail or back.
- `cc validate` now stops two past problems that were only written rules: a cue later than 1 s in a spoken scene must hang on a `[#marker]`
  (typed seconds do not move with the voice, which is how pictures once ran ahead of it), and an episode longer than its format aims at
  (90 s for a Short) says so. The second is a note: the user may allow the length.
- The guides carry the corrected RSI numbers and the newest proposed wording (`ใน 100 คนที่ไม่ดู RSI ก็มีประมาณ 17 คน`): with the number
  after the name, the ear hears `RSI 100`.

Three AIs that had never seen the project then used the skill: a Golden Cross Short from nothing, one scene of a finished clip, and a script
about the Sharpe ratio. All three stopped for the user where they should, with scripts worth showing. What stopped them, and what changed:

- Approvals were lost in a fresh copy of the project: `manifest.json` was ignored by git, so a finished clip looked like a new one. It is now
  committed, and `cc status` asks about a missing record instead of starting over. `cc status` also says how many content findings are open.
- One scene could not be voiced while another scene had an open finding. `cc tts --scenes` now waits only for its own scenes; the full render
  still waits for all.
- A review went stale when the same words moved to another template. It now follows the words, their order and their sources.
- Times heard in the old take stopped `cc validate` after a rewording. They are ignored until the new take.
- Every `|` was sent to the voice as a space, which is a pause in the middle of a phrase. Now only a real space is a breath.
- `SignalBars` filled in a unit nobody wrote, and changed an old clip on screen when the default changed. `luck.unit` is now required.
- `after` also judges how often the price rose (`up_p`): in the Golden Cross data it disagreed with the average. `between` gives a rule its exit.
- A finding about a wording the user has not approved says that it is only proposed. `CanSay` refuses a `tone` it would ignore.
- A voice run stopped by the system for lack of memory (two at once) says so. A test keeps every prop of a scene in the guide.
- The silent voice was faster than the real one (14 characters a second against 12), so a picture that stood still too long could pass at the
  storyboard and fail after the yes. It now keeps the channel voice's pace, and a new episode starts with that voice's settings.
- The end card printed `Decision Rule`, which no reviewer was shown. The brief lists it, and `rule_title` changes it.
- A chart note can point at an average line (`on`), where two averages cross and the price is elsewhere. `SignalBars` can show a count
  (`signed: false`). Both were written by the AI that tried the skill.
- `cc status` says "show script.md" once it is written.
- A marker moved to another word kept the time of the old word, without a sign, and its picture came early. What was heard now wins; a time set
  by hand stays only where nothing was heard. `cc tts --scenes` reports doubtful words of those scenes only.
- The finished voice was not in git, so one changed scene in a fresh copy meant speaking the whole clip again. `audio_cache/sNN.*` is now kept.
- Known: a take spoken before `|` stopped being a pause counts as out of date. To keep it, give the scene a `tts_text` with the old spacing.
- Guides: holding period for a slow signal, trading days in each market, a topic that is not a buy or sell signal, the real length of the
  model Short, and one scene of an older clip.

## Changes in 2026-12-30.16

- User decision (2026-12-30, "ปรับเลย"): six lines of the RSI Short reworded, and a second pass on every script: a fresh reader of the Thai
  alone, then a rewrite with the source open. Why this form: telling a model to be natural in the same prompt left GPT-4's share of
  translated-sounding texts at 50 -> 53%, polishing in a separate pass took it from 43 to 25% (Lost in Literalism, arXiv 2503.04369,
  English-Chinese and German-English); without the source, meaning drifts (arXiv 2306.03856); long lists of rules are over-applied
  (EAMT 2024, 1.35). None of these tested Thai. On the RSI script one reader misunderstood two lines, one of them newly written.
- `สุ่ม 100 รอบ` is gone from the guides and from the bar scene's own words: it was never 100 random tries.
- Its approved replacement, `ช่วงอื่นทุก 100 ช่วง ก็มีประมาณ 18 ช่วง`, was wrong, and an independent content reviewer caught it: heard
  as single 20-day periods the number is 49 (S&P 500, RSI below 30), 18 belongs to all 151 trades moved together. Recomputed from
  the prices: 48.9 and 17.7. Cause: the words were settled with the user before the content check read them. The second pass now
  says to check such lines first. The replacement that counts imagined people waits for the user.
- Past problems put back one at a time into a copy of the RSI Short, to see what stops them. Numbers, sources, ruled-out words, a
  missing test period and text that does not fit were stopped. Three phrases were not stopped, or only because the claim was quoted word for
  word; they are now in `glossary.json`. Still only a written rule: length, and a cue typed in seconds instead of tied to a word.

## Changes in 2026-12-30.15

- User decision (2026-12-30): tools used in every episode ship with the skill. `cc prices` keeps high, low and volume and says from
  when they can be trusted; new indicators (`ema`, `macd`, `bollinger`, `stochastic`, `new_high`, `new_low`, `unusual_volume`);
  `test_all`, `other_days` and `tune` run a whole episode's tests. The RSI data script rewritten on them gives the same 368 values.
- `cc probe` also writes `storyboard.jpg`, each scene once with its words: the picture the user approves at step 3.

## Changes in 2026-12-30.14

- User decision (2026-12-30): of four ways to say `overbought`, the one cut from an English sentence in the same voice. `cc tts` now
  puts such recordings into the take, moves the later marker times with them, and `cc voice word` makes a new one to listen to.
- `signals.after` says how many other periods were compared (`others`), and `random_as_good_of_100` became `others_as_good_of_100`:
  there were never 100 random tries, every other position in the history is counted.

## Changes in 2026-12-30.13

- User decision (2026-12-30): split the toolkit by job before adding tools. One folder per job, one file per scene template, no
  imports in a circle (it was one ring of 10 files); the longest function went from 110 branches to 31. Output is unchanged.
- `scripts/MAP.md`: which file to open for what. This history moved out of `references/registry.md`, which keeps only what holds today.

## Changes in 2026-12-30.12

- User decision (2026-12-30): what every episode uses ships with the skill, and size is no reason to leave it out.
- Six steps with three looks by the user (script, storyboard, clip) replace the 13 gates. Approvals are now steps 2, 3 and 5;
  the content check belongs to step 3.
- Root cause of pictures ahead of the voice: marker times were guessed from character counts. `cc tts` now listens to the take and
  times every marker; on the RSI Short 21 of 22 were within 0.2 s of times found by hand, and the other hand time was the wrong one.
  Both used the same listener, so a person still watches once with sound.
- `codecraft.signals`: one signal test for every technical-analysis episode; gives the same 208 numbers as the two earlier scripts.
- Scenes `AskHook`, `LevelGauge`, `GuessCards`, `SignalBars`, `ResultGrid`, `CanSay`; indicator lines in `ChartReveal`; `art:` pictures.

## Changes in 2026-12-30.11

- User decision (2026-12-30): the RSI script is the model for the channel. Its eight principles, the long and the
  Short shape are in [narrative.md](../../.claude/skills/codecraft-video-quant/references/narrative.md); both scripts are in [example-rsi.md](../../.claude/skills/codecraft-video-quant/references/example-rsi.md).
  Length is a target, not a limit: propose a little more time when the story needs it, unless the user sets one.
- An independent reviewer found `โอกาสบังเอิญ 18%` in the model script: right number, wrong meaning. The wording
  for a p value is now in [narrative.md](../../.claude/skills/codecraft-video-quant/references/narrative.md) (user approved the corrected script, 2026-12-30).
- User decision (2026-12-30): the word `quant` may be used, but never to describe the maker; viewers draw that
  conclusion themselves ([narrative.md](../../.claude/skills/codecraft-video-quant/references/narrative.md)).
- `EndCard` takes an optional `picture` (the channel's owl); first used in the RSI Short.
- Found on the RSI Short: cues and subtitles ran up to 2 s ahead of the voice, because `0.78%` was counted as three
  letters. Numbers and initials are now counted as they sound, and `heard_at` pins markers to the real take.
- The local male voice says about 12 characters a second, not 16: a 1,100-character Short is 95 s before any speed-up.
- Pictures of real people and things: a licensed photo or our own drawing ([visual-system.md](../../.claude/skills/codecraft-video-quant/references/visual-system.md)).

## Changes in 2026-12-30.10

- Channel glossary ([glossary.json](../../.claude/skills/codecraft-video-quant/references/glossary.json), per project `videos/glossary.json`): technical
  terms stay in English and are never translated; `cc facts` stops on a ruled-out rendering and on an
  English term the glossary does not hold; the reviewer's brief asks for `language` notes.
- User decision (2026-12-30): `กฎ` for *trading rule* reads as a translation; the channel says
  `กลยุทธ์`. `in-sample`, `out-of-sample`, `fee`, `equity curve` stay in English. Entries whose
  `approved` is empty are a starter list the user has not confirmed one by one.
- User decision (2026-12-30): no limit on the number of English terms in a script; use the English term
  whenever it is the clearer one.

## Changes in 2026-12-30.9

- Content check added: `facts.json`, `cc facts` (`brief`, `import`, `accept`), `facts.md`,
  [fact-check.md](../../.claude/skills/codecraft-video-quant/references/fact-check.md). Gate 2 now needs a drafted `timeline.json` and `cc facts` exit 0.
- Gate 2 approval, a real voice, the full render and the delivery pack refuse while a `FIX` is open
  or the check is older than the script. Previews and `stub` voice do not.
- Banned: citing a page that was not opened; `cc facts accept` without the user's words; editing a
  reviewer's answer.
- After an independent code review (2026-12-30), same version: a reviewer's answer is tied to its
  brief by a code; a `wrong` survives a second look at the same words; a reviewer who gives a scene no
  verdict is reported; words changed after Gate 2 need the user's yes again; a data script must write
  the JSON its claims cite; `facts.md` no longer lists an unopened source as found; 404 pages are named;
  pages in Thai encodings and Thai-letter addresses are read; `5 ล้าน`, `10k`, `x10`, `10,20,30%` are read
  as numbers; damaged files are named instead of crashing; a source-only fix needs no new render.

## Changes in 2026-12-30.8

- Shorter silence between scenes (0.55 s, was 1.05 s), so narration runs on like one person talking.
- `SplitCompare` lists can appear item by item as they are spoken (`items_at`).
- Script pacing rules for spoken Thai and for English terms.

## Changes in 2026-12-30.7

- `cc validate` checks the shape of `timeline.json` first: wrong types, unknown or missing fields,
  text no font can draw, malformed markers, and chart columns that do not exist.
- Charts show the `x` column: first and last value, or every bar's name when they fit.
- `cc tts --retake`; paid takes are kept even when rejected; `voice.style` is part of the cache key.
- A replaced recording or a changed voice backend is reported before anything is rendered.
- Hiss is measured inside each narrated scene, not only in the silence the toolkit adds.
- A step whose episode was edited while it ran is not recorded.
- `cc still --at` takes `MM:SS.s`.

## Changes in 2026-12-30.6

- Toolkit built: `scripts/cc.py` and `scripts/codecraft/`, with tests (`bash scripts/run_tests.sh`).
- Episode folder comes first in every command, including `cc gate <episode_dir> approve <n>`.
- `cc probe` makes the smoke render. A re-render after a fix is `cc render --mode full`.
- Gate 11 approves one exact version. `cc pack` needs `seo.json`.
- Banned: `.ass` `BorderStyle=3` for the Style B bar (uneven edge under stacked Thai marks).

## Changes in 2026-12-30.5

- Split the single file into `SKILL.md` + `references/`; gates now name the command to run and
  mark which ones stop for the user.
- Description rewritten around trigger phrases.
- Fixed three dead section references (openings, subtitle style, end card).
- Episodes hold data only; pipeline code moves to the bundled toolkit.
- Burn command made explicit: `ass=…:shaping=complex`.
- `-g 48` → `-g 60` (2-second GOP at 30 fps; 48 was a 24 fps value).
- Scene files named by content hash, so `-n` and scene re-renders no longer conflict.
- Added: contact sheet, layout lint, marker-anchored cues, `cc status` resume, optional
  ASR check of narration, `stub` audio guard.
