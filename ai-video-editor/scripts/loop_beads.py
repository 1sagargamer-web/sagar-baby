"""LOOP (top format: Marble Run Samurai 'reverse beads motion'): glossy beads on a 3D knot swing forward, reverse, forward. python3 scripts/loop_beads.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

N = 70


def curve(th, rot):
    x = np.sin(2 * th + 0.4) * 0.9 + 0.35 * np.sin(th)
    y = np.cos(3 * th) * 0.55
    z = np.sin(3 * th + 1.1) * 0.8 + np.cos(th) * 0.3
    c, s = np.cos(rot), np.sin(rot)
    return x * c + z * s, y, -x * s + z * c


def make(T):
    cx, cy = W // 2, 700
    cols = [tuple(int(v * 255) for v in colorsys.hsv_to_rgb(i / N, 0.55, 1.0)[::-1]) for i in range(N)]

    def fn(t):
        ph = 2 * np.pi * t / T
        img = np.full((H, W, 3), (13, 10, 14), np.uint8)
        pts = []
        for i in range(N):
            th = 2 * np.pi * i / N + 0.9 * np.sin(ph) + ph  # swings forward, reverses, plus one full lap per loop
            x, y, z = curve(th, 0.5 * np.sin(ph))
            pts.append((z, x, y, i))
        pts.sort()
        for z, x, y, i in pts:
            sc = 1.0 / (1.8 - 0.55 * z)
            px, py = cx + x * 540 * sc, cy + y * 620 * sc
            r = 44 * sc * 1.4
            col = np.array(cols[i], np.float32)
            sh = 0.55 + 0.35 * (z + 1) / 2
            cv2.circle(img, (int(px + r * 0.15), int(py + r * 0.4)), int(r), (4, 3, 5), -1, cv2.LINE_AA)
            cv2.circle(img, (int(px), int(py)), int(r), tuple(int(v * sh * 0.55) for v in col), -1, cv2.LINE_AA)
            cv2.circle(img, (int(px - r * 0.07), int(py - r * 0.08)), int(r * 0.88), tuple(int(min(255, v * sh)) for v in col), -1, cv2.LINE_AA)
            cv2.circle(img, (int(px - r * 0.34), int(py - r * 0.38)), max(1, int(r * 0.22)), (255, 255, 255), -1, cv2.LINE_AA)
        return bloom(img, 0.2)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("BEADS GO FORWARD", "THEN BACKWARD"), root=146.8, scale=(0, 3, 5, 7, 10), snap=a.snap)
