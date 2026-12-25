"""LOOP (pixel art 'the highlighters each have a colour except one', Pixel Pals): 5 highlighters mark a stripe each, the 4th stays blank, bounces. python3 scripts/loop_hl.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 200, 250), (110, 220, 90), (230, 150, 50), None, (200, 80, 220)]


def make(T):
    def fn(t):
        n = 5
        step = (t % T) / T * n
        k = int(step)
        c = step - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cv2.rectangle(im, (6, 100), (102, 124), (235, 235, 240), -1)
        w = 14
        x0 = 8 + (LW - 16 - n * w) // 2
        for i in range(n):
            col = COLS[i]
            x = x0 + i * (w + 4)
            lift = 0
            if i == k:
                lift = int(14 * np.sin(np.pi * min(1, c / 0.6))) if c < 0.6 else 0
            body = col if col is not None else (225, 225, 230)
            top = 40 - lift
            cv2.rectangle(im, (x, top), (x + w, 96 - lift), body, -1)
            cv2.rectangle(im, (x, 96 - lift), (x + w, 100 - lift), (230, 230, 235), -1)
            cv2.rectangle(im, (x + 3, 100 - lift), (x + w - 3, 104 - lift), body if col else (200, 200, 205), -1)
            cv2.rectangle(im, (x, top - 6), (x + w, top), (70, 70, 80), -1)
            # eyes
            ey = top + 14
            cv2.circle(im, (x + 4, ey), 2, (255, 255, 255), -1)
            cv2.circle(im, (x + 10, ey), 2, (255, 255, 255), -1)
            cv2.circle(im, (x + 4, ey), 1, (20, 20, 20), -1)
            cv2.circle(im, (x + 10, ey), 1, (20, 20, 20), -1)
            if col is None:
                cv2.line(im, (x + 3, ey + 8), (x + 11, ey + 6), (60, 60, 70), 1)  # frown-ish
            # stripe on paper after played
            played = (i < k) or (i == k and c > 0.6)
            if played and col is not None:
                cv2.rectangle(im, (x + 3, 112), (x + w - 3, 122), col, -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("EACH HIGHLIGHTER HAS A", "COLOUR EXCEPT ONE"), root=261.6, scale=(0, 2, 4, 7, 9), ping_every=1.6, snap=a.snap)
