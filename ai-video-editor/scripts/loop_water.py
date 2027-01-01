"""LOOP (pixel art 'who drank blue's water', Fixel): 5 cups, blue's is empty, spotlight checks each, green burps a bubble. python3 scripts/loop_water.py <out> [--seconds 10]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 60, 230), (110, 220, 90), (230, 150, 50), (60, 220, 250), (200, 80, 200)]  # red, green, blue, yellow, purple


def make(T):
    def fn(t):
        n = 5
        step = (t % T) / T * n
        k = int(step); c = step - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cv2.rectangle(im, (0, 120), (LW, 126), (110, 90, 70), -1)
        w = 14
        x0 = (LW - n * (w + 4)) // 2 + 2
        for i in range(n):
            x = x0 + i * (w + 4)
            col = COLS[i]
            empty = (i == 2)
            wig = int(np.sin(c * 40)) if i == k and c < 0.5 else 0
            cv2.rectangle(im, (x + wig, 86), (x + w + wig, 120), (225, 225, 235), -1)
            cv2.rectangle(im, (x + 2 + wig, 88), (x + w - 2 + wig, 118), (60, 50, 65), -1)
            lvl = 0 if empty else 22
            if lvl:
                cv2.rectangle(im, (x + 2 + wig, 118 - lvl), (x + w - 2 + wig, 118), col, -1)
            else:
                cv2.circle(im, (x + 7 + wig, 117), 1, col, -1)
            # eyes
            ey = 98
            cv2.circle(im, (x + 4 + wig, ey), 2, (255, 255, 255), -1); cv2.circle(im, (x + 10 + wig, ey), 2, (255, 255, 255), -1)
            look = 1 if i == k else 0
            cv2.circle(im, (x + 4 + wig + look, ey), 1, (20, 20, 20), -1); cv2.circle(im, (x + 10 + wig + look, ey), 1, (20, 20, 20), -1)
            if empty:
                cv2.line(im, (x + 3, 106), (x + 11, 108), (230, 150, 50), 1)
        # spotlight beam on current suspect
        f2 = max(0.0, (c - 0.75) / 0.25); f2 = f2 * f2 * (3 - 2 * f2)
        sx = (x0 + k * (w + 4) + w // 2) * (1 - f2) + (x0 + ((k + 1) % n) * (w + 4) + w // 2) * f2
        sx = int(sx)
        ov = im.copy()
        cv2.fillPoly(ov, [np.array([(sx - 4, 30), (sx + 4, 30), (sx + 14, 120), (sx - 14, 120)], np.int32)], (220, 240, 255))
        im = cv2.addWeighted(ov, 0.18, im, 0.82, 0)
        # green (i=1) burps a blue bubble when spotlit
        if k == 1 and c > 0.3:
            f = (c - 0.3) / 0.7
            bx = x0 + 1 * (w + 4) + 7
            cv2.circle(im, (bx, 82 - int(10 * f)), 3, (230, 150, 50), -1)
            cv2.putText(im, "BURP", (bx - 8, 72 - int(10 * f)), cv2.FONT_HERSHEY_PLAIN, 0.8, (255, 255, 255), 1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("WHO DRANK", "BLUE'S WATER?"), root=261.6, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
