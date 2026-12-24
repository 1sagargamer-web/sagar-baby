"""LOOP (top format: pixel-art 'the paint bottle that always drips', Thimble Saga): worried bottle drips 4 colours into a pot, forever. python3 scripts/loop_drip.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 60, 230), (60, 200, 250), (230, 150, 50), (110, 220, 90)]  # BGR red, yellow, blue, green


def make(T):
    cyc = T / 4

    def fn(t):
        k = int(t // cyc) % 4
        c = (t % cyc) / cyc  # 0..1 within one drip
        col = COLS[k]
        pc = COLS[(k - 1) % 4]
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        # bottle (upside down, hanging), cap at the bottom
        bx = 54
        cv2.rectangle(im, (bx - 14, 6), (bx + 14, 46), (220, 220, 235), -1)
        cv2.rectangle(im, (bx - 14, 16), (bx + 14, 36), col, -1)  # paint label colour
        cv2.rectangle(im, (bx - 7, 46), (bx + 7, 56), (200, 200, 215), -1)
        cv2.rectangle(im, (bx - 4, 56), (bx + 4, 60), col, -1)
        # worried eyes follow the drop
        look = 1 if c > 0.35 else 0
        for ex in (-6, 6):
            cv2.circle(im, (bx + ex, 24), 4, (255, 255, 255), -1)
            cv2.circle(im, (bx + ex, 24 + look * 2), 2, (30, 20, 20), -1)
        cv2.line(im, (bx - 9, 17), (bx - 3, 19), (30, 20, 20), 1)
        cv2.line(im, (bx + 9, 17), (bx + 3, 19), (30, 20, 20), 1)
        cv2.line(im, (bx - 4, 33), (bx + 4, 33), (30, 20, 20), 1)
        # pot
        cv2.rectangle(im, (bx - 22, 104), (bx + 22, 126), (90, 90, 110), -1)
        cv2.rectangle(im, (bx - 22, 104), (bx + 22, 108), (130, 130, 150), -1)
        cv2.rectangle(im, (bx - 18, 108), (bx + 18, 112), pc, -1)  # previous colour in the pot
        # drop: swells, falls, splashes
        if c < 0.35:
            r = 1 + 5 * (c / 0.35)
            cv2.circle(im, (bx, int(61 + r)), int(r), col, -1)
            cv2.circle(im, (bx, int(61 + r)), int(r), col, -1)
        elif c < 0.75:
            g = (c - 0.35) / 0.4
            y = 66 + (102 - 66) * g * g
            cv2.circle(im, (bx, int(y)), 5, col, -1)
            cv2.rectangle(im, (bx - 1, int(y - 8 * g)), (bx + 1, int(y)), col, -1)
        else:
            g = (c - 0.75) / 0.25
            cv2.rectangle(im, (bx - 18, 108), (bx + 18, 112), col, -1)
            if g < 0.8:
                for dx, dy in ((-10, -1), (-5, -1.6), (5, -1.6), (10, -1)):
                    px, py = bx + dx * (0.6 + g), 102 + dy * 16 * g * (1 - g) * 4 * 0.6
                    cv2.circle(im, (int(px), int(py)), 2, col, -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE PAINT BOTTLE", "THAT ALWAYS DRIPS"), root=220.0, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
