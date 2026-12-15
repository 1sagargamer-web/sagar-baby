"""Original background music for the SagarisLive gaming videos (lo-fi / trap style bed). Everything is synthesised here
with numpy, so there is no copyright or licence issue. NOT used by the Bhagwan + Sagar channel (that has make_music.py).

Calm bed (soft pad, sub bass, light kick/clap/hat) with HYPE sections (four-on-the-floor kick, snare, 16th hats, pluck
arpeggio) that fade in and out smoothly.

Usage:
    python3 scripts/make_music_gaming.py out.wav --seconds 120 [--bpm 92] [--seed 3] [--hype 0.3:12.5,110:116]

--hype is a comma list of start:end seconds where the energy goes up. Mono 48 kHz 16-bit WAV, peak about -3 dBFS
(the mixer sets the final level and ducks it under the voice).
"""
import argparse
import wave

import numpy as np

SR = 48000
# A minor loop: Am - F - C - G (root, third, fifth in Hz)
CHORDS = [
    (110.00, 130.81, 164.81),  # Am
    (87.31, 110.00, 130.81),   # F
    (130.81, 164.81, 196.00),  # C
    (98.00, 123.47, 146.83),   # G
]


def env_ad(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1.0) * np.exp(-t / max(d, 1e-4))


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x)
    s = 0.0
    for i in range(len(x)):  # simple one-pole; fine for short sounds
        s = a * s + (1 - a) * x[i]
        y[i] = s
    return y


def kick(rng):
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    f = 45 + 95 * np.exp(-t / 0.045)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.11)


def clap(rng):
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    nz = nz - np.concatenate([[0], nz[:-1]]) * 0.9  # high-passed
    return nz * np.exp(-t / 0.05) * 0.5


def hat(rng, dur=0.05):
    n = int(dur * SR)
    t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    nz = nz - np.concatenate([[0], nz[:-1]])
    return nz * np.exp(-t / (dur / 4)) * 0.25


def pluck(freq):
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * freq * t)) * 0.5 + np.sin(2 * np.pi * freq * 2 * t) * 0.25
    return x * np.exp(-t / 0.07)


def add(buf, snd, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(snd))
    buf[i:j] += snd[: j - i] * gain


def smooth_env(total, spans, ramp=0.6):
    t = np.arange(int(total * SR)) / SR
    e = np.zeros_like(t)
    for a, b in spans:
        up = np.clip((t - a) / ramp, 0, 1)
        dn = np.clip((b - t) / ramp, 0, 1)
        e = np.maximum(e, np.minimum(up, dn))
    return e


def render(total, bpm, seed, hype):
    rng = np.random.default_rng(seed)
    n = int(total * SR)
    beat = 60.0 / bpm
    bar = 4 * beat
    pad = np.zeros(n)
    bass = np.zeros(n)
    calm_drums = np.zeros(n)
    hype_drums = np.zeros(n)
    arp = np.zeros(n)
    k, c, h16, pl = kick(rng), clap(rng), hat(rng), None
    nbars = int(total / bar) + 2
    for b in range(nbars):
        t0 = b * bar
        root, third, fifth = CHORDS[b % 4]
        # pad: three detuned sines per note, slow attack/release over the bar
        m = int(bar * SR)
        t = np.arange(m) / SR
        sw = np.minimum(t / 0.5, 1) * np.minimum((bar - t) / 0.5, 1)
        seg = np.zeros(m)
        for f in (root * 2, third * 2, fifth * 2):
            for dt in (-0.4, 0.0, 0.4):
                seg += np.sin(2 * np.pi * (f + dt) * t) * 0.12
        add(pad, seg * sw, t0)
        # bass: root on beat 1 and on the "and" of beat 2
        for off in (0.0, 1.5 * beat):
            nn = int(0.5 * SR)
            tt = np.arange(nn) / SR
            add(bass, np.sin(2 * np.pi * root * tt) * env_ad(nn, 0.01, 0.25), t0 + off, 0.9)
        # calm drums
        for off in (0.0, 2 * beat):
            add(calm_drums, k, t0 + off, 0.55)
        for off in (beat, 3 * beat):
            add(calm_drums, c, t0 + off, 0.25)
        for i in range(8):
            add(calm_drums, h16, t0 + i * beat / 2, 0.45)
        # hype drums
        for i in range(4):
            add(hype_drums, k, t0 + i * beat, 0.9)
        for off in (beat, 3 * beat):
            add(hype_drums, c, t0 + off, 0.7)
        for i in range(16):
            add(hype_drums, h16, t0 + i * beat / 4, 0.55 if i % 2 else 0.8)
        # arpeggio (8th notes, up/down)
        notes = [root * 4, third * 4, fifth * 4, third * 4]
        for i in range(8):
            add(arp, pluck(notes[i % 4]), t0 + i * beat / 2, 0.4)
    he = smooth_env(total, hype)
    he = he[:n] if len(he) >= n else np.pad(he, (0, n - len(he)))
    mix = pad * 0.9 + bass * 0.9 + calm_drums * (1 - 0.6 * he) + hype_drums * he + arp * he * 0.8
    mix = mix[:n]
    fade = np.minimum(np.arange(n) / SR / 0.5, 1) * np.minimum((n - np.arange(n)) / SR / 1.5, 1)
    mix *= fade
    mix = np.tanh(mix * 0.9)
    peak = np.max(np.abs(mix)) or 1.0
    return (mix / peak * 0.7).astype(np.float32)  # about -3 dBFS


def save(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=120)
    ap.add_argument("--bpm", type=float, default=92)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--hype", default="")
    a = ap.parse_args()
    spans = []
    for part in filter(None, a.hype.split(",")):
        s, e = part.split(":")
        spans.append((float(s), float(e)))
    save(a.out, render(a.seconds, a.bpm, a.seed, spans))
    print(f"wrote {a.out} ({a.seconds}s, {a.bpm} bpm, hype {spans})")


if __name__ == "__main__":
    main()
