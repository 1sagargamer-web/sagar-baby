"""Illusion short: 12 balls each move on a STRAIGHT line, lines fade, the balls look like a rolling circle (Tusi-couple illusion). No voice.
python3 scripts/ill_tusi.py <out_dir> [--seconds 30] [--snap SEC]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

N = 12
R = 430
CX, CY = W // 2, 800
PERIOD = 4.0
W0 = 2 * np.pi / PERIOD


def hc(k):
    r, g, b = colorsys.hsv_to_rgb(k / N * 0.85 + 0.02, 0.65, 1.0)
    return (int(b * 255), int(g * 255), int(r * 255))


def line_alpha(t, T):
    if t < 11.0:
        return 1.0
    if t < 13.0:
        return 1 - (t - 11.0) / 2.0
    if t < 22.0:
        return 0.0
    if t < 24.0:
        return (t - 22.0) / 2.0
    return 1.0


def pos(k, t):
    phi = np.pi * k / N
    s = R * np.cos(W0 * t - phi)
    return CX + s * np.cos(phi), CY + s * np.sin(phi), s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=30.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    bg = bg_grad((8, 6, 12), (26, 18, 34))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    trail = np.zeros((H, W, 3), np.float32)
    for fi in range(nfr):
        t = fi / FPS
        al = line_alpha(t, T)
        frame = bg.copy()
        if al > 0.01:
            ov = frame.copy()
            for k in range(N):
                phi = np.pi * k / N
                p0 = (int(CX - R * np.cos(phi)), int(CY - R * np.sin(phi)))
                p1 = (int(CX + R * np.cos(phi)), int(CY + R * np.sin(phi)))
                cv2.line(ov, p0, p1, (150, 130, 120), 2, cv2.LINE_AA)
                for pp in (p0, p1):
                    cv2.circle(ov, pp, 6, (200, 180, 170), -1, cv2.LINE_AA)
            frame = cv2.addWeighted(ov, 0.55 * al, frame, 1 - 0.55 * al, 0)
        trail *= 0.80
        for k in range(N):
            x, y, s = pos(k, t)
            cv2.circle(trail, (int(x), int(y)), 22, tuple(float(v) * 0.5 for v in hc(k)), -1, cv2.LINE_AA)
        frame = np.clip(frame.astype(np.float32) + trail * 0.8, 0, 255).astype(np.uint8)
        for k in range(N):
            x, y, s = pos(k, t)
            cv2.circle(frame, (int(x), int(y)), 24, hc(k), -1, cv2.LINE_AA)
            cv2.circle(frame, (int(x), int(y)), 9, (255, 255, 255), -1, cv2.LINE_AA)
        frame = bloom(frame, 0.35)
        if t < 5.0:
            a_ = min(1.0, t / 0.5) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "EVERY BALL MOVES", 76, 1360, a_, spacing=3)
            blit(frame, "IN A STRAIGHT LINE", 76, 1450, a_, color=(255, 214, 120), spacing=3)
        elif 13.5 <= t < 22.0:
            a_ = min(1.0, (t - 13.5) / 0.6) * min(1.0, (22.0 - t) / 0.6)
            blit(frame, "SO WHY DOES IT LOOK", 66, 1360, a_, spacing=3)
            blit(frame, "LIKE A CIRCLE?", 84, 1455, a_, color=(255, 214, 120), spacing=3)
        elif 24.0 <= t < T - 4.0:
            a_ = min(1.0, (t - 24.0) / 0.6)
            blit(frame, "STRAIGHT LINES ONLY", 68, 1380, a_, color=(255, 214, 120), spacing=3)
        subscribe_card(frame, t, T, lines=("YOUR BRAIN JUST LOST", "SUBSCRIBE, THE NEXT TRICK IS WORSE"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    Nn = int(T * SR)
    L = np.zeros(Nn + 2 * SR, np.float32)
    Rr = np.zeros(Nn + 2 * SR, np.float32)
    tt = np.arange(Nn) / SR
    drone = (np.sin(2 * np.pi * 73.4 * tt) * 0.5 + np.sin(2 * np.pi * 110 * tt + np.sin(2 * np.pi * 0.15 * tt)) * 0.3) * 0.06 * np.clip(tt / 1.5, 0, 1)
    L[:Nn] += drone
    Rr[:Nn] += drone
    tn = np.arange(int(0.4 * SR)) / SR
    pent = [0, 2, 4, 7, 9]
    for k in range(N):
        phi = np.pi * k / N
        semi = pent[k % 5] + 12 * (k // 5)
        f = 261.63 * 2 ** (semi / 12.0)
        wv = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.16) * (1 - np.exp(-tn / 0.003))).astype(np.float32)
        # ball k is at an end when cos(W0 t - phi) = +-1  -> W0 t - phi = m*pi
        m = 0
        while True:
            ts = (phi + m * np.pi) / W0
            m += 1
            if ts < 0:
                continue
            if ts >= T - 4.0:
                break
            pan = 0.5 + 0.5 * np.cos(phi)
            add(L, Rr, int(ts * SR), wv * 0.09, 1 - 0.5 * pan, 0.5 + 0.5 * pan)
    r = riser(Nn, 0.0, T - 4.0, 0.05)
    L[:Nn] += r
    Rr[:Nn] += r
    ie = int((T - 4.0) * SR)
    te = np.arange(Nn - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((196.0, 1.0), (246.94, 0.7), (293.66, 0.7), (392.0, 0.4))) * np.exp(-te / 2.0) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    add(L, Rr, ie, thud(50, 1.0) * 0.5)
    finish(a.out, np.stack([L[:Nn], Rr[:Nn]], 1))
    print("done")


if __name__ == "__main__":
    main()
