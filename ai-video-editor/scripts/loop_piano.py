"""LOOP (top format: pixel-art 'this piano key only says thunk', Fixel): a finger plays 8 keys, the 4th one only goes thunk. python3 scripts/loop_piano.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
NOTE = [(70, 70, 230), (60, 150, 250), (60, 220, 250), (120, 120, 120), (110, 220, 90), (230, 200, 60), (230, 100, 110), (200, 80, 220)]


def make(T):
    def fn(t):
        step = int(t // 1.0) % 8
        c = t % 1.0
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        kw = 12
        x0 = (LW - 8 * kw) // 2 + 0
        top = 70
        # note sparkle
        for i in range(8):
            x = x0 + i * kw
            pressed = (i == step) and c < 0.6
            dip = 3 if pressed else 0
            body = (235, 235, 240) if i != 3 else (110, 110, 125)
            if i == 3 and step == 3 and c < 0.9:
                body = (80, 80, 100)
            cv2.rectangle(im, (x + 1, top + dip), (x + kw - 1, top + 40), body, -1)
            cv2.rectangle(im, (x + 1, top + 36), (x + kw - 1, top + 40), (150, 150, 165), -1)
        cv2.rectangle(im, (x0 - 3, top - 8), (x0 + 8 * kw + 3, top), (70, 50, 90), -1)
        # finger above the active key
        fx = x0 + step * kw + kw // 2
        fy = top - 24 + (18 * (1 - abs(c - 0.15) / 0.15) if c < 0.3 else 0)
        if c < 0.3:
            fy = top - 30 + 26 * (c / 0.15) if c < 0.15 else top - 4 - 26 * ((c - 0.15) / 0.15)
        else:
            fy = top - 30
        cv2.rectangle(im, (int(fx - 3), int(fy - 22)), (int(fx + 3), int(fy)), (190, 215, 250), -1)
        cv2.rectangle(im, (int(fx - 4), int(fy - 36)), (int(fx + 4), int(fy - 22)), (60, 60, 200), -1)
        # note burst (colour) or thunk cloud
        if c < 0.7:
            col = NOTE[step]
            if step == 3:
                for k in range(3):
                    cv2.circle(im, (fx - 8 + k * 8, top - 52 - int(c * 20)), 3, (90, 90, 100), -1)
                cv2.putText(im, "x", (fx - 3, top - 64 - int(c * 20)), cv2.FONT_HERSHEY_PLAIN, 1.0, (140, 140, 160), 1)
            else:
                r = 3 + int(10 * c)
                cv2.circle(im, (fx, top - 52 - int(c * 18)), r, col, 1)
                cv2.circle(im, (fx, top - 52 - int(c * 18)), 2, col, -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THIS PIANO KEY", "ONLY SAYS THUNK"), root=261.6, scale=(0, 2, 4, 7, 9, 12), ping_every=1.0, snap=a.snap)
