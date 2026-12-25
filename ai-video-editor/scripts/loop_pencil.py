"""LOOP (pixel art 'the pencil that lost its point', Pixel Nudge): pencil draws a line, point snaps, sharpener fixes it, repeat. python3 scripts/loop_pencil.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        c = (t % T) / T  # 0..1
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        paper_y = 100
        cv2.rectangle(im, (12, paper_y), (96, 124), (235, 235, 240), -1)
        # phases: 0-.4 draw line (point ok), .4-.5 snap + sad, .5-.9 sharpen, .9-1 reset
        px = 18
        if c < 0.4:
            g = c / 0.4
            px = 18 + 60 * g
            line_to = px
        elif c < 0.9:
            line_to = 78
        else:
            line_to = 78 * (1 - (c - 0.9) / 0.1) + 18 * ((c - 0.9) / 0.1)
        line_to = 78 if 0.4 <= c < 0.9 else line_to
        if c >= 0.9:
            line_to = 78 - 60 * ((c - 0.9) / 0.1)
        cv2.line(im, (18, 112), (int(line_to), 112), (60, 60, 60), 2)
        # pencil tip position
        tipx = int(line_to) if c < 0.4 or c >= 0.9 else 78
        snap = 0.4 <= c < 0.5
        sharp = 0.5 <= c < 0.9
        # pencil body slanted: tip at (tipx, 110), body up-right
        L = 40
        tip = (tipx, 110)
        body_end = (tipx + 22, 110 - 34)
        pt_len = 0.0 if (snap or (0.5 <= c < 0.62)) else 1.0
        if c >= 0.9:
            pt_len = 1.0
        import math
        ang = math.atan2(-34, 22)
        def pt(f):
            return (int(tip[0] + (body_end[0] - tip[0]) * f), int(tip[1] + (body_end[1] - tip[1]) * f))
        if sharp and c >= 0.62:
            pt_len = min(1.0, (c - 0.62) / 0.2)
        base_f = 0.2
        # wood + lead
        cv2.line(im, pt(base_f), body_end, (60, 200, 250), 8)
        cv2.line(im, pt(base_f), pt(base_f + 0.0), (60, 200, 250), 8)
        cv2.line(im, pt(0.97), body_end, (130, 130, 230), 8)
        if pt_len > 0.05:
            cv2.line(im, pt(0.05 + base_f * (1 - pt_len)), pt(base_f), (150, 200, 235), 5)
            cv2.circle(im, pt(0.05 + base_f * (1 - pt_len)), 1, (50, 50, 60), -1)
        # snapped tip flies
        if snap:
            g = (c - 0.4) / 0.1
            cv2.circle(im, (int(tip[0] + 8 * g), int(100 - 14 * g * (1 - g) * 4 + 10 * g)), 2, (50, 50, 60), -1)
        # sad face on pencil
        fx, fy = pt(0.6)
        cv2.circle(im, (fx - 1, fy - 1), 1, (30, 20, 20), -1)
        cv2.circle(im, (fx + 3, fy - 1), 1, (30, 20, 20), -1)
        cv2.line(im, (fx, fy + 3), (fx + 2, fy + 3 if not snap else fy + 2), (30, 20, 20), 1)
        # sharpener on the right appears while sharpening
        if sharp:
            cv2.rectangle(im, (88, 70), (104, 86), (200, 120, 60), -1)
            cv2.circle(im, (92, 78), 2, (20, 20, 20), -1)
            if int(c * 40) % 2:
                cv2.circle(im, (96, 66), 1, (150, 200, 235), -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE PENCIL THAT", "LOST ITS POINT"), root=233.0, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
