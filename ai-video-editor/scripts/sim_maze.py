"""Satisfying sim: a maze fills with water, will it find the exit? (no voice).  python3 scripts/sim_maze.py <out_dir> [--seed 7] [--seconds 48] [--hue 0.52]"""
import argparse
import math
import os
import sys
from collections import deque

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

CELL = 28
NX, NY = 15, 22          # maze cells -> grid (2n+1)
GX, GY = 2 * NX + 1, 2 * NY + 1
OX, OY = (W - GX * CELL) // 2, 250


def make_maze(rng):
    g = np.zeros((GY, GX), np.uint8)  # 0 wall, 1 passage
    seen = np.zeros((NY, NX), bool)
    st = [(0, 0)]
    seen[0, 0] = True
    g[1, 1] = 1
    while st:
        y, x = st[-1]
        nb = [(y + dy, x + dx) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= y + dy < NY and 0 <= x + dx < NX and not seen[y + dy, x + dx]]
        if not nb:
            st.pop()
            continue
        ny, nx = nb[rng.integers(len(nb))]
        seen[ny, nx] = True
        g[2 * ny + 1, 2 * nx + 1] = 1
        g[y + ny + 1, x + nx + 1] = 1
        st.append((ny, nx))
    return g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--hue", type=float, default=0.52)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    g = make_maze(rng)
    start, exitc = (1, 1), (GY - 2, GX - 2)
    dist = np.full(g.shape, -1, np.int32)
    dist[start] = 0
    q = deque([start])
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < GY and 0 <= nx < GX and g[ny, nx] and dist[ny, nx] < 0:
                dist[ny, nx] = dist[y, x] + 1
                q.append((ny, nx))
    dmax = int(dist.max())
    dex = int(dist[exitc])
    npass = int((dist >= 0).sum())
    T = a.seconds
    tw = 0.86 * T                       # water reaches the far end here
    t_exit = tw * dex / dmax            # ...and the exit at this time (pace follows depth)
    # the exit is the real finish: pace so it is found at ~0.84 T, everything else floods before that
    t_exit = 0.84 * T
    speed = dex / (t_exit - 2.0)        # cells per second (grid steps)
    bg = bg_grad((26, 16, 12), (44, 28, 20))
    proc = pipe(a.out)
    wall = np.full((GY, GX, 3), (90, 74, 66), np.uint8)
    n = int(T * FPS)
    sound_pts = []
    last_pct = -1
    for fi in range(n):
        t = fi / FPS
        D = max(0.0, (t - 2.0) * speed)
        filled = (dist >= 0) & (dist <= D)
        cnt = int(filled.sum())
        img = np.zeros((GY, GX, 3), np.uint8)
        img[g == 0] = (62, 44, 36)
        img[(g == 1) & ~filled] = (20, 12, 10)
        hv = (a.hue + 0.25 * np.clip(dist / max(1, dmax), 0, 1)) % 1.0
        col = np.zeros((GY, GX, 3), np.uint8)
        for (yy, xx) in zip(*np.nonzero(filled & (dist > D - 40))):
            pass
        # colour by depth: cyan -> blue -> violet
        tt = np.clip(dist / max(1, dmax), 0, 1)
        b = (255 * (0.95 - 0.1 * tt)).astype(np.uint8)
        gg = (255 * (0.85 - 0.55 * tt)).astype(np.uint8)
        rr = (255 * (0.25 + 0.6 * tt)).astype(np.uint8)
        wavef = np.clip(1 - (D - dist) / 6.0, 0.8, 1.0)  # bright front
        wavef = np.where(filled, wavef, 0)[..., None]
        wcol = np.stack([b, gg, rr], -1).astype(np.float32) * wavef
        img = np.where(filled[..., None], wcol.astype(np.uint8), img)
        big = cv2.resize(img, (GX * CELL, GY * CELL), interpolation=cv2.INTER_NEAREST)
        # exit marker
        frame = bg.copy()
        frame[OY:OY + GY * CELL, OX:OX + GX * CELL] = big
        ex_y, ex_x = OY + exitc[0] * CELL + CELL // 2, OX + exitc[1] * CELL + CELL // 2
        pulse = 0.5 + 0.5 * math.sin(t * 6)
        found = D >= dex
        cv2.circle(frame, (ex_x, ex_y), 10 + int(4 * pulse), (80, 214, 255) if not found else (255, 255, 255), -1, cv2.LINE_AA)
        cv2.rectangle(frame, (OX - 3, OY - 3), (OX + GX * CELL + 3, OY + GY * CELL + 3), (150, 130, 120), 3, cv2.LINE_AA)
        frame = bloom(frame, 0.45)
        pct = int(100 * cnt / npass)
        blit(frame, f"{pct}%", 170, 135, 1.0)
        blit(frame, "OF THE MAZE FLOODED", 40, 245 - 40, 0.0)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "WILL THE WATER", 66, 1600, al, spacing=5)
            blit(frame, "FIND THE EXIT?", 80, 1685, al, color=(255, 214, 120), spacing=4)
        if t_exit - 3.0 <= t < t_exit - 0.2:
            blit(frame, "ALMOST THERE...", 64, 1640, min(1.0, (t - (t_exit - 3.0)) / 0.5) * 0.9, spacing=5)
        if t >= t_exit:
            al = min(1.0, (t - t_exit) / 0.5)
            blit(frame, "EXIT FOUND!", 92, 1640, al, color=(255, 214, 120), spacing=4)
        if t >= t_exit + 2.2:
            pass
        blit(frame, "Made By Sagar Mishra", 30, 1800, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
        if pct != last_pct and t > 2.0:
            sound_pts.append((t, pct))
            last_pct = pct
    proc.stdin.close()
    proc.wait()
    # audio
    N = int(T * SR)
    L = np.zeros(N + SR, np.float32)
    Rr = np.zeros(N + SR, np.float32)
    bank = note_bank()
    for (t, pct) in sound_pts:
        deg = min(14, int(pct / 100 * 14.99))
        add(L, Rr, int(t * SR), bank[deg] * 0.28, 0.8, 0.8)
    p = pad(N, T, ((110.0, 1.0), (164.81, 0.6), (220.0, 0.6), (277.18, 0.3)), t_exit)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, t_exit - 5.0, t_exit, 0.13)
    L[:N] += r
    Rr[:N] += r
    th = thud(60, 0.9)
    add(L, Rr, int(t_exit * SR), th * 1.1)
    te = np.arange(N - int((t_exit + 0.3) * SR)) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 1.8) * 0.1
    add(L, Rr, int((t_exit + 0.3) * SR), ch.astype(np.float32))
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done: steps to exit", dex, "max depth", dmax, "passage cells", npass)


if __name__ == "__main__":
    main()
