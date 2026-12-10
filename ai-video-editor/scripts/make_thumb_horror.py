"""DARK HORROR thumbnails for the horror "niyam" Shorts (Sagar, 10 Dec 2026: thumbnails must LOOK like horror, and each one different).

Usage: python3 scripts/make_thumb_horror.py <style> <picture.png> <out.jpg> "LINE1" "LINE2" ["LINE3"] [--eye 0.5,0.3] [--zoom 2.2] [--fake-eyes]

Every style is dark: desaturated, crushed blacks, heavy vignette, film grain, fog, glowing white eyes of the creature.
  blood   deep-red grade, creature + big blood-red DRIPPING text
  eyes    extreme close-up of the glowing eyes, black around, small red tag + white words
  cctv    cold grey-blue security-camera look: scanlines, "REC" and timecode, mono text
  night   dark night-vision green, creature, red warning words
  glitch  dark glitch: red/cyan split text over a very dark frame
The creature's eyes are found automatically (brightest white blob); use --eye x,y (fractions of the picture) if not found,
--fake-eyes to paint glowing eyes on a silhouette that has none. 1280x720, all text in the centre 405 px (YouTube's 9:16 crop).
Roman letters only. LOOK at the result and the centre crop (437..842 px) before uploading.
"""
import random
import sys

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
W, H = 1280, 720
MAXW = 400
BLOOD = (245, 25, 35)
WHITE = (240, 240, 240)


def font(size, path=FONT):
    return ImageFont.truetype(path, size)


def fit(d, text, maxw, size, path=FONT):
    while size > 28 and d.textlength(text, font=font(size, path)) > maxw:
        size -= 4
    return font(size, path)


def find_eyes(pic):
    """Fraction (x, y) of the creature's glowing eyes: the near-white pixels with the darkest surroundings; None if absent."""
    import numpy as np
    from PIL import ImageFilter as F
    sm = pic.resize((144, 256))
    a = np.asarray(sm).min(axis=2).astype(float)
    ring = np.asarray(sm.convert("L").filter(F.BoxBlur(9))).astype(float)
    cand = (a > 225) & (ring < 110)
    ys, xs = np.nonzero(cand)
    if len(xs) < 3:
        return None
    return (float(xs.mean()) / 144, float(ys.mean()) / 256)


def frame(path, zoom, eye, ey_at):
    """Scale the portrait picture to width W*zoom and put the point `eye` at (W/2, H*ey_at)."""
    pic = Image.open(path).convert("RGB")
    s = W * zoom / pic.width
    big = pic.resize((round(pic.width * s), round(pic.height * s)), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), (0, 0, 0))
    canvas.paste(big, (int(W / 2 - eye[0] * big.width), int(H * ey_at - eye[1] * big.height)))
    return canvas.filter(ImageFilter.GaussianBlur(1.2))


def grade(im, tint, sat=0.35, bright=0.62, contrast=1.45):
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    return ImageChops.multiply(im, Image.new("RGB", im.size, tint))


def mono_tint(im, tint, bright=0.85, contrast=1.55):
    g = ImageEnhance.Color(im).enhance(0.0)
    g = ImageEnhance.Contrast(ImageEnhance.Brightness(g).enhance(bright)).enhance(contrast)
    return ImageChops.multiply(g, Image.new("RGB", (W, H), tint))


def vignette(im, strength=0.9):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((W * 0.12, -H * 0.15, W * 0.88, H * 1.15), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(130))
    return Image.composite(im, Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), strength), m)


def grain(im, amt=28):
    noise = Image.effect_noise((W, H), amt).convert("RGB")
    return Image.blend(im, ImageChops.add(im, noise, 1.0, -128), 0.6)


def fog(im, color, strength=70):
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for y in range(H // 2, H):
        d.line([(0, y), (W, y)], fill=int(strength * (y - H // 2) / (H // 2)))
    return Image.composite(Image.new("RGB", (W, H), color), im, m.filter(ImageFilter.GaussianBlur(25)))


def glow_eyes(im, at, spread=70, strength=1.0):
    """Soft white glow at fractional screen position `at`."""
    cx, cy = int(W * at[0]), int(H * at[1])
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(layer).ellipse((cx - spread * 2, cy - spread, cx + spread * 2, cy + spread), fill=(255, 255, 255))
    layer = layer.filter(ImageFilter.GaussianBlur(spread * 0.9))
    return ImageChops.screen(im, ImageEnhance.Brightness(layer).enhance(0.5 * strength))


def paint_eyes(im, at, gap=44, size=(32, 17)):
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = int(W * at[0]), int(H * at[1])
    for sx in (-1, 1):
        x = cx + sx * gap
        d.polygon([(x - size[0], cy - size[1] // 2), (x + size[0], cy - size[1]), (x + size[0] * 0.5, cy + size[1] // 2),
                   (x - size[0] * 0.8, cy + size[1] // 3)], fill=(255, 255, 255))
    return ImageChops.screen(ImageChops.screen(im, layer.filter(ImageFilter.GaussianBlur(16))), layer)


def blood_text(im, lines, sizes, y0, gap=6):
    rnd = random.Random(3)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    y = y0
    for t, sz in zip(lines, sizes):
        f = fit(d, t.upper(), MAXW, sz)
        d.text(((W - d.textlength(t.upper(), font=f)) / 2, y), t.upper(), font=f, fill=255)
        y += f.size + gap
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, m.filter(ImageFilter.MaxFilter(9)))
    d = ImageDraw.Draw(im)
    px, bb = m.load(), m.getbbox()
    if bb:
        for _ in range(18):  # drips
            x = rnd.randint(bb[0] + 6, bb[2] - 6)
            ybot = max((yy for yy in range(bb[1], bb[3]) if px[x, yy] > 128), default=None)
            if ybot is None:
                continue
            ln, wd = rnd.randint(14, 80), rnd.randint(4, 8)
            d.rounded_rectangle((x - wd / 2, ybot - 4, x + wd / 2, ybot + ln), wd // 2, fill=BLOOD)
            d.ellipse((x - wd, ybot + ln - wd, x + wd, ybot + ln + wd), fill=BLOOD)
    red = Image.composite(Image.new("RGB", (W, H), BLOOD), im, m)
    halo = Image.composite(Image.new("RGB", (W, H), (90, 0, 0)), Image.new("RGB", (W, H), (0, 0, 0)), m.filter(ImageFilter.GaussianBlur(16)))
    return ImageChops.screen(red, halo)


def plain_text(im, lines, sizes, y0, fills, stroke=7, path=FONT, gap=8):
    d = ImageDraw.Draw(im)
    y = y0
    for t, sz, fill in zip(lines, sizes, fills):
        f = fit(d, t.upper(), MAXW, sz, path)
        d.text(((W - d.textlength(t.upper(), font=f)) / 2, y), t.upper(), font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
        y += f.size + gap
    return im


def tag(im, text, y, fill=BLOOD, color=(255, 255, 255), size=46):
    d = ImageDraw.Draw(im)
    f = fit(d, text.upper(), MAXW - 30, size)
    w = d.textlength(text.upper(), font=f)
    d.rectangle(((W - w) / 2 - 14, y, (W + w) / 2 + 14, y + f.size + 18), fill=fill)
    d.text((W / 2, y + 9 + f.size / 2), text.upper(), font=f, fill=color, anchor="mm")
    return im


# ---------------------------------------------------------------- styles
def s_blood(src, lines, eye, zoom, fake):
    z = zoom or 1.35
    im = grade(frame(src, z, eye, 0.28), (255, 110, 110), 0.3, 0.6, 1.5)
    im = ImageChops.screen(im, Image.new("RGB", (W, H), (45, 0, 0)))
    im = vignette(fog(im, (120, 20, 20), 60), 0.92)
    if fake:
        im = paint_eyes(im, (0.5, 0.28))
    im = grain(glow_eyes(im, (0.5, 0.28), 60))
    return blood_text(im, lines[1:3] or lines[:1], (130, 100), 330)


def s_eyes(src, lines, eye, zoom, fake):
    z = zoom or 3.2
    im = grade(frame(src, z, eye, 0.40), (230, 215, 215), 0.2, 0.55, 1.6)
    if fake:
        im = paint_eyes(im, (0.5, 0.40))
    im = grain(vignette(glow_eyes(im, (0.5, 0.40), 55, 1.2), 0.95), 30)
    im = tag(im, lines[0], 40)
    rest = lines[1:3]
    return plain_text(im, rest, [120] * len(rest), 580 - 112 * len(rest), [WHITE, (235, 25, 35)], 8)


def s_cctv(src, lines, eye, zoom, fake):
    z = zoom or 1.3
    im = mono_tint(frame(src, z, eye, 0.42), (190, 215, 255))
    d = ImageDraw.Draw(im)
    for y in range(0, H, 4):
        d.line([(0, y), (W, y)], fill=(0, 0, 0), width=1)
    if fake:
        im = paint_eyes(im, (0.5, 0.42))
    im = grain(vignette(glow_eyes(im, (0.5, 0.42), 45, 0.9), 0.8), 34)
    d = ImageDraw.Draw(im)
    d.rectangle((W // 2 - 195, 20, W // 2 + 195, 84), outline=(240, 240, 240), width=2)
    d.ellipse((W // 2 - 185, 40, W // 2 - 161, 64), fill=(230, 20, 20))
    d.text((W // 2 - 148, 52), "REC", font=font(32, MONO), fill=(240, 240, 240), anchor="lm")
    d.text((W // 2 - 60, 52), "03:00 AM", font=font(30, MONO), fill=(240, 240, 240), anchor="lm")
    ls = lines[:3]
    return plain_text(im, ls, [110, 110, 90][:len(ls)], 610 - 100 * len(ls), [WHITE, WHITE, (235, 45, 45)], 6, MONO)


def s_night(src, lines, eye, zoom, fake):
    z = zoom or 1.5
    im = mono_tint(frame(src, z, eye, 0.36), (70, 255, 90), 0.9, 1.6)
    if fake:
        im = paint_eyes(im, (0.5, 0.36))
    im = grain(vignette(glow_eyes(im, (0.5, 0.36), 50, 0.8), 0.93), 36)
    im = tag(im, lines[0], 60, (0, 0, 0), (110, 255, 110))
    rest = lines[1:3]
    return plain_text(im, rest, [130] * len(rest), 600 - 125 * len(rest), [(255, 255, 255), (235, 25, 35)], 8)


def s_glitch(src, lines, eye, zoom, fake):
    z = zoom or 1.4
    im = grade(frame(src, z, eye, 0.30), (200, 215, 255), 0.35, 0.55, 1.5)
    if fake:
        im = paint_eyes(im, (0.5, 0.30))
    im = vignette(glow_eyes(im, (0.5, 0.30), 60), 0.92)
    r, g, b = im.split()
    im = grain(Image.merge("RGB", (ImageChops.offset(r, 8, 0), g, ImageChops.offset(b, -8, 0))), 28)
    d = ImageDraw.Draw(im)
    y = 400
    for k, t in enumerate(lines[:3]):
        f = fit(d, t.upper(), MAXW, 120 if k else 80)
        x = (W - d.textlength(t.upper(), font=f)) / 2
        d.text((x - 7, y), t.upper(), font=f, fill=(255, 30, 60))
        d.text((x + 7, y), t.upper(), font=f, fill=(0, 230, 255))
        d.text((x, y), t.upper(), font=f, fill=WHITE, stroke_width=2, stroke_fill=(0, 0, 0))
        y += f.size + 12
    return im


STYLES = {"blood": s_blood, "eyes": s_eyes, "cctv": s_cctv, "night": s_night, "glitch": s_glitch}


def main():
    a = sys.argv[1:]
    eye = zoom = None
    fake = "--fake-eyes" in a
    a = [x for x in a if x != "--fake-eyes"]
    if "--eye" in a:
        i = a.index("--eye"); eye = tuple(float(v) for v in a[i + 1].split(",")); del a[i:i + 2]
    if "--zoom" in a:
        i = a.index("--zoom"); zoom = float(a[i + 1]); del a[i:i + 2]
    if len(a) < 4 or a[0] not in STYLES:
        sys.exit(__doc__)
    eye = eye or find_eyes(Image.open(a[1]).convert("RGB")) or (0.5, 0.35)
    STYLES[a[0]](a[1], a[3:6], eye, zoom, fake).save(a[2], quality=92)
    print("saved", a[2], "eye at", tuple(round(v, 2) for v in eye))


if __name__ == "__main__":
    main()
