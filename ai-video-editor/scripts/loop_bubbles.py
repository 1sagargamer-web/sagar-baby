"""LOOP: rings of bubbles inside rings of bubbles, endless zoom. python3 scripts/loop_bubbles.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

Q = 0.55
M = 4
NB = 10
PAL = [tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v)[::-1]) for h, s, v in ((0.52, 0.6, 1.0), (0.88, 0.55, 1.0), (0.1, 0.65, 1.0), (0.7, 0.5, 1.0))]


def make(T):
    cx, cy = W // 2, 760

    def fn(t):
        u = M * t / T
        img = np.full((H, W, 3), (14, 10, 12), np.uint8)
        for k in range(-2, 22):
            r = 640.0 * Q ** (k - u)
            if r < 4:
                break
            br = r * 0.29
            base = PAL[k % 4]
            ang0 = (k - u) * (np.pi / NB)
            for b in range(NB):
                a = ang0 + b * 2 * np.pi / NB
                x, y = cx + r * np.cos(a), cy + r * np.sin(a)
                if abs(x - cx) > 900 or abs(y - cy) > 1200:
                    continue
                c = (int(x), int(y))
                cv2.circle(img, c, int(br), tuple(int(v * 0.55) for v in base), -1, cv2.LINE_AA)
                cv2.circle(img, (int(x - br * 0.08), int(y - br * 0.08)), int(br * 0.86), base, -1, cv2.LINE_AA)
                cv2.circle(img, (int(x - br * 0.35), int(y - br * 0.38)), max(1, int(br * 0.18)), (255, 255, 255), -1, cv2.LINE_AA)
        return bloom(img, 0.2)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("BUBBLES INSIDE BUBBLES", "WHERE DOES IT END?"), root=174.6, scale=(0, 2, 4, 7, 9), snap=a.snap)
