"""LOOP: squares inside squares forever (each turned 45 degrees), endless zoom. python3 scripts/loop_squares.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

Q = 1 / np.sqrt(2)
M = 4
PAL = [tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)[::-1]) for h, s, v in ((0.58, 0.55, 1.0), (0.02, 0.6, 1.0), (0.14, 0.6, 1.0), (0.78, 0.5, 0.95))]


def make(T):
    cx, cy = W // 2, 760

    def fn(t):
        u = M * t / T
        img = np.full((H, W, 3), (14, 10, 12), np.uint8)
        for k in range(-3, 34):
            s = 1500.0 * Q ** (k - u)
            if s < 3:
                break
            ang = np.deg2rad(45.0) * (k - u) + np.deg2rad(45.0)
            pts = np.array([(cx + s / 2 * np.sqrt(2) * np.cos(ang + np.pi / 4 + i * np.pi / 2), cy + s / 2 * np.sqrt(2) * np.sin(ang + np.pi / 4 + i * np.pi / 2)) for i in range(4)], np.int32)
            cv2.fillPoly(img, [pts], PAL[k % 4], cv2.LINE_AA)
            cv2.polylines(img, [pts], True, (20, 12, 16), 3, cv2.LINE_AA)
        return bloom(img, 0.2)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("SQUARES INSIDE SQUARES", "HOW DEEP DOES IT GO?"), root=164.8, scale=(0, 3, 5, 8, 10), snap=a.snap)
