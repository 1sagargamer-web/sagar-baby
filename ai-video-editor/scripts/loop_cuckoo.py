"""LOOP (pixel art 'this cuckoo clock only says moo', Tiny Pixel Trouble): clock door opens, cow pops out MOO, back in, 3 times. python3 scripts/loop_cuckoo.py <out> [--seconds 9]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        u = (t % T) / T
        c = (u * 3) % 1.0  # 3 cycles
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        cx = 54
        # clock house
        cv2.fillPoly(im, [np.array([(cx - 28, 56), (cx + 28, 56), (cx, 30)], np.int32)], (60, 90, 170))
        cv2.rectangle(im, (cx - 24, 56), (cx + 24, 120), (80, 120, 200), -1)
        cv2.rectangle(im, (cx - 24, 118), (cx + 24, 124), (50, 80, 140), -1)
        # door
        cv2.rectangle(im, (cx - 8, 60), (cx + 8, 76), (30, 20, 25), -1)
        o = np.sin(np.pi * min(1, max(0, (c - 0.1) / 0.6)))  # 0..1..0
        if o > 0.05:
            ext = int(14 * o)
            # cow head pops out
            cv2.rectangle(im, (cx - 6, 74 - ext), (cx + 6, 74), (245, 245, 250), -1)
            cv2.rectangle(im, (cx - 3, 70 - ext), (cx - 1, 72 - ext), (30, 20, 20), -1)
            cv2.rectangle(im, (cx + 1, 70 - ext), (cx + 3, 72 - ext), (30, 20, 20), -1)
            cv2.rectangle(im, (cx - 6, 74 - ext), (cx - 2, 77 - ext), (150, 130, 220), -1)
            cv2.rectangle(im, (cx - 8, 66 - ext), (cx - 6, 69 - ext), (230, 230, 240), -1)
            cv2.rectangle(im, (cx + 6, 66 - ext), (cx + 8, 69 - ext), (230, 230, 240), -1)
            if o > 0.6:
                cv2.putText(im, "MOO", (cx + 10, 62 - ext), cv2.FONT_HERSHEY_PLAIN, 1.0, (255, 255, 255), 1)
        # clock face
        cv2.circle(im, (cx, 96), 14, (240, 240, 245), -1)
        ang = 2 * np.pi * u * 3 - np.pi / 2
        cv2.line(im, (cx, 96), (int(cx + 10 * np.cos(ang)), int(96 + 10 * np.sin(ang))), (30, 20, 20), 1)
        cv2.line(im, (cx, 96), (cx, 90), (30, 20, 20), 1)
        # pendulum
        pa = 0.35 * np.sin(2 * np.pi * u * 6)
        cv2.line(im, (cx, 110), (int(cx + 16 * np.sin(pa)), int(110 + 16 * np.cos(pa))), (190, 190, 205), 1)
        cv2.circle(im, (int(cx + 16 * np.sin(pa)), int(110 + 16 * np.cos(pa))), 3, (60, 200, 250), -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THIS CUCKOO CLOCK", "ONLY SAYS MOO"), root=220.0, scale=(0, 2, 4, 7, 9), ping_every=3.0, snap=a.snap)
