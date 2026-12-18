"""Satisfying sim: coloured sand pours through two shelves and fills a jar, grain counter (no voice).
python3 scripts/sim_sand.py <out_dir> [--seconds 48] [--snap SEC]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

GW, GH, CS = 180, 190, 5
X0, Y0 = (W - GW * CS) // 2, 340
SUB = 4
PAL = [(0.03, 0.75), (0.10, 0.80), (0.92, 0.55), (0.78, 0.50), (0.55, 0.60), (0.45, 0.65)]


def make_walls():
    g = np.zeros((GH, GW), np.int8)
    g[:, :2] = -1
    g[:, -2:] = -1
    g[-2:, :] = -1
    for (cc, rr, hw) in ((55, 70, 28), (125, 120, 30), (60, 150, 14)):   # triangle islands: apex col/row, half width
        for k in range(hw):
            g[rr + k, cc - k:cc + k + 1] = -1
    return g


def step(g, par, rng):
    for r in range(GH - 2, -1, -1):
        row = g[r]
        below = g[r + 1]
        mv = (row > 0) & (below == 0)
        if mv.any():
            below[mv] = row[mv]
            row[mv] = 0
        blk = (row > 0) & (below != 0)
        if blk.any():
            if par == 0:
                tgt = np.zeros(GW, bool)
                tgt[1:] = blk[1:] & (below[:-1] == 0)      # to the left-down
                src = np.zeros(GW, bool)
                src[1:] = tgt[1:]
                idx = np.where(tgt)[0]
                below[idx - 1] = row[idx]
                row[idx] = 0
            else:
                tgt = np.zeros(GW, bool)
                tgt[:-1] = blk[:-1] & (below[1:] == 0)
                idx = np.where(tgt)[0]
                below[idx + 1] = row[idx]
                row[idx] = 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    ap.add_argument("--fill", type=float, default=0.95)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    rng = np.random.default_rng(15)
    g = make_walls()
    free = int((g == 0).sum())
    t0, t_done = 4.0, T - 11.0
    total = int(free * a.fill)
    rate = total / ((t_done - t0) * FPS)
    noise = (0.88 + 0.12 * rng.random((GH, GW))).astype(np.float32)
    lut = np.zeros((len(PAL) + 2, 3), np.float32)
    lut[1:len(PAL) + 1] = [[b * 255 for b in colorsys.hsv_to_rgb(h, s, 0.95)[::-1]] for h, s in PAL]
    bg = bg_grad((20, 12, 12), (40, 26, 22))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    spawned = 0.0
    nsp = 0
    flow = []
    for fi in range(nfr):
        t = fi / FPS
        before = nsp
        if t0 <= t < t_done:
            spawned += rate
            cidx = int((t - t0) / (t_done - t0) * 12) % len(PAL) + 1
            while nsp < int(spawned):
                c = 30 + int(rng.integers(0, 120))
                if g[1, c] == 0:
                    g[1, c] = cidx
                    nsp += 1
                else:
                    nsp = int(spawned)
        flow.append(nsp - before)
        for s in range(SUB):
            step(g, s % 2, rng)
        # draw
        idx = np.where(g < 0, len(PAL) + 1, g)
        img = lut[idx]
        img[g < 0] = (150, 120, 100)
        img[g > 0] *= noise[g > 0][:, None]
        big = np.repeat(np.repeat(img, CS, 0), CS, 1)
        frame = bg.copy()
        reg = frame[Y0:Y0 + GH * CS, X0:X0 + GW * CS].astype(np.float32)
        m = np.repeat(np.repeat((g != 0), CS, 0), CS, 1)[..., None]
        reg = np.where(m, big, reg * 0.9)
        frame[Y0:Y0 + GH * CS, X0:X0 + GW * CS] = np.clip(reg, 0, 255).astype(np.uint8)
        frame = bloom(frame, 0.25)
        blit(frame, f"{nsp:,}", 170, 160, 1.0)
        blit(frame, "GRAINS OF SAND", 44, 275, 0.55, spacing=10)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "SAND VS 3 ROCKS", 72, 1385, al, spacing=3)
            blit(frame, "WHO WINS?", 80, 1480, al, color=(255, 214, 120), spacing=3)
        if t_done <= t < T - 4.0:
            al = min(1.0, (t - t_done) / 0.6)
            blit(frame, "SAND WINS!", 90, 1390, al, color=(255, 214, 120), spacing=4)
            blit(frame, f"{nsp:,} GRAINS", 56, 1480, al * 0.9, spacing=4)
        subscribe_card(frame, t, T, lines=("THAT FILLED UP FAST, RIGHT?", "SUBSCRIBE, MORE SAND IS COMING"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    Ls = np.zeros(N + 2 * SR, np.float32)
    Rs = np.zeros(N + 2 * SR, np.float32)
    # sand hiss: filtered noise whose level follows the pour, pitch brighter as jar fills
    nz = rng.normal(0, 1, N).astype(np.float32)
    fl = np.array(flow, np.float32)
    env = np.interp(np.arange(N) / SR, np.arange(len(fl)) / FPS, np.convolve(fl / max(1, fl.max()), np.ones(15) / 15, "same"))
    hp = np.concatenate([[0], np.diff(nz)])
    lp = np.convolve(hp, np.ones(3) / 3, "same")
    hiss = (lp * env * 0.35).astype(np.float32)
    Ls[:N] += hiss
    Rs[:N] += hiss
    # rising tone with the fill level + colour-change notes
    fill = np.clip((np.arange(N) / SR - t0) / (t_done - t0), 0, 1)
    ph = np.cumsum(2 * np.pi * (180 + 360 * fill) / SR)
    tone = (np.sin(ph) * 0.04 * (env > 0.05)).astype(np.float32)
    Ls[:N] += tone
    Rs[:N] += tone
    tn = np.arange(int(0.5 * SR)) / SR
    pent = [0, 2, 4, 7, 9, 12]
    for k in range(12):
        ts = t0 + k / 12 * (t_done - t0)
        f = 261.63 * 2 ** (pent[k % 6] / 12.0)
        wv = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.2) * (1 - np.exp(-tn / 0.003))).astype(np.float32)
        add(Ls, Rs, int(ts * SR), wv * 0.16)
    p = pad(N, T, ((110.0, 1.0), (164.81, 0.6), (220.0, 0.5), (277.18, 0.3)), t_done)
    Ls[:N] += p
    Rs[:N] += p
    r = riser(N, max(0.0, t_done - 5.0), t_done, 0.10)
    Ls[:N] += r
    Rs[:N] += r
    ie = int(t_done * SR)
    te_ = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te_) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te_ / 2.0) * 0.11
    add(Ls, Rs, ie, ch.astype(np.float32))
    add(Ls, Rs, ie, thud(50, 1.0) * 0.6)
    finish(a.out, np.stack([Ls[:N], Rs[:N]], 1))
    print("done grains", nsp, "free", free)


if __name__ == "__main__":
    main()
