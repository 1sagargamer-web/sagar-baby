"""Remove the small moving 'Nishita's Animation' text from frames by template matching + inpainting.
Usage: .venv-tts/bin/python scripts/unmark.py in.png [more.png]  -> in.clean.png   (template from scripts/duo_wm_template.png)"""
import sys
from pathlib import Path
import cv2
import numpy as np

HERE = Path(__file__).resolve().parent.parent


def darkmap(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    med = cv2.medianBlur(g.astype(np.uint8), 21).astype(np.float32)
    return np.clip(med - g, 0, 60)


def make_template(img, box):
    x0, y0, x1, y1 = box
    d = darkmap(img)[y0:y1, x0:x1]
    return d


if __name__ == "__main__":
    tpl_path = HERE / "scripts" / "duo_wm_template.npy"
    if not tpl_path.exists():
        img = cv2.imread(sys.argv[1])
        np.save(tpl_path, make_template(img, (420, 336, 590, 364)))
        print("template saved")
        sys.exit()
    tpl = np.load(tpl_path).astype(np.float32)
    for p in sys.argv[1:]:
        img = cv2.imread(p)
        d = darkmap(img)
        r = cv2.matchTemplate(d, tpl, cv2.TM_CCOEFF_NORMED)
        _, score, _, loc = cv2.minMaxLoc(r)
        h, w = tpl.shape
        mask = (tpl > 14).astype(np.uint8) * 255
        full = np.zeros(img.shape[:2], np.uint8)
        full[loc[1]:loc[1] + h, loc[0]:loc[0] + w] = mask
        full = cv2.dilate(full, np.ones((5, 5), np.uint8))
        out = cv2.inpaint(img, full, 4, cv2.INPAINT_TELEA) if score > 0.35 else img
        cv2.imwrite(str(Path(p).with_suffix(".clean.png")), out)
        print(p, "score", round(float(score), 2), "at", loc)
