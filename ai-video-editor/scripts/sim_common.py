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


SUB_LINES = [
    ("TOMORROW'S VIDEO IS CRAZIER", "SUBSCRIBE SO YOU DON'T MISS IT"),
    ("YOU WATCHED TILL THE END", "NOW SUBSCRIBE, YOU EARNED IT"),
    ("ONLY 1 IN 10 WILL SUBSCRIBE", "BE ONE OF THEM"),
    ("DON'T SCROLL AWAY YET", "TAP SUBSCRIBE FOR THE NEXT ONE"),
    ("NEW SATISFYING VIDEO EVERY DAY", "SUBSCRIBE SO YOU NEVER MISS ONE"),
    ("THE NEXT ONE IS EVEN BETTER", "SUBSCRIBE TO SEE IT FIRST"),
    ("WANT MORE OF THIS?", "HIT SUBSCRIBE RIGHT NOW"),
    ("YOUR BRAIN WANTS MORE", "SUBSCRIBE TO FEED IT"),
    ("YOU'LL FORGET THIS CHANNEL", "SUBSCRIBE BEFORE YOU SCROLL"),
    ("SUBSCRIBE KAR DO", "WARNA NEXT VIDEO MISS HO JAYEGA"),
    ("DON'T LEAVE YET", "THE NEXT ONE IS WILD, SUBSCRIBE"),
    ("JOIN BEFORE EVERYONE ELSE", "THIS CHANNEL IS GROWING FAST"),
    ("1 TAP = DAILY SATISFACTION", "SUBSCRIBE NOW"),
    ("AAJ KA AAKHRI VIDEO NAHI HAI", "SUBSCRIBE KARO, ROZ NAYA AAYEGA"),
    ("THIS WAS JUST THE START", "SUBSCRIBE FOR THE CRAZY ONES"),
    ("DID YOU GUESS IT RIGHT?", "SUBSCRIBE AND TRY THE NEXT ONE"),
]


def _fit(text, size, maxw=900, spacing=3):
    from PIL import ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    while size > 24 and sum(f.getlength(c) + spacing for c in text) > maxw:
        size -= 2
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    return size


def subscribe_card(frame, t, T, variant=0, lines=None, last=4.0):
    """Sagar's rule (14 Dec 2026): EVERY video ends with a strong SUBSCRIBE call, a DIFFERENT line every time.
    variant = episode number (picks SUB_LINES[variant % len]); or pass lines=("LINE ONE", "LINE TWO") written for this video's payoff.
    Call in every frame loop after the HUD text. Last `last` seconds: gold hook line, red SUBSCRIBE button, second line."""
    t0 = T - last
    if t < t0:
        return
    l1, l2 = lines if lines else SUB_LINES[variant % len(SUB_LINES)]
    al = min(1.0, (t - t0) / 0.5)
    al2 = min(1.0, max(0.0, (t - t0 - 0.5) / 0.5))
    cy = 1480
    x0, x1, h = 250, 830, 130
    ov = frame.copy()
    cv2.rectangle(ov, (x0 + h // 2, cy - h // 2), (x1 - h // 2, cy + h // 2), (40, 30, 230), -1, cv2.LINE_AA)
    cv2.circle(ov, (x0 + h // 2, cy), h // 2, (40, 30, 230), -1, cv2.LINE_AA)
    cv2.circle(ov, (x1 - h // 2, cy), h // 2, (40, 30, 230), -1, cv2.LINE_AA)
    frame[:] = cv2.addWeighted(ov, al2, frame, 1 - al2, 0)
    pulse = 1.0 + 0.05 * np.sin((t - t0) * 10)
    blit(frame, l1, _fit(l1, 54), cy - 135, al, color=(255, 214, 120), spacing=3)
    blit(frame, "SUBSCRIBE", int(66 * pulse), cy, al2, spacing=4)
    blit(frame, l2, _fit(l2, 44), cy + 110, al2 * 0.95, spacing=3)


def subscribe_popup(frame, t, T, at=None, dur=2.6, cy=1640, line="SUBSCRIBE FOR MORE"):
    """Sagar's rule (19 Dec 2026): LOOP videos must never show that they end. No end card. One small SUBSCRIBE pop-up in the MIDDLE
    of the video (pops in, stays ~2.6 s, pops out). Call in every frame loop. `at` = start time (default 45% of T)."""
    at = T * 0.45 if at is None else at
    u = t - at
    if u < 0 or u > dur:
        return
    k = min(1.0, u / 0.3) if u < dur - 0.3 else max(0.0, (dur - u) / 0.3)
    k = 1 - (1 - k) ** 3 if u < dur - 0.3 else k
    s = (0.5 + 0.5 * k) * (1.0 + 0.04 * np.sin(u * 9))
    w, h = int(520 * s), int(104 * s)
    cx = W // 2
    ov = frame.copy()
    x0, x1, y0, y1 = cx - w // 2, cx + w // 2, cy - h // 2, cy + h // 2
    cv2.rectangle(ov, (x0 + h // 2, y0), (x1 - h // 2, y1), (40, 30, 230), -1, cv2.LINE_AA)
    cv2.circle(ov, (x0 + h // 2, cy), h // 2, (40, 30, 230), -1, cv2.LINE_AA)
    cv2.circle(ov, (x1 - h // 2, cy), h // 2, (40, 30, 230), -1, cv2.LINE_AA)
    frame[:] = cv2.addWeighted(ov, k, frame, 1 - k, 0)
    blit(frame, "SUBSCRIBE", int(54 * s), cy, k, spacing=4)
    if u > 0.35:
        blit(frame, line, int(30 * s), cy + 82, min(1.0, (u - 0.35) / 0.3) * k * 0.9, spacing=3)


def popup_pop(L, R, at, gain=0.25):
    """A soft 'pop' for subscribe_popup."""
    tt = np.arange(int(0.25 * SR)) / SR
    w = (np.sin(2 * np.pi * (500 + 900 * tt / 0.25) * tt) * np.exp(-tt / 0.06) * 0.6).astype(np.float32)
    add(L, R, int(at * SR), w * gain)


def fold_loop(L, R, N):
    """Wrap audio that rings past the end back to the start so the sound loops without a click."""
    ex = min(len(L) - N, N)
    L[:ex] += L[N:N + ex]
    R[:ex] += R[N:N + ex]
