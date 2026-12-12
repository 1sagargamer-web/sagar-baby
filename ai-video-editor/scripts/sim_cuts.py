"""Satisfying sim: cut a block in half again and again (counter of cuts + size fraction), zoom follows the keeper (no voice).
python3 scripts/sim_cuts.py <out_dir> [--seed 3] [--seconds 48] [--cuts 30] [--snap SEC]"""
import argparse
import colorsys
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def col(i, v=0.92, s=0.58):
    r, g, b = colorsys.hsv_to_rgb((0.80 + 0.035 * i) % 1.0, s, v)
    return (int(b * 255), int(g * 255), int(r * 255))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--cuts", type=int, default=30)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(a.seed)
    T, NC = a.seconds, a.cuts
    t0 = 3.0
    # cut durations: fast-forward feel, last cut then a hold
    durs = [2.3 * 0.925 ** i + 0.42 for i in range(NC)]
    starts = np.cumsum([t0] + durs[:-1])
    t_end_cuts = t0 + sum(durs)
    sc = (T - 6.0 - 0.0) / (t_end_cuts)  # not used; keep natural timing, extend final hold instead
    # world: keeper rect (x0,y0,x1,y1) in world units, start 1x1... use width 1.0 each axis
    rect = [0.0, 0.0, 1.0, 1.0]
    cuts = []   # per cut: dict(axis, keep_side, rect_before, rect_after)
    for i in range(NC):
        w, h = rect[2] - rect[0], rect[3] - rect[1]
        axis = 0 if w >= h else 1
        side = int(rng.integers(2))
        nr = list(rect)
        if axis == 0:
            mid = (rect[0] + rect[2]) / 2
            if side == 0:
                nr[2] = mid
            else:
                nr[0] = mid
        else:
            mid = (rect[1] + rect[3]) / 2
            if side == 0:
                nr[3] = mid
            else:
                nr[1] = mid
        cuts.append(dict(axis=axis, side=side, before=list(rect), after=nr, mid=mid))
        rect = nr
    # view: the keeper's longest side maps to VIEW px, centre of screen
    VIEW = 640.0
    CXs, CYs = W / 2, 930.0

    def view(r):
        s = VIEW / max(r[2] - r[0], r[3] - r[1])
        return s, ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)

    bg = bg_grad((20, 12, 10), (36, 22, 18))
    proc = pipe(a.out)
    nfr = int(T * FPS)
    hits = []   # (t, cut index)
    prev_hit = -1
    for fi in range(nfr):
        t = fi / FPS
        # which cut are we in
        ci = int(np.searchsorted(starts, t, side="right") - 1)
        done = 0
        ph = None
        if t >= t0:
            ci = min(ci, NC - 1)
            if t >= t0 + sum(durs):
                done = NC
            else:
                u = (t - starts[ci]) / durs[ci]
                done = ci
                ph = u
        frame = bg.copy()
        if done == NC:
            base = cuts[-1]["after"]
            i_col = NC
            s, c = view(base)
            drawn = [(base, col(i_col), 1.0, 0.0)]
        elif t < t0:
            base = [0, 0, 1, 1]
            s, c = view(base)
            drawn = [(base, col(0), 1.0, 0.0)]
        else:
            cu = cuts[ci]
            b, af = cu["before"], cu["after"]
            sb, cb = view(b)
            sa, ca = view(af)
            z = ease((ph - 0.40) / 0.55)  # zoom after the cut
            s = sb + (sa - sb) * z
            c = (cb[0] + (ca[0] - cb[0]) * z, cb[1] + (ca[1] - cb[1]) * z)
            drawn = []
            sep = ease((ph - 0.25) / 0.2)
            fall = max(0.0, (ph - 0.35)) ** 2 * 6.0
            keep = af
            # the discarded half
            dr = list(b)
            if cu["axis"] == 0:
                if cu["side"] == 0:
                    dr[0] = cu["mid"]
                else:
                    dr[2] = cu["mid"]
            else:
                if cu["side"] == 0:
                    dr[1] = cu["mid"]
                else:
                    dr[3] = cu["mid"]
            gap = 0.03 * sep * (b[2] - b[0] if cu["axis"] == 0 else b[3] - b[1])
            if cu["axis"] == 0:
                sgn = 1 if cu["side"] == 0 else -1
                dr = [dr[0] + sgn * gap, dr[1], dr[2] + sgn * gap, dr[3]]
            else:
                sgn = 1 if cu["side"] == 0 else -1
                dr = [dr[0], dr[1] + sgn * gap, dr[2], dr[3] + sgn * gap]
            ph_fall = fall
            drawn.append((dr, col(ci), max(0.0, 1 - max(0.0, ph - 0.55) / 0.35), ph_fall * max(b[2] - b[0], b[3] - b[1])))
            drawn.append((keep, col(ci + 1), 1.0, 0.0))
            if ph < 0.40:
                # one block, a bright cut line sweeping across
                drawn = [(b, col(ci), 1.0, 0.0)]
        # draw blocks
        for (r, cl, al, drop) in drawn:
            x0 = CXs + (r[0] - c[0]) * s
            x1 = CXs + (r[2] - c[0]) * s
            y0 = CYs + (r[1] - c[1]) * s + drop * s
            y1 = CYs + (r[3] - c[1]) * s + drop * s
            if al <= 0.01:
                continue
            ov = frame.copy()
            cv2.rectangle(ov, (int(x0), int(y0)), (int(x1), int(y1)), cl, -1, cv2.LINE_AA)
            # soft top-left highlight
            hl = tuple(min(255, int(v + 60)) for v in cl)
            cv2.rectangle(ov, (int(x0), int(y0)), (int(x1), int(y0 + max(2, (y1 - y0) * 0.06))), hl, -1, cv2.LINE_AA)
            frame = cv2.addWeighted(ov, al, frame, 1 - al, 0)
        # cut line
        if t >= t0 and done < NC and ph is not None and ph < 0.40:
            cu = cuts[ci]
            sw = ease(ph / 0.30)
            b = cu["before"]
            if cu["axis"] == 0:
                xm = CXs + (cu["mid"] - c[0]) * s
                ya = CYs + (b[1] - c[1]) * s - 40
                yb = CYs + (b[3] - c[1]) * s + 40
                cv2.line(frame, (int(xm), int(ya)), (int(xm), int(ya + (yb - ya) * sw)), (255, 255, 255), 5, cv2.LINE_AA)
            else:
                ym = CYs + (cu["mid"] - c[1]) * s
                xa = CXs + (b[0] - c[0]) * s - 40
                xb = CXs + (b[2] - c[0]) * s + 40
                cv2.line(frame, (int(xa), int(ym)), (int(xa + (xb - xa) * sw), int(ym)), (255, 255, 255), 5, cv2.LINE_AA)
        frame = bloom(frame, 0.35)
        ncut = done if done == NC else (ci + (1 if (ph is not None and ph > 0.30) else 0)) if t >= t0 else 0
        blit(frame, f"{ncut}", 190, 215, 1.0)
        blit(frame, "CUTS", 44, 330, 0.55, spacing=14)
        frac = 2 ** ncut
        blit(frame, f"SIZE  1 / {frac:,}", 52, 1480, 0.85 if ncut else 0.0, spacing=4, color=(220, 200, 255))
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "CUT IT IN HALF", 70, 1590, al, spacing=5)
            blit(frame, f"{NC} TIMES", 88, 1680, al, color=(255, 214, 120), spacing=4)
        if done == NC:
            al = min(1.0, (t - (t0 + sum(durs))) / 0.6)
            blit(frame, "STILL NOT", 80, 1590, al, spacing=5)
            blit(frame, "ZERO", 100, 1685, al, color=(255, 214, 120), spacing=5)
        blit(frame, "Made By Sagar Mishra", 30, 1800, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
        if t >= t0 and done < NC and ph is not None and ph >= 0.30 and prev_hit != ci:
            hits.append((t, ci))
            prev_hit = ci
    proc.stdin.close()
    proc.wait()
    # audio
    N = int(T * SR)
    L = np.zeros(N + SR, np.float32)
    Rr = np.zeros(N + SR, np.float32)
    bank = note_bank()
    for (t, i) in hits:
        add(L, Rr, int((t - 0.3 * durs[i]) * SR), swoosh(0.28, i) * 0.4)
        add(L, Rr, int(t * SR), thud(75, 0.3) * 0.55)
        add(L, Rr, int(t * SR), bank[min(14, i // 2)] * 0.5, 0.8, 0.8)
    p = pad(N, T, ((98.0, 1.0), (146.83, 0.6), (196.0, 0.6), (246.94, 0.3)), t_end_cuts)
    L[:N] += p
    Rr[:N] += p
    r = riser(N, max(0, t_end_cuts - 5.0), t_end_cuts, 0.12)
    L[:N] += r
    Rr[:N] += r
    ie = int(t_end_cuts * SR)
    add(L, Rr, ie, thud(45, 1.2) * 0.9)
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((196.0, 1.0), (246.94, 0.7), (293.66, 0.7), (392.0, 0.4))) * np.exp(-te / 1.8) * 0.1
    add(L, Rr, ie, ch.astype(np.float32))
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done: cuts", NC, "cut phase ends", round(t_end_cuts, 1), "s")


if __name__ == "__main__":
    main()
