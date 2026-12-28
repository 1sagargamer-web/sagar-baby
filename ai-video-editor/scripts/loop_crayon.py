"""LOOP (pixel art 'green called in sick', Odd Crayon Out): crayon box roll-call, green's slot is empty and a sick crayon sneezes in bed. python3 scripts/loop_crayon.py <out> [--seconds 10]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 60, 230), (60, 150, 250), (60, 220, 250), None, (230, 150, 50), (200, 80, 200)]


def make(T):
    def fn(t):
        n = 6
        step = (t % T) / T * n
        k = int(step); c = step - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        w = 12
        x0 = (LW - n * (w + 2)) // 2 + 1
        for i in range(n):
            x = x0 + i * (w + 2)
            col = COLS[i]
            if col is None:
                # empty slot with tiny 'sick' crayon in bed below
                cv2.rectangle(im, (x, 70), (x + w, 100), (50, 42, 60), -1)
                continue
            lift = int(8 * np.sin(np.pi * min(1, c / 0.5))) if (i == k and c < 0.5) else 0
            cv2.rectangle(im, (x, 70 - lift), (x + w, 100 - lift), col, -1)
            cv2.fillPoly(im, [np.array([(x, 70 - lift), (x + w, 70 - lift), (x + w // 2, 60 - lift)], np.int32)], col)
            cv2.circle(im, (x + 4, 84 - lift), 1, (255, 255, 255), -1); cv2.circle(im, (x + 9, 84 - lift), 1, (255, 255, 255), -1)
            if i == k and 0.1 < c < 0.7:
                cv2.putText(im, "HERE", (x - 6, 54 - lift), cv2.FONT_HERSHEY_PLAIN, 0.8, (255, 255, 255), 1)
        # bed with green crayon at bottom
        gx = x0 + 3 * (w + 2)
        cv2.rectangle(im, (20, 112), (88, 124), (230, 230, 240), -1)
        cv2.rectangle(im, (20, 108), (26, 124), (150, 110, 90), -1)
        cv2.rectangle(im, (30, 108), (76, 118), (110, 220, 90), -1)
        cv2.circle(im, (82, 112), 1, (30, 20, 20), -1)
        if k == 3 and c > 0.2:
            cv2.putText(im, "ACHOO", (40, 100), cv2.FONT_HERSHEY_PLAIN, 0.8, (120, 230, 100), 1)
        elif k != 3:
            pass
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("GREEN CALLED", "IN SICK"), root=246.9, scale=(0, 2, 4, 7, 9), ping_every=1.6, snap=a.snap)
