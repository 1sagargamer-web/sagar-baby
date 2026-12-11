"""Satisfying simulation Short, no voice: "every bounce = +1 ball" (Sagar's order of 12 Dec 2026, reference style: oddly
satisfying physics videos with a counter, sound design instead of voice, a payoff at the end).

Usage: python3 scripts/make_satisfying_bounce.py <out_dir> [--seed 1] [--seconds 50] [--hue 0.55] [--final 1400] [--fast]

One ball bounces inside a glowing ring; every wall hit spawns a new ball (up to a growing cap), each hit plays a note of a
pentatonic scale (the sound IS the music), the counter climbs, a riser builds, then the exit opens and the balls pour out.
Writes <out_dir>/render.mp4 (1080x1920, 30 fps, AAC audio) + frames for a thumbnail. Deterministic for a given seed.
Never copies anyone's video: only the idea of the genre. Change --seed/--hue (and the code's rule) for the next video.
"""
import argparse
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
CX, CY, R = 540, 940, 430
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_cache = {}


def text_mask(text, size, spacing=0):
    key = (text, size, spacing)
    if key not in _cache:
        f = ImageFont.truetype(BOLD, size)
        widths = [f.getlength(c) + spacing for c in text]
        w, h = int(sum(widths)) + 8, int(size * 1.35)
        im = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(im)
        x = 4
        for c, cw in zip(text, widths):
            d.text((x, 0), c, font=f, fill=255)
            x += cw
        _cache[key] = np.asarray(im, dtype=np.float32) / 255.0
    return _cache[key]


def blit(frame, text, size, cy, alpha=1.0, color=(255, 255, 255), spacing=0, cx=W // 2):
    if alpha <= 0.01:
        return
    m = text_mask(text, size, spacing)
    h, w = m.shape
    x0, y0 = cx - w // 2, cy - h // 2
    x1, y1 = max(x0, 0), max(y0, 0)
    x2, y2 = min(x0 + w, W), min(y0 + h, H)
    if x2 <= x1 or y2 <= y1:
        return
    a = (m[y1 - y0:y2 - y0, x1 - x0:x2 - x0] * alpha)[..., None]
    region = frame[y1:y2, x1:x2].astype(np.float32)
    frame[y1:y2, x1:x2] = (region * (1 - a) + np.array(color[::-1], np.float32) * a).astype(np.uint8)


def hsv_bgr(h, s=0.78, v=0.95):
    r, g, b = [int(255 * c) for c in __import__("colorsys").hsv_to_rgb(h % 1.0, s, v)]
    return (b, g, r)


def background():
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    base = np.zeros((H, W, 3), np.float32)
    d = np.sqrt((x * 0.9) ** 2 + ((y - 0.49) * 1.6) ** 2)
    glow = np.clip(1 - d, 0, 1) ** 2
    base[..., 0] = 26 + 26 * glow  # B
    base[..., 1] = 14 + 12 * glow  # G
    base[..., 2] = 12 + 8 * glow   # R
    return base.astype(np.uint8)


def simulate_and_render(a):
    rng = np.random.default_rng(a.seed)
    T = a.seconds
    nframes = int(T * FPS)
    bg = background()
    # balls
    pos = np.array([[CX - 150.0, CY - 120.0]])
    ang = rng.uniform(0, 2 * math.pi)
    spd = 950.0
    vel = np.array([[math.cos(ang) * spd, math.sin(ang) * spd]])
    ids = np.array([0])
    hue = np.array([a.hue])
    nid = 1
    trail = np.zeros((H, W, 3), np.uint8)
    hits_log = []   # (t, x, ball id, loudness weight)
    exits_log = []  # t of balls leaving the ring
    counts = []
    maxN = 1
    t_open, t_close = 0.80 * T, 0.92 * T
    t_grow_end = 0.80 * T
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(a.out, "video-only.mp4")],
        stdin=subprocess.PIPE)
    dt = 1 / (FPS * 2)
    gap_c = math.pi / 2  # bottom of the screen
    for fi in range(nframes):
        t = fi / FPS
        cap = 1 + int(a.final * (min(t, t_grow_end) / t_grow_end) ** 3.0)
        if t > t_open:
            cap = 0
        gap_half = 0.0
        if t_open <= t < t_close:
            gap_half = 0.62 * min(1.0, (t - t_open) / 1.2)
        elif t >= t_close:
            gap_half = 0.62 * max(0.0, 1 - (t - t_close) / 1.0)
        grav = 0.0 if t < t_open else 2000.0 * min(1.0, (t - t_open) / 1.0)
        N0 = len(pos)
        rad = max(4.0, 16.0 - 12.0 * math.sqrt(min(N0, 1500) / 1500.0))
        frame_hits = []
        for _ in range(2):
            vel[:, 1] += grav * dt
            pos += vel * dt
            d = pos - np.array([CX, CY])
            dist = np.hypot(d[:, 0], d[:, 1]) + 1e-6
            out = dist + rad > R
            if gap_half > 0:
                th = np.arctan2(d[:, 1], d[:, 0])
                dth = np.abs((th - gap_c + math.pi) % (2 * math.pi) - math.pi)
                out &= ~(dth < gap_half)
            if out.any():
                idx = np.nonzero(out)[0]
                n = d[idx] / dist[idx, None]
                vn = (vel[idx] * n).sum(1)
                bounce = vn > 0
                idx, n, vn = idx[bounce], n[bounce], vn[bounce]
                if len(idx):
                    e = 1.0 if grav == 0 else 0.86
                    vel[idx] -= (1 + e) * vn[:, None] * n
                    if grav == 0:  # keep the energy constant, add a tiny random turn so paths never repeat
                        jitter = rng.normal(0, 0.05, len(idx))
                        c, s = np.cos(jitter), np.sin(jitter)
                        vx, vy = vel[idx, 0].copy(), vel[idx, 1].copy()
                        vel[idx, 0], vel[idx, 1] = vx * c - vy * s, vx * s + vy * c
                        sp = np.hypot(vel[idx, 0], vel[idx, 1])
                        vel[idx] *= (spd / sp)[:, None]
                    pos[idx] = np.array([CX, CY]) + n * (R - rad - 0.5)
                    for k in idx:
                        frame_hits.append(k)
        # spawn on hits (growth phase only)
        spawned = 0
        if frame_hits and cap > len(pos):
            order = list(rng.permutation(frame_hits))
            for k in order:
                if len(pos) >= cap or len(pos) >= 2400:
                    break
                rot = rng.uniform(0.5, 1.3) * rng.choice([-1, 1])
                c, s = math.cos(rot), math.sin(rot)
                v = vel[k]
                nv = np.array([[v[0] * c - v[1] * s, v[0] * s + v[1] * c]])
                pos = np.vstack([pos, pos[k:k + 1]])
                vel = np.vstack([vel, nv])
                ids = np.append(ids, nid)
                hue = np.append(hue, a.hue + 0.17 * math.sin(nid * 0.021))
                nid += 1
                spawned += 1
        # sound events: up to 3 hits per frame, spawning hits first
        if frame_hits:
            pick = list(rng.permutation(frame_hits))[:3]
            for k in pick:
                hits_log.append((t, float(pos[k, 0]), int(ids[k]), len(pos)))
        # balls leaving through the exit
        if t >= t_open:
            gone = pos[:, 1] > H + 60
            if gone.any():
                exits_log += [t] * int(gone.sum())
                keep = ~gone
                pos, vel, ids, hue = pos[keep], vel[keep], ids[keep], hue[keep]
        d = pos - np.array([CX, CY])
        inside = int((np.hypot(d[:, 0], d[:, 1]) < R + 5).sum())
        shown = inside if t >= t_open else len(pos)
        counts.append(shown)
        maxN = max(maxN, len(pos))
        # draw
        fresh = np.zeros((H, W, 3), np.uint8)
        r_i = int(round(rad))
        for p, h in zip(pos.astype(np.int32), hue):
            cv2.circle(fresh, (int(p[0]), int(p[1])), r_i, hsv_bgr(h), -1, cv2.LINE_AA)
        trail = cv2.max((trail * 0.70).astype(np.uint8), fresh)
        ring = np.zeros((H, W, 3), np.uint8)
        pulse = 1.0 + 0.0
        if gap_half > 0:
            a0 = math.degrees(gap_c + gap_half)
            a1 = math.degrees(gap_c - gap_half) + 360
            cv2.ellipse(ring, (CX, CY), (R, R), 0, a0, a1, (255, 255, 255), 5, cv2.LINE_AA)
        else:
            cv2.circle(ring, (CX, CY), R, (255, 255, 255), 5, cv2.LINE_AA)
        src = cv2.add(trail, (ring * 0.7).astype(np.uint8))
        small = cv2.resize(src, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        bloom = cv2.GaussianBlur(small, (0, 0), 10)
        bloom2 = cv2.GaussianBlur(small, (0, 0), 3)
        glow = cv2.resize(cv2.add((bloom * 0.8).astype(np.uint8), (bloom2 * 0.3).astype(np.uint8)), (W, H), interpolation=cv2.INTER_LINEAR)
        frame = cv2.add(bg, cv2.add(src, (glow * 0.55).astype(np.uint8)))
        # HUD
        blit(frame, f"{shown:,}", 190, 215, 1.0)
        blit(frame, "BALLS", 44, 330, 0.55, spacing=14)
        if t < 5.0:
            al = min(1.0, t / 0.6) * (1.0 if t < 4.2 else max(0.0, (5.0 - t) / 0.8))
            blit(frame, "EVERY BOUNCE", 70, 1560, al, spacing=6)
            blit(frame, "= +1 BALL", 92, 1650, al, color=(255, 214, 120), spacing=4)
        if t_open - 0.2 <= t < t_open + 2.4:
            al = min(1.0, (t - (t_open - 0.2)) / 0.4) * (1.0 if t < t_open + 1.8 else max(0.0, (t_open + 2.4 - t) / 0.6))
            blit(frame, "THE EXIT OPENS", 74, 1560, al, spacing=6)
        t_end = t_close + 0.6
        if t >= t_end:
            al = min(1.0, (t - t_end) / 0.7)
            blit(frame, "FROM 1 BALL TO", 56, 800, al * 0.85, spacing=5)
            blit(frame, f"{maxN:,}", 230, 960, al, color=(255, 214, 120))
            blit(frame, f"IN {int(t_grow_end)} SECONDS", 56, 1120, al * 0.85, spacing=5)
        blit(frame, "Made By Sagar Mishra", 30, 1800, 0.45)
        proc.stdin.write(frame.tobytes())
        if a.snap is not None and fi == int(a.snap * FPS):
            cv2.imwrite(os.path.join(a.out, "snap.png"), frame)
    proc.stdin.close()
    proc.wait()
    return hits_log, exits_log, maxN, counts


# ---------------------------------------------------------------- sound design
PENT = [0, 2, 4, 7, 9]


def note_bank():
    bank = []
    t = np.arange(int(0.8 * SR)) / SR
    for deg in range(15):
        semi = PENT[deg % 5] + 12 * (deg // 5)
        f = 261.63 * 2 ** (semi / 12)
        env = np.exp(-t / 0.20) * (1 - np.exp(-t / 0.003))
        w = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.08)
             + 0.12 * np.sin(2 * np.pi * 3.97 * f * t) * np.exp(-t / 0.04))
        bank.append((w * env).astype(np.float32))
    return bank


def build_audio(a, hits, exits, T):
    n = int(T * SR)
    L = np.zeros(n + SR, np.float32)
    Rr = np.zeros(n + SR, np.float32)
    bank = note_bank()
    for (t, x, bid, N) in hits:
        w = bank[(bid * 7 + int(t * 10)) % 15]
        amp = 0.55 / (1 + N / 120.0) ** 0.38
        pan = min(1.0, max(0.0, x / W))
        i = int(t * SR)
        L[i:i + len(w)] += w * amp * (1 - pan * 0.7)
        Rr[i:i + len(w)] += w * amp * (0.3 + pan * 0.7)
    t_open, t_close = 0.80 * T, 0.92 * T
    tt = np.arange(n) / SR
    # pad: A minor-ish, grows with time
    pad = np.zeros(n, np.float32)
    for f, g in ((110.0, 1.0), (164.81, 0.6), (220.0, 0.7), (261.63, 0.4), (329.63, 0.3)):
        pad += g * np.sin(2 * np.pi * f * tt + np.sin(2 * np.pi * 0.11 * tt))
    gain = 0.020 + 0.075 * np.clip(tt / t_open, 0, 1) ** 1.5
    fade = np.clip(tt / 2.0, 0, 1) * np.clip((T - tt) / 1.5, 0, 1)
    pad = pad * gain * fade
    L[:n] += pad
    Rr[:n] += pad
    # riser before the exit opens
    r0 = t_open - 5.5
    m = (tt >= r0) & (tt < t_open)
    u = np.clip((tt - r0) / 5.5, 0, 1)
    noise = np.random.default_rng(5).normal(0, 1, n).astype(np.float32)
    hp = np.concatenate([[0], np.diff(noise)])
    riser = (hp * 0.25 + np.sin(2 * np.pi * np.cumsum(220 * 2 ** (u * 2.6)) / SR) * 0.5) * (u ** 2.2) * 0.16
    riser *= m
    L[:n] += riser
    Rr[:n] += riser
    # release thump + noise burst at the exit
    i0 = int(t_open * SR)
    tb = np.arange(int(1.2 * SR)) / SR
    thump = np.sin(2 * np.pi * (52 + 90 * np.exp(-tb / 0.08)) * tb) * np.exp(-tb / 0.35) * 0.55
    burst = np.random.default_rng(6).normal(0, 1, len(tb)).astype(np.float32) * np.exp(-tb / 0.25) * 0.22
    L[i0:i0 + len(tb)] += thump + burst
    Rr[i0:i0 + len(tb)] += thump + burst
    # sparkles for balls leaving (max 8 per second)
    last = -1.0
    sp = 0
    for t in exits:
        if t - last < 0.12:
            continue
        last = t
        w = bank[10 + (sp % 5)] * 0.22
        sp += 1
        i = int(t * SR)
        L[i:i + len(w)] += w
        Rr[i:i + len(w)] += w
    # closing click + warm chord at the end
    i1 = int((t_close + 0.6) * SR)
    te = np.arange(n - i1) / SR
    chord = sum(np.sin(2 * np.pi * f * te) * g for f, g in ((220.0, 1.0), (277.18, 0.7), (329.63, 0.7), (493.88, 0.4)))
    chord = chord * np.exp(-te / 1.6) * (1 - np.exp(-te / 0.08)) * 0.09
    L[i1:i1 + len(te)] += chord
    Rr[i1:i1 + len(te)] += chord
    st = np.stack([L[:n], Rr[:n]], 1)
    st = np.tanh(st * 1.4) / np.tanh(1.4)
    st /= max(1e-6, np.abs(st).max())
    return (st * 0.9 * 32767).astype(np.int16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--seconds", type=float, default=50.0)
    ap.add_argument("--hue", type=float, default=0.55)
    ap.add_argument("--final", type=int, default=1400)
    ap.add_argument("--snap", type=float, default=None, help="save one frame (seconds) as snap.png")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    hits, exits, maxN, counts = simulate_and_render(a)
    import soundfile as sf
    audio = build_audio(a, hits, exits, a.seconds)
    sf.write(os.path.join(a.out, "audio.wav"), audio, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(a.out, "video-only.mp4"), "-i", os.path.join(a.out, "audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(a.out, "render.mp4")], check=True)
    print("done: max balls", maxN, "hits logged", len(hits), "exits", len(exits))


if __name__ == "__main__":
    main()
