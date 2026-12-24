"""Warm, emotional ad bed (all synthesised, no copyright): soft piano-like arpeggio + pad + gentle heartbeat pulse that lifts after ~13 s.
Usage: python3 tools/make_emotional_music.py out.wav --seconds 70 [--bpm 72] [--seed 3]"""
import argparse, numpy as np, soundfile as sf
SR = 44100
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def piano(f, dur=1.6):
    n = int(SR * dur); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (3 + 2.2 * k)) for k, a in ((1, 1), (2, .45), (3, .22), (4, .1), (5, .05)))
    x += 0.15 * np.exp(-t * 60) * np.sin(2 * np.pi * f * 6 * t)
    return x * np.minimum(1, t * 600) * 0.5
def pad(f, dur):
    n = int(SR * dur); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * (1 + d) * t) for d in (-0.004, 0, 0.004)) + 0.4 * np.sin(2 * np.pi * f * 2 * t)
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.0)
    return x * env * 0.12
def soft_kick(n=SR // 3):
    t = np.arange(n) / SR; f = 45 + 60 * np.exp(-t * 22)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * 0.9
def add(buf, snd, at):
    i = int(at * SR)
    if 0 <= i < len(buf): m = min(len(snd), len(buf) - i); buf[i:i + m] += snd[:m]
def reverb(x, rng, rt=1.8, mix=0.35):
    n = int(SR * rt); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * 3.2); ir[:int(SR * 0.02)] = 0
    L = len(x) + n; w = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:len(x)]
    w /= np.max(np.abs(w)) + 1e-9; return x * (1 - mix) + w * mix * np.max(np.abs(x))
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--seconds", type=float, default=70)
    ap.add_argument("--bpm", type=float, default=72); ap.add_argument("--seed", type=int, default=3); a = ap.parse_args()
    rng = np.random.default_rng(a.seed); total = int(a.seconds * SR); buf = np.zeros(total)
    beat = 60 / a.bpm; bar = beat * 4; bars = int(a.seconds / bar) + 1
    # A minor feel: Am, F, C, G  (root midi, minor/major third)
    prog = [(57, 3), (53, 4), (60, 4), (55, 4)]
    for b in range(bars):
        r, third = prog[b % 4]; t0 = b * bar
        tones = [r, r + third, r + 7, r + 12, r + third + 12, r + 7 + 12, r + 12 + 12, r + 7 + 12]
        lift = 1.0 if t0 > 12.5 else 0.8
        for s in range(8):  # slow eighth arpeggio
            add(buf, piano(midi(tones[[0, 2, 3, 4, 5, 4, 3, 2][s]] + 12)) * (0.55 + 0.25 * (s % 2 == 0)) * lift, t0 + s * beat / 2)
        add(buf, piano(midi(r - 12), 3.0) * 0.9, t0)  # bass note
        for k in (0, third, 7):
            add(buf, pad(midi(r + k), bar + 0.8), t0)
        if t0 > 12.5:  # gentle heartbeat lift
            add(buf, soft_kick() * 0.5, t0); add(buf, soft_kick() * 0.35, t0 + 2 * beat)
    buf = reverb(buf, rng)
    buf = np.tanh(buf * 1.1); buf /= np.max(np.abs(buf)) + 1e-9
    fi = int(1.0 * SR); buf[:fi] *= np.linspace(0, 1, fi)
    fo = int(2.0 * SR); buf[-fo:] *= np.linspace(1, 0, fo)
    sf.write(a.out, (buf * 0.9).astype(np.float32), SR); print("saved", a.out)
main()
