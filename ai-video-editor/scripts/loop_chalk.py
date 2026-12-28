"""LOOP (pixel art 'the chalk that can only draw circles', Pixel Deskmates): chalk tries a square/star/triangle but draws a circle every time. python3 scripts/loop_chalk.py <out> [--seconds 12]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        u = (t % T) / T
        k = int(u * 3); c = u * 3 - k  # 3 attempts
        im = np.full((LH, LW, 3), (40, 55, 45), np.uint8)  # blackboard
        cv2.rectangle(im, (0, 126), (LW, LH), (60, 45, 35), -1)
        cv2.rectangle(im, (4, 60), (LW - 4, 124), (70, 95, 75), 2)
        cx, cy, r = 54, 92, 18
        # shape wanted shown as faint ghost, thought bubble at top
        ghost = (95, 120, 100)
        if k == 0:
            cv2.rectangle(im, (cx - 14, 20), (cx + 14, 48), ghost, 1)
        elif k == 1:
            cv2.fillPoly(im, [np.array([(cx, 18), (cx - 16, 48), (cx + 16, 48)], np.int32)], ghost)
        else:
            cv2.polylines(im, [np.array([(cx, 18), (cx + 6, 34), (cx + 18, 34), (cx + 8, 42), (cx + 12, 54), (cx, 46), (cx - 12, 54), (cx - 8, 42), (cx - 18, 34), (cx - 6, 34)], np.int32)], True, ghost, 1)
        base = im.copy()
        d = min(1.0, c / 0.7)
        ang = 2 * np.pi * d
        n = int(60 * d)
        for j in range(n):
            a = 2 * np.pi * j / 60
            cv2.circle(im, (int(cx + r * np.cos(a)), int(cy + r * np.sin(a))), 1, (245, 245, 250), -1)
        # chalk
        a = ang
        px, py = int(cx + r * np.cos(a)), int(cy + r * np.sin(a))
        cv2.line(im, (px, py), (px + 10, py - 18), (250, 250, 255), 4)
        cv2.circle(im, (px + 10, py - 20), 1, (30, 20, 20), -1)
        # fade circle out at the very end of each attempt (so the next attempt starts clean)
        if c > 0.85:
            f = (c - 0.85) / 0.15
            im = cv2.addWeighted(base, f, im, 1 - f, 0)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE CHALK THAT CAN", "ONLY DRAW CIRCLES"), root=233.0, scale=(0, 2, 4, 7, 9), ping_every=4.0, snap=a.snap)
