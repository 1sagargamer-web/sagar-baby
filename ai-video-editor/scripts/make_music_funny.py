"""Funny / goofy background music for the reaction Shorts (THE REAL SAGAR): bouncy pizzicato melody, staccato bass,
woodblock + shaker, a little 'boing' slide. Fully synthesised here, so no copyright issue.

Usage: python3 scripts/make_music_funny.py out.wav --seconds 30 [--seed 1] [--bpm 118]
"""
import argparse

import numpy as np
import soundfile as sf

SR = 44100
SCALE = [0, 2, 4, 7, 9, 12, 14, 16]  # C major pentatonic, two octaves
CHORDS = [(0, [0, 4, 7]), (5, [5, 9, 12]), (7, [7, 11, 14]), (0, [0, 4, 7])]


def hz(semi, octave=4):
    return 261.63 * 2 ** (semi / 12 + (octave - 4))


def pluck(f, dur, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.5 * bright * np.sin(4 * np.pi * f * t) * np.exp(-t * 18) + 0.2 * np.sin(6 * np.pi * f * t) * np.exp(-t * 30)
    return x * np.exp(-t * 9) * np.minimum(1, t * 400)


def bass(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * f * t)) * 0.35 + np.sin(2 * np.pi * f * t)
    return x * np.exp(-t * 7) * np.minimum(1, t * 300)


def wood(freq=900):
    n = int(0.06 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * freq * t) * np.exp(-t * 70)


def shaker():
    n = int(0.05 * SR)
    return np.random.randn(n) * np.exp(-np.arange(n) / SR * 90) * 0.25


def boing(dur=0.35):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 330 + 220 * np.sin(2 * np.pi * 7 * t) * np.exp(-t * 6) + 300 * np.exp(-t * 5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)


def put(buf, x, at):
    i = int(at * SR)
    if i < len(buf):
        buf[i:i + len(x)] += x[:len(buf) - i]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("--seconds", type=float, default=30)
    ap.add_argument("--seed", type=int, default=1); ap.add_argument("--bpm", type=float, default=118)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed); np.random.seed(a.seed)
    beat = 60 / a.bpm
    n = int(a.seconds * SR); buf = np.zeros(n)
    bars = int(a.seconds / (4 * beat)) + 1
    hook = [rng.choice(len(SCALE), 8) for _ in range(2)]
    for bar in range(bars):
        root, tri = CHORDS[bar % 4]
        t0 = bar * 4 * beat
        for b in range(4):
            put(buf, bass(hz(root, 2), beat * 0.5) * 0.55, t0 + b * beat)
            put(buf, wood(1000 if b % 2 else 700) * 0.6, t0 + b * beat + (beat / 2 if b % 2 == 0 else 0))
            put(buf, shaker(), t0 + b * beat + beat * 0.75)
        for k, idx in enumerate(hook[(bar // 2) % 2]):
            at = t0 + k * beat / 2
            if rng.random() < 0.72:
                put(buf, pluck(hz(SCALE[idx] % 24, 5 if idx > 4 else 4), 0.3) * 0.38, at)
        if bar % 4 == 3:
            put(buf, boing() * 0.3, t0 + 3.5 * beat)
    buf *= np.minimum(1, np.arange(n) / SR / 0.05) * np.minimum(1, (n - np.arange(n)) / SR / 0.6)
    buf = buf / max(1e-6, np.abs(buf).max()) * 0.8
    sf.write(a.out, buf.astype("float32"), SR)


if __name__ == "__main__":
    main()
