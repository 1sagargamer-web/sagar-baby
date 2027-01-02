"""LOOP (pixel art 'the pink brush that only paints clouds', Rossnator): brush paints a tree, a house, a sun; each becomes a cloud. python3 scripts/loop_brush.py <out> [--seconds 12]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def cloud(im, cx, cy, col):
    for dx, dy, r in ((-8, 1, 6), (0, -3, 8), (8, 1, 6), (0, 3, 6)):
        cv2.circle(im, (cx + dx, cy + dy), r, col, -1)


def make(T):
    def fn(t):
        u = (t % T) / T
        k = int(u * 3); c = u * 3 - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cv2.rectangle(im, (6, 56), (LW - 6, 124), (235, 235, 240), -1)
        cx, cy = 54, 92
        ghost = (205, 205, 215)
        if k == 0:
            cv2.rectangle(im, (cx - 2, cy + 6), (cx + 2, cy + 20), ghost, 1); cv2.circle(im, (cx, cy - 4), 12, ghost, 1)
        elif k == 1:
            cv2.rectangle(im, (cx - 12, cy), (cx + 12, cy + 18), ghost, 1); cv2.fillPoly(im, [np.array([(cx - 14, cy), (cx + 14, cy), (cx, cy - 14)], np.int32)], ghost)
        else:
            cv2.circle(im, (cx, cy), 10, ghost, 1)
        base = im.copy()
        d = min(1.0, c / 0.7)
        col = (200, 120, 240)
        if d > 0:
            rr = int(1 + 1 * d)
            cloud_im = im.copy()
            # cloud grows from brush stroke
            cv2.ellipse(im, (cx, cy), (int(16 * d), int(10 * d)), 0, 0, 360, col, -1)
            if d > 0.3:
                cloud(im, cx, cy, col)
                im = cv2.addWeighted(im, min(1.0, (d - 0.3) / 0.4), cloud_im, 1 - min(1.0, (d - 0.3) / 0.4), 0)
        # brush
        bx, by = cx + 14, cy - 10
        cv2.line(im, (bx, by), (bx + 10, by - 22), (120, 80, 50), 3)
        cv2.circle(im, (bx, by), 3, col, -1)
        cv2.circle(im, (bx + 9, by - 24), 1, (30, 20, 20), -1)
        if c > 0.88:
            f = (c - 0.88) / 0.12
            im = cv2.addWeighted(base, f, im, 1 - f, 0)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE PINK BRUSH THAT", "ONLY PAINTS CLOUDS"), root=261.6, scale=(0, 2, 4, 7, 9), ping_every=4.0, snap=a.snap)
