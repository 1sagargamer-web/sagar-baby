"""LOOP: colour tiles spin in, fit perfectly, then leave in a wave; endless. python3 scripts/loop_slide.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

NX, NY = 5, 7
TS = 190
GAP = 14
PAL = [tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)[::-1]) for h, s, v in ((0.55, 0.6, 1.0), (0.93, 0.55, 1.0), (0.12, 0.65, 1.0), (0.72, 0.5, 0.95), (0.38, 0.55, 0.9))]


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def make(T):
    cx0 = W / 2 - (NX - 1) / 2 * (TS + GAP)
    cy0 = 700 - (NY - 1) / 2 * (TS + GAP)

    def fn(t):
        img = np.full((H, W, 3), (16, 12, 14), np.uint8)
        for j in range(NY):
            for i in range(NX):
                ph = 0.2 * (i + j) / (NX + NY - 2)
                v = (t / T - ph) % 1.0
                if v < 0.3:
                    a = ease(v / 0.3)
                    s, rot, dy, al = 0.3 + 0.7 * a, (1 - a) * 1.57, -(1 - a) * 260, a
                elif v < 0.8:
                    s, rot, dy, al = 1.0, 0.0, 0.0, 1.0
                else:
                    a = ease((v - 0.8) / 0.2)
                    s, rot, dy, al = 1.0 - 0.7 * a, a * 1.57, a * 260, 1 - a
                if al < 0.02:
                    continue
                cx, cy = cx0 + i * (TS + GAP), cy0 + j * (TS + GAP) + dy
                h = TS * s / 2
                pts = np.array([(cx + h * (x * np.cos(rot) - y * np.sin(rot)), cy + h * (x * np.sin(rot) + y * np.cos(rot))) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], np.int32)
                col = PAL[(i * 2 + j * 3) % 5]
                lay = img.copy()
                cv2.fillPoly(lay, [pts], col, cv2.LINE_AA)
                cv2.polylines(lay, [pts], True, tuple(int(c * 0.6) for c in col), 4, cv2.LINE_AA)
                img = cv2.addWeighted(lay, al, img, 1 - al, 0)
        return bloom(img, 0.15)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("EVERY TILE FITS", "PERFECTLY. EVERY TIME."), root=196.0, scale=(0, 2, 4, 7, 9), snap=a.snap)
