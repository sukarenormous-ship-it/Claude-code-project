# Audio pipeline (audio-first)

Read at step 3 (which voice, and its cost), step 4 (`cc tts`), and step 5 (`cc mix`).

The real voice comes after the user's yes to the words and the pictures (step 3). Before it, the silent `stub` voice gives each scene a
length from its script. Scene length follows the voice, never the reverse, so `cc probe` runs again once the real voice exists.

[Per-scene TTS](#per-scene-tts) · [SFX and BGM](#sfx-and-bgm) · [Mixing rules](#mixing-rules)

## Per-scene TTS

- `cc tts` generates `audio_cache/sNN.wav` for each scene from `tts_text`, after applying
  `videos/pronunciation_map.json`: the channel's list of words written another way for the voice, for a Thai word it misreads or a
  sign it cannot read (`"ฯลฯ": "และอื่นๆ"`). The map applies to every `tts_text`, written by hand or defaulted.
  **Never respell an English term in Thai letters** (`"overbought": "โอเวอร์บอต"`): the voice then says it with a Thai accent, and the
  channel's owner wants the normal English one. English terms stay in Latin letters; one the voice says badly is recorded once (below).
- A scene is regenerated only when `SHA-256(tts_text after mapping, voice, speed, model, style)`
  changes. Editing one line, or one map entry, regenerates only the scenes it touches.
- It measures each WAV and writes the exact scene duration into `timeline.json`, every run, so a
  duration edited by hand is put right. If a cue then falls outside its scene, it says which.
- It checks the median F0 of each take: male `85–155 Hz`, female `165–255 Hz`. A take outside
  the range of the chosen voice is rejected.
- **It listens to every take** and writes `heard_at` into `timeline.json`: when each `[#marker]` and each subtitle break is
  really spoken. Pictures, sounds and subtitles follow those times. A line starting `CHECK` names an English word that was heard as
  another word (`overbought` as `overboard`), or Thai words that seem to be missing (`ไม่[ได้]แปลว่า`), when none of the 3 takes was right.
  Listen, then `--retake`; a Thai word may be respelled in `pronunciation_map.json`, an English one is recorded (below). A missing `ไม่` turns the meaning around: never let one pass.
- **The channel's voice** was chosen by the user by ear, from three speakers saying the same line. A `local` take keeps that voice as it was
  spoken: only the silence at both ends goes, a stop inside a line is at most 0.3 s, and every take gets the same level (`voice/trim.py`).
  Add no speed, pitch, tone or noise filter on top: every one tried brought out hiss or echo.
- **When the user wants another voice, change the speaker, not the sound.** The voice copies everything in its reference, hiss and room
  included. VoxCPM2 makes a new speaker from a description in brackets before the text, without a reference: make three or more, send the
  same line equally loud, and let the user choose. **The reference is the recording the chosen line was spoken from, not the chosen line
  itself**: with the chosen line as its own reference, every scene came out with 6 dB more at 4 to 8 kHz and sharper s sounds than what the
  user had picked. That recording becomes `assets/voices/male.wav`, its exact words go into `male.json`, and the recorded English words
  are made again from it, because they are in the old voice. Earlier voices stay in `assets/voices/earlier/`.
- **A sample is one line; the clip is twelve.** Before the user hears a whole clip in a new voice, check that its scenes sound like the
  sample they chose: same reference, same call, and the same share of high sound. Twice a clip was "not as soft as the sample".
- **English words the `local` voice says badly in a Thai sentence come from recordings**: `assets/voices/male-words/`, one file per
  word, the file name is the word (`overbought`, `oversold`). `cc tts` puts them into every take by itself, as loud as the speech before
  them. To add one, let the voice say it in English, where it keeps the last sounds (t, -ld) that it drops in Thai:
  `cc voice word drawdown "The worst drop is called the drawdown. Then it recovers." /tmp/drawdown.wav`, send the user the file, and copy
  it into that folder only after they say it sounds right. Scenes spoken before that need `cc tts --retake`. Judge these by ear:
  the listening tool may still write such a word differently when it stands in a Thai sentence. Look at how a word ends: when the
  puff of air after a last d, b or g is as loud as the vowel, the ear hears t, p or k (`oversold` was heard as "oversolt"); bring
  that puff down by about 14 dB and keep 30 ms of it.
- A deliverable render is refused while a marker has no heard time. Only drafts (`--no-audio`) and `stub` may estimate.
  When one cannot be found (the words right after it were not heard), retake the scene, or set that `heard_at` by hand (a time that was heard replaces it).

| Backend (`episode.voice.backend`) | Use | Cost |
|---|---|---|
| `local` | **The channel's male voice** (VoxCPM2, on this machine). `cc voice setup` installs it once per machine (2 min 39 s and 8.7 GB of disk when measured), then says one kept sentence and compares it with the channel's recording ([new-machine.md](new-machine.md)). It needs about 8 GB of memory while it speaks, so a second voice run waits for the first. Numbers are read as Thai words; up to 3 takes a scene until one passes. Leave `speed` at 1.0: speeding up finished speech makes it echo, and `cc tts` refuses it | none |
| `gemini` | Google AI Studio, model `gemini-3.8-flash-tts` (supports Thai; the `-lite` model does not). Needs `GEMINI_API_KEY` | **Paid: confirm with the user first** |
| `file` | Human VO, or takes made elsewhere. Put `sNN.wav` files in `vo_in/`. Heard and timed the same way when `cc voice setup` has been run | none |
| `stub` | Silent placeholders sized from the script, for layout work before the voice exists | none |

Speaking is slow: an 88 s Short took 15 minutes on 4 CPUs, so run `cc tts` in the background. Moving a marker or a subtitle
break later costs nothing: run `cc tts` again, and it takes the time of its new word from what was already heard.

A cloud machine is wiped between sessions, so a new session that makes narration runs `cc voice setup` again. If the download is refused, use `file`.

The Gemini API has no numeric speed: `voice.speed` and `voice.style` are sent as a description of
the delivery, so pace is approximate. Every paid take is kept in `audio_cache/takes/`, even one that is then
rejected for pitch; going back to earlier wording reuses it at no cost.

To get another reading of the same words: `cc tts --retake s03 --dry-run`, tell the user the cost,
then `cc tts --retake s03 --confirm-paid`. The earlier take is kept beside the new one.

An episode with any `stub` audio is marked in `manifest.json`, and `cc pack` refuses it.

**Before any `gemini` run:**

1. Step 3 settles whether a paid backend may be used at all. The exact amount is confirmed
   here: `cc tts --dry-run` prints which scenes would be sent and their character count. Give
   the user that figure and wait.
2. `GEMINI_API_KEY` must be set in the environment. If it is missing, ask the user to add it
   in their environment settings. Never ask them to paste a key into the chat.
3. Run `cc tts --confirm-paid` only after the user agrees to that run. A later re-take after a
   script change is a new run and needs a new go-ahead.

The voice name, `model`, and `speed` are the ones agreed with the user at step 3 and stored in
`episode.voice`.

## SFX and BGM

- SFX: clean UI / tech sounds (`click`, `tick`, `pop`, `blip`: these four names), **12–15 dB below
  the VO**. Place them on the motion they belong to.
- BGM: optional. Ambient electronic or lo-fi, 20 dB below the VO, dipping 6 dB more during scenes
  with beat `rule`. The
  user supplies the file; set it in `episode.bgm`.
- Licence: `license == 'cc0'`, or attributed CC BY, from Openverse (20 requests/min, 200/day).
  `cc mix` writes `sources.json` in the episode folder from the timeline; every sound needs a
  licence and a source there.
- Fallback: `cc mix` synthesises micro UI clicks and blips with `numpy`
  (`"source": "numpy_synth"` in `sources.json`). Never synthesise room tone or speech.

## Mixing rules

`cc mix` enforces these. They also bind any manual ffmpeg command.

- 48 kHz, frame-accurate placement.
- Pre-delay VO by padding the WAV itself. Do not use `adelay` in the mix graph.
- Never `silenceremove` on VO. Never `areverse`. Never `-shortest`.
- A gentle peak limiter first, so one fixed gain is enough, then 2-pass `loudnorm` with targets `-16 LUFS` and `TP -2.5`. Verify the second pass reports
  `linear=true`.
- Audio codec **AAC 256k**. Verify with `ffprobe`. Never ship ALAC.
- Measured again after AAC encode (which raises peaks slightly): true peak `≤ -2.0 dBTP`;
  hiss above 6 kHz `< -50 dBFS`, measured between scenes and at the quietest moments inside each
  scene, so a noisy recording fails here. Skipped when the episode has music.
- The user listens once on headphones at step 5.
