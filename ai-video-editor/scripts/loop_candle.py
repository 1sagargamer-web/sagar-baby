"""LOOP (pixel art 'the candle that was afraid of fire', Embas Clips): candle's flame lights, candle shakes and blows it out, smoke, relights. python3 scripts/loop_candle.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        u = (t % T) / T
        c = (u * 2) % 1.0
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cx = 54
        lit = c < 0.55
        scared = 0.15 < c < 0.55
        sh = int(2 * np.sin(c * 80)) if scared else 0
        # glow
        if lit:
            cv2.circle(im, (cx + sh, 70), int(24 * min(1, c / 0.12)), (60, 60, 90), -1)
        cv2.rectangle(im, (cx - 10 + sh, 86), (cx + 10 + sh, 124), (240, 235, 245), -1)
        cv2.rectangle(im, (cx - 10 + sh, 86), (cx + 10 + sh, 90), (220, 215, 230), -1)
        cv2.line(im, (cx + sh, 86), (cx + sh, 78), (30, 20, 20), 1)
        if lit:
            fh = max(1, int((14 if not scared else 10) * min(1, c / 0.12)))
            cv2.fillPoly(im, [np.array([(cx - 5 + sh, 78), (cx + 5 + sh, 78), (cx + sh, 78 - fh)], np.int32)], (60, 150, 250))
            cv2.fillPoly(im, [np.array([(cx - 2 + sh, 78), (cx + 2 + sh, 78), (cx + sh, 78 - fh // 2)], np.int32)], (60, 230, 255))
        else:
            sm = (c - 0.55) / 0.45
            for j in range(4 if sm < 0.8 else 0):
                cv2.circle(im, (cx + int(3 * np.sin(sm * 6 + j)), 76 - int(sm * 30) - j * 5), 2 + j // 2, (150, 150, 165), -1)
        # face
        ey = 100
        for ex in (-4, 4):
            cv2.circle(im, (cx + ex + sh, ey), 3 if scared else 2, (255, 255, 255), -1)
            cv2.circle(im, (cx + ex + sh, ey), 1, (20, 20, 20), -1)
        if scared:
            cv2.rectangle(im, (cx - 2 + sh, 108), (cx + 2 + sh, 111), (40, 20, 40), -1)
        else:
            cv2.line(im, (cx - 3 + sh, 109), (cx + 3 + sh, 109), (40, 20, 40), 1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE CANDLE THAT WAS", "AFRAID OF FIRE"), root=233.0, scale=(0, 2, 4, 7, 9), ping_every=4.0, snap=a.snap)
