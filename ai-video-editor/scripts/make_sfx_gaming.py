"""Extra original sound effects for the SagarisLive gaming videos (synthesised, no licence issues).
The older effects (whoosh, pop, boom, ding, bassdrop, airhorn ...) come from scripts/make_sfx.py and live in sfx/.

Usage: python3 scripts/make_sfx_gaming.py sfx/
Writes: g-slam.wav (heavy text impact), g-stamp.wav (verdict stamp), g-rewind.wav (replay), g-click.wav (mouse click),
        g-riser.wav (build-up), g-beep.wav (soft censor beep, 1 kHz, 0.35 s)
Mono 48 kHz 16-bit, normalised to peak about -3 dBFS (the mixer sets the level).
"""
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
rng = np.random.default_rng(11)


def tt(d):
    return np.arange(int(d * SR)) / SR


def hp_noise(n):
    nz = rng.standard_normal(n)
    return nz - np.concatenate([[0], nz[:-1]]) * 0.95


def slam():
    t = tt(0.7)
    f = 38 + 140 * np.exp(-t / 0.06)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22)
    crack = hp_noise(len(t)) * np.exp(-t / 0.025) * 0.6
    tail = np.sin(2 * np.pi * 55 * t) * np.exp(-t / 0.4) * 0.3
    return body + crack + tail


def stamp():
    t = tt(0.55)
    thump = np.sin(2 * np.pi * (60 + 90 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.12)
    ring = (np.sin(2 * np.pi * 1450 * t) + 0.6 * np.sin(2 * np.pi * 2210 * t)) * np.exp(-t / 0.09) * 0.18
    crack = hp_noise(len(t)) * np.exp(-t / 0.012) * 0.7
    return thump + ring + crack


def rewind():
    t = tt(0.9)
    f = 300 + 2600 * (t / 0.9) ** 1.5          # tape speeding up
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sign(np.sin(ph)) * 0.25 + np.sin(ph * 1.5) * 0.2
    flutter = 1 + 0.25 * np.sin(2 * np.pi * 14 * t)
    nz = hp_noise(len(t)) * 0.18
    env = np.minimum(t / 0.05, 1) * np.minimum((0.9 - t) / 0.12, 1)
    return (tone * flutter + nz) * env


def click():
    out = np.zeros(int(0.25 * SR))
    for at, f in ((0.0, 2600), (0.09, 1900)):
        t = tt(0.03)
        s = (np.sin(2 * np.pi * f * t) + hp_noise(len(t)) * 0.4) * np.exp(-t / 0.006)
        i = int(at * SR)
        out[i:i + len(s)] += s
    return out


def riser():
    d = 1.2
    t = tt(d)
    nz = rng.standard_normal(len(t))
    # moving low-pass: mix of filtered copies, brightness rises with time
    y = np.zeros_like(nz)
    s = 0.0
    for i in range(len(nz)):
        cutoff = 300 + 6000 * (t[i] / d) ** 2
        a = np.exp(-2 * np.pi * cutoff / SR)
        s = a * s + (1 - a) * nz[i]
        y[i] = s
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / d) ** 2) / SR) * 0.3
    return (y * 6 + tone) * (t / d) ** 1.5


def beep():
    t = tt(0.35)
    return np.sin(2 * np.pi * 1000 * t) * np.minimum(t / 0.01, 1) * np.minimum((0.35 - t) / 0.02, 1)


def save(x, path):
    x = x / (np.max(np.abs(x)) or 1) * 0.7
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "sfx")
    out.mkdir(parents=True, exist_ok=True)
    for name, fn in (("slam", slam), ("stamp", stamp), ("rewind", rewind), ("click", click), ("riser", riser), ("beep", beep)):
        save(fn(), out / f"g-{name}.wav")
        print("wrote", out / f"g-{name}.wav")


if __name__ == "__main__":
    main()
