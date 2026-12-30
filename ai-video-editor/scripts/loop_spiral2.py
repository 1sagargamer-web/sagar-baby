"""LOOP (pixel art 'the purple crayon that only draws spirals', The Sound Of Data): crayon draws a house, a sun, a tree... all become spirals. python3 scripts/loop_spiral2.py <out> [--seconds 12]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def spiral(im, cx, cy, turns, rmax, col, d):
    n = int(90 * d)
    for j in range(n):
        a = turns * 2 * np.pi * j / 90
        r = rmax * j / 90
        cv2.circle(im, (int(cx + r * np.cos(a)), int(cy + r * np.sin(a))), 1, col, -1)
    a = turns * 2 * np.pi * n / 90; r = rmax * n / 90
    return int(cx + r * np.cos(a)), int(cy + r * np.sin(a))


def make(T):
    def fn(t):
        u = (t % T) / T
        k = int(u * 3); c = u * 3 - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cv2.rectangle(im, (6, 56), (LW - 6, 124), (235, 235, 240), -1)
        col = (200, 70, 160)
        cx, cy = 54, 92
        # ghost target (what the crayon wanted)
        ghost = (205, 205, 215)
        if k == 0:   # house
            cv2.rectangle(im, (cx - 12, cy), (cx + 12, cy + 18), ghost, 1); cv2.fillPoly(im, [np.array([(cx - 14, cy), (cx + 14, cy), (cx, cy - 14)], np.int32)], ghost)
        elif k == 1:  # sun
            cv2.circle(im, (cx, cy), 12, ghost, 1)
            for a in range(0, 360, 45):
                cv2.line(im, (cx + int(15 * np.cos(np.radians(a))), cy + int(15 * np.sin(np.radians(a)))), (cx + int(20 * np.cos(np.radians(a))), cy + int(20 * np.sin(np.radians(a)))), ghost, 1)
        else:        # tree
            cv2.rectangle(im, (cx - 2, cy + 6), (cx + 2, cy + 20), ghost, 1); cv2.circle(im, (cx, cy - 4), 12, ghost, 1)
        base = im.copy()
        d = min(1.0, c / 0.75)
        ex, ey = spiral(im, cx, cy, 3, 20, col, d)
        cv2.line(im, (ex, ey), (ex + 6, ey - 18), col, 4)
        cv2.circle(im, (ex + 6, ey - 20), 1, (30, 20, 20), -1)
        if c > 0.88:
            f = (c - 0.88) / 0.12
            im = cv2.addWeighted(base, f, im, 1 - f, 0)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE PURPLE CRAYON THAT", "ONLY DRAWS SPIRALS"), root=261.6, scale=(0, 2, 4, 7, 9), ping_every=4.0, snap=a.snap)
