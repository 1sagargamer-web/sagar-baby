"""LOOP (pixel art 'one of these clouds is not a cloud', Peekabyte): 5 clouds drift by, one blinks and is a sheep. python3 scripts/loop_cloud.py <out> [--seconds 10]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def cloud(im, cx, cy, sheep):
    col = (245, 245, 250)
    for dx, dy, r in ((-8, 1, 6), (0, -3, 8), (8, 1, 6), (0, 3, 6)):
        cv2.circle(im, (cx + dx, cy + dy), r, col, -1)
    cv2.circle(im, (cx - 3, cy), 1, (30, 20, 30), -1); cv2.circle(im, (cx + 3, cy), 1, (30, 20, 30), -1)
    if sheep:
        cv2.rectangle(im, (cx - 6, cy + 8), (cx - 4, cy + 14), (60, 50, 60), -1)
        cv2.rectangle(im, (cx + 4, cy + 8), (cx + 6, cy + 14), (60, 50, 60), -1)
        cv2.rectangle(im, (cx - 4, cy - 2), (cx + 4, cy + 4), (60, 50, 60), -1)
        cv2.circle(im, (cx - 2, cy), 1, (255, 255, 255), -1); cv2.circle(im, (cx + 2, cy), 1, (255, 255, 255), -1)


def make(T):
    def fn(t):
        u = (t % T) / T
        im = np.full((LH, LW, 3), (200, 150, 90), np.uint8)
        im[:, :] = (np.linspace(230, 170, LH)[:, None, None] * np.array([[[1.0, 0.75, 0.45]]])).astype(np.uint8)
        n = 5; sp = LW / n * 1.3
        total = n * sp
        for i in range(n):
            x = (i * sp + u * total) % total - sp * 0.5
            y = 70 + (8 if i % 2 else 0)
            cloud(im, int(x), y, i == 3)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("ONE OF THESE CLOUDS", "IS NOT A CLOUD"), root=220.0, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
