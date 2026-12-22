"""LOOP (top format: star that gets more and more points with every hit: Blendix3D / MrExplore). Points 5 -> 100 with a hit each step, then back. python3 scripts/loop_monster.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

STEPS = [5, 8, 12, 18, 26, 38, 54, 76, 100]


def make(T):
    cx, cy = W // 2, 700

    def star(n, R, r, rot):
        pts = []
        for i in range(2 * n):
            a = rot + i * np.pi / n
            rr = R if i % 2 == 0 else r
            pts.append((cx + rr * np.cos(a), cy + rr * np.sin(a)))
        return np.array(pts, np.int32)

    def fn(t):
        # ping-pong progress 0..1..0, whole cycle = T
        u = (1 - np.cos(2 * np.pi * t / T)) / 2
        pos = u * (len(STEPS) - 1)
        k = min(int(pos), len(STEPS) - 2)
        f = pos - k
        e = f * f * (3 - 2 * f)
        n = STEPS[k] if e < 0.5 else STEPS[k + 1]
        hit = np.exp(-((f - 0.5) ** 2) / 0.004)  # pulse at the moment points change
        img = np.full((H, W, 3), (12, 9, 14), np.uint8)
        sev = 0.35 + 0.65 * u  # spikes get sharper (more monster)
        hue = (0.62 - 0.62 * u) % 1.0
        col = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hue, 0.7, 1.0)[::-1])
        R = 470 * (1 + 0.06 * hit)
        r = R * (0.78 - 0.5 * sev * min(1, n / 40.0))
        rot = 0.6 * np.sin(2 * np.pi * t / T) + 2 * np.pi * t / T
        glow = np.zeros_like(img)
        cv2.fillPoly(glow, [star(n, R * 1.04, r * 0.96, rot)], col, cv2.LINE_AA)
        img = cv2.addWeighted(img, 1, cv2.GaussianBlur(glow, (0, 0), 30), 0.9, 0)
        cv2.fillPoly(img, [star(n, R, r, rot)], tuple(int(c * 0.8) for c in col), cv2.LINE_AA)
        cv2.fillPoly(img, [star(n, R * 0.8, r * 0.8, rot)], col, cv2.LINE_AA)
        cv2.circle(img, (cx, cy), int(r * 0.35), (255, 255, 255), -1, cv2.LINE_AA)
        # hit counter
        cv2.putText(img, f"{n} POINTS", (cx - 190, cy + 640), cv2.FONT_HERSHEY_DUPLEX, 2.0, (255, 255, 255), 4, cv2.LINE_AA)
        return bloom(img, 0.25)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("EVERY HIT ADDS POINTS", "HOW SHARP CAN IT GET?"), root=164.8, scale=(0, 2, 4, 7, 9), ping_every=16.0 / 16, snap=a.snap)
