"""LOOP (pixel art 'nobody takes the rainbow stairs', DotYay): little people stream past rainbow stairs, each stair sags sadly; the last one finally climbs. python3 scripts/loop_stairs.py <out> [--seconds 10]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10
COLS = [(60, 60, 230), (60, 150, 250), (60, 220, 250), (110, 220, 90), (230, 150, 50), (200, 80, 200)]
PCOLS = [(230, 150, 60), (120, 200, 120), (180, 120, 230), (90, 190, 240)]


def make(T):
    def fn(t):
        u = (t % T) / T
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        # stairs in the middle, 6 steps rising left to right
        for i, col in enumerate(COLS):
            x = 18 + i * 12
            h = 6 + i * 6
            sag = int(1.5 * np.sin(u * 2 * np.pi * 6 + i))
            cv2.rectangle(im, (x, 124 - h + sag), (x + 12, 124), col, -1)
        # sad stairs: tiny eyes on the top step
        cv2.circle(im, (18 + 5 * 12 + 4, 124 - 36 - 5), 1, (255, 255, 255), -1)
        cv2.circle(im, (18 + 5 * 12 + 8, 124 - 36 - 5), 1, (255, 255, 255), -1)
        # people walk left to right along the floor BEHIND stairs? in front, on the ground line; 4 people
        n = 4
        for k in range(n):
            ph = (u * 1.0 + k / n) % 1.0
            x = -8 + ph * (LW + 16)
            bob = int(1.2 * abs(np.sin(ph * 40)))
            y = 126 - 12 - bob
            cv2.rectangle(im, (int(x), y), (int(x) + 7, y + 10), PCOLS[k % 4], -1)
            cv2.circle(im, (int(x) + 3, y - 3), 3, (190, 215, 250), -1)
            # they look at the elevator sign on the right, not the stairs
            cv2.circle(im, (int(x) + 4, y - 3), 1, (30, 20, 20), -1)
        # elevator sign far right
        cv2.rectangle(im, (94, 96), (104, 126), (110, 110, 130), -1)
        cv2.rectangle(im, (96, 100), (102, 108), (60, 220, 250), -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("NOBODY TAKES", "THE RAINBOW STAIRS"), root=220.0, scale=(0, 2, 4, 7, 9), ping_every=2.5, snap=a.snap)
