"""Synthesize the reel's sound effects from sfx-cues.json and write sfx.flac (48 kHz stereo, lossless).

Every sound is generated here from sine waves and filtered noise, so there is nothing to license.
Needs: pip install numpy soundfile.   Usage: python sfx.py [--level 0]   (--level adds dB to all effects)
"""
import argparse
import json
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
SR = 48000
rng = np.random.default_rng(7)


def t_axis(dur):
    return np.arange(int(dur * SR)) / SR


def glide_sine(f0, f1, dur, tau):
    """Sine whose pitch slides from f0 to f1, with an exponential decay."""
    t = t_axis(dur)
    f = f1 + (f0 - f1) * np.exp(-t / (dur / 4))
    phase = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(phase) * np.exp(-t / tau)


def attack(x, ms=2.0):
    n = min(len(x), int(ms * SR / 1000))
    x[:n] *= np.linspace(0, 1, n)
    return x


def svf_bandpass(x, cutoff, q=1.2):
    """State-variable band-pass filter with a time-varying cutoff (Hz, array)."""
    low = band = 0.0
    out = np.empty_like(x)
    damp = 1.0 / q
    f = 2 * np.sin(np.pi * np.clip(cutoff, 20, SR / 6) / SR)
    for i in range(len(x)):
        high = x[i] - low - damp * band
        band += f[i] * high
        low += f[i] * band
        out[i] = band
    return out


def norm(x, peak_db):
    return x / (np.abs(x).max() + 1e-9) * 10 ** (peak_db / 20)


def whoosh():
    dur = 0.5
    t = t_axis(dur)
    sweep = 350 * (9 ** np.sin(np.pi * t / dur) ** 1.4)          # 350 Hz -> ~3 kHz -> back
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2 * np.exp(-t / 0.6)
    mono = svf_bandpass(rng.standard_normal(len(t)), sweep, q=1.6) * env
    pan = np.linspace(-0.6, 0.6, len(t))                         # moves left to right
    return norm(mono, -11), pan


def impact():
    boom = glide_sine(95, 42, 0.9, 0.32)
    noise = svf_bandpass(rng.standard_normal(int(0.9 * SR)), np.full(int(0.9 * SR), 180.0), q=0.8)
    noise *= np.exp(-t_axis(0.9) / 0.05)
    return norm(attack(boom + 0.5 * noise / (np.abs(noise).max() + 1e-9)), -7), 0.0


def pop():
    p = 1 + rng.uniform(-0.07, 0.07)
    body = glide_sine(1150 * p, 380 * p, 0.12, 0.035)
    click = rng.standard_normal(len(body)) * np.exp(-t_axis(0.12) / 0.0015) * 0.25
    return norm(attack(body + click, 1.0), -9), rng.uniform(-0.15, 0.15)


def tick(n):
    p = 1 + 0.07 * n                                             # each card a step higher
    t = t_axis(0.09)
    x = 0.8 * np.sin(2 * np.pi * 1760 * p * t) * np.exp(-t / 0.012)
    x += 0.6 * np.sin(2 * np.pi * 660 * p * t) * np.exp(-t / 0.025)
    return norm(attack(x, 1.0), -12), 0.0


def key(n):
    t = t_axis(0.03)
    p = rng.uniform(0.85, 1.2)
    x = rng.standard_normal(len(t)) * np.exp(-t / 0.0025)
    x += 0.5 * np.sin(2 * np.pi * 3400 * p * t) * np.exp(-t / 0.004)
    return norm(attack(x, 0.3), -27 + rng.uniform(-3, 0)), rng.uniform(-0.25, 0.25)


def bell(f, dur=1.4, tau=0.38):
    t = t_axis(dur)
    x = np.sin(2 * np.pi * f * t) + 0.28 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.12) \
        + 0.08 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t / 0.06)
    return attack(x * np.exp(-t / tau), 3.0)


def notes(freqs, gap, peak_db, tau):
    total = np.zeros(int((gap * len(freqs) + 1.6) * SR))
    for i, f in enumerate(freqs):
        b = bell(f, tau=tau)
        j = int(i * gap * SR)
        total[j:j + len(b)] += b
    return norm(total, peak_db), 0.0


SOUNDS = {
    "whoosh": lambda c: whoosh(),
    "impact": lambda c: impact(),
    "pop": lambda c: pop(),
    "tick": lambda c: tick(c.get("n", 0)),
    "key": lambda c: key(c.get("n", 0)),
    "ding": lambda c: notes([987.77, 1318.51], 0.09, -10, 0.35),           # B5, E6: "done"
    "chime": lambda c: notes([659.25, 830.61, 987.77, 1318.51], 0.085, -10, 0.6),  # E major arpeggio
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--level", type=float, default=0.0, help="dB added to every effect")
    args = ap.parse_args()
    data = json.loads((HERE / "sfx-cues.json").read_text())
    out = np.zeros((int((data["total"] + 2) * SR), 2))
    for c in data["cues"]:
        x, pan = SOUNDS[c["type"]](c)
        x = x * 10 ** (args.level / 20)
        pan = np.broadcast_to(pan, x.shape)
        left, right = x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)
        i = int(c["t"] * SR)
        n = min(len(x), len(out) - i)
        out[i:i + n, 0] += left[:n]
        out[i:i + n, 1] += right[:n]
    out = out[: int(data["total"] * SR)]
    peak = np.abs(out).max()
    if peak > 0.95:
        out *= 0.95 / peak
    sf.write(HERE / "sfx.flac", out.astype(np.float32), SR, subtype="PCM_16")
    print(f"wrote sfx.flac: {len(data['cues'])} effects, peak {20 * np.log10(np.abs(out).max()):.1f} dBFS")


if __name__ == "__main__":
    main()
