"""Satisfying sim: 4 colour armies conquer a pixel board, who takes everything? (no voice).
python3 scripts/sim_territory.py <out_dir> [--seed 5] [--seconds 48] [--snap SEC]"""
import argparse
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

CELL = 20
GW, GH = 48, 66                      # 960 x 1320 board
OX, OY = (W - GW * CELL) // 2, 250
SPEED = 0.12
COLS = [(40, 28, 24), (220, 160, 60), (100, 80, 225), (110, 200, 140), (70, 170, 225)]   # empty, blue, coral, mint, amber (BGR)
NAMES = ["", "BLUE", "CORAL", "MINT", "GOLD"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    T = a.seconds
    grid = np.zeros((GH, GW), np.uint8)
    seeds = [(10, 8), (10, GW - 9), (GH - 11, 8), (GH - 11, GW - 9)]
    order = rng.permutation(4)
    for k, (y, x) in enumerate(seeds):
        grid[y - 1:y + 2, x - 1:x + 2] = order[k] + 1
    winner = int(rng.integers(1, 5))
    t_end = T - 8.0
    bg = bg_grad((22, 14, 12), (38, 24, 20))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    lead_changes = 0
    last_lead = 0
    conq = []   # sound: (t, colour, amount)
    full_t = None
    for fi in range(nfr):
        t = fi / FPS
        u = min(1.0, t / t_end)
        w = np.array([0.0, 1.0, 1.0, 1.0, 1.0])
        w[winner] = 1.0 + 4.0 * u ** 2.2          # the winner slowly gets stronger
        if full_t is None:
            moved = 0
            for _ in range(3):
                dy, dx = [(0, 1), (0, -1), (1, 0), (-1, 0)][int(rng.integers(4))]
                nb = np.roll(grid, (dy, dx), (0, 1))
                r = rng.random((GH, GW))
                pe = np.where(grid == 0, 0.30 * SPEED, 0.0)
                pf = np.where((grid != 0) & (nb != 0) & (nb != grid), 0.16 * SPEED * w[nb] / (w[nb] + w[grid] + 1e-6) * 2.0, 0.0)
                m = (nb != 0) & (r < pe + pf)
                moved += int(m.sum())
                grid = np.where(m, nb, grid)
            counts = np.bincount(grid.ravel(), minlength=5)
            if counts[winner] == GW * GH:
                full_t = t
            conq.append((t, moved))
        counts = np.bincount(grid.ravel(), minlength=5)
        frame = bg.copy()
        img = np.zeros((GH, GW, 3), np.uint8)
        for c in range(5):
            img[grid == c] = COLS[c]
        big = cv2.resize(img, (GW * CELL, GH * CELL), interpolation=cv2.INTER_NEAREST)
        # soft cell grid lines
        big[::CELL, :] = (big[::CELL, :] * 0.8).astype(np.uint8)
        big[:, ::CELL] = (big[:, ::CELL] * 0.8).astype(np.uint8)
        frame[OY:OY + GH * CELL, OX:OX + GW * CELL] = big
        cv2.rectangle(frame, (OX - 3, OY - 3), (OX + GW * CELL + 3, OY + GH * CELL + 3), (150, 130, 120), 3, cv2.LINE_AA)
        frame = bloom(frame, 0.2)
        # top bars: share of the board
        tot = GW * GH
        bw = 220
        x0 = (W - 4 * bw - 3 * 20) // 2
        lead = int(np.argmax(counts[1:]) + 1)
        for k in range(1, 5):
            xb = x0 + (k - 1) * (bw + 20)
            cv2.rectangle(frame, (xb, 150), (xb + bw, 166), (50, 40, 36), -1)
            cv2.rectangle(frame, (xb, 150), (xb + int(bw * counts[k] / tot), 166), COLS[k], -1)
            blit(frame, f"{int(100 * counts[k] / tot)}%", 54, 100, 1.0 if k == lead else 0.6, color=COLS[k][::-1], cx=xb + bw // 2)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "4 ARMIES, 1 BOARD", 62, 1650, al, spacing=4)
            blit(frame, "WHO TAKES IT ALL?", 76, 1740, al, color=(255, 214, 120), spacing=3)
        if full_t is not None:
            al = min(1.0, (t - full_t) / 0.6)
            blit(frame, f"{NAMES[winner]} WINS!", 100, 1690, al, color=COLS[winner][::-1], spacing=5)
        blit(frame, "Made By Sagar Mishra", 30, 1815, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    bank = note_bank()
    r2 = np.random.default_rng(9)
    for (t, moved) in conq[::3]:
        deg = int(r2.integers(0, 15))
        amp = min(0.3, 0.03 + moved / 3000.0)
        add(L, Rr, int(t * SR), bank[deg] * amp * 0.6, 0.8, 0.8)
    t_full = full_t if full_t is not None else T - 3
    p = pad(N, T, ((110.0, 1.0), (164.81, 0.6), (207.65, 0.5), (277.18, 0.3)), t_full)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0.0, t_full - 5.0), t_full, 0.12)
    L[:N] += r
    Rr[:N] += r
    ie = int(t_full * SR)
    add(L, Rr, ie, thud(45, 1.4))
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 1.8) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done: winner", NAMES[winner], "full at", full_t)


if __name__ == "__main__":
    main()
