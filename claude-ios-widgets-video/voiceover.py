"""Make the narration for the reel from voiceover.json.

Writes voiceover.wav (the full narration track) and timeline.js (scene and beat times),
which scenes.html reads so every visual lands on its spoken line.

Needs: pip install kokoro-onnx soundfile
and the Kokoro model files kokoro-v1.0.onnx and voices-v1.0.bin from
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0

Usage: python voiceover.py --models /path/to/folder/with/model/files [--voice af_heart] [--speed 1.0]
"""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent


def trim(audio, sr, thresh=0.008, pad=0.04):
    """Cut the silence the model leaves at the start and end of a line."""
    idx = np.where(np.abs(audio) > thresh)[0]
    if len(idx) == 0:
        return audio
    p = int(pad * sr)
    return audio[max(0, idx[0] - p): min(len(audio), idx[-1] + p)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", required=True, help="folder holding kokoro-v1.0.onnx and voices-v1.0.bin")
    ap.add_argument("--voice")
    ap.add_argument("--speed", type=float)
    args = ap.parse_args()

    cfg = json.loads((HERE / "voiceover.json").read_text())
    voice = args.voice or cfg["voice"]
    speed = args.speed or cfg["speed"]
    m = Path(args.models)
    tts = Kokoro(str(m / "kokoro-v1.0.onnx"), str(m / "voices-v1.0.bin"))

    clips, timeline = [], {"scenes": {}, "beats": {}}
    t, sr = 0.0, 24000
    for sc in cfg["scenes"]:
        start, cur, prev_end = t, cfg["lead"], None
        for i, b in enumerate(sc["beats"]):
            audio, sr = tts.create(b["text"], voice=voice, speed=speed, lang=cfg["lang"])
            audio = trim(np.asarray(audio, dtype=np.float32), sr)
            dur = len(audio) / sr
            if prev_end is not None:
                cur = prev_end + b.get("gap", cfg["gap"])
            timeline["beats"][b["id"]] = {"at": round(cur, 3), "dur": round(dur, 3)}
            clips.append((start + cur, audio))
            prev_end = cur + dur
            print(f"{b['id']:10} at {start + cur:6.2f}s  {dur:5.2f}s  {b['text']}")
        hold = 1.6 if sc.get("last") else cfg["tail"]
        length = max(sc["min"], prev_end + hold)
        timeline["scenes"][sc["id"]] = {"start": round(start, 3), "end": round(start + length, 3)}
        t = start + length

    timeline["total"] = round(t, 3)
    track = np.zeros(int(t * sr) + sr, dtype=np.float32)
    for at, audio in clips:
        i = int(at * sr)
        track[i:i + len(audio)] += audio
    track = track[: int(t * sr)]
    track /= max(1e-6, np.abs(track).max()) / 0.89
    sf.write(HERE / "voiceover.wav", track, sr)
    (HERE / "timeline.js").write_text(
        "// Written by voiceover.py: scene and beat times (seconds) that match voiceover.wav.\n"
        "window.TIMELINE = " + json.dumps(timeline, indent=1) + ";\n")
    print(f"total {t:.2f}s -> voiceover.wav, timeline.js")


if __name__ == "__main__":
    main()
