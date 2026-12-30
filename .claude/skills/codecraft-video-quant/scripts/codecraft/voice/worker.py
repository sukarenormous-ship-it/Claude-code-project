"""Runs inside the voice environment only (torch, voxcpm, faster-whisper): worker.py speak|listen HOME ask.json answer.json"""
import json
import os
import subprocess
import sys


def quiet(wav):
    """The same voice without the hiss the model leaves in the gaps. The filter answers two frames late."""
    import numpy as np
    from pyrnnoise import RNNoise
    late, pcm = 960, (np.clip(wav, -1, 1) * 32767).astype(np.int16)
    parts = [np.asarray(frame).reshape(-1) for _, frame in RNNoise(48000).denoise_chunk(np.append(pcm, np.zeros(late, np.int16)), partial=True)]
    return np.concatenate(parts)[late:late + len(pcm)]


def speak(home, jobs):
    import soundfile as sf
    import torch
    from voxcpm import VoxCPM
    torch.set_num_threads(os.cpu_count() or 4)
    model = VoxCPM.from_pretrained(os.path.join(home, "voxcpm2"), load_denoiser=False, optimize=False)
    for j in jobs:
        torch.manual_seed(j["seed"])
        wav = model.generate(text=j["text"], cfg_value=2.0, inference_timesteps=25, prompt_wav_path=j["ref"],
                             prompt_text=j["ref_text"], reference_wav_path=j["ref"])
        sf.write(j["out"] + ".part", quiet(wav), model.tts_model.sample_rate, subtype="PCM_16", format="WAV")
        os.replace(j["out"] + ".part", j["out"])
        print(f"  spoken: {os.path.basename(j['out'])} {len(wav) / model.tts_model.sample_rate:.1f}s", flush=True)
    return {"spoken": len(jobs)}


def listen(home, wavs):
    import numpy as np
    from faster_whisper import WhisperModel
    model = WhisperModel(os.path.join(home, "whisper"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    out = {}
    for f in wavs:
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        parts, _ = model.transcribe(np.frombuffer(pcm, np.float32), language="th", word_timestamps=True)
        out[f] = [[w.word, round(float(w.start), 2), round(float(w.end), 2)] for p in parts for w in p.words]
    return out


if __name__ == "__main__":
    task, home, ask, answer = sys.argv[1:]
    with open(ask, encoding="utf-8") as f:
        result = {"speak": speak, "listen": listen}[task](home, json.load(f))
    with open(answer, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)
