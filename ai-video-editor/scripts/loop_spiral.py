"""LOOP: hypnotic log-spiral that keeps pulling you in. python3 scripts/loop_spiral.py <out> [--seconds 16]"""
from loop_common import *  # noqa

PW, PH = 540, 960


def make(T):
    xs = (np.arange(PW)[None, :] - PW / 2) / (PW / 2)
    ys = (np.arange(PH)[:, None] - 470) / (PW / 2)
    r = np.sqrt(xs ** 2 + ys ** 2) + 1e-4
    th = np.arctan2(ys, xs)
    lr = np.log(r)
    arms = 5
    fog = np.clip((r - 0.02) / 0.22, 0, 1)

    def fn(t):
        ph = 2 * np.pi * t / T * 2            # 2 turns per loop
        v = np.sin(arms * th + 3.2 * lr * 3.0 - ph)
        w = 0.5 + 0.5 * np.tanh(v * 3.0)
        hue = (0.58 + 0.25 * np.sin(2 * np.pi * t / T) * 0 + 0.20 * np.cos(lr * 2.0 - ph)) % 1.0
        a_ = np.stack([w * (0.55 + 0.45 * np.sin(2 * np.pi * (hue + k / 3.0))) for k in range(3)], -1)
        img = np.clip(a_ * fog[..., None] * 255, 0, 255).astype(np.uint8)
        return img
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("DON'T BLINK", "STARE AT THE CENTRE"), root=146.8, scale=(0, 3, 7, 10), ping_every=0.5, snap=a.snap)
