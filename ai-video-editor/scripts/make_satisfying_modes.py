"""Satisfying simulation Shorts, no voice, two more concepts (Sagar 11 Dec 2026: every video a different idea).

Usage: python3 scripts/make_satisfying_modes.py <grow|shrink> <out_dir> [--seed 1] [--seconds 48] [--hue 0.08] [--snap SEC]

grow   : ONE ball, every wall hit it grows a little; the ring fills up; at the end the ball POPS into confetti.
shrink : 70 balls, every wall hit the ring gets smaller; at the end the ring BREAKS and the balls fly out.
Reuses the look/helpers of make_satisfying_bounce.py. Writes <out_dir>/render.mp4 (1080x1920, 30 fps, AAC) + snap.png.
"""
import argparse
import math
import os
import subprocess

import cv2
import numpy as np

import make_satisfying_bounce as B
from make_satisfying_bounce import W, H, FPS, SR, CX, CY, blit, hsv_bgr, background, note_bank

R0 = 430


def run(a):
    rng = np.random.default_rng(a.seed)
    T = a.seconds
    tg = 0.82 * T          # the event (pop / break) happens here
    n = int(T * FPS)
    bg = background()
    shrink = a.mode == "shrink"
    N = 70 if shrink else 1
    rad_b = 9.0 if shrink else 14.0
    spd = 900.0 if shrink else 1500.0
    ang = rng.uniform(0, 2 * math.pi, N)
    pos = np.stack([CX + rng.uniform(-200, 200, N), CY + rng.uniform(-200, 200, N)], 1)
    vel = np.stack([np.cos(ang), np.sin(ang)], 1) * spd
    hue = a.hue + 0.10 * np.sin(np.arange(N) * 0.7)
    hits = []
    nhit = 0
    trail = np.zeros((H, W, 3), np.uint8)
    conf = None          # confetti after the pop: pos, vel, hue
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(a.out, "video-only.mp4")],
                            stdin=subprocess.PIPE)
    dt = 1 / (FPS * 2)
    broke = False
    for fi in range(n):
        t = fi / FPS
        u = min(1.0, t / tg)
        if shrink:
            Rn = R0 - (R0 - 175) * u ** 1.15 if not broke else R0 - (R0 - 175)
            rad = rad_b
        else:
            rad = rad_b + (R0 * 0.93 - rad_b) * u ** 1.5
            Rn = R0
        frame_hits = []
        if not broke:
            for _ in range(2):
                pos += vel * dt
                d = pos - np.array([CX, CY])
                dist = np.hypot(d[:, 0], d[:, 1]) + 1e-6
                out = dist + rad > Rn
                if out.any():
                    idx = np.nonzero(out)[0]
                    nn = d[idx] / dist[idx, None]
                    vn = (vel[idx] * nn).sum(1)
                    idx, nn, vn = idx[vn > 0], nn[vn > 0], vn[vn > 0]
                    if len(idx):
                        vel[idx] -= 2 * vn[:, None] * nn
                        j = rng.normal(0, 0.06, len(idx))
                        c, s = np.cos(j), np.sin(j)
                        vx, vy = vel[idx, 0].copy(), vel[idx, 1].copy()
                        vel[idx, 0], vel[idx, 1] = vx * c - vy * s, vx * s + vy * c
                        sp = np.hypot(vel[idx, 0], vel[idx, 1])
                        vel[idx] *= (spd / sp)[:, None]
                        pos[idx] = np.array([CX, CY]) + nn * (Rn - rad - 0.5)
                        frame_hits += list(idx)
                # pushed by the shrinking ring
                d = pos - np.array([CX, CY]); dist = np.hypot(d[:, 0], d[:, 1]) + 1e-6
                over = dist + rad > Rn
                if over.any():
                    pos[over] = np.array([CX, CY]) + d[over] / dist[over, None] * (Rn - rad - 0.5)
            nhit += len(frame_hits)
            for k in frame_hits[:3]:
                hits.append((t, float(pos[k, 0]), nhit, u))
            if t >= tg:
                broke = True
                hits.append((t, 540.0, -1, 1.0))  # the pop / break marker
                m = 420 if not shrink else 0
                if shrink:
                    conf = (pos.copy(), vel * 1.6 + (pos - np.array([CX, CY])) * 1.8, hue.copy())
                else:
                    a2 = rng.uniform(0, 2 * math.pi, m)
                    s2 = rng.uniform(300, 1700, m)
                    conf = (np.tile(pos[0], (m, 1)) + 0.0, np.stack([np.cos(a2), np.sin(a2)], 1) * s2[:, None],
                            a.hue + 0.18 * rng.uniform(-1, 1, m))
        else:
            cp, cv_, ch = conf
            cv_[:, 1] += 900 * dt * 2
            cp += cv_ * dt * 2
        # draw
        fresh = np.zeros((H, W, 3), np.uint8)
        if not broke:
            for p, h in zip(pos.astype(np.int32), hue):
                cv2.circle(fresh, (int(p[0]), int(p[1])), int(round(rad)), hsv_bgr(h), -1, cv2.LINE_AA)
        else:
            cr = 7 if not shrink else int(rad_b)
            for p, h in zip(conf[0].astype(np.int32), conf[2]):
                if -50 < p[0] < W + 50 and -50 < p[1] < H + 50:
                    cv2.circle(fresh, (int(p[0]), int(p[1])), cr, hsv_bgr(h), -1, cv2.LINE_AA)
        trail = cv2.max((trail * 0.72).astype(np.uint8), fresh)
        ring = np.zeros((H, W, 3), np.uint8)
        if not (broke and (t - tg) > 0.15):
            cv2.circle(ring, (CX, CY), int(Rn), (255, 255, 255), 5, cv2.LINE_AA)
        src = cv2.add(trail, (ring * 0.7).astype(np.uint8))
        small = cv2.resize(src, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        glow = cv2.resize(cv2.add((cv2.GaussianBlur(small, (0, 0), 10) * 0.8).astype(np.uint8),
                                  (cv2.GaussianBlur(small, (0, 0), 3) * 0.3).astype(np.uint8)), (W, H))
        frame = cv2.add(bg, cv2.add(src, (glow * 0.55).astype(np.uint8)))
        if broke and (t - tg) < 0.25:  # flash
            frame = cv2.add(frame, np.full_like(frame, int(110 * (1 - (t - tg) / 0.25))))
        blit(frame, f"{nhit:,}", 190, 215, 1.0)
        blit(frame, "BOUNCES", 44, 330, 0.55, spacing=14)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            if shrink:
                blit(frame, "EVERY BOUNCE", 70, 1560, al, spacing=6)
                blit(frame, "= RING SHRINKS", 84, 1650, al, color=(255, 190, 110), spacing=3)
            else:
                blit(frame, "EVERY BOUNCE", 70, 1560, al, spacing=6)
                blit(frame, "= BALL GROWS", 84, 1650, al, color=(255, 190, 110), spacing=3)
        if tg - 4.0 <= t < tg - 0.3:
            al = min(1.0, (t - (tg - 4.0)) / 0.5)
            blit(frame, "NO MORE SPACE...", 64, 1560, al * 0.9, spacing=5)
        if broke and t >= tg + 0.8:
            al = min(1.0, (t - tg - 0.8) / 0.7)
            blit(frame, "IT TOOK", 56, 800, al * 0.85, spacing=6)
            blit(frame, f"{nhit:,}", 230, 960, al, color=(255, 190, 110))
            blit(frame, "BOUNCES", 56, 1120, al * 0.85, spacing=6)
        blit(frame, "Made By Sagar Mishra", 30, 1800, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    return hits, nhit, tg


def audio(a, hits, tg):
    T = a.seconds
    n = int(T * SR)
    L = np.zeros(n + SR * 2, np.float32)
    Rr = np.zeros(n + SR * 2, np.float32)
    bank = note_bank()
    for (t, x, k, u) in hits:
        i = int(t * SR)
        if k == -1:
            tb = np.arange(int(1.4 * SR)) / SR
            th = np.sin(2 * np.pi * (48 + 110 * np.exp(-tb / 0.07)) * tb) * np.exp(-tb / 0.4) * 0.7
            nz = np.random.default_rng(3).normal(0, 1, len(tb)).astype(np.float32) * np.exp(-tb / 0.3) * 0.3
            L[i:i + len(tb)] += th + nz
            Rr[i:i + len(tb)] += th + nz
            continue
        deg = min(14, int(u * 14.99))           # pitch climbs with progress
        w = bank[deg] * (0.5 if a.mode == "shrink" else 0.62)
        pan = min(1.0, max(0.0, x / W))
        L[i:i + len(w)] += w * (1 - pan * 0.7)
        Rr[i:i + len(w)] += w * (0.3 + pan * 0.7)
    tt = np.arange(n) / SR
    pad = np.zeros(n, np.float32)
    for f, g in ((98.0, 1.0), (146.83, 0.6), (196.0, 0.7), (246.94, 0.4)):
        pad += g * np.sin(2 * np.pi * f * tt + np.sin(2 * np.pi * 0.09 * tt))
    pad *= (0.02 + 0.07 * np.clip(tt / tg, 0, 1) ** 1.5) * np.clip(tt / 2, 0, 1) * np.clip((T - tt) / 1.5, 0, 1)
    L[:n] += pad
    Rr[:n] += pad
    r0 = tg - 5.0
    u = np.clip((tt - r0) / 5.0, 0, 1)
    nz = np.random.default_rng(5).normal(0, 1, n).astype(np.float32)
    ris = (np.concatenate([[0], np.diff(nz)]) * 0.25 + np.sin(2 * np.pi * np.cumsum(200 * 2 ** (u * 2.8)) / SR) * 0.5) * u ** 2.2 * 0.16 * ((tt >= r0) & (tt < tg))
    L[:n] += ris
    Rr[:n] += ris
    i1 = int((tg + 0.8) * SR)
    te = np.arange(n - i1) / SR
    ch = sum(np.sin(2 * np.pi * f * te) * g for f, g in ((196.0, 1.0), (246.94, 0.7), (293.66, 0.7), (392.0, 0.4)))
    ch = ch * np.exp(-te / 1.6) * (1 - np.exp(-te / 0.08)) * 0.09
    L[i1:i1 + len(te)] += ch
    Rr[i1:i1 + len(te)] += ch
    st = np.stack([L[:n], Rr[:n]], 1)
    st = np.tanh(st * 1.4) / np.tanh(1.4)
    st /= max(1e-6, np.abs(st).max())
    return (st * 0.9 * 32767).astype(np.int16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["grow", "shrink"])
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--seconds", type=float, default=48.0)
    ap.add_argument("--hue", type=float, default=0.08)
    ap.add_argument("--snap", type=float, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    hits, nhit, tg = run(a)
    import soundfile as sf
    sf.write(os.path.join(a.out, "audio.wav"), audio(a, hits, tg), SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(a.out, "video-only.mp4"), "-i", os.path.join(a.out, "audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(a.out, "render.mp4")], check=True)
    print("done: bounces", nhit)


if __name__ == "__main__":
    main()
