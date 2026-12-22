"""LOOP (top format: Tinkerie '1x1 gold piece locking in'): puzzle pieces slide in, the last tiny gold piece locks, everything glows, then it unlocks. python3 scripts/loop_puzzle.py <out> [--seconds 14]"""
import colorsys
from loop_common import *  # noqa

N = 6
CELL = 150
rng = np.random.RandomState(11)


def partition():
    owner = -np.ones((N, N), int)
    owner[2, 3] = 0  # gold 1x1 piece = id 0 at (row 2, col 3)
    pid = 1
    cells = [(r, c) for r in range(N) for c in range(N) if owner[r, c] < 0]
    rng.shuffle(cells)
    for r, c in cells:
        if owner[r, c] >= 0:
            continue
        owner[r, c] = pid
        size = rng.randint(3, 6)
        cur = [(r, c)]
        for _ in range(size - 1):
            rr, cc = cur[rng.randint(len(cur))]
            nb = [(rr + dr, cc + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= rr + dr < N and 0 <= cc + dc < N and owner[rr + dr, cc + dc] < 0]
            if nb:
                x = nb[rng.randint(len(nb))]
                owner[x] = pid
                cur.append(x)
        pid += 1
    return owner, pid


OWNER, NP = partition()
CX0 = W / 2 - N * CELL / 2
CY0 = 700 - N * CELL / 2


def make(T):
    order = list(range(1, NP)) + [0]  # gold last
    rng2 = np.random.RandomState(3)
    dirs = {p: np.array([[1, 0], [-1, 0], [0, 1], [0, -1]][rng2.randint(4)], float) for p in order}
    cols = {p: tuple(int(c * 255) for c in colorsys.hsv_to_rgb((p * 0.173) % 1.0, 0.55, 0.95)[::-1]) for p in order}
    cols[0] = (40, 200, 255)  # gold (BGR)

    def fn(t):
        u = (1 - np.cos(2 * np.pi * t / T)) / 2  # 0..1..0
        img = np.full((H, W, 3), (14, 11, 13), np.uint8)
        # empty frame
        cv2.rectangle(img, (int(CX0) - 14, int(CY0) - 14), (int(CX0 + N * CELL) + 14, int(CY0 + N * CELL) + 14), (60, 50, 55), 4, cv2.LINE_AA)
        n = len(order)
        glow = 0.0
        for idx, p in enumerate(order):
            a = np.clip((u - 0.05) * 1.0 / 0.8 * n - idx, 0, 1) if p != 0 else np.clip((u - 0.87) / 0.1, 0, 1)
            if p != 0:
                a = np.clip(((u - 0.04) / 0.8) * (n - 1) - idx, 0, 1)
            e = 1 - (1 - a) ** 3
            off = dirs[p] * (1 - e) * 900
            if a <= 0:
                continue
            lay = img.copy()
            for r in range(N):
                for c in range(N):
                    if OWNER[r, c] == p:
                        x0, y0 = CX0 + c * CELL + off[0], CY0 + r * CELL + off[1]
                        col = np.array(cols[p], np.float32)
                        cv2.rectangle(lay, (int(x0 + 3), int(y0 + 3)), (int(x0 + CELL - 3), int(y0 + CELL - 3)), tuple(int(v) for v in col), -1)
                        cv2.rectangle(lay, (int(x0 + 3), int(y0 + 3)), (int(x0 + CELL - 3), int(y0 + 14)), tuple(int(min(255, v * 1.25)) for v in col), -1)
                        cv2.rectangle(lay, (int(x0 + 3), int(y0 + CELL - 14)), (int(x0 + CELL - 3), int(y0 + CELL - 3)), tuple(int(v * 0.6) for v in col), -1)
            img = lay
        if u > 0.97:
            glow = (u - 0.97) / 0.03
            gl = cv2.GaussianBlur(img, (0, 0), 25)
            img = cv2.addWeighted(img, 1, gl, 0.3 * glow, 0)
        return bloom(img, 0.15)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("THE LAST TINY GOLD PIECE", "LOCKS IT ALL"), root=174.6, scale=(0, 2, 4, 7, 9), snap=a.snap)
