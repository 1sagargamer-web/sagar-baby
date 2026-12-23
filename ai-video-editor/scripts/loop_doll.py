"""LOOP (top format: pixel-art 'what's inside the smallest doll', Pixel Tonk): a doll opens, a smaller doll inside, camera zooms into it, forever. 3 colour levels per loop. python3 scripts/loop_doll.py <out> [--seconds 13.5]"""
from loop_common import *  # noqa

K = 1 / 0.62
PALS = [  # (dress, scarf, apron, skin) BGR
    ((60, 60, 220), (40, 190, 250), (240, 240, 250), (190, 215, 250)),
    ((220, 120, 40), (60, 200, 120), (250, 240, 200), (190, 215, 250)),
    ((90, 190, 70), (180, 80, 200), (230, 245, 255), (190, 215, 250)),
]
BASE, CUT = 1150, 810  # level-0 base line, cut line y (doll is 700 tall)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def doll_part(img, cx, base, s, pal, part, dy=0, dx=0):
    dress, scarf, apron, skin = pal
    cy = base - 330 * s
    cut = base - 340 * s
    mask = np.zeros(img.shape[:2], np.uint8)
    layer = img.copy()
    cv2.ellipse(layer, (int(cx + dx), int(cy + dy)), (int(250 * s), int(330 * s)), 0, 0, 360, dress, -1, cv2.LINE_AA)
    if part == "top":
        # face + scarf + eyes
        fy = base - 470 * s + dy
        cv2.ellipse(layer, (int(cx + dx), int(fy)), (int(150 * s), int(130 * s)), 0, 0, 360, skin, -1, cv2.LINE_AA)
        cv2.ellipse(layer, (int(cx + dx), int(fy - 70 * s)), (int(175 * s), int(95 * s)), 0, 180, 360, scarf, -1, cv2.LINE_AA)
        for sx in (-55, 55):
            cv2.circle(layer, (int(cx + dx + sx * s), int(fy + 5 * s)), max(2, int(16 * s)), (30, 20, 20), -1, cv2.LINE_AA)
            cv2.circle(layer, (int(cx + dx + sx * 1.5 * s), int(fy + 50 * s)), max(2, int(22 * s)), (150, 150, 240), -1, cv2.LINE_AA)
        cv2.circle(layer, (int(cx + dx - 120 * s), int(fy - 70 * s)), int(28 * s), (60, 80, 240), -1, cv2.LINE_AA)
        # keep only above the cut
        m = np.zeros(img.shape[:2], np.uint8)
        cv2.rectangle(m, (0, 0), (img.shape[1], int(cut + dy)), 255, -1)
    else:
        cv2.ellipse(layer, (int(cx + dx), int(base - 150 * s + dy)), (int(150 * s), int(130 * s)), 0, 0, 360, apron, -1, cv2.LINE_AA)
        cv2.circle(layer, (int(cx + dx), int(base - 150 * s + dy)), int(45 * s), scarf, -1, cv2.LINE_AA)
        m = np.zeros(img.shape[:2], np.uint8)
        cv2.rectangle(m, (0, int(cut + dy)), (img.shape[1], img.shape[0]), 255, -1)
    ell = np.zeros(img.shape[:2], np.uint8)
    cv2.ellipse(ell, (int(cx + dx), int(cy + dy)), (int(250 * s), int(330 * s)), 0, 0, 360, 255, -1, cv2.LINE_AA)
    mm = (cv2.bitwise_and(m, ell) > 0)
    img[mm] = layer[mm]
    return img


def make(T):
    L = T / 3

    def scene(tl, lvl):
        """tl 0..1 inside one level; returns full-res BGR image in level coordinates (pre-zoom)."""
        pal, pal2 = PALS[lvl % 3], PALS[(lvl + 1) % 3]
        img = np.full((H, W, 3), (20, 16, 24), np.uint8)
        wob = 6 * np.sin(tl * 60) * (1 - ease((tl - 0.12) / 0.1)) if tl < 0.22 else 0.0
        o = ease((tl - 0.25) / 0.25)  # top lifts
        z = ease((tl - 0.55) / 0.40)  # zoom
        cx = 540
        # inner doll (scale .62) rises from the cavity as top lifts
        rise = ease((tl - 0.32) / 0.2)
        ib = BASE - 120 * (1 - rise) - 220 * rise * 0 + (CUT - BASE + 120) * rise * 0
        ib = (BASE - 120) + ((CUT) - (BASE - 120)) * rise  # base moves up to the cut line
        if o > 0:
            inner = img.copy()
            doll_part(inner, cx, ib, 0.62, pal2, "bottom")
            doll_part(inner, cx, ib, 0.62, pal2, "top")
            img = inner
        doll_part(img, cx, BASE, 1.0, pal, "bottom", dy=700 * z, dx=wob)
        if o < 1:
            top_dy = -1500 * o
            top_dx = 260 * o
            doll_part(img, cx, BASE, 1.0, pal, "top", dy=top_dy, dx=wob + top_dx)
        # zoom into the inner doll; the outer lower half falls away
        if z > 0:
            P = 254.0
            k = 1 + (K - 1) * z
            M = np.float32([[k, 0, 540 * (1 - k)], [0, k, P * (1 - k)]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(20, 16, 24))
        return img

    def fn(t):
        lvl = int(t // L)
        tl = (t - lvl * L) / L
        img = scene(tl, lvl)
        # outer lower half would block the zoom: it is already part of the image, but fade it down during zoom
        small = cv2.resize(img, (W // 12, H // 12), interpolation=cv2.INTER_AREA)
        img = cv2.resize(small, (W, H), interpolation=cv2.INTER_NEAREST)
        return img
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("WHAT'S INSIDE", "THE SMALLEST DOLL?"), root=196.0, scale=(0, 2, 4, 7, 9), ping_every=13.5 / 3, snap=a.snap)
