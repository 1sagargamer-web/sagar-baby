"""Original hype/trap-style ad beat (all synthesised, no copyright). Usage: python3 tools/make_ad_music.py out.wav --seconds 36 [--bpm 132] [--seed 1]
Layers: 808 bass + kick, clap, hi-hat rolls, dark pluck arpeggio, riser into the last section (CTA)."""
import argparse, numpy as np, soundfile as sf
SR = 44100
def hp(x, a):  # simple one-pole highpass
    y = np.empty_like(x); lp = 0.0; a = np.broadcast_to(a, x.shape)
    for i, v in enumerate(x):
        lp += a[i] * (v - lp); y[i] = v - lp
    return y
def kick(n=SR // 3):
    t = np.arange(n) / SR; f = 50 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 1.1
def bass808(freq, n):
    t = np.arange(n) / SR; f = freq * (1 + 1.2 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR); x += 0.25 * np.tanh(3 * x)
    return x * np.minimum(1, t * 400) * np.exp(-t * 2.2)
def clap(rng, n=int(SR * 0.22)):
    t = np.arange(n) / SR; x = rng.standard_normal(n)
    e = sum(np.exp(-np.clip(t - d, 0, None) * 60) * (t >= d) for d in (0, 0.012, 0.025)) * 0.5 + np.exp(-t * 18) * 0.6
    return hp(x, 0.2) * e * 0.5
def hat(rng, n=int(SR * 0.05)):
    t = np.arange(n) / SR; return hp(rng.standard_normal(n), 0.6) * np.exp(-t * 90) * 0.25
def pluck(freq, n=int(SR * 0.28)):
    t = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * freq * k * t) / k for k in (1, 2, 3, 5))
    return x * np.exp(-t * 11) * 0.18
def add(buf, snd, at):
    i = int(at * SR)
    if i < len(buf): m = min(len(snd), len(buf) - i); buf[i:i + m] += snd[:m]
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--seconds", type=float, default=36)
    ap.add_argument("--bpm", type=float, default=132); ap.add_argument("--seed", type=int, default=1); a = ap.parse_args()
    rng = np.random.default_rng(a.seed); total = int(a.seconds * SR); buf = np.zeros(total); side = np.ones(total)
    beat = 60 / a.bpm; bars = int(a.seconds / (beat * 4)) + 1
    root = 55.0  # A1
    prog = [0, 0, 3, 5]  # Am, Am, C, D feel in semitones
    pent = [0, 3, 5, 7, 10, 12, 15, 17]
    for b in range(bars):
        t0 = b * beat * 4; r = root * 2 ** (prog[b % 4] / 12)
        for k in (0, 2.5):
            add(buf, kick() * 0.9, t0 + k * beat)
            i = int((t0 + k * beat) * SR); side[i:i + int(0.12 * SR)] *= np.linspace(0.35, 1, min(int(0.12 * SR), len(side) - i)) if i < total else 1
        add(buf, bass808(r, int(beat * 1.6 * SR)) * 0.8, t0)
        add(buf, bass808(r * 1.5, int(beat * 0.9 * SR)) * 0.6, t0 + 2.5 * beat)
        add(buf, clap(rng), t0 + 2 * beat)
        for s in range(16):
            vel = 1.0 if s % 2 == 0 else 0.6
            add(buf, hat(rng) * vel, t0 + s * beat / 4)
            if b % 4 == 3 and s >= 12: add(buf, hat(rng) * 0.9, t0 + s * beat / 4 + beat / 8)
        for s in range(16):
            if (s * 7 + b) % 3 != 1:
                f = root * 4 * 2 ** ((prog[b % 4] + pent[(s * 3 + b) % len(pent)]) / 12)
                add(buf, pluck(f), t0 + s * beat / 4)
    buf *= side
    # riser into the last 5 s
    rs = int(5 * SR); t = np.arange(rs) / SR; n = hp(rng.standard_normal(rs), 0.1 + 0.5 * t / 5)
    riser = n * (t / 5) ** 2 * 0.25; i0 = max(0, total - int(6.5 * SR)); m = min(rs, total - i0); buf[i0:i0 + m] += riser[:m]
    buf = np.tanh(buf * 1.2); buf /= np.max(np.abs(buf)) + 1e-9
    fade = int(0.5 * SR); buf[-fade:] *= np.linspace(1, 0, fade)
    sf.write(a.out, (buf * 0.9).astype(np.float32), SR); print("saved", a.out)
main()
