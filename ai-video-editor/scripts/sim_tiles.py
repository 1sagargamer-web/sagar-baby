"""Satisfying sim: 256 tiles flip in diamond/square waves, then a rainbow finale (no voice).
python3 scripts/sim_tiles.py <out_dir> [--seconds 48] [--snap SEC]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

C = R_ = 16
TS = 60
X0 = (W - C * TS) // 2
Y0 = 340
FD = 0.38
SPEED = 13.0


def hcol(h, s=0.65, v=0.95):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, s, v)
    return np.array([b * 255, g * 255, r * 255], np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    rng = np.random.default_rng(13)
    t0, t_done = 4.5, T - 11.0
    nrip = 11
    base = np.array([62, 44, 40], np.float32)
    ev = [[] for _ in range(C * R_)]      # per tile: (start, colour)
    ripples = []
    tt = t0
    hue = 0.55
    for k in range(nrip + 1):
        final = k == nrip
        if final:
            ox, oy, mode = 0, 0, 0
            tt = t_done - 4.0
        else:
            ox, oy, mode = int(rng.integers(0, C)), int(rng.integers(0, R_)), k % 2
        ripples.append((tt, ox, oy))
        hue += 0.17
        for r in range(R_):
            for c in range(C):
                d = abs(c - ox) + abs(r - oy) if mode == 0 else max(abs(c - ox), abs(r - oy)) * 1.6
                st = tt + d / SPEED
                col = hcol((c + r) / (C + R_) * 0.9) if final else hcol(hue + 0.05 * d / 10)
                ev[r * C + c].append((st, col))
        tt += 3.3 - k * 0.2
    for e in ev:
        e.sort(key=lambda x: x[0])
    allst = np.array(sorted(s for e in ev for s, _ in e))
    bg = bg_grad((22, 14, 12), (40, 26, 22))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    for fi in range(nfr):
        t = fi / FPS
        frame = bg.copy()
        for r in range(R_):
            for c in range(C):
                cur = base
                prev = base
                prog = 1.0
                for st, col in ev[r * C + c]:
                    if st <= t:
                        prev = cur
                        cur = col
                        prog = min(1.0, (t - st) / FD)
                    else:
                        break
                if prog < 1.0:
                    sx = abs(np.cos(prog * np.pi))
                    colr = prev if prog < 0.5 else cur
                    lit = 1.0
                else:
                    sx, colr, lit = 1.0, cur, 0.0
                w = max(1, int((TS - 4) * sx))
                cx = X0 + c * TS + TS // 2
                cy = Y0 + r * TS + TS // 2
                col = colr * (1 - 0.35 * lit) + 255 * 0.35 * lit
                cv2.rectangle(frame, (cx - w // 2, cy - (TS - 4) // 2), (cx + w // 2, cy + (TS - 4) // 2), tuple(int(v) for v in col), -1)
        frame = bloom(frame, 0.3)
        n = int(np.searchsorted(allst, t, side="right"))
        blit(frame, f"{n:,}", 170, 160, 1.0)
        blit(frame, "TILES FLIPPED", 44, 275, 0.55, spacing=10)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "ONE WAVE AT A TIME", 66, 1360, al, spacing=3)
            blit(frame, "WATCH THE BOARD", 76, 1450, al, color=(255, 214, 120), spacing=3)
        if t_done <= t < T - 4.0:
            al = min(1.0, (t - t_done) / 0.6)
            blit(frame, "ALL FLIPPED, ONE RAINBOW", 62, 1380, al, color=(255, 214, 120), spacing=3)
        subscribe_card(frame, t, T, lines=("THAT WAVE FELT GOOD, RIGHT?", "SUBSCRIBE OR MISS THE NEXT ONE"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    penta = [0, 2, 4, 7, 9]
    tn = np.arange(int(0.25 * SR)) / SR
    for (rt, ox, oy) in ripples:
        for step in range(0, 32):
            ts = rt + step / SPEED * 1.0
            if ts >= T - 4:
                break
            semi = penta[step % 5] + 12 * ((step // 5) % 3)
            f = 220.0 * 2 ** (semi / 12.0)
            w = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.08) * (1 - np.exp(-tn / 0.002))).astype(np.float32)
            pan = ox / (C - 1)
            add(L, Rr, int(ts * SR), w * 0.13, 1 - pan * 0.5, 0.5 + pan * 0.5)
    p = pad(N, T, ((110.0, 1.0), (164.81, 0.6), (220.0, 0.5), (277.18, 0.3)), t_done)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0.0, t_done - 5.0), t_done, 0.10)
    L[:N] += r
    Rr[:N] += r
    ie = int((t_done - 0.5) * SR)
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 2.0) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    add(L, Rr, int((t_done - 0.5) * SR), thud(50, 1.0) * 0.6)
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done")


if __name__ == "__main__":
    main()
