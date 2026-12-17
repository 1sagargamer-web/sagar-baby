"""Satisfying sim: a snake follows a perfect loop, eats apples, fills the whole 16x16 board (no voice).
python3 scripts/sim_snake.py <out_dir> [--seconds 48] [--snap SEC]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

G = 16
CS = 56
X0 = (W - G * CS) // 2
Y0 = 360


def cycle():
    p = [(0, c) for c in range(G)]            # top row, left->right
    for c in range(G - 1, -1, -1):             # snake through rows 1..G-1 in columns 1..G-1, return via column 0
        rows = range(1, G) if (G - 1 - c) % 2 == 0 else range(G - 1, 0, -1)
        if c == 0:
            break
        for r in rows:
            p.append((r, c))
    for r in range(G - 1, 0, -1):
        p.append((r, 0))
    return p


def col_of(k, n):
    h = 0.42 - 0.30 * k / max(1, n - 1)        # head green -> tail gold
    r, g, b = colorsys.hsv_to_rgb(h, 0.80, 0.95)
    return (int(b * 255), int(g * 255), int(r * 255))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    path = cycle()
    NC = len(path)
    assert NC == G * G, NC
    rng = np.random.default_rng(14)
    # simulate: head index h along the cycle, length L; apple at cycle index ahead
    L = 3
    h = L - 1
    apple = (h + 6) % NC
    steps = []  # (head_idx, length, apple_idx)
    while L < NC and len(steps) < 6000:
        h += 1
        if h % NC == apple % NC and False:
            pass
        if (h % NC) == apple:
            L += 1
            if L < NC:
                free = NC - L
                off = int(rng.integers(2, min(free, 9) + 1)) if free >= 2 else 1
                apple = (h + off) % NC
        steps.append((h, L, apple))
    nst = len(steps)
    t0, t_done = 4.0, T - 11.0
    # time per step: speed ramps up
    u = np.linspace(0, 1, nst)
    rate = 9 + 50 * u ** 1.3
    st_t = np.cumsum(1.0 / rate)
    st_t = t0 + st_t / st_t[-1] * (t_done - t0)
    bg = bg_grad((10, 18, 16), (22, 38, 30))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    si = 0
    eat_t = []
    prevL = 3
    for k, s in enumerate(steps):
        if s[1] != (steps[k - 1][1] if k else 3):
            eat_t.append(st_t[k])
    for fi in range(nfr):
        t = fi / FPS
        while si + 1 < nst and st_t[si + 1] <= t:
            si += 1
        if t < t0:
            hd, Lc, ap_ = 2, 3, 8 % NC
        else:
            hd, Lc, ap_ = steps[si]
        frame = bg.copy()
        # grid
        for r in range(G):
            for c in range(G):
                x, y = X0 + c * CS, Y0 + r * CS
                cv2.rectangle(frame, (x + 2, y + 2), (x + CS - 2, y + CS - 2), (34, 48, 42), -1)
        flash = t >= t_done
        for k in range(Lc):
            r, c = path[(hd - k) % NC]
            x, y = X0 + c * CS, Y0 + r * CS
            cc = col_of(k, Lc)
            if flash:
                sweep = (t - t_done) / 1.6 * (G + G)
                if r + c <= sweep:
                    cc = (255, 235, 170) if r + c > sweep - 4 else cc
            cv2.rectangle(frame, (x + 2, y + 2), (x + CS - 2, y + CS - 2), cc, -1)
        if Lc < NC:
            r, c = path[ap_]
            x, y = X0 + c * CS, Y0 + r * CS
            pulse = 0.5 + 0.5 * np.sin(t * 9)
            cv2.rectangle(frame, (x + 10, y + 10), (x + CS - 10, y + CS - 10), (60, 60, int(200 + 55 * pulse)), -1)
        r, c = path[hd % NC]
        x, y = X0 + c * CS, Y0 + r * CS
        cv2.rectangle(frame, (x + 2, y + 2), (x + CS - 2, y + CS - 2), (255, 255, 255), 3)
        frame = bloom(frame, 0.3)
        blit(frame, str(Lc), 190, 160, 1.0)
        blit(frame, "SNAKE LENGTH", 44, 280, 0.55, spacing=10)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "CAN THE SNAKE", 76, 1385, al, spacing=3)
            blit(frame, "FILL THE BOARD?", 80, 1480, al, color=(255, 214, 120), spacing=3)
        if t_done <= t < T - 4.0:
            al = min(1.0, (t - t_done) / 0.6)
            blit(frame, "BOARD 100% FULL", 80, 1390, al, color=(255, 214, 120), spacing=4)
            blit(frame, "256 / 256", 56, 1480, al * 0.9, spacing=4)
        subscribe_card(frame, t, T, lines=("YOU JUST SAW A PERFECT SNAKE", "SUBSCRIBE BEFORE IT GETS HUNGRY"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    Ls = np.zeros(N + 2 * SR, np.float32)
    Rs = np.zeros(N + 2 * SR, np.float32)
    tn = np.arange(int(0.3 * SR)) / SR
    pent = [0, 2, 4, 7, 9]
    for i, te in enumerate(eat_t):
        semi = pent[i % 5] + 12 * ((i // 5) % 3)
        f = 261.63 * 2 ** (semi / 12.0) * (1 + 0.5 * (i / max(1, len(eat_t))))
        w = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.09) * (1 - np.exp(-tn / 0.002))).astype(np.float32)
        add(Ls, Rs, int(te * SR), w * 0.16)
    # soft step ticks
    tk = np.arange(int(0.03 * SR)) / SR
    tick = (np.sin(2 * np.pi * 900 * tk) * np.exp(-tk / 0.006)).astype(np.float32)
    last = -1
    for te in st_t:
        if te - last >= 0.09:
            add(Ls, Rs, int(te * SR), tick * 0.04)
            last = te
    p = pad(N, T, ((130.81, 1.0), (196.0, 0.6), (261.63, 0.5), (329.63, 0.3)), t_done)
    Ls[:N] += p
    Rs[:N] += p
    r = riser(N, max(0.0, t_done - 5.0), t_done, 0.10)
    Ls[:N] += r
    Rs[:N] += r
    ie = int((t_done + 0.3) * SR)
    te_ = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te_) * g_ for f, g_ in ((261.63, 1.0), (329.63, 0.7), (392.0, 0.7), (523.25, 0.4))) * np.exp(-te_ / 2.0) * 0.11
    add(Ls, Rs, ie, ch.astype(np.float32))
    add(Ls, Rs, int(t_done * SR), thud(50, 1.0) * 0.6)
    finish(a.out, np.stack([Ls[:N], Rs[:N]], 1))
    print("done steps", nst, "eats", len(eat_t))


if __name__ == "__main__":
    main()
