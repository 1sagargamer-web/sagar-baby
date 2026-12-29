"""LOOP (pixel art 'the umbrella that only rains inside', dreamia_ai): a person holds an umbrella, a rain cloud is under it, sunny outside. python3 scripts/loop_umbrella.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        u = (t % T) / T
        im = np.full((LH, LW, 3), (230, 190, 120), np.uint8)
        im[:70] = (235, 200, 140)
        cv2.rectangle(im, (0, 126), (LW, LH), (70, 150, 80), -1)
        # sun
        cv2.circle(im, (92, 18), 8, (60, 220, 250), -1)
        ux = 54 + int(2 * np.sin(2 * np.pi * u * 2))
        # umbrella canopy
        cv2.ellipse(im, (ux, 70), (30, 18), 0, 180, 360, (60, 60, 230), -1)
        for k in range(-2, 3):
            cv2.line(im, (ux, 52), (ux + k * 14, 70), (40, 40, 160), 1)
        cv2.line(im, (ux, 70), (ux, 114), (60, 50, 50), 2)
        # rain under umbrella only, falling streaks looping
        for j in range(14):
            x = ux - 22 + (j * 37) % 44
            ph = (u * 3 + j * 0.173) % 1.0
            y = 74 + int(ph * 46)
            cv2.line(im, (x, y), (x, y + 4), (230, 130, 60), 1)
        # small cloud at canopy underside
        for dx in (-8, 0, 8):
            cv2.circle(im, (ux + dx, 76), 5, (150, 150, 165), -1)
        # person: head + body
        cv2.rectangle(im, (ux - 6, 114), (ux + 6, 126), (190, 120, 60), -1)
        cv2.circle(im, (ux, 110), 5, (190, 215, 250), -1)
        cv2.circle(im, (ux - 2, 110), 1, (30, 20, 20), -1); cv2.circle(im, (ux + 2, 110), 1, (30, 20, 20), -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE UMBRELLA THAT", "ONLY RAINS INSIDE"), root=220.0, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
