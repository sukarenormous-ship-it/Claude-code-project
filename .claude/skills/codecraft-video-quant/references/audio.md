# Audio pipeline (audio-first)

Read at Gate 3 (TTS source and cost), Gate 4 (`cc tts`), and Gate 7 (`cc mix`).

Audio is generated before any picture. Scene length follows the voice, never the reverse.

## Per-scene TTS

- `cc tts` generates `audio_cache/sNN.wav` for each scene from `tts_text`, after applying
  `videos/pronunciation_map.json` (e.g. `"Backtest": "แบ็คเทสต์"`, `"Sharpe Ratio": "ชาร์ป เรโช"`,
  `"Overfitting": "โอเวอร์ฟิตติ้ง"`).
- Cache key: `SHA-256(tts_text, voice, speed, model)`. Editing one line regenerates only that
  scene.
- It measures each WAV and writes the exact scene duration into `timeline.json`.
- It checks the median F0 of each take: male `85–155 Hz`, female `165–255 Hz`. A take outside
  the range of the chosen voice is rejected.

| Backend (`episode.voice.backend`) | Use | Cost |
|---|---|---|
| `gemini` | Google AI Studio, Gemini Flash TTS. Needs `GEMINI_API_KEY` | **Paid: confirm with the user first** |
| `file` | Human VO. Put `sNN.wav` files in `vo_in/` | none |
| `stub` | Silent placeholders sized from the script, for layout work before the voice exists | none |

An episode built on `stub` audio is marked in `manifest.json`, and `cc pack` refuses it.

## SFX and BGM

- SFX: clean UI / tech sounds (`soft click`, `tick`, `pop`, `data blip`), **12–15 dB below
  the VO**. Place them on the motion they belong to.
- BGM: ambient electronic or lo-fi, low and steady, dipping on key punchlines.
- Licence: `license == 'cc0'`, or attributed CC BY, from Openverse (20 requests/min, 200/day).
  Record every file in `sources.json`.
- Fallback: `cc mix` synthesises micro UI clicks and blips with `numpy`
  (`"source": "numpy_synth"` in `sources.json`). Never synthesise room tone or speech.

## Mixing rules

`cc mix` enforces these. They also bind any manual ffmpeg command.

- 48 kHz, frame-accurate placement.
- Pre-delay VO by padding the WAV itself. Do not use `adelay` in the mix graph.
- Never `silenceremove` on VO. Never `areverse`. Never `-shortest`.
- 2-pass `loudnorm`: `-16 LUFS`, `TP -2.5`. Verify the second pass reports `linear=true`.
- Audio codec **AAC 256k**. Verify with `ffprobe`. Never ship ALAC.
- After AAC encode: true peak `≤ -2.0 dBTP`; hiss in silences above 6 kHz `< -50 dBFS`.
- Listen once on headphones before Gate 11.
