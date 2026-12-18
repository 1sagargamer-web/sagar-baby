"""LOOP illusion (Sagar 19 Dec 2026): 12 balls on STRAIGHT lines look like a circle (Tusi couple). Seamless picture + sound loop, no end card,
one small subscribe pop-up in the middle. python3 scripts/loop_tusi.py <out_dir> [--seconds 16]  (multiple of 4)"""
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
CX, CY = W // 2, 780
PERIOD = 4.0
W0 = 2 * np.pi / PERIOD


def hc(k):
    r, g, b = colorsys.hsv_to_rgb(k / N * 0.85 + 0.02, 0.65, 1.0)
    return (int(b * 255), int(g * 255), int(r * 255))


def line_alpha(t, T):
    s = T / 16.0
    t = t / s
    if t < 5.0:
        return 1.0
    if t < 6.5:
        return 1 - (t - 5.0) / 1.5
    if t < 10.5:
        return 0.0
    if t < 12.0:
        return (t - 10.5) / 1.5
    return 1.0


def pos(k, t):
    phi = np.pi * k / N
    s = R * np.cos(W0 * t - phi)
    return CX + s * np.cos(phi), CY + s * np.sin(phi)


def draw(t, T, bg, trail):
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
        x, y = pos(k, t)
        cv2.circle(trail, (int(x), int(y)), 22, tuple(float(v) * 0.5 for v in hc(k)), -1, cv2.LINE_AA)
    frame = np.clip(frame.astype(np.float32) + trail * 0.8, 0, 255).astype(np.uint8)
    for k in range(N):
        x, y = pos(k, t)
        cv2.circle(frame, (int(x), int(y)), 24, hc(k), -1, cv2.LINE_AA)
        cv2.circle(frame, (int(x), int(y)), 9, (255, 255, 255), -1, cv2.LINE_AA)
    return bloom(frame, 0.35), al


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=16.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    assert abs(T / PERIOD - round(T / PERIOD)) < 1e-6
    bg = bg_grad((8, 6, 12), (26, 18, 34))
    proc = pipe(a.out)
    nfr = int(round(T * FPS))
    trail = np.zeros((H, W, 3), np.float32)
    for fi in range(-45, 0):                      # pre-roll so the trails at frame 0 match the end of the loop
        draw(fi / FPS + T, T, bg, trail)
    for fi in range(nfr):
        t = fi / FPS
        frame, al = draw(t, T, bg, trail)
        s = T / 16.0
        tt_ = t / s
        if tt_ < 5.5 or tt_ >= 12.0:
            blit(frame, "EVERY BALL MOVES", 76, 1350, 1.0, spacing=3)
            blit(frame, "IN A STRAIGHT LINE", 76, 1440, 1.0, color=(255, 214, 120), spacing=3)
        elif tt_ >= 6.5 and tt_ < 11.5:
            blit(frame, "SO WHY DOES IT LOOK", 66, 1350, 1.0, spacing=3)
            blit(frame, "LIKE A CIRCLE?", 84, 1445, 1.0, color=(255, 214, 120), spacing=3)
        subscribe_popup(frame, t, T, at=T * 0.55, line="SUBSCRIBE FOR MORE LOOPS")
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    Nn = int(round(T * SR))
    L = np.zeros(Nn + 2 * SR, np.float32)
    Rr = np.zeros(Nn + 2 * SR, np.float32)
    tt = np.arange(Nn) / SR
    f1, f2 = [round(f * T) / T for f in (73.4, 110.0)]
    drone = (np.sin(2 * np.pi * f1 * tt) * 0.5 + np.sin(2 * np.pi * f2 * tt + np.sin(2 * np.pi * (3 / T) * tt)) * 0.3) * 0.06
    L[:Nn] += drone
    Rr[:Nn] += drone
    tn = np.arange(int(0.4 * SR)) / SR
    pent = [0, 2, 4, 7, 9]
    for k in range(N):
        phi = np.pi * k / N
        semi = pent[k % 5] + 12 * (k // 5)
        f = 261.63 * 2 ** (semi / 12.0)
        wv = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.16) * (1 - np.exp(-tn / 0.003))).astype(np.float32)
        m = 0
        while True:
            ts = (phi + m * np.pi) / W0
            m += 1
            if ts >= T:
                break
            pan = 0.5 + 0.5 * np.cos(phi)
            add(L, Rr, int(ts * SR), wv * 0.09, 1 - 0.5 * pan, 0.5 + 0.5 * pan)
    fold_loop(L, Rr, Nn)
    popup_pop(L, Rr, T * 0.55)
    finish(a.out, np.stack([L[:Nn], Rr[:Nn]], 1))
    print("done")


if __name__ == "__main__":
    main()
