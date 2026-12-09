"""Original synthetic sound effects (made with numpy, no samples, no copyrighted sounds) for Sagarnewshortavideomotion.
Usage: python3 synth_sfx.py <sfx.json> <out.wav> <duration_s>
sfx.json: [{"t": 1.2, "kind": "whoosh|pop|tick|chime|hit|click|riser|swipe", "gain": 0.5, "seed": 3, "f": 880, "dur": 0.4}, ...]
Every call differs a little (seed / pitch) so the same sound is never repeated exactly. Output: stereo 48 kHz wav, peak-safe."""
import json, sys, numpy as np, soundfile as sf
SR = 48000
def env(n, a, r, p=2.0):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4)) ** 1; return e
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def lp_sweep(x, f0, f1):
    n = len(x); fc = np.geomspace(f0, f1, n); a = np.exp(-2 * np.pi * fc / SR); y = np.zeros(n); s = 0.0
    for i in range(n): s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y
def fade(x, a=0.004, b=0.01):
    n = len(x); fa = int(a * SR); fb = int(b * SR); x = x.copy(); x[:fa] *= np.linspace(0, 1, fa); x[-fb:] *= np.linspace(1, 0, fb); return x
def whoosh(dur, rng, f=1.0):
    n = int(dur * SR); x = rng.standard_normal(n); y = lp_sweep(x, 300 * f, 5200 * f)
    y = y - lp(y, 120); e = np.sin(np.linspace(0, np.pi, n)) ** 2.2; y = y * e; return y / (np.abs(y).max() + 1e-9) * 0.9
def swipe(dur, rng, f=1.0):
    n = int(dur * SR); x = rng.standard_normal(n); y = lp_sweep(x, 6000 * f, 500 * f); y = y - lp(y, 200)
    e = np.sin(np.linspace(0, np.pi, n)) ** 1.6; y = y * e; return y / (np.abs(y).max() + 1e-9) * 0.8
def pop(f, rng):
    n = int(0.16 * SR); t = np.arange(n) / SR; fr = f * (1 + 0.9 * np.exp(-t / 0.018)); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.sin(ph) * env(n, 0.001, 0.045); y += 0.15 * lp(rng.standard_normal(n), 3000) * env(n, 0.0005, 0.01); return fade(y, 0.001, 0.02) * 0.9
def tick(f, rng):
    n = int(0.05 * SR); t = np.arange(n) / SR; y = np.sin(2 * np.pi * f * t) * env(n, 0.0004, 0.008); return fade(y, 0.0004, 0.01) * 0.7
def chime(f, rng):
    n = int(1.1 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, (m, g, d) in enumerate([(1, 1, 0.35), (2.0, 0.4, 0.22), (3.01, 0.22, 0.14), (4.2, 0.1, 0.08)]): y += g * np.sin(2 * np.pi * f * m * t) * env(n, 0.002, d)
    y += 0.9 * np.sin(2 * np.pi * f * 1.5 * (t - 0.09)).clip(-1, 1) * env(n, 0.002, 0.3) * (t > 0.09)
    return fade(y / np.abs(y).max(), 0.002, 0.05) * 0.8
def hit(f, rng):
    n = int(0.7 * SR); t = np.arange(n) / SR; fr = f * (1 + 2.2 * np.exp(-t / 0.05)); ph = 2 * np.pi * np.cumsum(fr) / SR
    y = np.sin(ph) * env(n, 0.001, 0.16) + 0.25 * lp(rng.standard_normal(n), 1800) * env(n, 0.0005, 0.05); return fade(y, 0.001, 0.05) * 0.95
def click(f, rng):
    n = int(0.12 * SR); t = np.arange(n) / SR; y = np.sin(2 * np.pi * f * t) * env(n, 0.0003, 0.012) + 0.5 * np.sin(2 * np.pi * f * 2.5 * t) * env(n, 0.0003, 0.006)
    return fade(y, 0.0003, 0.02) * 0.8
def riser(dur, rng, f=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); y = lp_sweep(x, 250 * f, 7000 * f) * np.linspace(0, 1, n) ** 2.2
    tone = np.sin(2 * np.pi * np.cumsum(np.geomspace(180 * f, 900 * f, n)) / SR) * np.linspace(0, 1, n) ** 2 * 0.3
    y = y - lp(y, 150) + tone; return fade(y / (np.abs(y).max() + 1e-9), 0.01, 0.02) * 0.8
def make(spec, total):
    out = np.zeros((int(total * SR) + SR, 2))
    for s in spec:
        rng = np.random.default_rng(s.get("seed", 1)); k = s["kind"]; f = s.get("f")
        y = {"whoosh": lambda: whoosh(s.get("dur", 0.5), rng, (f or 1000) / 1000), "swipe": lambda: swipe(s.get("dur", 0.4), rng, (f or 1000) / 1000),
             "pop": lambda: pop(f or 520, rng), "tick": lambda: tick(f or 1800, rng), "chime": lambda: chime(f or 880, rng),
             "hit": lambda: hit(f or 70, rng), "click": lambda: click(f or 1500, rng), "riser": lambda: riser(s.get("dur", 1.0), rng, (f or 1000) / 1000)}[k]()
        y = y * s.get("gain", 0.5); i = int(s["t"] * SR); pan = s.get("pan", 0.0)
        out[i:i + len(y), 0] += y * (1 - max(0, pan)); out[i:i + len(y), 1] += y * (1 + min(0, pan))
    return out[:int(total * SR)]
if __name__ == "__main__":
    spec = json.loads(open(sys.argv[1]).read()); y = make(spec, float(sys.argv[3]))
    pk = np.abs(y).max()
    if pk > 0.95: y *= 0.95 / pk
    sf.write(sys.argv[2], y.astype("float32"), SR); print("sfx", len(spec), "peak", round(float(np.abs(y).max()), 3))
