"""Satisfying sim: a bouncing rectangle logo, counter of bounces, it finally hits the exact corner (no voice).
python3 scripts/sim_dvd.py <out_dir> [--seconds 48] [--snap SEC]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

AX0, AX1, AY0, AY1 = 90, 990, 340, 1290
BW, BHh = 230, 130
LX, LY = AX1 - AX0 - BW, AY1 - AY0 - BHh
VX, VY = 310.0, 377.0


def pos(t, tc):
    x = LX * abs(((VX * (t - tc) / LX + 1) % 2) - 1)
    y = LY * abs(((VY * (t - tc) / LY + 1) % 2) - 1)
    return x, y


def hue_bgr(h):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, 0.75, 1.0)
    return (int(b * 255), int(g * 255), int(r * 255))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    tc = T - 12.0
    t0 = 4.0
    bg = bg_grad((14, 8, 20), (30, 16, 44))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    # bounce events (wall hits) from the analytic position
    ts = np.arange(0, T, 1 / 600.0)
    xs = np.array([pos(t, tc) for t in ts])
    evs = []
    for k in (0, 1):
        v = xs[:, k]
        d = np.diff(v)
        idx = np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0] + 1
        for i in idx:
            evs.append((ts[i], k))
    evs.sort()
    evt = np.array([e[0] for e in evs])
    trail = np.zeros((H, W, 3), np.float32)
    rain = np.random.default_rng(3).random((140, 3))
    for fi in range(nfr):
        t = fi / FPS
        n = int(np.searchsorted(evt, min(t, tc + 0.02), side="right")) if t >= t0 else 0
        frame = bg.copy()
        trail *= 0.90
        x, y = pos(min(max(t, t0), tc), tc)
        hh = 0.55 + n * 0.071
        c = hue_bgr(hh)
        bx, by = int(AX0 + x), int(AY0 + y)
        cv2.rectangle(trail, (bx, by), (bx + BW, by + BHh), tuple(float(v) * 0.6 for v in c), -1)
        frame = np.clip(frame.astype(np.float32) + trail, 0, 255).astype(np.uint8)
        cv2.rectangle(frame, (AX0 - 4, AY0 - 4), (AX1 + 4, AY1 + 4), (120, 90, 150), 3, cv2.LINE_AA)
        cv2.rectangle(frame, (bx, by), (bx + BW, by + BHh), c, -1)
        cv2.rectangle(frame, (bx + 8, by + 8), (bx + BW - 8, by + BHh - 8), (20, 12, 28), 3)
        blit(frame, "SAGAR", 54, by + BHh // 2, 1.0, color=(20, 12, 28), cx=bx + BW // 2, spacing=6)
        # corner marks
        for cx_, cy_ in ((AX0, AY0), (AX1, AY0), (AX0, AY1), (AX1, AY1)):
            cv2.circle(frame, (cx_, cy_), 10, (110, 220, 255) if (cx_, cy_) == (AX0, AY0) else (110, 90, 150), -1, cv2.LINE_AA)
        # corner celebration
        if t >= tc:
            u = t - tc
            ff = max(0.0, 1 - u / 0.5)
            frame = np.clip(frame.astype(np.float32) + 55 * ff, 0, 255).astype(np.uint8)
            for j, r_ in enumerate(rain[:140]):
                ang = r_[0] * 6.283
                sp = 200 + r_[1] * 900
                px = AX0 + sp * np.cos(ang) * u * 1.0
                py = AY0 + sp * np.sin(ang) * u + 500 * u * u
                if 0 <= px < W and 0 <= py < H and u < 3.5:
                    cv2.rectangle(frame, (int(px), int(py)), (int(px) + 14, int(py) + 14), hue_bgr(r_[2] + u), -1)
        frame = bloom(frame, 0.3)
        blit(frame, str(n), 170, 160, 1.0)
        blit(frame, "BOUNCES", 44, 275, 0.55, spacing=14)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "WILL IT HIT", 76, 1385, al, spacing=3)
            blit(frame, "THE CORNER?", 90, 1480, al, color=(255, 214, 120), spacing=3)
        if tc <= t < T - 4.0:
            al = min(1.0, (t - tc) / 0.4)
            blit(frame, "PERFECT CORNER!", 84, 1380, al, color=(255, 214, 120), spacing=4)
            blit(frame, f"AFTER {n} BOUNCES", 56, 1470, al * 0.9, spacing=4)
        subscribe_card(frame, t, T, lines=("YOU WAITED FOR THAT CORNER", "SUBSCRIBE, THE NEXT ONE IS WILDER"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    tn = np.arange(int(0.4 * SR)) / SR
    pent = [0, 2, 4, 7, 9]
    for i, (te, k) in enumerate(evs):
        if te < t0 or te >= tc:
            continue
        semi = pent[i % 5] + 12 * ((i // 5) % 3)
        f = 330.0 * 2 ** (semi / 12.0)
        w = (np.sin(2 * np.pi * f * tn) + 0.25 * np.sin(2 * np.pi * 3 * f * tn)) * np.exp(-tn / 0.12) * (1 - np.exp(-tn / 0.002))
        add(L, Rr, int(te * SR), (w * 0.2).astype(np.float32), 0.8 if k == 0 else 1.0, 1.0 if k == 0 else 0.8)
        add(L, Rr, int(te * SR), thud(140, 0.1) * 0.2)
    p = pad(N, T, ((98.0, 1.0), (146.83, 0.6), (196.0, 0.5), (246.94, 0.3)), tc)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0.0, tc - 6.0), tc, 0.12)
    L[:N] += r
    Rr[:N] += r
    ie = int(tc * SR)
    te_ = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te_) * g_ for f, g_ in ((196.0, 1.0), (246.94, 0.7), (293.66, 0.7), (392.0, 0.5), (587.33, 0.3))) * np.exp(-te_ / 2.2) * 0.12
    add(L, Rr, ie, ch.astype(np.float32))
    add(L, Rr, ie, thud(50, 1.0) * 0.7)
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done bounces", int(np.searchsorted(evt, tc)))


if __name__ == "__main__":
    main()
