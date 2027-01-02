"""LOOP (pixel art '5 alarm clocks vs 6:59 AM', PixelWink): 5 alarm clocks wait, clock hand ticks to 7:00, all ring and shake, sleeper sleeps on, repeat. python3 scripts/loop_alarm.py <out> [--seconds 8]"""
from loop_common import *  # noqa

LW, LH, S = 108, 192, 10


def make(T):
    def fn(t):
        u = (t % T) / T
        im = np.full((LH, LW, 3), (36, 28, 44), np.uint8)
        cv2.rectangle(im, (0, 126), (LW, LH), (55, 45, 65), -1)
        ring = 0.55 < u < 0.9
        # bed with sleeper
        cv2.rectangle(im, (10, 104), (98, 126), (110, 90, 70), -1)
        cv2.rectangle(im, (14, 98), (94, 108), (230, 230, 240), -1)
        cv2.circle(im, (22, 98), 6, (190, 215, 250), -1)
        zz = int(u * 20) % 3
        cv2.putText(im, "z" * (zz + 1), (30, 90), cv2.FONT_HERSHEY_PLAIN, 0.9, (200, 200, 255), 1)
        # 5 clocks on a shelf
        for i in range(5):
            cx = 14 + i * 20; cy = 52
            sh = int(2 * np.sin(u * 200 + i)) if ring else 0
            cv2.circle(im, (cx + sh, cy), 8, (230, 230, 240), -1)
            cv2.circle(im, (cx + sh - 7, cy - 8), 3, (60, 200, 250), -1)
            cv2.circle(im, (cx + sh + 7, cy - 8), 3, (60, 200, 250), -1)
            # minute hand from 6:59 to 7:00 over u in 0..0.55
            f = min(1.0, u / 0.55)
            ang = np.radians(-90 + 360 * (59 / 60) + 6 * f)  # hand near 12
            cv2.line(im, (cx + sh, cy), (cx + sh + int(6 * np.cos(ang)), cy + int(6 * np.sin(ang))), (30, 20, 20), 1)
            cv2.line(im, (cx + sh, cy), (cx + sh - 3, cy + 1), (30, 20, 20), 1)
            # eyes
            cv2.circle(im, (cx + sh - 3, cy - 2), 1, (30, 20, 20), -1); cv2.circle(im, (cx + sh + 3, cy - 2), 1, (30, 20, 20), -1)
            if ring:
                cv2.putText(im, "!", (cx + sh - 2, cy - 14), cv2.FONT_HERSHEY_PLAIN, 0.9, (80, 80, 255), 1)
        cv2.rectangle(im, (4, 62), (LW - 4, 66), (110, 90, 70), -1)
        return cv2.resize(im, (W, LH * S), interpolation=cv2.INTER_NEAREST)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("5 ALARM CLOCKS", "VS 6:59 AM"), root=233.0, scale=(0, 2, 4, 7, 9), ping_every=2.0, snap=a.snap)
