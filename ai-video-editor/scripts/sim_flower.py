"""Satisfying sim: only ONE angle makes a perfect sunflower (golden angle 137.5deg). The angle slowly turns and the pattern
snaps into place (no voice). python3 scripts/sim_flower.py <out_dir> [--seconds 48] [--seeds 1800] [--snap SEC]"""
import argparse
import colorsys
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

GOLD = 137.50776405
CXs, CYs = 540, 880
RMAX = 470.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--seeds", type=int, default=1800)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T, NS = a.seconds, a.seeds
    t_lock = T - 12.0                    # angle reaches the golden angle here
    n = np.arange(1, NS + 1, dtype=np.float64)
    rad = RMAX * np.sqrt(n / NS)
    hue = (0.50 + 0.45 * n / NS)
    cols = []
    for h in hue:
        r, g, b = colorsys.hsv_to_rgb(h % 1.0, 0.60, 0.97)
        cols.append((int(b * 255), int(g * 255), int(r * 255)))
    size = (2.2 + 5.2 * np.sqrt(n / NS)).astype(np.float32)
    bg = bg_grad((22, 14, 12), (38, 24, 20))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    a_hist = []
    for fi in range(nfr):
        t = fi / FPS
        # angle: slow wander far from gold, then closes in and locks
        u = min(1.0, t / t_lock)
        start = 110.0
        ang = start + (GOLD - start) * (u ** 2.3)
        if u < 1.0:
            ang += 4.0 * (1 - u) * math.sin(t * 0.9)
        a_hist.append((t, ang))
        count = min(NS, int(NS * min(1.0, (t - 0.5) / 4.0))) if t > 0.5 else 0
        frame = bg.copy()
        th = np.radians(ang) * n[:count] + np.radians(t * 2.0)
        xs = CXs + rad[:count] * np.cos(th)
        ys = CYs + rad[:count] * np.sin(th)
        for k in range(count):
            cv2.circle(frame, (int(xs[k]), int(ys[k])), int(size[k]), cols[k], -1, cv2.LINE_AA)
        frame = bloom(frame, 0.3)
        locked = t >= t_lock
        blit(frame, f"{ang:.2f}°" if not locked else f"{GOLD:.2f}°", 150, 180, 1.0, color=(255, 214, 120) if locked else (255, 255, 255))
        blit(frame, "ANGLE BETWEEN SEEDS", 40, 290, 0.55, spacing=8)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "ONLY ONE ANGLE", 70, 1560, al, spacing=4)
            blit(frame, "MAKES THIS WORK", 80, 1650, al, color=(255, 214, 120), spacing=3)
        if t_lock - 5.0 <= t < t_lock:
            blit(frame, "ALMOST...", 72, 1600, min(1.0, (t - (t_lock - 5.0)) / 0.6) * 0.9, spacing=5)
        if t_lock <= t < T - 4.0:
            al = min(1.0, (t - t_lock) / 0.5)
            blit(frame, "THE GOLDEN ANGLE", 74, 1620, al, color=(255, 214, 120), spacing=4)
            blit(frame, "NATURE USES IT IN SUNFLOWERS", 40, 1700, al * 0.9, spacing=3)
        subscribe_card(frame, t, T, lines=("NATURE'S SECRET, YOU JUST SAW IT", "SUBSCRIBE TO SEE WHAT'S NEXT"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    tt = np.arange(N) / SR
    # a drifting tone whose pitch follows the angle; consonance grows near the golden angle
    ang_t = np.interp(tt, [x[0] for x in a_hist], [x[1] for x in a_hist])
    prog = np.clip((ang_t - 110.0) / (GOLD - 110.0), 0, 1)
    f = 130.81 * 2 ** (prog * 1.5)
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = (np.sin(ph) + 0.5 * np.sin(2 * ph * (1.0 + (1 - prog) * 0.02)) + 0.25 * np.sin(3 * ph)) * (0.05 + 0.10 * prog) * np.clip(tt / 2, 0, 1)
    L[:N] += tone
    Rr[:N] += tone
    p = pad(N, T, ((98.0, 1.0), (146.83, 0.6), (196.0, 0.5), (246.94, 0.3)), t_lock)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0.0, t_lock - 6.0), t_lock, 0.12)
    L[:N] += r
    Rr[:N] += r
    bank = note_bank()
    for k in range(40):                              # seeds appearing: soft sparkles in the first 4.5 s
        add(L, Rr, int((0.5 + k * 0.1) * SR), bank[(k * 3) % 15] * 0.12, 0.8, 0.8)
    ie = int(t_lock * SR)
    add(L, Rr, ie, thud(45, 1.6))
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * fr * te) * g_ for fr, g_ in ((196.0, 1.0), (246.94, 0.7), (293.66, 0.7), (392.0, 0.5), (587.33, 0.25))) * np.exp(-te / 2.2) * 0.12
    add(L, Rr, ie, ch.astype(np.float32))
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done: lock at", t_lock)


if __name__ == "__main__":
    main()
