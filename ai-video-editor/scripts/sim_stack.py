"""Satisfying sim: perfect tower stacking, 70 floors, rising notes, camera climbs then zooms out to a rainbow tower (no voice).
python3 scripts/sim_stack.py <out_dir> [--seconds 48] [--snap SEC]"""
import argparse
import colorsys
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

NF = 70
BH = 44
BASEY = 1180
TOPY = 640


def col(i, lit=0.0):
    h = (0.55 + i / NF * 0.95) % 1.0
    r, g, b = colorsys.hsv_to_rgb(h, 0.70 - 0.45 * lit, 0.95)
    return (int(b * 255), int(g * 255), int(r * 255))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    t0, t_done = 4.5, T - 12.0
    dt = (t_done - 3.5 - t0) / NF
    rng = np.random.default_rng(12)
    # widths: first floors get trimmed a bit, then perfect
    width = []
    w = 560.0
    for i in range(NF):
        if i in (2, 4, 7, 9):
            w -= float(rng.integers(26, 46))
        width.append(w)
    land = [t0 + i * dt for i in range(NF)]
    bg = bg_grad((26, 16, 14), (46, 28, 22))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    snds = []
    zoom_t0 = t_done - 3.0
    for fi in range(nfr):
        t = fi / FPS
        frame = bg.copy()
        n_land = sum(1 for x in land if x <= t)
        # camera scale / offset
        top_h = min(n_land + 1, NF) * BH
        if t < zoom_t0:
            s = 1.0
            off = max(0.0, BASEY - TOPY - top_h)  # push down while climbing... (negative = scroll)
            scroll = max(0.0, top_h - (BASEY - TOPY))
        else:
            k = min(1.0, (t - zoom_t0) / 3.0)
            k = k * k * (3 - 2 * k)
            full = NF * BH
            s_end = (BASEY - 380) / (full + 20)
            s0 = 1.0
            scroll0 = max(0.0, NF * BH - (BASEY - TOPY))
            s = s0 + (s_end - s0) * k
            scroll = scroll0 * (1 - k)
        def sy(wy):  # world height -> screen y
            return int(BASEY - (wy - scroll) * s) if s == 1.0 else int(BASEY - (wy - scroll * (1 if False else 1)) * s)
        # unified transform: screen = BASEY - (wy - scroll)*s  (scroll in world units, s scale)
        def tr(wy):
            return BASEY - (wy - scroll) * s
        cv2.line(frame, (0, int(tr(0))), (W, int(tr(0))), (110, 90, 80), 3, cv2.LINE_AA)
        cv2.rectangle(frame, (0, int(tr(0))), (W, H), (30, 20, 17), -1)
        flash = 0.0
        for i in range(NF):
            if land[i] > t + 0.6:
                break
            tt = t - land[i]
            wy = i * BH
            if tt < 0:
                # sliding in from side, alternate
                p = 1.0 - (-tt / 0.6)
                p = 1 - (1 - p) ** 3
                side = -1 if i % 2 == 0 else 1
                cx = W // 2 + side * (1 - p) * 700
                drop = 0
            else:
                cx = W // 2
                drop = max(0.0, 12 * np.exp(-tt / 0.08) * np.cos(tt * 40))
                if tt < 0.35:
                    flash = max(flash, 1 - tt / 0.35)
            lit = max(0.0, 1 - tt / 0.35) if tt >= 0 else 0.0
            ww = width[i] * s
            y1 = int(tr(wy + BH)) + int(drop * s)
            y0 = int(tr(wy))
            x0 = int(cx - ww / 2)
            c = col(i, lit)
            cv2.rectangle(frame, (x0, y1), (int(x0 + ww), max(y0, y1 + 1)), c, -1)
            if s > 0.5:
                cv2.rectangle(frame, (x0, y1), (int(x0 + ww), y1 + max(2, int(5 * s))), tuple(min(255, int(v * 1.25 + 20)) for v in c), -1)
        frame = bloom(frame, 0.35)
        floors = min(n_land, NF)
        blit(frame, str(floors), 190, 170, 1.0)
        blit(frame, "FLOORS", 44, 285, 0.55, spacing=14)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "70 FLOORS", 100, 1400, al, color=(255, 214, 120), spacing=3)
            blit(frame, "ZERO MISTAKES", 70, 1500, al, spacing=3)
        if t_done <= t < T - 4.0:
            al = min(1.0, (t - t_done) / 0.6)
            blit(frame, "PERFECT TOWER", 80, 1400, al, color=(255, 214, 120), spacing=4)
            blit(frame, "70 FLOORS HIGH", 56, 1490, al * 0.9, spacing=4)
        subscribe_card(frame, t, T, lines=("YOU STAYED TILL THE TOP", "NOW SUBSCRIBE, TAKE IT HIGHER"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    R = np.zeros(N + 2 * SR, np.float32)
    penta = [0, 2, 4, 7, 9]
    tn = np.arange(int(0.5 * SR)) / SR
    for i in range(NF):
        deg = i % 5 + 5 * (i // 5 % 4)
        semi = penta[deg % 5] + 12 * (deg // 5)
        f = 261.63 * 2 ** (semi / 12.0) * (1.0 if i < 40 else 1.0)
        wv = (np.sin(2 * np.pi * f * tn) + 0.3 * np.sin(2 * np.pi * 2 * f * tn)) * np.exp(-tn / 0.22) * (1 - np.exp(-tn / 0.003))
        add(L, R, int(land[i] * SR), (wv * 0.20).astype(np.float32), 0.9, 0.9)
        add(L, R, int(land[i] * SR), thud(120, 0.12) * 0.25)
    p = pad(N, T, ((130.81, 1.0), (196.0, 0.6), (261.63, 0.5), (329.63, 0.3)), t_done)
    L[:N] += p
    R[:N] += p
    r = riser(N, max(0.0, t_done - 5.0), t_done, 0.10)
    L[:N] += r
    R[:N] += r
    ie = int((t_done + 1.0) * SR)
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((261.63, 1.0), (329.63, 0.7), (392.0, 0.7), (523.25, 0.4))) * np.exp(-te / 2.0) * 0.11
    add(L, R, ie, ch.astype(np.float32))
    add(L, R, int((t_done + 0.2) * SR), thud(50, 1.0) * 0.6)
    finish(a.out, np.stack([L[:N], R[:N]], 1))
    print("done")


if __name__ == "__main__":
    main()
