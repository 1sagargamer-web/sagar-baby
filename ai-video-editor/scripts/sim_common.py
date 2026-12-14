"""Shared helpers for the satisfying-sim generators (sim_*.py): ffmpeg pipe, bloom, audio mux, sound bits."""
import os
import subprocess

import cv2
import numpy as np

from make_satisfying_bounce import W, H, FPS, SR, blit, hsv_bgr, note_bank  # noqa: F401


def bg_grad(top=(24, 14, 12), mid=(40, 24, 20)):
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    g = np.clip(1 - np.sqrt((x * 0.9) ** 2 + ((y - 0.49) * 1.6) ** 2), 0, 1) ** 2
    out = np.zeros((H, W, 3), np.float32)
    for c in range(3):
        out[..., c] = top[c] + (mid[c] - top[c]) * g
    return out.astype(np.uint8)


def pipe(out_dir):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(out_dir, "video-only.mp4")],
                            stdin=subprocess.PIPE)


def bloom(img, k=0.55):
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    g = cv2.add((cv2.GaussianBlur(small, (0, 0), 10) * 0.8).astype(np.uint8), (cv2.GaussianBlur(small, (0, 0), 3) * 0.3).astype(np.uint8))
    return cv2.add(img, (cv2.resize(g, (W, H)) * k).astype(np.uint8))


def finish(out_dir, st):
    import soundfile as sf
    st = np.tanh(st * 1.4) / np.tanh(1.4)
    st = st / max(1e-6, np.abs(st).max())
    sf.write(os.path.join(out_dir, "audio.wav"), (st * 0.9 * 32767).astype(np.int16), SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(out_dir, "video-only.mp4"), "-i", os.path.join(out_dir, "audio.wav"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(out_dir, "render.mp4")], check=True)


def add(L, R, i, w, gl=1.0, gr=1.0):
    n = len(L)
    if i < 0 or i >= n:
        return
    w = w[: n - i]
    L[i:i + len(w)] += w * gl
    R[i:i + len(w)] += w * gr


def swoosh(dur=0.3, seed=0):
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    nz = rng.normal(0, 1, len(t)).astype(np.float32)
    # moving band-ish: difference filter gets brighter over time
    hp = np.concatenate([[0], np.diff(nz)])
    return (0.6 * hp * np.sin(np.pi * t / dur) ** 2 * (0.4 + t / dur)).astype(np.float32)


def thud(f=70.0, dur=0.35):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * (f + 60 * np.exp(-t / 0.05)) * t) * np.exp(-t / 0.12) * 0.6).astype(np.float32)


def riser(n, r0, r1, amp=0.16, seed=5):
    tt = np.arange(n) / SR
    u = np.clip((tt - r0) / (r1 - r0), 0, 1)
    nz = np.random.default_rng(seed).normal(0, 1, n).astype(np.float32)
    return (np.concatenate([[0], np.diff(nz)]) * 0.25 + np.sin(2 * np.pi * np.cumsum(200 * 2 ** (u * 2.8)) / SR) * 0.5) * u ** 2.2 * amp * ((tt >= r0) & (tt < r1))


def pad(n, T, chord, peak_t, lo=0.02, hi=0.07):
    tt = np.arange(n) / SR
    p = np.zeros(n, np.float32)
    for f, g in chord:
        p += g * np.sin(2 * np.pi * f * tt + np.sin(2 * np.pi * 0.09 * tt))
    return p * (lo + (hi - lo) * np.clip(tt / peak_t, 0, 1) ** 1.5) * np.clip(tt / 2, 0, 1) * np.clip((T - tt) / 1.5, 0, 1)


def subscribe_card(frame, t, T, last=3.5):
    """Sagar's rule (14 Dec 2026): EVERY video ends with a SUBSCRIBE call. Call in every frame loop, after the HUD text.
    Shows a red SUBSCRIBE button + 'Uth Ja Sagar' in the last `last` seconds (fades in over 0.5 s)."""
    t0 = T - last
    if t < t0:
        return
    al = min(1.0, (t - t0) / 0.5)
    cy = 1480
    x0, x1, h = 250, 830, 130
    ov = frame.copy()
    cv2.rectangle(ov, (x0 + h // 2, cy - h // 2), (x1 - h // 2, cy + h // 2), (40, 30, 230), -1, cv2.LINE_AA)
    cv2.circle(ov, (x0 + h // 2, cy), h // 2, (40, 30, 230), -1, cv2.LINE_AA)
    cv2.circle(ov, (x1 - h // 2, cy), h // 2, (40, 30, 230), -1, cv2.LINE_AA)
    frame[:] = cv2.addWeighted(ov, al, frame, 1 - al, 0)
    pulse = 1.0 + 0.04 * np.sin((t - t0) * 9)
    blit(frame, "SUBSCRIBE", int(66 * pulse), cy, al, spacing=4)
    blit(frame, "FOR MORE SATISFYING VIDEOS", 36, cy + 105, al * 0.85, spacing=3)
    blit(frame, "UTH JA SAGAR", 44, cy - 130, al * 0.9, color=(255, 214, 120), spacing=6)
