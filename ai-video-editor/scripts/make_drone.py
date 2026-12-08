"""Dark horror bed for the "niyam" reels: low drone, slow wind, soft heartbeat, rare high eerie note. Synthetic, no samples.

Usage: python3 scripts/make_drone.py out.wav --seconds 60 --seed 3
"""
import argparse

import numpy as np
import soundfile as sf

SR = 44100


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    n = int(a.seconds * SR)
    t = np.arange(n) / SR
    base = 55.0 * (2 ** (rng.integers(-2, 3) / 12))
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t + rng.uniform(0, 6))
    drone = (np.sin(2 * np.pi * base * t) + 0.6 * np.sin(2 * np.pi * base * 1.5 * t + 1) + 0.35 * np.sin(2 * np.pi * base * 2.01 * t)) * lfo
    # wind: low-passed noise with slow swell
    noise = rng.normal(0, 1, n)
    k = 400
    wind = np.convolve(noise, np.ones(k) / k, mode="same") * (3.0 + 2.0 * np.sin(2 * np.pi * 0.11 * t))
    # heartbeat: two soft thuds, getting a bit faster toward the end
    beat = np.zeros(n)
    pos = 1.0
    while pos < a.seconds - 0.5:
        for off, amp in ((0.0, 1.0), (0.26, 0.7)):
            i = int((pos + off) * SR)
            m = int(0.22 * SR)
            if i + m < n:
                env = np.exp(-np.arange(m) / (0.05 * SR))
                beat[i:i + m] += np.sin(2 * np.pi * 52 * np.arange(m) / SR) * env * amp
        pos += 1.7 - 0.5 * (pos / a.seconds)
    # rare high eerie note
    high = np.zeros(n)
    for _ in range(max(2, int(a.seconds // 14))):
        i = int(rng.uniform(2, a.seconds - 4) * SR)
        m = int(3.2 * SR)
        f = base * rng.choice([8, 9.5, 12])
        env = np.sin(np.pi * np.arange(m) / m) ** 2
        if i + m < n:
            high[i:i + m] += np.sin(2 * np.pi * f * np.arange(m) / SR + 3 * np.sin(2 * np.pi * 5 * np.arange(m) / SR)) * env * 0.08
    mix = 0.30 * drone + 0.55 * wind + 0.9 * beat + high
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.8
    fade = np.minimum(1, np.minimum(t / 1.0, (a.seconds - t) / 1.5))
    sf.write(a.out, (mix * fade).astype(np.float32), SR)
    print(f"saved {a.out} ({a.seconds:.1f}s, seed {a.seed})")


if __name__ == "__main__":
    main()
