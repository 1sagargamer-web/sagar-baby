"""LOOP: infinite nested hexagons, alternate layers counter-rotate, zoom forever. python3 scripts/loop_hex.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

PW, PH = 540, 960
Q = 0.74
M = 4                      # layers passed per loop (multiple of the 4-colour cycle)
PAL = [tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, 0.65, v)[::-1]) for h, v in ((0.60, 0.95), (0.80, 0.85), (0.95, 0.95), (0.12, 0.95))]


def make(T):
    def fn(t):
        s = M * t / T
        img = np.zeros((PH, PW, 3), np.uint8)
        img[:] = (14, 8, 12)
        cx, cy = PW // 2, 470
        for k in range(-1, 34):
            r = 560 * Q ** (k - s)
            if r < 2:
                break
            ang = np.deg2rad(11.0) * (k - s) * (1 if True else 1)
            pts = np.array([(cx + r * np.cos(ang + i * np.pi / 3), cy + r * np.sin(ang + i * np.pi / 3)) for i in range(6)], np.int32)
            kk = k % 4
            col = PAL[kk]
            cv2.fillPoly(img, [pts], col, cv2.LINE_AA)
            cv2.polylines(img, [pts], True, (20, 10, 20), 2, cv2.LINE_AA)
        return img
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("INFINITE HEXAGONS", "CAN YOU FIND THE END?"), root=196.0, snap=a.snap)
