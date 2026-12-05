"""Merge who_speaks.py output into speaker turns. Usage: python3 scripts/turns.py audio.wav who.json [voiced_rms=0.012]
Prints 'start-end M|F' (M = boy/Krishna, F = girl/Radha; '-' = silence). ALWAYS confirm with frame strips."""
import json, sys
import numpy as np, soundfile as sf
wav, js = sys.argv[1], sys.argv[2]
th = float(sys.argv[3]) if len(sys.argv) > 3 else 0.012
d = json.load(open(js)); y, sr = sf.read(wav)
T = len(y) / sr; n = int(T / 0.1)
lab = []
for i in range(n):
    t = i * 0.1 + 0.05
    s = sum((1 if w['who'] == 'male' else -1) * w['conf'] for w in d if w['t0'] <= t <= w['t1'])
    seg = y[int(i * 0.1 * sr):int((i + 1) * 0.1 * sr)]
    lab.append((s, float(np.sqrt((seg ** 2).mean())) if len(seg) else 0))
sm = [sum(l[0] for l in lab[max(0, i - 3):i + 4]) for i in range(n)]
cur = None; st = 0; out = []
for i in range(n):
    v = '-' if lab[i][1] < th else ('M' if sm[i] > 0 else 'F')
    if v != cur:
        if cur is not None: out.append((st * 0.1, i * 0.1, cur))
        cur = v; st = i
out.append((st * 0.1, n * 0.1, cur))
res = []
for a, b, v in out:
    if res and (b - a < 0.35 or res[-1][2] == v): res[-1] = (res[-1][0], b, res[-1][2])
    else: res.append((a, b, v))
for a, b, v in res: print(f"{a:5.1f}-{b:5.1f} {v}")
