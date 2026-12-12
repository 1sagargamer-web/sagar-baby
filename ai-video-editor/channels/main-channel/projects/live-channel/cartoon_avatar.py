"""Comic-style avatar of Sagar from a selfie (flat colours + black outlines + red headset + mic), like a streamer logo.
Usage: python3 cartoon_avatar.py work/selfie.jpg work/selfie-cut.png assets/avatar.png"""
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw

src, cut, out = sys.argv[1:4]
img = cv2.imread(src)
H0, W0 = img.shape[:2]
# 1) remove the pink flower sticker (inpaint)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
pink = cv2.inRange(hsv, (140, 60, 120), (179, 255, 255)) | cv2.inRange(hsv, (0, 90, 200), (12, 255, 255))
pink[:, :200] = 0; pink[:, 420:] = 0; pink[:300] = 0; pink[520:] = 0     # only the forehead-left area
pink = cv2.dilate(pink, np.ones((15, 15), np.uint8))
img = cv2.inpaint(img, pink, 9, cv2.INPAINT_TELEA)
# 2) head mask: person cut-out AND an ellipse around head + neck/collar (drops the ceiling fan behind the hair)
alpha = np.array(Image.open(cut).convert("RGBA"))[:, :, 3]
ell = np.zeros((H0, W0), np.uint8)
cv2.ellipse(ell, (535, 560), (292, 432), 0, 0, 360, 255, -1)
cv2.rectangle(ell, (170, 850), (910, 1080), 255, -1)
mask = cv2.bitwise_and(alpha, ell)
mask = cv2.GaussianBlur(mask, (0, 0), 2)
# 3) cartoonise: smooth, flatten colours, strong outline
sm = img.copy()
for _ in range(3):
    sm = cv2.bilateralFilter(sm, 9, 55, 55)
Z = sm.reshape(-1, 3).astype(np.float32)
sel = (mask.reshape(-1) > 128)
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
_, lab, cen = cv2.kmeans(Z[sel], 9, None, crit, 3, cv2.KMEANS_PP_CENTERS)
flat = Z.copy(); flat[sel] = cen[lab.flatten()]
flat = flat.reshape(img.shape).astype(np.uint8)
hsv = cv2.cvtColor(flat, cv2.COLOR_BGR2HSV).astype(np.float32)
hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.25, 0, 255); hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.04, 0, 255)
flat = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
gray = cv2.cvtColor(cv2.GaussianBlur(img, (0, 0), 2.2), cv2.COLOR_BGR2GRAY)
edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 13, 7)
edges = cv2.erode(edges, np.ones((2, 2), np.uint8))
toon = cv2.bitwise_and(flat, flat, mask=None)
toon[edges == 0] = (18, 14, 20)
# outer outline of the silhouette
sil = (mask > 128).astype(np.uint8) * 255
ring = cv2.dilate(sil, np.ones((17, 17), np.uint8)) - sil
rgba = cv2.cvtColor(toon, cv2.COLOR_BGR2RGBA)
rgba[:, :, 3] = cv2.GaussianBlur(sil, (0, 0), 1.2)
rgba[ring > 0] = (18, 14, 20, 255)
im = Image.fromarray(rgba)
# 4) headset + mic drawn in the same comic style (2x supersample)
S = 2
ov = Image.new("RGBA", (W0 * S, H0 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
ink = (18, 14, 20, 255); red = (225, 29, 46, 255); dark = (60, 20, 26, 255); hi = (255, 120, 120, 255)
def P(x, y): return (x * S, y * S)
# headband arc over the hair
d.arc([*P(262, 40), *P(808, 760)], 196, 344, fill=ink, width=44 * S // 2 + 14)
d.arc([*P(262, 40), *P(808, 760)], 196, 344, fill=(70, 70, 80, 255), width=26 * S // 2)
# mic boom from left cup to mouth
d.line([P(300, 640), P(330, 820), P(420, 880), P(500, 800)], fill=ink, width=18 * S, joint="curve")
d.line([P(300, 640), P(330, 820), P(420, 880), P(500, 800)], fill=(70, 70, 80, 255), width=9 * S, joint="curve")
d.ellipse([*P(468, 770), *P(540, 842)], fill=ink); d.ellipse([*P(478, 780), *P(530, 832)], fill=(90, 90, 100, 255))
# ear cups
for cx, cy in ((296, 600), (752, 588)):
    d.rounded_rectangle([*P(cx - 62, cy - 112), *P(cx + 62, cy + 112)], radius=60 * S, fill=ink)
    d.rounded_rectangle([*P(cx - 48, cy - 98), *P(cx + 48, cy + 98)], radius=48 * S, fill=red)
    d.rounded_rectangle([*P(cx - 30, cy - 80), *P(cx + 6, cy - 20)], radius=18 * S, fill=hi)
    d.ellipse([*P(cx - 22, cy - 22), *P(cx + 22, cy + 22)], fill=dark)
ov = ov.resize((W0, H0), Image.LANCZOS)
im = Image.alpha_composite(im, ov)
box = im.getbbox(); im = im.crop((max(0, box[0] - 20), max(0, box[1] - 20), min(W0, box[2] + 20), min(H0, box[3] + 20)))
im.save(out); print("saved", out, im.size)
