"""LOOP (pixel art 'a rainbow that won't bend', Wonky Row): a stiff rainbow bar tries to arch, strains, springs flat again. python3 scripts/loop_rainbow.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 60, 230), (60, 150, 250), (60, 220, 250), (110, 220, 90), (230, 150, 50), (200, 80, 200)]


def make(T):
    def fn(t):
        u = (t % T) / T
        bend = 0.5 * (1 - np.cos(2 * np.pi * u))  # 0 -> 1 -> 0
        bend = min(1.0, bend * 1.0) * 0.35  # only tries a little, never gets there
        shake = np.sin(u * 2 * np.pi * 14) * 0.5 * bend * 2
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        # clouds as the ends
        for xe in (10, 98):
            cv2.circle(im, (xe, 112), 8, (245, 245, 250), -1); cv2.circle(im, (xe + (6 if xe < 50 else -6), 114), 7, (245, 245, 250), -1)
        for k, col in enumerate(COLS):
            pts = []
            for x in range(14, 95):
                v = (x - 54) / 40.0
                y = 100 + k * 4 - 14 * bend * (1 - v * v) + shake * np.sin(x * 0.4)
                pts.append((x, int(y)))
            cv2.polylines(im, [np.array(pts, np.int32)], False, col, 4)
        # worried face in the middle
        fy = int(100 + 10 - 14 * bend)
        cv2.circle(im, (47, fy), 2, (255, 255, 255), -1); cv2.circle(im, (61, fy), 2, (255, 255, 255), -1)
        cv2.circle(im, (47, fy), 1, (20, 20, 20), -1); cv2.circle(im, (61, fy), 1, (20, 20, 20), -1)
        cv2.line(im, (50, fy + 5), (58, fy + 5), (20, 20, 20), 1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("A RAINBOW", "THAT WON'T BEND"), root=261.6, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
