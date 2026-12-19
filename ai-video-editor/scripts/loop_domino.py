"""LOOP: dominoes along a spiral fall in an endless wave and stand up again. python3 scripts/loop_domino.py <out> [--seconds 16]"""
import colorsys
from loop_common import *  # noqa

N = 340
CX, CY = W // 2, 760


def smooth(a, b, x):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def build():
    th = np.linspace(0, 2 * np.pi * 5.2, N)
    r = 60 + th * 14.0
    return th, r


def make(T):
    th, r = build()
    # tangent direction
    px, py = CX + r * np.cos(th), CY + r * np.sin(th)
    tx, ty = np.gradient(px), np.gradient(py)
    nrm = np.hypot(tx, ty)
    tx, ty = tx / nrm, ty / nrm
    cols = []
    for i in range(N):
        rr, gg, bb = colorsys.hsv_to_rgb((0.55 + 0.9 * i / N) % 1.0, 0.65, 1.0)
        cols.append((bb * 255, gg * 255, rr * 255))
    bgimg = bg_grad((16, 10, 14), (36, 22, 30))

    def fn(t):
        img = bgimg.copy()
        ph = 2.0 * t / T
        order = np.arange(N)
        for i in order:
            u = (ph - i / N) % 1.0
            tau = smooth(0.0, 0.16, u) - smooth(0.80, 0.97, u)
            hgt = 74.0
            L = 16 * np.cos(tau * 1.5) + hgt * np.sin(tau * np.pi / 2)    # footprint length along the tangent
            L = max(L, 10.0)
            nx, ny = -ty[i], tx[i]
            w = 30.0
            p0x, p0y = px[i], py[i]
            c = np.array(cols[i])
            shade = 1.0 - 0.45 * tau
            p = [(p0x - nx * w / 2, p0y - ny * w / 2), (p0x + nx * w / 2, p0y + ny * w / 2),
                 (p0x + nx * w / 2 + tx[i] * L, p0y + ny * w / 2 + ty[i] * L), (p0x - nx * w / 2 + tx[i] * L, p0y - ny * w / 2 + ty[i] * L)]
            # shadow
            sh = np.array([(x + 5, y + 7) for x, y in p], np.int32)
            cv2.fillPoly(img, [sh], (6, 4, 8), cv2.LINE_AA)
            cv2.fillPoly(img, [np.array(p, np.int32)], tuple(int(v * shade) for v in c), cv2.LINE_AA)
            cv2.polylines(img, [np.array(p, np.int32)], True, tuple(int(min(255, v * shade * 1.3 + 25)) for v in c), 2, cv2.LINE_AA)
        return bloom(img, 0.25)
    return fn


if __name__ == "__main__":
    a = args()
    T = a.seconds
    render_loop(a.out, T, make(T), ("DOMINO SPIRAL", "NEVER STOPS"), root=196.0, scale=(0, 2, 4, 7, 9), ping_every=0.5, snap=a.snap)
