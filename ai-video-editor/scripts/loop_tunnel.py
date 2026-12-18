"""LOOP illusion (Sagar 19 Dec 2026): endless 3D tunnel, seamless picture AND sound loop, no end card, one small subscribe pop-up in the middle.
python3 scripts/loop_tunnel.py <out_dir> [--seconds 16]   (seconds must make seconds*1.5 a multiple of 4: 16, 24, 32)"""
import argparse
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from sim_common import *  # noqa

PW, PH = 540, 960
SPEED = 1.5
K = 1.6
PAL = np.array([(235, 190, 70), (200, 70, 150), (70, 110, 240), (110, 220, 190)], np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=16.0)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    T = a.seconds
    assert abs(T * SPEED / 4 - round(T * SPEED / 4)) < 1e-6, "T*1.5 must be a multiple of 4"
    xs = (np.arange(PW)[None, :] - PW / 2) / (PW / 2)
    ys = (np.arange(PH)[:, None] - PH / 2) / (PH / 2)
    ax, ay = np.abs(xs), np.abs(ys)
    d = np.maximum(ax, ay) + 1e-4
    wall = np.where(ax > ay, 1.0, np.where(ys > 0, 0.60, 0.80))
    z = 1.0 / d
    fog = np.clip((d - 0.035) / 0.30, 0, 1) ** 0.8
    proc = pipe(a.out)
    nfr = int(round(T * FPS))
    for fi in range(nfr):
        t = fi / FPS
        p = z * K - t * SPEED
        fl = np.floor(p)
        fr = p - fl
        col = PAL[(fl.astype(int) % 4)]
        line = np.clip(np.minimum(fr, 1 - fr) / 0.07, 0, 1)
        img = col * (wall * fog * (0.35 + 0.65 * line))[..., None] + (np.exp(-fr * 6.0) * 55 * fog * wall)[..., None]
        frame = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
        ov = frame.copy()
        cv2.rectangle(ov, (0, 1290), (W, 1470), (0, 0, 0), -1)
        frame = cv2.addWeighted(ov, 0.5, frame, 0.5, 0)
        blit(frame, "SMALLER OR DEEPER?", 76, 1345, 1.0, spacing=3)
        blit(frame, "STARE AT THE CENTRE", 54, 1425, 1.0, color=(255, 214, 120), spacing=3)
        subscribe_popup(frame, t, T, at=T * 0.5, line="SUBSCRIBE FOR MORE LOOPS")
        blit(frame, "Made By Sagar Mishra", 30, 1860, 0.5)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    N = int(round(T * SR))
    L = np.zeros(N + 2 * SR, np.float32)
    Rr = np.zeros(N + 2 * SR, np.float32)
    tt = np.arange(N) / SR
    # all frequencies / modulations are whole cycles per T so the sound wraps cleanly
    f1, f2, f3 = [round(f * T) / T for f in (55.0, 82.4, 110.0)]
    drone = (np.sin(2 * np.pi * f1 * tt) * 0.5 + np.sin(2 * np.pi * f2 * tt + np.sin(2 * np.pi * (4 / T) * tt)) * 0.3 + np.sin(2 * np.pi * f3 * tt) * 0.15)
    drone *= 0.07 + 0.03 * np.sin(2 * np.pi * (2 / T) * tt)
    L[:N] += drone
    Rr[:N] += drone
    tn = np.arange(int(0.5 * SR)) / SR
    notes = [220.0, 261.63, 329.63, 392.0]
    for k in range(int(round(T * SPEED))):
        f = notes[k % 4] * (2 if (k // 4) % 2 else 1)
        wv = (np.sin(2 * np.pi * f * tn) * np.exp(-tn / 0.22) * (1 - np.exp(-tn / 0.004))).astype(np.float32)
        add(L, Rr, int(k / SPEED * SR), wv * 0.10, 1 - 0.3 * (k % 2), 0.7 + 0.3 * (k % 2))
    fold_loop(L, Rr, N)
    popup_pop(L, Rr, T * 0.5)
    finish(a.out, np.stack([L[:N], Rr[:N]], 1))
    print("done")


if __name__ == "__main__":
    main()
