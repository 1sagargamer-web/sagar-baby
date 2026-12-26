"""LOOP (pixel art 'the piping bag that only makes squiggles', Wonky Bits): bag pipes 4 neat dots then a squiggle on a cake. python3 scripts/loop_bag.py <out> [--seconds 10]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        c = (t % T) / T
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cv2.rectangle(im, (10, 96), (98, 124), (245, 220, 235), -1)
        cv2.rectangle(im, (10, 96), (98, 100), (255, 240, 250), -1)
        pts = []
        base = im.copy()
        # 5 slots: dots at 0..3, squiggle at 4 (the 5th)
        for i in range(5):
            start = i / 5; d = min(1, max(0, (c - start) / 0.12))
            x = 20 + i * 16
            if d > 0:
                if i < 4:
                    cv2.circle(im, (x, 108), int(2 + 2 * d), (80, 90, 240), -1)
                else:
                    for j in range(int(12 * d)):
                        cv2.circle(im, (x - 4 + j * 2 // 1, int(108 + 6 * np.sin(j * 1.3))), 2, (80, 90, 240), -1)
        if c > 0.92:
            a = (c - 0.92) / 0.08
            im = cv2.addWeighted(base, a, im, 1 - a, 0)
        # bag follows current slot
        cur = min(4, int(c * 5))
        local = c * 5 - cur
        bx = 20 + cur * 16 + (6 if cur == 4 else 0)
        if c > 0.92:
            bx = int(bx + (20 - bx) * (c - 0.92) / 0.08)
        by = 60 - (6 if (local < 0.3 or c > 0.92) else 0)
        cv2.fillPoly(im, [np.array([(bx - 10, by - 30), (bx + 10, by - 30), (bx + 3, by), (bx - 3, by)], np.int32)], (245, 245, 250))
        cv2.rectangle(im, (bx - 3, by), (bx + 3, by + 6), (200, 200, 215), -1)
        ey = by - 18
        cv2.circle(im, (bx - 4, ey), 2, (255, 255, 255), -1); cv2.circle(im, (bx + 4, ey), 2, (255, 255, 255), -1)
        cv2.circle(im, (bx - 4, ey), 1, (20, 20, 20), -1); cv2.circle(im, (bx + 4, ey), 1, (20, 20, 20), -1)
        cv2.line(im, (bx - 3, ey + 6), (bx + 3, ey + 6), (30, 20, 20), 1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE PIPING BAG THAT", "ONLY MAKES SQUIGGLES"), root=246.9, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
