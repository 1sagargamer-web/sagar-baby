"""LOOP: only two sets of plain lines, yet waves appear (moire). python3 scripts/loop_moire.py <out> [--seconds 16]"""
from loop_common import *  # noqa

PW, PH = 540, 960


def make(T):
    xs = (np.arange(PW)[None, :] - PW / 2) / (PW / 2)
    ys = (np.arange(PH)[:, None] - 470) / (PW / 2)
    F = 24.0

    def fn(t):
        a2 = np.deg2rad(6.0) * np.sin(2 * np.pi * t / T)
        u1 = xs * F
        u2 = (xs * np.cos(a2) + ys * np.sin(a2)) * F * 1.0
        l1 = 0.5 + 0.5 * np.cos(2 * np.pi * u1)
        l2 = 0.5 + 0.5 * np.cos(2 * np.pi * u2 + 2 * np.pi * np.sin(2 * np.pi * t / T) * 0)
        v = np.clip((l1 ** 3) * 0 + np.minimum(l1, l2) ** 1.0, 0, 1)
        v = np.clip((l1 * l2) ** 0.6 * 1.25, 0, 1)
        h = 0.5 + 0.5 * np.sin(2 * np.pi * (ys * 0.3 + np.sin(2 * np.pi * t / T) * 0.5))
        col = np.stack([v * (0.55 + 0.45 * h), v * (0.75 + 0.25 * h), v * (1.0 - 0.3 * h)], -1)
        return np.clip(col * 255, 0, 255).astype(np.uint8)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("ONLY STRAIGHT LINES", "SO WHO MADE THE WAVES?"), root=130.8, scale=(0, 4, 7, 11), ping_every=1.0, snap=a.snap)
