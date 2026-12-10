"""Varied clickbait thumbnails for the horror "niyam" Shorts (Sagar, 10 Dec 2026: "every horror thumbnail looked the same").

Usage: python3 scripts/make_thumb_horror.py <style> <picture.png> <out.jpg> "LINE1" "LINE2" ["LINE3"] [--y 0.35]

Styles (each has its own colour grade and layout; rotate them, never use the same one twice in a row):
  red     blood-red grade, small white line + HUGE red word
  teal    cyan/teal grade, glitch (red/cyan offset) text
  yellow  orange-yellow grade, hazard stripes, black-on-yellow warning label
  zoom    green grade, tight zoom on the creature, big white text at the bottom
  number  blue grade, giant ghost number/word behind the text (LINE3 or "3" is used as the giant word with --big "2AM")
1280x720 with all text in the centre 405 px (YouTube builds its 9:16 version by cropping the centre). Roman letters only.
Look at the result and at the centre crop before uploading. (The story channel's make_thumb_story.py is not touched.)
"""
import sys

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W, H = 1280, 720
WHITE, BLACK, RED, YELLOW = (255, 255, 255), (0, 0, 0), (225, 20, 30), (255, 214, 10)
MAXW = 400  # text must stay inside the centre crop (405 px)


def font(size):
    return ImageFont.truetype(FONT, size)


def fit(d, text, maxw, size):
    while size > 30 and d.textlength(text, font=font(size)) > maxw:
        size -= 4
    return font(size)


def cover(path, yfrac=0.35, zoom=1.0):
    pic = Image.open(path).convert("RGB")
    s = W * zoom / pic.width
    pic = pic.resize((round(pic.width * s), round(pic.height * s)), Image.LANCZOS)
    x = (pic.width - W) // 2
    y = int((pic.height - H) * yfrac)
    return pic.crop((x, y, x + W, y + H))


def hue(im, target, sat=1.0, bright=1.0, contrast=1.0):
    """Rotate the picture's colours so its dominant hue becomes `target` (0-255 PIL hue: red 0, yellow 30, green 85, cyan 128, blue 160)."""
    h, s, v = im.convert("HSV").split()
    hist = [0.0] * 256
    for hp, sp, vp in zip(h.resize((160, 90)).getdata(), s.resize((160, 90)).getdata(), v.resize((160, 90)).getdata()):
        hist[hp] += sp * vp
    shift = (target - max(range(256), key=lambda i: hist[i])) % 256
    h = h.point(lambda p: (p + shift) % 256)
    im = Image.merge("HSV", (h, s, v)).convert("RGB")
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bright)
    return ImageEnhance.Contrast(im).enhance(contrast)


def vignette(im, strength=0.75):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((-W * 0.15, -H * 0.3, W * 1.15, H * 1.3), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(120))
    return Image.composite(im, Image.blend(im, Image.new("RGB", (W, H), BLACK), strength), m)


def badge(d, x, y, r=46, label="?"):
    d.ellipse((x - r, y - r, x + r, y + r), fill=RED, outline=WHITE, width=5)
    d.text((x, y + 2), label, font=font(int(r * 1.3)), fill=WHITE, anchor="mm")


def stack(d, lines, y, sizes, fills, strokes, gap=8, stroke_fill=BLACK):
    for t, sz, fill, sw in zip(lines, sizes, fills, strokes):
        f = fit(d, t.upper(), MAXW, sz)
        w = d.textlength(t.upper(), font=f)
        d.text(((W - w) / 2, y), t.upper(), font=f, fill=fill, stroke_width=sw, stroke_fill=stroke_fill)
        y += f.size + gap
    return y


def style_red(src, lines, yf, big):
    im = vignette(hue(cover(src, yf), 0, 1.5, 0.8, 1.25), 0.8)
    glow = Image.new("RGB", (W, H), (120, 0, 0))
    im = ImageChops.screen(im, Image.composite(glow, Image.new("RGB", (W, H), BLACK), Image.new("L", (W, H), 40)))
    d = ImageDraw.Draw(im)
    d.rectangle((W // 2 - 210, 70, W // 2 + 210, 70 + 70), fill=BLACK)
    f = fit(d, lines[0].upper(), MAXW - 20, 64)
    d.text((W // 2, 105), lines[0].upper(), font=f, fill=WHITE, anchor="mm")
    y = 190
    for t in lines[1:2]:
        f = fit(d, t.upper(), MAXW, 190)
        d.text((W / 2, y + f.size / 2), t.upper(), font=f, fill=RED, anchor="mm", stroke_width=10, stroke_fill=WHITE)
        y += f.size + 6
    if len(lines) > 2:
        f = fit(d, lines[2].upper(), MAXW, 110)
        w = d.textlength(lines[2].upper(), font=f)
        d.rectangle(((W - w) / 2 - 14, y + 70, (W + w) / 2 + 14, y + 70 + f.size + 14), fill=BLACK)
        d.text((W / 2, y + 77 + f.size / 2), lines[2].upper(), font=f, fill=YELLOW, anchor="mm")
    return im


def style_teal(src, lines, yf, big):
    im = vignette(hue(cover(src, yf), 128, 1.3, 0.95, 1.2), 0.7)
    d = ImageDraw.Draw(im)
    y = 120
    for k, t in enumerate(lines[:3]):
        f = fit(d, t.upper(), MAXW, 130 if k else 84)
        w = d.textlength(t.upper(), font=f)
        x = (W - w) / 2
        d.text((x - 7, y), t.upper(), font=f, fill=(255, 40, 70))
        d.text((x + 7, y), t.upper(), font=f, fill=(0, 255, 240))
        d.text((x, y), t.upper(), font=f, fill=WHITE, stroke_width=2, stroke_fill=BLACK)
        y += f.size + 24
    badge(d, W // 2 + 150, 60, 40, "!")
    return im


def style_yellow(src, lines, yf, big):
    im = vignette(hue(cover(src, yf), 30, 1.4, 1.05, 1.15), 0.6)
    d = ImageDraw.Draw(im)
    for yy in (0, H - 62):  # hazard stripes
        d.rectangle((0, yy, W, yy + 62), fill=YELLOW)
        for x in range(-80, W + 80, 70):
            d.polygon([(x, yy + 62), (x + 35, yy + 62), (x + 70, yy), (x + 35, yy)], fill=BLACK)
    y = 120
    t = lines[0].upper()
    f = fit(d, t, MAXW - 30, 80)
    w = d.textlength(t, font=f)
    d.rectangle(((W - w) / 2 - 18, y, (W + w) / 2 + 18, y + f.size + 22), fill=YELLOW)
    d.text((W / 2, y + 11 + f.size / 2), t, font=f, fill=BLACK, anchor="mm")
    y += f.size + 50
    for t in lines[1:3]:
        f = fit(d, t.upper(), MAXW, 150)
        d.text((W / 2, y + f.size / 2), t.upper(), font=f, fill=WHITE, anchor="mm", stroke_width=10, stroke_fill=BLACK)
        y += f.size + 10
    return im


def style_zoom(src, lines, yf, big):
    im = vignette(hue(cover(src, yf, 1.9), 85, 1.3, 0.95, 1.2), 0.65)
    d = ImageDraw.Draw(im)
    badge(d, W // 2 - 150, 70, 44, "?")
    t = lines[0].upper()
    f = fit(d, t, MAXW, 70)
    d.text((W / 2, 150), t, font=f, fill=(150, 255, 90), anchor="mm", stroke_width=6, stroke_fill=BLACK)
    y = H - 60 - sum(fit(d, x.upper(), MAXW, 120).size + 6 for x in lines[1:3])
    for t in lines[1:3]:
        f = fit(d, t.upper(), MAXW, 120)
        d.text((W / 2, y + f.size / 2), t.upper(), font=f, fill=WHITE, anchor="mm", stroke_width=9, stroke_fill=BLACK)
        y += f.size + 6
    return im


def style_number(src, lines, yf, big):
    im = vignette(hue(cover(src, yf), 160, 1.2, 0.85, 1.2), 0.75)
    g = big or "3"
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((W / 2, H / 2 + 20), g, font=fit(ld, g, 560, 700), fill=(255, 255, 255, 40), anchor="mm")
    im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    d2 = ImageDraw.Draw(im)
    y = 150
    y = stack(d2, lines[:3], y, (84, 130, 130), (YELLOW, WHITE, (255, 80, 90)), (6, 9, 9), 14)
    return im


STYLES = {"red": style_red, "teal": style_teal, "yellow": style_yellow, "zoom": style_zoom, "number": style_number}


def main():
    a = sys.argv[1:]
    yf, big = 0.35, None
    if "--y" in a:
        i = a.index("--y"); yf = float(a[i + 1]); del a[i:i + 2]
    if "--big" in a:
        i = a.index("--big"); big = a[i + 1]; del a[i:i + 2]
    if len(a) < 5 or a[0] not in STYLES:
        sys.exit(__doc__)
    im = STYLES[a[0]](a[1], a[3:6], yf, big)
    im.save(a[2], quality=92)
    print("saved", a[2])


if __name__ == "__main__":
    main()
