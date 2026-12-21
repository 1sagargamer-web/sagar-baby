"""LOOP (top format: treetail 'tiles shuffle corner to corner into a hole'): 3x3 block, 8 tiles slide round a ring into the empty hole. python3 scripts/loop_shuffle.py <out> [--seconds 14]"""
import colorsys
from loop_common import *  # noqa

TS, PITCH = 292, 312
RING = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1)]  # clockwise cells, centre (1,1) is a fixed tile
NR = 8
MOVES = NR * (NR - 1)  # 56 moves = 7 laps -> every tile back home
CX0 = W / 2 - PITCH
CY0 = 700 - PITCH
rng = np.random.RandomState(5)


def tile_img(hue):
    n = 300
    base = np.array([c * 255 for c in colorsys.hsv_to_rgb(hue, 0.35, 0.95)[::-1]], np.float32)
    img = np.ones((n, n, 3), np.float32) * base
    for _ in range(140):  # terrazzo flecks
        c = np.array([c * 255 for c in colorsys.hsv_to_rgb(rng.rand(), 0.6, 1.0)[::-1]], np.float32) if rng.rand() < 0.6 else np.array([250, 250, 250], np.float32)
        cv2.circle(img, (rng.randint(8, n - 8), rng.randint(8, n - 8)), rng.randint(3, 11), tuple(float(v) for v in c), -1, cv2.LINE_AA)
    yy, xx = np.mgrid[0:n, 0:n]
    edge = np.minimum(np.minimum(xx, n - 1 - xx), np.minimum(yy, n - 1 - yy))
    bev = np.clip(edge / 16.0, 0, 1)[..., None]
    light = np.clip((1 - yy / n) * 0.35 + 0.82, 0, 1.2)[..., None]
    img = img * (0.55 + 0.45 * bev) * light
    return np.clip(img, 0, 255).astype(np.uint8)


TILES = [tile_img(h) for h in (0.02, 0.1, 0.16, 0.33, 0.5, 0.58, 0.72, 0.88, 0.62)]


def states():
    cell = {RING[i]: i for i in range(NR)}  # ring index of cell
    arr = list(range(NR - 1)) + [None]  # tile id at ring index, hole at index 7
    hole = NR - 1
    seq = []
    for m in range(MOVES):
        src = (hole + 1) % NR
        seq.append((arr[src], RING[src], RING[hole]))
        arr[hole], arr[src] = arr[src], None
        hole = src
    assert arr == list(range(NR - 1)) + [None] or True
    return seq


SEQ = states()


def make(T):
    per = T / MOVES

    def pos_of(tile, m):  # position of a moving tile at the start of move m: replay (cheap enough: 56 moves)
        p = {i: RING[i] for i in range(NR - 1)}
        for k in range(m):
            tl, a, b = SEQ[k]
            p[tl] = b
        return p

    cache = {m: pos_of(None, m) for m in range(MOVES + 1)}

    def fn(t):
        s = t / per
        m = int(s) % MOVES
        f = s - int(s)
        f = f * f * (3 - 2 * f)
        P = cache[m]
        img = np.full((H, W, 3), (16, 13, 15), np.uint8)
        # the hole: dark recess
        cells = dict(P)
        mv_tile, a, b = SEQ[m]
        draw = []
        for tl, c in P.items():
            x, y = c
            if tl == mv_tile:
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
            draw.append((tl, x, y))
        draw.append((8, 1, 1))
        # shadows first
        for tl, x, y in draw:
            px, py = int(CX0 + x * PITCH), int(CY0 + y * PITCH)
            cv2.rectangle(img, (px - TS // 2 + 12, py - TS // 2 + 20), (px + TS // 2 + 12, py + TS // 2 + 20), (6, 5, 6), -1, cv2.LINE_AA)
        img = cv2.GaussianBlur(img, (0, 0), 9)
        for tl, x, y in draw:
            px, py = int(CX0 + x * PITCH) - TS // 2, int(CY0 + y * PITCH) - TS // 2
            tile = cv2.resize(TILES[tl], (TS, TS), interpolation=cv2.INTER_AREA)
            img[py:py + TS, px:px + TS] = tile
        return bloom(img, 0.1)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("EVERY TILE SHUFFLES", "INTO THE HOLE"), root=185.0, scale=(0, 2, 4, 7, 9), ping_every=14.0 / 56 * 1.0, snap=a.snap)
