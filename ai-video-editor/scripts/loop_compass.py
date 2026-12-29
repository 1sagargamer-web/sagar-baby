"""LOOP (pixel art 'the compass that only draws eggs', Pip & Bix): compass swings to draw a circle but ends with an egg shape; repeat with 3 colours. python3 scripts/loop_compass.py <out> [--seconds 12]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 60, 230), (60, 200, 250), (230, 150, 50)]


def make(T):
    def fn(t):
        u = (t % T) / T
        k = int(u * 3); c = u * 3 - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cv2.rectangle(im, (6, 60), (LW - 6, 124), (235, 235, 240), -1)
        cx, cy = 54, 96
        col = COLS[k]
        d = min(1.0, c / 0.75)
        n = int(70 * d)
        for j in range(n):
            a = 2 * np.pi * j / 70 - np.pi / 2
            r = 22 + 9 * np.sin(a / 2 + np.pi / 4) ** 2 * (1 if np.sin(a) < 0 else 0.2)
            rx = 22 * (1 + 0.0)
            ry = 22 * (1.25 if np.sin(a) < 0 else 0.95)
            cv2.circle(im, (int(cx + rx * np.cos(a)), int(cy + ry * np.sin(a))), 1, col, -1)
        a = 2 * np.pi * d - np.pi / 2
        ry = 22 * (1.25 if np.sin(a) < 0 else 0.95)
        px, py = int(cx + 22 * np.cos(a)), int(cy + ry * np.sin(a))
        # compass: pivot needle at centre, arm to pen
        cv2.line(im, (cx, cy), (cx, 30), (190, 190, 205), 2)
        cv2.line(im, (cx, 30), (px, py), (190, 190, 205), 2)
        cv2.circle(im, (cx, 28), 3, (60, 160, 250), -1)
        cv2.circle(im, (px, py), 2, col, -1)
        # worried eyes on the hinge
        cv2.circle(im, (cx - 2, 27), 1, (255, 255, 255), -1); cv2.circle(im, (cx + 2, 27), 1, (255, 255, 255), -1)
        if c > 0.9:
            f = (c - 0.9) / 0.1
            base = np.full_like(im, 0)
            clean = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
            cv2.rectangle(clean, (0, 126), (LW, LH), (55, 45, 65), -1)
            cv2.rectangle(clean, (6, 60), (LW - 6, 124), (235, 235, 240), -1)
            cv2.line(clean, (cx, cy), (cx, 30), (190, 190, 205), 2)
            cv2.line(clean, (cx, 30), (cx, cy - 22), (190, 190, 205), 2)
            cv2.circle(clean, (cx, 28), 3, (60, 160, 250), -1)
            im = cv2.addWeighted(clean, f, im, 1 - f, 0)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE COMPASS THAT", "ONLY DRAWS EGGS"), root=246.9, scale=(0, 2, 4, 7, 9), ping_every=4.0, snap=a.snap)
