"""Illusion short: endless 3D tunnel, 'is the dark square getting smaller or deeper?' Seamless loop. No voice.
python3 scripts/ill_tunnel.py <out_dir> [--seconds 28] [--snap SEC]"""
import argparse
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

PW, PH = 540, 960
SPEED = 1.5          # stripe shifts per second (24 s loop => 36 shifts, divisible by 4 colours)
K = 1.6
PAL = np.array([(235, 190, 70), (200, 70, 150), (70, 110, 240), (110, 220, 190)], np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=28.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    xs = (np.arange(PW)[None, :] - PW / 2) / (PW / 2)
    ys = (np.arange(PH)[:, None] - PH / 2) / (PH / 2)
    ax, ay = np.abs(xs), np.abs(ys)
    d = np.maximum(ax, ay) + 1e-4
    horiz = ax > ay
    wall = np.where(horiz, 1.0, np.where(ys > 0, 0.60, 0.80))
    z = 1.0 / d
    fog = np.clip((d - 0.035) / 0.30, 0, 1) ** 0.8
    proc = pipe(a.out)
    nfr = int(T * FPS)
    for fi in range(nfr):
        t = fi / FPS
        p = z * K - t * SPEED
        fl = np.floor(p)
        fr = p - fl
        ci = (fl.astype(int) % 4)
        col = PAL[ci]
        edge = np.minimum(fr, 1 - fr)
        line = np.clip(edge / 0.07, 0, 1)
        img = col * (wall * fog * (0.35 + 0.65 * line))[..., None]
        # bright glow at the near edge of each ring
        img += (np.exp(-fr * 6.0) * 55 * fog * wall)[..., None]
        img = np.clip(img, 0, 255).astype(np.uint8)
        frame = cv2.resize(img, (W, H), interpolation=cv2.INTER_LINEAR)
        if t >= T - 4.0:
            frame = (frame * 0.4).astype(np.uint8)
        if t < 5.0:
            al = min(1.0, t / 0.5) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            ov = frame.copy()
            cv2.rectangle(ov, (0, 1290), (W, 1560), (0, 0, 0), -1)
            frame = cv2.addWeighted(ov, 0.55 * al, frame, 1 - 0.55 * al, 0)
            blit(frame, "SMALLER OR DEEPER?", 76, 1360, al, spacing=3)
            blit(frame, "STARE AT THE CENTRE", 62, 1470, al, color=(255, 214, 120), spacing=3)
        subscribe_card(frame, t, T, lines=("YOUR EYES JUST GOT FOOLED", "SUBSCRIBE FOR MORE BRAIN TRICKS"))
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.5)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(T * SR)
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    tt = np.arange(N) / SR
    # deep drone that slowly breathes + a soft pulse each time a ring passes (pitch cycles with the 4 colours)
    drone = (np.sin(2 * np.pi * 55 * tt) * 0.5 + np.sin(2 * np.pi * 82.4 * tt + np.sin(2 * np.pi * 0.2 * tt)) * 0.3 + np.sin(2 * np.pi * 110 * tt) * 0.15)
    drone *= (0.07 + 0.03 * np.sin(2 * np.pi * tt / 6)) * np.clip(tt / 1.5, 0, 1)
    L[:N] += drone
    Rr[:N] += drone
    tn = np.arange(int(0.5 * SR)) / SR
    notes = [220.0, 261.63, 329.63, 392.0]
    for k in range(int(T * SPEED)):
        ts = k / SPEED
        f = notes[k % 4] * (2 if (k // 4) % 2 else 1)
        wv = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.22) * (1 - np.exp(-tn / 0.004))).astype(np.float32)
        add(L, Rr, int(ts * SR), wv * 0.10, 1 - 0.3 * (k % 2), 0.7 + 0.3 * (k % 2))
    r = riser(N, 0.0, T - 4.0, 0.06)
    L[:N] += r
    Rr[:N] += r
    ie = int((T - 4.0) * SR)
    te = np.arange(N - ie) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g_ for f, g_ in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (440.0, 0.4))) * np.exp(-te / 2.0) * 0.11
    add(L, Rr, ie, ch.astype(np.float32))
    add(L, Rr, ie, thud(50, 1.0) * 0.5)
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done")


if __name__ == "__main__":
    main()
