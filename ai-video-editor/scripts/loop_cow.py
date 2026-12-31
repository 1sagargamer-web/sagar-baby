"""LOOP (pixel art 'the cow who could only quack', Pixel Tonk): cow opens mouth to moo, a duck QUACK comes out, cow is shocked, repeat 3x. python3 scripts/loop_cow.py <out> [--seconds 9]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        u = (t % T) / T
        c = (u * 3) % 1.0
        im = np.full((LH, LW, 3), (150, 200, 120), np.uint8)
        im[:70] = (235, 200, 140)
        cv2.rectangle(im, (0, 100), (LW, LH), (70, 150, 80), -1)
        cx, cy = 54, 96
        # body
        cv2.rectangle(im, (cx - 20, cy), (cx + 20, cy + 24), (245, 245, 250), -1)
        cv2.rectangle(im, (cx - 12, cy + 4), (cx - 4, cy + 12), (40, 30, 40), -1)
        cv2.rectangle(im, (cx + 6, cy + 10), (cx + 16, cy + 18), (40, 30, 40), -1)
        for lx in (-16, -6, 6, 14):
            cv2.rectangle(im, (cx + lx, cy + 24), (cx + lx + 4, cy + 34), (60, 50, 60), -1)
        # head
        hx, hy = cx, cy - 16
        cv2.rectangle(im, (hx - 12, hy - 10), (hx + 12, hy + 10), (245, 245, 250), -1)
        cv2.rectangle(im, (hx - 14, hy - 12), (hx - 10, hy - 6), (60, 50, 60), -1)
        cv2.rectangle(im, (hx + 10, hy - 12), (hx + 14, hy - 6), (60, 50, 60), -1)
        cv2.rectangle(im, (hx - 8, hy + 2), (hx + 8, hy + 10), (180, 160, 235), -1)
        mouth = np.sin(np.pi * min(1, max(0, (c - 0.15) / 0.5)))
        cv2.rectangle(im, (hx - 4, hy + 4), (hx + 4, hy + 4 + int(5 * mouth)), (40, 20, 40), -1)
        shock = c > 0.4 and c < 0.85
        ey = hy - 4
        for ex in (-6, 6):
            cv2.circle(im, (hx + ex, ey), 3 if shock else 2, (255, 255, 255), -1)
            cv2.circle(im, (hx + ex, ey), 1, (20, 20, 20), -1)
        if 0.3 < c < 0.8:
            f = (c - 0.3) / 0.5
            qx = hx + 12 + int(20 * f); qy = hy - 6 - int(8 * f)
            cv2.rectangle(im, (qx, qy), (qx + 6, qy + 5), (60, 220, 250), -1)
            cv2.rectangle(im, (qx + 6, qy + 2), (qx + 9, qy + 4), (60, 150, 250), -1)
            cv2.putText(im, "QUACK", (qx - 8, qy - 6), cv2.FONT_HERSHEY_PLAIN, 0.9, (255, 255, 255), 1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE COW WHO COULD", "ONLY QUACK"), root=196.0, scale=(0, 2, 4, 7, 9), ping_every=3.0, snap=a.snap)
