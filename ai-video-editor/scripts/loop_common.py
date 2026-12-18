"""Shared helper for seamless-loop videos (Sagar 19 Dec 2026). Picture + sound loop, persistent caption, one small subscribe pop-up in the middle."""
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa


def render_loop(out, T, frame_fn, caption, root=220.0, scale=(0, 2, 4, 7, 9), ping_every=0.5, ping_oct=2, drone=(55.0, 82.5), popup_at=None,
                popup_line="SUBSCRIBE FOR MORE LOOPS", band=True, snap=None, bg_alpha=0.5):
    """frame_fn(t) -> BGR uint8 HxWx3 (picture for time t, must be periodic in T). caption=(line1, line2)."""
    os.makedirs(out, exist_ok=True)
    proc = pipe(out)
    nfr = int(round(T * FPS))
    pa = T * 0.5 if popup_at is None else popup_at
    for fi in range(nfr):
        t = fi / FPS
        frame = frame_fn(t)
        if frame.shape[0] != H:
            frame = cv2.resize(frame, (W, H), interpolation=cv2.INTER_LINEAR)
        if band:
            ov = frame.copy()
            cv2.rectangle(ov, (0, 1290), (W, 1470), (0, 0, 0), -1)
            frame = cv2.addWeighted(ov, bg_alpha, frame, 1 - bg_alpha, 0)
        blit(frame, caption[0], 76 if len(caption[0]) < 20 else 62, 1345, 1.0, spacing=3)
        blit(frame, caption[1], 54, 1425, 1.0, color=(255, 214, 120), spacing=3)
        subscribe_popup(frame, t, T, at=pa, line=popup_line)
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.5)
        proc.stdin.write(frame.tobytes())
        if snap is not None and fi == int(snap * FPS):
            cv2.imwrite(os.path.join(out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(round(T * SR))
    L = np.zeros(N + 2 * SR, np.float32)
    R = np.zeros(N + 2 * SR, np.float32)
    tt = np.arange(N) / SR
    f1, f2 = [round(f * T) / T for f in drone]
    d = (np.sin(2 * np.pi * f1 * tt) * 0.5 + np.sin(2 * np.pi * f2 * tt + np.sin(2 * np.pi * (3 / T) * tt)) * 0.3) * (0.07 + 0.025 * np.sin(2 * np.pi * (2 / T) * tt))
    L[:N] += d
    R[:N] += d
    tn = np.arange(int(0.5 * SR)) / SR
    npg = int(round(T / ping_every))
    for k in range(npg):
        semi = scale[k % len(scale)] + 12 * ((k // len(scale)) % ping_oct)
        f = root * 2 ** (semi / 12.0)
        wv = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.2) * (1 - np.exp(-tn / 0.004))).astype(np.float32)
        add(L, R, int(k * ping_every * SR), wv * 0.10, 1 - 0.3 * (k % 2), 0.7 + 0.3 * (k % 2))
    fold_loop(L, R, N)
    popup_pop(L, R, pa)
    finish(out, np.stack([L[:N], R[:N]], 1))
    print("done")


def args(default_t=16.0):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=default_t)
    ap.add_argument("--snap", type=float, default=None)
    return ap.parse_args()
