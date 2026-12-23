"""LOOP (top format: pixel-art 'jack-in-the-box won't stay closed', Bit Teardown): clown springs out, a glove pushes him back, lid slams, again. python3 scripts/loop_jack.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH = 108, 192
S = 10


def make(T):
    cyc = T / 2

    def fn(t):
        c = (t % cyc) / cyc * 4.0  # seconds-like 0..4 within a cycle
        im = np.full((LH, LW, 3), (28, 22, 36), np.uint8)
        cv2.rectangle(im, (0, 112), (LW, LH), (50, 40, 60), -1)
        shake = int(round(np.sin(c * 50) * 1.2)) if (c < 0.8 or c > 3.45) else 0
        bx = 54 + shake
        # clown spring length
        if c < 0.9:
            Lh, lid = 0.0, 0.0
        elif c < 2.6:
            tau = c - 0.9
            Lh = 44 * (1 - np.exp(-6 * tau) * np.cos(16 * tau)) * min(1.0, 1.0)
            lid = min(1.0, (c - 0.9) / 0.12)
        elif c < 3.0:
            Lh, lid = 44 * (1 - ease((c - 2.6) / 0.4)), 1.0
        elif c < 3.35:
            Lh, lid = 0.0, 1 - ease((c - 3.0) / 0.35) * 1.0
        else:
            Lh, lid = 0.0, 0.0
        top = 96
        # glove from the right when pushing
        gx = None
        if 2.4 < c < 3.1:
            g = ease((c - 2.4) / 0.25) if c < 2.7 else 1 - ease((c - 2.8) / 0.3)
            gx = int(100 - 38 * g)
        # clown (behind box front)
        if Lh > 1:
            hy = int(top - Lh - 10)
            n = 8
            for i in range(n):
                y0 = int(top - Lh * i / n)
                y1 = int(top - Lh * (i + 1) / n)
                x0, x1 = bx + (6 if i % 2 else -6), bx + (-6 if i % 2 else 6)
                cv2.line(im, (x0, y0), (x1, y1), (180, 180, 200), 2)
            cv2.circle(im, (bx, hy), 11, (190, 215, 250), -1)
            cv2.circle(im, (bx - 4, hy - 2), 2, (30, 20, 20), -1)
            cv2.circle(im, (bx + 4, hy - 2), 2, (30, 20, 20), -1)
            cv2.circle(im, (bx, hy + 3), 3, (60, 60, 230), -1)
            cv2.circle(im, (bx - 9, hy - 3), 3, (60, 120, 250), -1)
            cv2.circle(im, (bx + 9, hy - 3), 3, (60, 120, 250), -1)
            pts = np.array([(bx - 10, hy - 6), (bx + 10, hy - 6), (bx, hy - 22)], np.int32)
            cv2.fillPoly(im, [pts], (70, 70, 230))
            cv2.circle(im, (bx, hy - 23), 3, (255, 255, 255), -1)
        # box body
        cv2.rectangle(im, (bx - 26, top), (bx + 26, top + 40), (60, 60, 220), -1)
        for k in range(0, 52, 13):
            cv2.rectangle(im, (bx - 26 + k, top), (bx - 26 + k + 6, top + 40), (40, 200, 250), -1)
        cv2.rectangle(im, (bx - 26, top + 34), (bx + 26, top + 40), (40, 40, 160), -1)
        # lid hinged at the back (left side tilts open)
        ang = lid * 1.9
        lx, ly = bx - 26, top
        lw = 52
        p = [(lx, ly), (lx + lw * np.cos(ang), ly - lw * np.sin(ang)), (lx + lw * np.cos(ang), ly - lw * np.sin(ang) - 4), (lx, ly - 4)]
        cv2.fillPoly(im, [np.array(p, np.int32)], (40, 150, 240))
        if gx is not None:
            cv2.rectangle(im, (gx, top - 30), (gx + 16, top - 18), (250, 250, 250), -1)
            cv2.rectangle(im, (gx + 16, top - 27), (LW, top - 21), (250, 250, 250), -1)
        return cv2.resize(im, (W, int(LH * S)), interpolation=cv2.INTER_NEAREST)
    return fn


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("IT WON'T", "STAY CLOSED"), root=220.0, scale=(0, 3, 5, 7, 10), ping_every=0.5, snap=a.snap)
