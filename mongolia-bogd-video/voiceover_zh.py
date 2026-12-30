"""Make the Mandarin narration for the reel from voiceover.json.

Writes voiceover.wav (deep, compressed male narration, 48 kHz) and timeline.js
(scene, beat and caption times) that scenes.html reads, so visuals and subtitles follow the voice.

Needs Python 3.12 (misaki 0.9 does not support 3.13):
  pip install kokoro-onnx "misaki[zh]==0.9.4" soundfile
and kokoro-v1.1-zh.onnx + voices-v1.1-zh.bin from
  https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
Also needs ffmpeg (with rubberband) on PATH.

Usage: python voiceover_zh.py --models <folder> [--voice zm_014] [--speed 1.12] [--pitch -1.0]
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro
from misaki import zh

HERE = Path(__file__).resolve().parent


def trim(audio, sr, thresh=0.008, pad=0.03):
    idx = np.where(np.abs(audio) > thresh)[0]
    if len(idx) == 0:
        return audio
    p = int(pad * sr)
    return audio[max(0, idx[0] - p): min(len(audio), idx[-1] + p)]


def spoken_len(s):
    return max(1, len(re.sub(r"[\s，。！？、：；“”|,.!?:;\"']", "", s)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", required=True)
    ap.add_argument("--voice")
    ap.add_argument("--speed", type=float)
    ap.add_argument("--pitch", type=float, default=-1.0, help="semitones; negative = deeper")
    args = ap.parse_args()

    cfg = json.loads((HERE / "voiceover.json").read_text())
    voice, speed = args.voice or cfg["voice"], args.speed or cfg["speed"]
    m = Path(args.models)
    tts = Kokoro(str(m / "kokoro-v1.1-zh.onnx"), str(m / "voices-v1.1-zh.bin"))
    g2p = zh.ZHG2P(version="1.1")

    clips, tl = [], {"scenes": {}, "beats": {}, "captions": []}
    t, sr = 0.0, 24000
    for sc in cfg["scenes"]:
        start, cur, prev_end = t, cfg["lead"], None
        for b in sc["beats"]:
            ph, _ = g2p(b["text"])
            audio, sr = tts.create(ph, voice=voice, speed=speed, is_phonemes=True)
            audio = trim(np.asarray(audio, dtype=np.float32), sr)
            dur = len(audio) / sr
            if prev_end is not None:
                cur = prev_end + b.get("gap", cfg["gap"])
            tl["beats"][b["id"]] = {"at": round(cur, 3), "dur": round(dur, 3)}
            clips.append((start + cur, audio))
            # subtitles: split the beat's time across its caption lines by spoken length
            lines = b["caption"].split("|")
            w = np.array([spoken_len(x) for x in lines], dtype=float)
            edges = np.concatenate([[0], np.cumsum(w) / w.sum()]) * dur
            for i, line in enumerate(lines):
                tl["captions"].append({"t0": round(start + cur + edges[i], 3),
                                       "t1": round(start + cur + edges[i + 1], 3), "text": line})
            prev_end = cur + dur
            print(f"{b['id']:9} at {start + cur:6.2f}s  {dur:5.2f}s  {b['text']}")
        hold = 1.3 if sc.get("last") else cfg["tail"]
        length = max(sc["min"], prev_end + hold)
        tl["scenes"][sc["id"]] = {"start": round(start, 3), "end": round(start + length, 3)}
        t = start + length

    # captions stay up until the next one starts (no flicker in the gaps)
    caps = tl["captions"]
    for a, b in zip(caps, caps[1:]):
        if b["t0"] - a["t1"] < 0.6:
            a["t1"] = b["t0"]
    tl["total"] = round(t, 3)

    track = np.zeros(int(t * sr) + sr, dtype=np.float32)
    for at, audio in clips:
        i = int(at * sr)
        track[i:i + len(audio)] += audio
    track = track[: int(t * sr)]
    track /= max(1e-6, np.abs(track).max()) / 0.8

    # deeper and punchier: pitch down, warm low end, presence, compression (length unchanged)
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "raw.wav"
        sf.write(raw, track, sr)
        ratio = 2 ** (args.pitch / 12)
        fx = (f"aresample=48000,rubberband=pitch={ratio:.4f}:formant=shifted,"
              "highpass=f=70,lowshelf=f=140:g=3.5,equalizer=f=2800:t=q:w=1.2:g=2.5,"
              "acompressor=threshold=0.12:ratio=3.5:attack=4:release=90:makeup=2.2,"
              "alimiter=limit=0.9:level=false")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", fx,
                        "-ar", "48000", "-ac", "1", str(HERE / "voiceover.wav")], check=True)

    (HERE / "timeline.js").write_text(
        "// Written by voiceover_zh.py: scene, beat and caption times (seconds) matching voiceover.wav.\n"
        "window.TIMELINE = " + json.dumps(tl, ensure_ascii=False, indent=1) + ";\n")
    print(f"total {t:.2f}s -> voiceover.wav, timeline.js")


if __name__ == "__main__":
    main()
