"""Satisfying sim: plinko / Galton board, thousands of balls fall through pegs and build a bell curve (no voice).
python3 scripts/sim_plinko.py <out_dir> [--seed 4] [--seconds 48] [--balls 1500] [--snap SEC]"""
import argparse
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

ROWS = 13
X0, XW = 90, 900                    # board x range
TOPY = 400
ROWH = 56
SLOTS = ROWS + 1
SLOTW = XW / SLOTS
FLOORY = TOPY + ROWS * ROWH + 40    # top of the bins
BINH = 420                          # max visible bin height


def peg_xy(r, k):
    return X0 + XW / 2 + (k - r / 2) * SLOTW, TOPY + r * ROWH


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=4)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--balls", type=int, default=1500)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    T = a.seconds
    t_stop = T - 8.0                                  # last ball is dropped here
    # drop times: slow start, then a flood
    u = np.linspace(0, 1, a.balls)
    drop_t = 2.5 + (t_stop - 2.5) * u ** 1.9
    paths = (rng.random((a.balls, ROWS)) < 0.5).astype(np.int32)   # right = 1
    fall_per_row = 0.115
    fall_t = ROWS * fall_per_row + 0.35
    land_t = drop_t + fall_t
    slot = paths.sum(1)
    bg = bg_grad((22, 14, 12), (38, 24, 20))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    binc = np.zeros(SLOTS, np.int32)
    landed = 0
    order = np.argsort(land_t)
    lp = 0
    hits = []
    for fi in range(nfr):
        t = fi / FPS
        while lp < a.balls and land_t[order[lp]] <= t:
            binc[slot[order[lp]]] += 1
            lp += 1
        landed = lp
        frame = bg.copy()
        # pegs
        for r in range(ROWS):
            for k in range(r + 1):
                x, y = peg_xy(r, k)
                cv2.circle(frame, (int(x), int(y)), 6, (150, 130, 120), -1, cv2.LINE_AA)
        # bins
        mx = max(1, binc.max())
        hmax = min(BINH, 40 + BINH * (mx / max(mx, 60)) ** 0.6) if mx > 0 else 40
        for s in range(SLOTS):
            xl = X0 + s * SLOTW
            cv2.line(frame, (int(xl), FLOORY), (int(xl), FLOORY + BINH + 10), (90, 76, 68), 2, cv2.LINE_AA)
            hh = int(BINH * binc[s] / max(mx, 60) ** 1.0 * 0.95) if mx > 0 else 0
            hh = min(hh, BINH)
            if hh > 0:
                dd = abs(s - (SLOTS - 1) / 2) / ((SLOTS - 1) / 2)
                c = (int(80 + 130 * dd), int(200 - 100 * dd), int(255 - 85 * dd))
                cv2.rectangle(frame, (int(xl + 5), FLOORY + BINH - hh), (int(xl + SLOTW - 5), FLOORY + BINH), (c[0], c[1], c[2]), -1, cv2.LINE_AA)
        cv2.line(frame, (X0, FLOORY + BINH + 10), (X0 + XW, FLOORY + BINH + 10), (120, 104, 96), 3, cv2.LINE_AA)
        # falling balls
        act = np.nonzero((drop_t <= t) & (land_t > t))[0]
        for b in act:
            tt = t - drop_t[b]
            r_f = tt / fall_per_row
            if r_f >= ROWS:
                # final drop into the bin
                k = slot[b]
                x = X0 + (k + 0.5) * SLOTW
                y = TOPY + (ROWS - 1) * ROWH + ROWH * min(1.0, (r_f - ROWS + 1)) + 20 + 40 * min(1.0, r_f - ROWS)
            else:
                r0 = int(r_f)
                fr = r_f - r0
                kk = int(paths[b, :r0].sum())
                x0, y0 = peg_xy(r0, kk)
                nk = kk + paths[b, r0]
                x1, y1 = peg_xy(r0 + 1, nk) if r0 + 1 < ROWS else (X0 + XW / 2 + (nk - (r0 + 1) / 2) * SLOTW, TOPY + (r0 + 1) * ROWH)
                e = fr
                x = x0 + (x1 - x0) * e
                y = y0 + (y1 - y0) * (e * e) - 22 * math.sin(math.pi * e)
                if r0 == 0 and fr < 0.0:
                    pass
            cv2.circle(frame, (int(x), int(y - 14)), 9, (210, 235, 255), -1, cv2.LINE_AA)
        frame = bloom(frame, 0.3)
        blit(frame, f"{landed:,}", 170, 160, 1.0)
        blit(frame, "BALLS DROPPED", 40, 270, 0.55, spacing=10)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "DROP 1,500 BALLS", 66, 1700, al, spacing=4)
            blit(frame, "WATCH THE PATTERN", 66, 1785, al, color=(255, 214, 120), spacing=3)
        if t >= t_stop + 1.0:
            al = min(1.0, (t - t_stop - 1.0) / 0.8)
            blit(frame, "A PERFECT BELL CURVE", 66, 1720, al, color=(255, 214, 120), spacing=3)
        blit(frame, "Made By Sagar Mishra", 30, 1850, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    bank = note_bank()
    last = -1.0
    n_sound = 0
    for j in range(a.balls):
        tl = land_t[order[j]]
        dens = 1.0
        if tl - last < max(0.012, 0.18 * (1 - tl / T)):
            continue
        last = tl
        deg = int(slot[order[j]] * 14 / (SLOTS - 1))
        pan = slot[order[j]] / (SLOTS - 1)
        add(L, Rr, int(tl * SR), bank[deg] * 0.30, 1 - pan * 0.7, 0.3 + pan * 0.7)
        n_sound += 1
    # peg ticks (sparse)
    tick = (np.sin(2 * np.pi * 2400 * np.arange(int(0.03 * SR)) / SR) * np.exp(-np.arange(int(0.03 * SR)) / SR / 0.006)).astype(np.float32)
    for j in range(0, a.balls, 3):
        tt0 = drop_t[j] + rng.uniform(0.1, 1.2)
        add(L, Rr, int(tt0 * SR), tick * 0.05)
    p = pad(N, T, ((110.0, 1.0), (164.81, 0.6), (220.0, 0.6), (277.18, 0.3)), t_stop)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, 25.0, t_stop, 0.10)
    L[:N] += r
    Rr[:N] += r
    ie = int((t_stop + 1.0) * SR)
    add(L, Rr, ie, thud(55, 1.2) * 0.8)
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 1.8) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done: balls", a.balls, "sounds", n_sound, "max bin", int(binc.max()))


if __name__ == "__main__":
    main()
