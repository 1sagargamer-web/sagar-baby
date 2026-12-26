"""LOOP (pixel art 'one of these sheep said BOO', The Bacon Guy): 5 sheep baa one by one, the 4th says BOO (ghost). python3 scripts/loop_sheep.py <out> [--seconds 10]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        n = 5
        step = (t % T) / T * n
        k = int(step); c = step - k
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 112), (LW, LH), (60, 110, 70), -1)
        w = 18
        x0 = (LW - n * w) // 2 + w // 2 - 1
        for i in range(n):
            cx = x0 + i * w
            hop = int(5 * np.sin(np.pi * min(1, c / 0.5))) if (i == k and c < 0.5) else 0
            cy = 100 - hop
            cv2.ellipse(im, (cx, cy), (8, 6), 0, 0, 360, (240, 240, 245), -1)
            cv2.rectangle(im, (cx - 6, cy + 4), (cx - 4, cy + 11), (60, 50, 60), -1)
            cv2.rectangle(im, (cx + 4, cy + 4), (cx + 6, cy + 11), (60, 50, 60), -1)
            cv2.rectangle(im, (cx - 4, cy - 5), (cx + 4, cy + 1), (60, 50, 60), -1)
            cv2.circle(im, (cx - 2, cy - 2), 1, (255, 255, 255), -1)
            cv2.circle(im, (cx + 2, cy - 2), 1, (255, 255, 255), -1)
            if i == k and 0.1 < c < 0.8:
                txt = "BOO" if i == 3 else "BAA"
                col = (230, 120, 255) if i == 3 else (250, 250, 250)
                cv2.putText(im, txt, (cx - 10, cy - 14 - int(c * 6)), cv2.FONT_HERSHEY_PLAIN, 0.9, col, 1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("ONE OF THESE SHEEP", "SAID BOO"), root=196.0, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
