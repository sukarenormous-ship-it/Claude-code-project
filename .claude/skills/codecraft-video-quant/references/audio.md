# Audio pipeline (audio-first)

Read at Gate 3 (TTS source and cost), Gate 4 (`cc tts`), and Gate 7 (`cc mix`).

Audio is generated before any picture. Scene length follows the voice, never the reverse.

## Per-scene TTS

- `cc tts` generates `audio_cache/sNN.wav` for each scene from `tts_text`, after applying
  `videos/pronunciation_map.json` (e.g. `"Backtest": "แบ็คเทสต์"`, `"Sharpe Ratio": "ชาร์ป เรโช"`,
  `"Overfitting": "โอเวอร์ฟิตติ้ง"`). The map applies to every `tts_text`, written by hand or
  defaulted. Create the file on the first episode; add a term whenever a take mispronounces it.
- A scene is regenerated only when `SHA-256(tts_text after mapping, voice, speed, model, style)`
  changes. Editing one line, or one map entry, regenerates only the scenes it touches.
- It measures each WAV and writes the exact scene duration into `timeline.json`, every run, so a
  duration edited by hand is put right. If a cue then falls outside its scene, it says which.
- It checks the median F0 of each take: male `85–155 Hz`, female `165–255 Hz`. A take outside
  the range of the chosen voice is rejected.

| Backend (`episode.voice.backend`) | Use | Cost |
|---|---|---|
| `gemini` | Google AI Studio, model `gemini-3.8-flash-tts` (supports Thai; the `-lite` model does not). Needs `GEMINI_API_KEY` | **Paid: confirm with the user first** |
| `file` | Human VO. Put `sNN.wav` files in `vo_in/` | none |
| `stub` | Silent placeholders sized from the script, for layout work before the voice exists | none |

The Gemini API has no numeric speed: `voice.speed` and `voice.style` are sent as a description of
the delivery, so pace is approximate. Every paid take is kept in `audio_cache/takes/`, even one that is then
rejected for pitch; going back to earlier wording reuses it at no cost.

To get another reading of the same words: `cc tts --retake s03 --dry-run`, tell the user the cost,
then `cc tts --retake s03 --confirm-paid`. The earlier take is kept beside the new one.

An episode with any `stub` audio is marked in `manifest.json`, and `cc pack` refuses it.

**Before any `gemini` run:**

1. Gate 3 settles whether a paid backend may be used at all. The exact amount is confirmed
   here: `cc tts --dry-run` prints which scenes would be sent and their character count. Give
   the user that figure and wait.
2. `GEMINI_API_KEY` must be set in the environment. If it is missing, ask the user to add it
   in their environment settings. Never ask them to paste a key into the chat.
3. Run `cc tts --confirm-paid` only after the user agrees to that run. A later re-take after a
   script change is a new run and needs a new go-ahead.

The voice name, `model`, and `speed` are the ones agreed with the user at Gate 3 and stored in
`episode.voice`.

## SFX and BGM

- SFX: clean UI / tech sounds (`soft click`, `tick`, `pop`, `data blip`), **12–15 dB below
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
- The user listens once on headphones at Gate 11.
