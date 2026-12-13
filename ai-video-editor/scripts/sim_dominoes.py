"""Satisfying sim: dominoes, each one 17% bigger than the last; the chain gets huge (no voice).
python3 scripts/sim_dominoes.py <out_dir> [--seconds 48] [--n 32] [--snap SEC]"""
import argparse
import colorsys
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

G = 1.17
GROUND = 1420


def dcol(i, n):
    h = 0.50 + 0.45 * i / max(1, n - 1)   # teal -> blue -> magenta
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, 0.62, 0.95)
    return (int(b * 255), int(g * 255), int(r * 255))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--n", type=int, default=32)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T, N = a.seconds, a.n
    h = np.array([G ** i for i in range(N)])
    th = 0.22 * h
    gap = 0.5 * h
    x = np.zeros(N)
    for i in range(1, N):
        x[i] = x[i - 1] + th[i - 1] + gap[i - 1]
    # fall timing: domino i starts when i-1 passed 30 deg
    t0 = 3.5
    p = 0.35
    base = np.array([g_ ** (p * i) for i, g_ in enumerate([G] * N)])
    scale_t = (0.80 * T - t0 - 3.0) / (0.707 * base.sum())
    Tf = 0.9 * scale_t * base * 1.0
    start = np.zeros(N)
    start[0] = t0
    for i in range(1, N):
        start[i] = start[i - 1] + 0.707 * Tf[i - 1]
    end_chain = start[-1] + Tf[-1]
    rest = np.full(N, 60.0)
    rest[-1] = 90.0

    def ang(i, t):
        u = min(1.0, max(0.0, (t - start[i]) / Tf[i]))
        a0 = 60.0 * u * u
        if i == N - 1:
            return 90.0 * u * u
        # keeps leaning further as the next one falls
        return min(85.0, a0 + 0.40 * ang(i + 1, t) * (1 if a0 >= 59.99 else 0))

    bg = bg_grad((22, 14, 12), (38, 24, 20))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    cam_x, cam_ls = 0.0, math.log(430 / 1.0)
    hits = []
    landed = set()
    for fi in range(nfr):
        t = fi / FPS
        angs = [ang(i, t) for i in range(N)]
        front = 0.0
        for i in range(N):
            if t >= start[i]:
                front = i + min(1.0, (t - start[i]) / max(1e-6, 0.707 * Tf[i]))
        front = min(front, N - 1.0)
        f_i = int(min(N - 1, math.floor(front)))
        fh = G ** front
        tgt_ls = math.log(620 / fh) if t >= t0 - 1.0 else math.log(430 / 1.0)
        fx = x[f_i] + th[f_i] + 0.9 * fh
        if t < t0 - 1.0:
            fx = x[0] + 0.7
        cam_ls += (tgt_ls - cam_ls) * 0.08
        cam_x += (fx - cam_x) * 0.08
        s = math.exp(cam_ls)
        frame = bg.copy()
        gy = GROUND
        cv2.rectangle(frame, (0, gy), (W, H), (30, 20, 16), -1)
        cv2.line(frame, (0, gy), (W, gy), (110, 90, 80), 3, cv2.LINE_AA)
        for i in range(N):
            px = 540 + (x[i] + th[i] - cam_x) * s      # pivot (right-bottom corner)
            if px < -1500 or px - th[i] * s > W + 1500:
                continue
            A = math.radians(angs[i])
            # rect corners relative to pivot, rotated clockwise by A around pivot (y up)
            pts = []
            for (cx_, cy_) in ((-th[i], 0), (0, 0), (0, h[i]), (-th[i], h[i])):
                rx = cx_ * math.cos(A) + cy_ * math.sin(A)
                ry = -cx_ * math.sin(A) + cy_ * math.cos(A)
                pts.append((px + rx * s, gy - ry * s))
            poly = np.array(pts, np.int32)
            cl = dcol(i, N)
            cv2.fillPoly(frame, [poly], cl, cv2.LINE_AA)
            edge = tuple(min(255, c + 70) for c in cl)
            cv2.polylines(frame, [poly], True, edge, 2, cv2.LINE_AA)
            if angs[i] >= 59.0 and i not in landed and t >= start[i]:
                landed.add(i)
        frame = bloom(frame, 0.3)
        mult = G ** front
        blit(frame, f"x{mult:,.0f}" if mult >= 10 else f"x{mult:.1f}", 190, 215, 1.0)
        blit(frame, "BIGGER THAN THE FIRST", 38, 335, 0.55, spacing=8)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "EACH DOMINO IS", 66, 1600, al, spacing=5)
            blit(frame, "17% BIGGER", 90, 1690, al, color=(255, 214, 120), spacing=4)
        if end_chain - 6.0 <= t < end_chain - 1.0:
            blit(frame, "THE LAST ONE IS HUGE...", 60, 1640, min(1.0, (t - (end_chain - 6.0)) / 0.6) * 0.9, spacing=4)
        if t >= end_chain + 0.2:
            al = min(1.0, (t - end_chain - 0.2) / 0.6)
            blit(frame, f"{N} DOMINOES", 70, 1600, al, spacing=5)
            blit(frame, f"x{G ** (N - 1):,.0f} BIGGER", 90, 1690, al, color=(255, 214, 120), spacing=4)
        blit(frame, "Made By Sagar Mishra", 30, 1800, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    Ns = int(T * SR)
    L = np.zeros(Ns + 2 * SR, np.float32)
    Rr = np.zeros(Ns + 2 * SR, np.float32)
    bank = note_bank()
    rng = np.random.default_rng(2)
    for i in range(N):
        tl = start[i] + Tf[i] * 0.707      # touches the next one
        f = 900.0 * 0.945 ** i
        tt = np.arange(int(0.25 * SR)) / SR
        click = (np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.03) + rng.normal(0, 1, len(tt)) * np.exp(-tt / 0.008) * 0.5).astype(np.float32)
        add(L, Rr, int(tl * SR), click * 0.35)
        add(L, Rr, int(tl * SR), thud(max(40.0, 120 * 0.96 ** i), 0.4) * (0.25 + 0.5 * i / N))
        add(L, Rr, int(tl * SR), bank[min(14, i * 14 // N)] * 0.3, 0.8, 0.8)
    p = pad(Ns, T, ((98.0, 1.0), (146.83, 0.6), (196.0, 0.5), (233.08, 0.4)), end_chain)
    L[:Ns] += p
    Rr[:Ns] += p
    r = riser(Ns, max(0.0, end_chain - 6.0), end_chain, 0.12)
    L[:Ns] += r
    Rr[:Ns] += r
    ie = int(end_chain * SR)
    add(L, Rr, ie, thud(38, 1.6) * 1.0)
    te = np.arange(Ns - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((196.0, 1.0), (233.08, 0.7), (293.66, 0.7), (392.0, 0.4))) * np.exp(-te / 1.8) * 0.1
    add(L, Rr, ie, ch.astype(np.float32))
    finish(a.out, np.stack([L[:Ns], Rr[:Ns]], 1))
    print("done: chain ends", round(end_chain, 1), "s, last domino x", round(G ** (N - 1)))


if __name__ == "__main__":
    main()
