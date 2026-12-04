"""Original warm, hopeful background music for Papa Ki Auto (all synthesised: soft piano-pluck arpeggio, pad, bass, light shaker).
Usage: python3 make_music.py out.wav --seconds 45 [--seed 1] [--bpm 100]   (no licence issues)"""
import argparse, wave, numpy as np
SR = 44100
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--seconds", type=float, default=40); ap.add_argument("--seed", type=int, default=1); ap.add_argument("--bpm", type=float, default=100); ap.add_argument("--mood", default="hopeful", choices=["hopeful", "sad"])
a = ap.parse_args(); rng = np.random.default_rng(a.seed)
n = int(a.seconds * SR); mix = np.zeros(n)
beat = 60 / a.bpm
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
PROG = [(57, [0, 3, 7]), (53, [0, 4, 7]), (60, [0, 4, 7]), (55, [0, 4, 7])]  # Am F C G (root midi, chord)
if a.mood == "sad": PROG = [(57, [0, 3, 7]), (53, [0, 4, 7]), (50, [0, 3, 7]), (52, [0, 4, 7])]  # Am F Dm E (slow, minor)
if a.seed % 2 == 0: PROG = [(60, [0, 4, 7]), (55, [0, 4, 7]), (57, [0, 3, 7]), (53, [0, 4, 7])]


def add(sig, t0, g=1.0):
    i = int(t0 * SR); j = min(n, i + len(sig))
    if i < n: mix[i:j] += g * sig[: j - i]


def pluck(m, dur=0.9):
    t = np.arange(int(dur * SR)) / SR; f = hz(m)
    s = sum(np.sin(2 * np.pi * f * k * t) * (0.55 ** (k - 1)) * np.exp(-t * (3 + 2.5 * k)) for k in (1, 2, 3, 4))
    return s * np.minimum(1, t * 400)


def pad(m, dur):
    t = np.arange(int(dur * SR)) / SR; f = hz(m); s = 0
    for d in (-0.15, 0, 0.15):
        s = s + np.sin(2 * np.pi * (f + d) * t) + 0.3 * np.sin(4 * np.pi * (f + d) * t)
    e = np.minimum(1, t * 1.2) * np.minimum(1, (dur - t) * 1.2)
    return s * e / 6


def kick():
    t = np.arange(int(0.25 * SR)) / SR; return np.sin(2 * np.pi * (50 * np.exp(-t * 18) + 40) * t) * np.exp(-t * 14)


def shaker():
    t = np.arange(int(0.07 * SR)) / SR; x = rng.standard_normal(len(t)); x = np.diff(x, prepend=0); return x * np.exp(-t * 60)


bar = 4 * beat; nb = int(a.seconds / bar) + 1
if a.mood == "sad":
    def soft(m, dur):
        t = np.arange(int(dur * SR)) / SR; f = hz(m)
        s_ = sum(np.sin(2 * np.pi * f * k * t) * (0.5 ** (k - 1)) * np.exp(-t * (1.1 + 0.9 * k)) for k in (1, 2, 3, 4, 5))
        return s_ * np.minimum(1, t * 250)
    def strings(m, dur):
        t = np.arange(int(dur * SR)) / SR; f = hz(m); x = 0
        for d in (-0.25, 0, 0.25):
            ph = (f + d) * t % 1.0; x = x + (2 * ph - 1)
        x = np.convolve(x, np.ones(18) / 18, mode="same")  # crude low-pass: warm, not buzzy
        e = np.minimum(1, t * 0.8) * np.minimum(1, (dur - t) * 0.8)
        return x * e / 6
    for b in range(nb):
        root, ch = PROG[b % 4]; t0 = b * bar
        for k in ch: add(strings(root + 12 + k, bar + 0.6), t0, 0.5)
        add(soft(root - 12, bar), t0, 0.55)
        mel = [ch[2] + 12, ch[1] + 12, ch[0] + 12, ch[1] + 12]  # slow falling piano line
        for i, o in enumerate(mel): add(soft(root + 12 + (o - 12), 2.4), t0 + i * beat, 0.5 if i == 0 else 0.34)
        for i, o in enumerate([0, ch[1], ch[2], 12]): add(soft(root + o, 1.6), t0 + i * beat + beat / 2, 0.22)
    nb = 0
for b in range(nb):
    root, ch = PROG[b % 4]; t0 = b * bar
    for k in ch: add(pad(root + 12 + k, bar + 0.3), t0, 0.5)
    add(pluck(root - 12, bar), t0, 0.55); add(pluck(root - 12, bar * 0.5), t0 + 2 * beat, 0.4)
    arp = [0, ch[1], ch[2], 12, ch[2], ch[1], 12 + ch[0], ch[2]]
    for i, o in enumerate(arp): add(pluck(root + 12 + o, 0.8), t0 + i * beat / 2, 0.42 + 0.06 * (i % 2 == 0))
    for q in range(4):
        add(kick(), t0 + q * beat, 0.5 if q in (0, 2) else 0.0)
    for e in range(8): add(shaker(), t0 + e * beat / 2 + (beat / 4 if e % 2 else 0) * 0, 0.12 if e % 2 else 0.07)
mix = mix / (np.abs(mix).max() + 1e-9) * 0.8
fade = int(1.2 * SR); mix[-fade:] *= np.linspace(1, 0, fade); mix[:int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))
with wave.open(a.out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("wrote", a.out, a.seconds, "s")
