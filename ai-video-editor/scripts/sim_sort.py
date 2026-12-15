"""Satisfying sim: 120 bars sort themselves (quicksort), every compare/swap plays a note, counter of swaps (no voice).
python3 scripts/sim_sort.py <out_dir> [--seed 6] [--seconds 48] [--snap SEC] [--ep 44]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

NB = 120
BW = 7
GAP = 1
X0 = (W - NB * (BW + GAP)) // 2
BASE = 1500
MAXH = 1050


def bar_col(v, lit=0.0):
    h = 0.52 + 0.45 * v / (NB - 1)          # teal -> violet -> pink
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, 0.62 - 0.35 * lit, 0.90 + 0.1 * lit)
    return (int(b * 255), int(g * 255), int(r * 255))


def quicksort_ops(arr, rng):
    ops = []   # ('swap', i, j) / ('cmp', i)
    a = list(arr)

    def qs(lo, hi):
        if lo >= hi:
            return
        p = a[hi]
        i = lo
        for j in range(lo, hi):
            ops.append(("cmp", j, hi))
            if a[j] < p:
                if i != j:
                    a[i], a[j] = a[j], a[i]
                    ops.append(("swap", i, j))
                i += 1
        if i != hi:
            a[i], a[hi] = a[hi], a[i]
            ops.append(("swap", i, hi))
        qs(lo, i - 1)
        qs(i + 1, hi)
    qs(0, len(a) - 1)
    return ops


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=6)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    ap.add_argument("--ep", type=int, default=44)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    T = a.seconds
    arr = list(rng.permutation(NB))
    ops = quicksort_ops(arr, rng)
    nsw = sum(1 for o in ops if o[0] == "swap")
    t0 = 4.5                       # hook time, then sorting
    t_done = T - 11.0              # sorted at this time
    # spread ops over the time, accelerating a little
    nops = len(ops)
    op_t = t0 + (t_done - t0) * (np.linspace(0, 1, nops) ** 0.85)
    bg = bg_grad((22, 14, 12), (38, 24, 20))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    cur = list(arr)
    swaps = 0
    oi = 0
    snds = []
    sweep_t0 = t_done + 0.3
    for fi in range(nfr):
        t = fi / FPS
        lit = {}
        while oi < nops and op_t[oi] <= t:
            o = ops[oi]
            if o[0] == "swap":
                cur[o[1]], cur[o[2]] = cur[o[2]], cur[o[1]]
                swaps += 1
                lit[o[1]] = lit[o[2]] = 1.0
                if len(snds) < 4000:
                    snds.append((op_t[oi], cur[o[1]]))
            else:
                lit[o[1]] = max(lit.get(o[1], 0), 0.5)
            oi += 1
        frame = bg.copy()
        sweep = (t - sweep_t0) / 2.2 * NB if t >= sweep_t0 else -1
        for i in range(NB):
            v = cur[i]
            hgt = int((v + 1) / NB * MAXH)
            lt = lit.get(i, 0.0)
            col = bar_col(v, lt)
            if sweep >= 0 and i <= sweep:
                col = (110, 230, 150) if i > sweep - 6 else bar_col(v, 0.0)
                if i > sweep - 6:
                    col = (255, 235, 170)
            x = X0 + i * (BW + GAP)
            cv2.rectangle(frame, (x, BASE - hgt), (x + BW, BASE), col, -1)
        cv2.line(frame, (X0 - 10, BASE + 4), (W - X0 + 10, BASE + 4), (110, 90, 80), 3, cv2.LINE_AA)
        frame = bloom(frame, 0.3)
        blit(frame, f"{swaps:,}", 170, 160, 1.0)
        blit(frame, "SWAPS", 44, 275, 0.55, spacing=14)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "120 BARS. TOTAL CHAOS.", 62, 1640, al, spacing=3)
            blit(frame, "WATCH THEM SORT", 80, 1730, al, color=(255, 214, 120), spacing=3)
        if t_done <= t < T - 4.0:
            al = min(1.0, (t - t_done) / 0.6)
            blit(frame, "PERFECTLY SORTED", 76, 1640, al, color=(255, 214, 120), spacing=4)
            blit(frame, f"IN {swaps:,} SWAPS", 56, 1730, al * 0.9, spacing=4)
        subscribe_card(frame, t, T, lines=("DID YOU WATCH IT SORT?", "SUBSCRIBE FOR MORE ORDER FROM CHAOS"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    # note per swap: pitch from bar value (sine blips, quiet, pentatonic-free: smooth glide scale)
    tt = np.arange(int(0.12 * SR)) / SR
    last = -1.0
    for (ts, v) in snds:
        if ts - last < 0.025:
            continue
        last = ts
        f = 220.0 * 2 ** (v / (NB - 1) * 3.0)
        w = (np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.035) * (1 - np.exp(-tt / 0.002))).astype(np.float32)
        pan = v / (NB - 1)
        add(L, Rr, int(ts * SR), w * 0.16, 1 - pan * 0.6, 0.4 + pan * 0.6)
    p = pad(N, T, ((110.0, 1.0), (165.0, 0.6), (220.0, 0.5), (277.18, 0.3)), t_done)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0.0, t_done - 5.0), t_done, 0.10)
    L[:N] += r
    Rr[:N] += r
    # the sweep: a rising run of notes across the sorted bars
    for k in range(NB):
        ts = sweep_t0 + k / NB * 2.2
        f = 220.0 * 2 ** (k / (NB - 1) * 3.0)
        w = (np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.06)).astype(np.float32)
        add(L, Rr, int(ts * SR), w * 0.12)
    ie = int((t_done + 2.6) * SR)
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 1.8) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    add(L, Rr, int(t_done * SR), thud(50, 1.0) * 0.6)
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done: ops", nops, "swaps", nsw)


if __name__ == "__main__":
    main()
