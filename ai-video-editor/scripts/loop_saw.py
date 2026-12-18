"""LOOP: a star slowly turns into a saw blade and back, spinning forever. python3 scripts/loop_saw.py <out> [--seconds 16]"""
from loop_common import *  # noqa

NT = 14


def make(T):
    def fn(t):
        img = bg_grad((22, 14, 12), (48, 30, 24)).copy()
        m = 0.5 - 0.5 * np.cos(2 * np.pi * t / T)
        D = 2 * np.pi / NT
        rot = (t / T) * D * 3
        cx, cy = W // 2, 760
        rin, rout = 250, 470
        pts = []
        for j in range(NT):
            a0 = rot + j * D
            pts.append((a0, rin))
            pts.append((a0 + (0.5 + 0.5 * m) * D, rout))
        poly = np.array([(cx + r * np.cos(a), cy + r * np.sin(a)) for a, r in pts], np.int32)
        # metallic shading: draw layers of shrinking polygons
        for i, f in enumerate(np.linspace(1.0, 0.0, 14)):
            col = np.array([210, 200, 190]) * (0.45 + 0.55 * (1 - f)) 
            pp = (np.array([cx, cy]) + (poly - [cx, cy]) * (0.25 + 0.75 * f)).astype(np.int32)
            cv2.fillPoly(img, [pp], tuple(int(v) for v in col[::-1]) if False else tuple(int(v) for v in (col * np.array([1.0, 0.92, 0.85]))), cv2.LINE_AA)
        cv2.polylines(img, [poly], True, (255, 255, 255), 3, cv2.LINE_AA)
        cv2.circle(img, (cx, cy), 70, (30, 20, 20), -1, cv2.LINE_AA)
        cv2.circle(img, (cx, cy), 70, (240, 230, 220), 4, cv2.LINE_AA)
        return bloom(img, 0.25)
    return fn


if __name__ == "__main__":
    a = args()
    render_loop(a.out, a.seconds, make(a.seconds), ("STAR OR SAW?", "WATCH IT CHANGE"), root=174.6, scale=(0, 3, 5, 7, 10), snap=a.snap)
