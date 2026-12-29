"""Ad sound effects, all synthesised: tick, cash (register), click, swoosh, impact, riser. Usage: python3 tools/make_ad_sfx.py assets/audio"""
import sys, numpy as np, soundfile as sf
SR = 48000
rng = np.random.default_rng(4)
def T(d): return np.arange(int(d * SR)) / SR
def tick():
    t = T(0.06); return np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 90) * 0.7
def click():
    t = T(0.12); x = rng.standard_normal(len(t)) * np.exp(-t * 120) * 0.6; return x + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 60) * 0.5
def cash():
    t = T(0.9); x = np.zeros_like(t)
    for f, d in ((2093, 0), (3136, 0.09), (4186, 0.19)):
        m = np.clip(t - d, 0, None); x += np.sin(2 * np.pi * f * m) * np.exp(-m * 7) * (t >= d) * 0.4
    return x + rng.standard_normal(len(t)) * np.exp(-t * 50) * 0.15 * (t < 0.1)
def swoosh():
    t = T(0.55); n = rng.standard_normal(len(t)); y = np.zeros_like(n); lp = 0.0
    a = 0.05 + 0.6 * np.sin(np.pi * t / 0.55) ** 2
    for i, v in enumerate(n): lp += a[i] * (v - lp); y[i] = lp
    return y * np.sin(np.pi * t / 0.55) ** 1.5 * 1.6
def impact():
    t = T(0.9); f = 70 * np.exp(-t * 3) + 35; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4)
    return np.tanh(x * 2) * 0.9 + rng.standard_normal(len(t)) * np.exp(-t * 30) * 0.3
def ting():
    t = T(0.7); return (np.sin(2 * np.pi * 2637 * t) + 0.4 * np.sin(2 * np.pi * 5274 * t)) * np.exp(-t * 6) * 0.5
out = sys.argv[1]
for n, f in dict(tick=tick, click=click, cash=cash, swoosh=swoosh, impact=impact, ting=ting).items():
    x = f(); x = x / (np.max(np.abs(x)) + 1e-9) * 0.85; sf.write(f"{out}/{n}.wav", x.astype(np.float32), SR); print("saved", n)
