"""Satisfying sim: cup shuffle, where is the ball? (no voice). python3 scripts/sim_cups.py <out_dir> [--seed 11] [--seconds 48] [--swaps 48] [--snap SEC]"""
import argparse
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

XS = [215.0, 540.0, 865.0]
Y0 = 1010.0
CW, CH = 190.0, 250.0
CUPCOL = [(120, 90, 235), (140, 190, 255), (200, 160, 120)]   # BGR: coral, amber, soft blue (darker, premium)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def draw_cup(frame, cx, cy, lift, col, scale=1.0):
    w_top, w_bot, h = CW * 0.72 * scale, CW * scale, CH * scale
    top = cy - h / 2 - lift
    bot = cy + h / 2 - lift
    pts = np.array([(cx - w_top / 2, top), (cx + w_top / 2, top), (cx + w_bot / 2, bot), (cx - w_bot / 2, bot)], np.int32)
    sh = np.array([(cx - w_bot / 2 + 6, cy + h / 2 + 12), (cx + w_bot / 2 + 6, cy + h / 2 + 12), (cx + w_bot / 2 - 4, cy + h / 2 + 2), (cx - w_bot / 2 + 4, cy + h / 2 + 2)], np.int32)
    if lift < 1:
        cv2.fillPoly(frame, [sh], (12, 8, 8), cv2.LINE_AA)
    cv2.fillPoly(frame, [pts], col, cv2.LINE_AA)
    hl = tuple(min(255, c + 55) for c in col)
    cv2.polylines(frame, [pts], True, hl, 3, cv2.LINE_AA)
    cv2.line(frame, (int(cx - w_top / 2 + 22), int(top + 12)), (int(cx - w_bot / 2 + 30), int(bot - 14)), hl, 6, cv2.LINE_AA)
    cv2.ellipse(frame, (int(cx), int(top)), (int(w_top / 2), 14), 0, 0, 360, tuple(min(255, c + 25) for c in col), -1, cv2.LINE_AA)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--swaps", type=int, default=48)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    T, NS = a.seconds, a.swaps
    t_show, t_sh0 = 1.2, 4.6            # ball shown from t_show, shuffle starts t_sh0
    t_susp = 3.0                         # silent-ish suspense before reveal
    t_rev = T - 7.0
    raw = np.array([0.95 * 0.955 ** k + 0.20 for k in range(NS)])
    avail = (t_rev - t_susp) - t_sh0
    durs = raw * (avail / raw.sum())
    starts = t_sh0 + np.concatenate([[0], np.cumsum(durs)[:-1]])
    t_stop = t_sh0 + durs.sum()
    # slot permutation: slot_of_cup[c] = slot index (0..2) over time
    slot = [0, 1, 2]
    perm = []
    prev = None
    for k in range(NS):
        pair = tuple(sorted(rng.choice(3, 2, replace=False)))
        while pair == prev and rng.random() < 0.7:
            pair = tuple(sorted(rng.choice(3, 2, replace=False)))
        prev = pair
        perm.append(pair)
    ball_cup = 1                          # the ball starts under the middle cup
    states = [list(slot)]
    for (p, q) in perm:
        cp = states[-1].index(p)          # which cup sits in slot p
        cq = states[-1].index(q)
        nxt = list(states[-1])
        nxt[cp], nxt[cq] = q, p
        states.append(nxt)
    final_slot = states[-1][ball_cup]
    wrong = [c for c in range(3) if c != ball_cup]
    wrong_first = wrong[0]
    bg = bg_grad((22, 14, 12), (40, 26, 22))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    swap_times = []
    for fi in range(nfr):
        t = fi / FPS
        k = int(np.searchsorted(starts, t, side="right") - 1) if t >= t_sh0 else -1
        k = min(k, NS - 1)
        cur = states[max(0, min(k, NS - 1)) if k >= 0 else 0]
        posx = [XS[cur[c]] for c in range(3)]
        posy = [Y0] * 3
        scl = [1.0] * 3
        n_done = max(0, k)
        if 0 <= k < NS and t < t_stop:
            u = ease((t - starts[k]) / durs[k])
            p, q = perm[k]
            cp = states[k].index(p)
            cq = states[k].index(q)
            xa, xb = XS[p], XS[q]
            ph = u * math.pi
            r = abs(xb - xa) / 2
            posx[cp] = (xa + xb) / 2 + (xa - xb) / 2 * math.cos(ph)
            posx[cq] = (xa + xb) / 2 - (xa - xb) / 2 * math.cos(ph)
            posy[cp] = Y0 - 0.38 * r * math.sin(ph)
            posy[cq] = Y0 + 0.38 * r * math.sin(ph)
            scl[cp] = 1 - 0.07 * math.sin(ph)
            scl[cq] = 1 + 0.07 * math.sin(ph)
            n_done = k + (1 if u > 0.5 else 0)
        if t >= t_stop:
            n_done = NS
            posx = [XS[final_slot if False else cur[c]] for c in range(3)] if False else [XS[states[-1][c]] for c in range(3)]
        lift = [0.0] * 3
        # show the ball under the middle cup at the start
        if t_show <= t < t_sh0:
            u = (t - t_show) / (t_sh0 - t_show)
            lift[ball_cup] = 175 * ease(min(1.0, u / 0.2)) * (1 - ease(max(0.0, (u - 0.75) / 0.25)))
        # reveal: wrong cup first, then the ball cup
        if t >= t_rev:
            u1 = ease((t - t_rev) / 0.6)
            lift[wrong_first] = 175 * u1
            if t >= t_rev + 1.6:
                lift[ball_cup] = 175 * ease((t - t_rev - 1.6) / 0.6)
        frame = bg.copy()
        # table
        cv2.rectangle(frame, (60, int(Y0 + CH / 2 + 8)), (W - 60, int(Y0 + CH / 2 + 22)), (70, 56, 50), -1)
        bx = posx[ball_cup]
        ball_vis = (t < t_sh0) or (t >= t_rev)
        order = sorted(range(3), key=lambda c: posy[c])   # far (smaller y) first
        if ball_vis:
            cv2.circle(frame, (int(bx), int(Y0 + CH / 2 - 34)), 34, (255, 236, 200), -1, cv2.LINE_AA)
            cv2.circle(frame, (int(bx - 10), int(Y0 + CH / 2 - 46)), 10, (255, 255, 255), -1, cv2.LINE_AA)
        for c in order:
            draw_cup(frame, posx[c], posy[c], lift[c], CUPCOL[c], scl[c])
        frame = bloom(frame, 0.25)
        blit(frame, f"{n_done}", 190, 215, 1.0)
        blit(frame, "SWAPS", 44, 330, 0.55, spacing=14)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "FIND THE BALL", 80, 1600, al, spacing=5)
            blit(frame, "DON'T BLINK", 66, 1690, al, color=(255, 214, 120), spacing=4)
        if t_stop <= t < t_rev:
            blit(frame, "WHERE IS THE BALL?", 62, 1640, min(1.0, (t - t_stop) / 0.5), spacing=4)
        if t >= t_rev + 2.4:
            al = min(1.0, (t - t_rev - 2.4) / 0.6)
            blit(frame, "WERE YOU RIGHT?", 76, 1640, al, color=(255, 214, 120), spacing=4)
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
    for k in range(NS):
        tm = starts[k] + durs[k] * 0.5
        add(L, Rr, int((tm - 0.12) * SR), swoosh(min(0.24, durs[k] * 0.9), k) * 0.35)
        add(L, Rr, int((starts[k] + durs[k]) * SR), thud(110.0, 0.12) * 0.25)
        add(L, Rr, int(tm * SR), bank[min(14, k * 14 // NS)] * 0.22, 0.8, 0.8)
    for tcup in (t_show, t_sh0 - 0.4):           # lift / drop of the first reveal
        add(L, Rr, int(tcup * SR), thud(130.0, 0.2) * 0.5)
    p = pad(Ns, T, ((110.0, 1.0), (164.81, 0.6), (220.0, 0.6), (277.18, 0.3)), t_rev)
    L[:Ns] += p
    Rr[:Ns] += p
    r = riser(Ns, max(0.0, t_rev - 5.0), t_rev, 0.12)
    L[:Ns] += r
    Rr[:Ns] += r
    add(L, Rr, int(t_rev * SR), thud(90.0, 0.4) * 0.7)
    ib = int((t_rev + 1.6) * SR)
    add(L, Rr, ib, thud(60.0, 1.0) * 0.9)
    te = np.arange(Ns - ib) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 1.8) * 0.11
    add(L, Rr, ib, ch.astype(np.float32))
    finish(a.out, np.stack([L[:Ns], Rr[:Ns]], 1))
    print("done: swaps", NS, "shuffle ends", round(t_stop, 1), "reveal", round(t_rev, 1))


if __name__ == "__main__":
    main()
