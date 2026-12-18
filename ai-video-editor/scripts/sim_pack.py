"""Satisfying sim: tetris-style pieces drop into a perfect 10x16 packing, zero gaps (no voice).
python3 scripts/sim_pack.py <out_dir> [--seconds 48] [--snap SEC]"""
import argparse
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

C, R = 10, 16
TS = 58
X0 = (W - C * TS) // 2
Y0 = 340
BASE = [
    [(0, 0), (0, 1), (0, 2), (0, 3)], [(0, 0), (0, 1), (1, 0), (1, 1)], [(0, 0), (0, 1), (0, 2), (1, 1)],
    [(0, 1), (0, 2), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 1), (1, 2)], [(0, 0), (1, 0), (2, 0), (2, 1)], [(0, 1), (1, 1), (2, 1), (2, 0)],
]
COLS = [(255, 220, 80), (80, 225, 255), (250, 100, 200), (90, 235, 120), (80, 90, 255), (60, 160, 255), (255, 120, 90)]  # BGR-ish mix


def orients(p):
    out = set()
    cur = p
    for _ in range(4):
        cur = [(c, -r) for r, c in cur]
        mr = min(r for r, c in cur)
        mc = min(c for r, c in cur)
        cur = sorted((r - mr, c - mc) for r, c in cur)
        out.add(tuple(cur))
        f = sorted((r, -c) for r, c in cur)
        mc2 = min(c for r, c in f)
        out.add(tuple(sorted((r, c - mc2) for r, c in f)))
    return [list(o) for o in out]


ALLO = [(k, o) for k, p in enumerate(BASE) for o in orients(p)]


def tile(rng):
    for attempt in range(500):
        grid = -np.ones((R, C), int)
        pieces = []

        def rec():
            idx = np.argwhere(grid < 0)
            if len(idx) == 0:
                return True
            r, c = idx[0]
            order = rng.permutation(len(ALLO))
            for oi in order:
                k, o = ALLO[oi]
                # anchor: first cell in row-major order of the shape sits on (r,c)
                ar, ac = o[0]
                cells = [(r + dr - ar, c + dc - ac) for dr, dc in o]
                if all(0 <= rr < R and 0 <= cc < C and grid[rr, cc] < 0 for rr, cc in cells):
                    for rr, cc in cells:
                        grid[rr, cc] = len(pieces)
                    pieces.append((k, cells))
                    if rec():
                        return True
                    pieces.pop()
                    for rr, cc in cells:
                        grid[rr, cc] = -1
            return False
        if rec():
            # ensure droppable order
            n = len(pieces)
            after = {i: set() for i in range(n)}   # i must come before j
            for i, (k, cells) in enumerate(pieces):
                for (rr, cc) in cells:
                    for r2 in range(rr):
                        j = grid[r2, cc]
                        if j != i:
                            after[i].add(j)
            order, done = [], set()
            while len(order) < n:
                ready = [i for i in range(n) if i not in done and all(j in done for j in range(n) if i in after[j])]
                if not ready:
                    break
                ready.sort(key=lambda i: -max(r for r, c in pieces[i][1]))
                order.append(ready[0])
                done.add(ready[0])
            if len(order) == n:
                return [pieces[i] for i in order]
    raise SystemExit("no tiling")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    rng = np.random.default_rng(16)
    pieces = tile(rng)
    n = len(pieces)
    t0, t_done = 4.0, T - 11.0
    dt = (t_done - t0 - 0.5) / n
    fall = min(0.55, dt * 0.8)
    land = [t0 + 0.4 + (i + 1) * dt for i in range(n)]
    bg = bg_grad((20, 12, 14), (44, 24, 30))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    for fi in range(nfr):
        t = fi / FPS
        frame = bg.copy()
        cv2.rectangle(frame, (X0 - 6, Y0 - 6), (X0 + C * TS + 6, Y0 + R * TS + 6), (110, 90, 100), 3)
        for r in range(R):
            for c in range(C):
                x, y = X0 + c * TS, Y0 + r * TS
                cv2.rectangle(frame, (x + 1, y + 1), (x + TS - 1, y + TS - 1), (34, 24, 28), -1)
        cnt = 0
        for i, (k, cells) in enumerate(pieces):
            tl = land[i]
            if t < tl - fall:
                break
            if t >= tl:
                off = 0.0
                lit = max(0.0, 1 - (t - tl) / 0.4)
                cnt += 1
            else:
                u = (t - (tl - fall)) / fall
                off = -(1 - u * u) * (Y0 + max(r for r, c in cells) * TS + 120)   # accelerating fall from above
                lit = 0.0
            col = np.array(COLS[k], np.float32)
            col = col * (1 - 0.4 * lit) + 255 * 0.4 * lit
            for rr, cc in cells:
                x, y = X0 + cc * TS, int(Y0 + rr * TS + off)
                cv2.rectangle(frame, (x + 1, y + 1), (x + TS - 1, y + TS - 1), tuple(int(v) for v in col), -1)
                cv2.rectangle(frame, (x + 1, y + 1), (x + TS - 1, y + 7), tuple(min(255, int(v * 1.25 + 25)) for v in col), -1)
        frame = bloom(frame, 0.28)
        blit(frame, f"{cnt}", 170, 160, 1.0)
        blit(frame, f"PIECES OF {n}", 44, 275, 0.55, spacing=12)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "ZERO GAPS", 90, 1385, al, color=(255, 214, 120), spacing=3)
            blit(frame, "CAN THEY ALL FIT?", 66, 1480, al, spacing=3)
        if t_done <= t < T - 4.0:
            al = min(1.0, (t - t_done) / 0.6)
            blit(frame, "PERFECT FIT", 90, 1390, al, color=(255, 214, 120), spacing=4)
            blit(frame, f"{n} PIECES, 0 GAPS", 56, 1480, al * 0.9, spacing=4)
        subscribe_card(frame, t, T, lines=("PERFECT FIT, ZERO GAPS", "SUBSCRIBE TO LOCK IN THE NEXT ONE"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    tn = np.arange(int(0.45 * SR)) / SR
    pent = [0, 2, 4, 7, 9]
    for i in range(n):
        semi = pent[i % 5] + 12 * ((i // 5) % 3)
        f = 196.0 * 2 ** (semi / 12.0)
        wv = (np.sin(2 * np.pi * f * tn) + 0.35 * np.sin(2 * np.pi * 2 * f * tn)) * np.exp(-tn / 0.2) * (1 - np.exp(-tn / 0.003))
        add(L, Rr, int(land[i] * SR), (wv * 0.2).astype(np.float32))
        add(L, Rr, int(land[i] * SR), thud(100, 0.16) * 0.35)
        add(L, Rr, int((land[i] - fall) * SR), swoosh(fall, i) * 0.1)
    p = pad(N, T, ((98.0, 1.0), (146.83, 0.6), (196.0, 0.5), (246.94, 0.3)), t_done)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0.0, t_done - 5.0), t_done, 0.10)
    L[:N] += r
    Rr[:N] += r
    ie = int(t_done * SR)
    te_ = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te_) * g_ for f, g_ in ((196.0, 1.0), (246.94, 0.7), (293.66, 0.7), (392.0, 0.4))) * np.exp(-te_ / 2.0) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    add(L, Rr, ie, thud(50, 1.0) * 0.6)
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done pieces", n)


if __name__ == "__main__":
    main()
