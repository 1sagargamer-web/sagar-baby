"""Glow text on a thumbnail. python3 scripts/glow_text.py in.jpg out.jpg "LINE1" "LINE2" [x y size]"""
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def main():
    a=sys.argv; im=Image.open(a[1]).convert("RGBA"); l1,l2=a[3],a[4]
    x=int(a[5]) if len(a)>5 else 40; y=int(a[6]) if len(a)>6 else 20; sz=int(a[7]) if len(a)>7 else 96
    lines=[(l1,(255,226,60),(255,140,0)),(l2,(255,255,255),(255,60,160))]
    glow=Image.new("RGBA",im.size,(0,0,0,0)); txt=Image.new("RGBA",im.size,(0,0,0,0))
    gd=ImageDraw.Draw(glow); td=ImageDraw.Draw(txt)
    for i,(t,fill,gc) in enumerate(lines):
        f=ImageFont.truetype(F,sz); yy=y+i*int(sz*1.08)
        gd.text((x,yy),t,font=f,fill=gc+(255,),stroke_width=14,stroke_fill=gc+(255,))
        td.text((x,yy),t,font=f,fill=fill+(255,),stroke_width=7,stroke_fill=(60,20,90,255))
    g1=glow.filter(ImageFilter.GaussianBlur(14)); g2=glow.filter(ImageFilter.GaussianBlur(5))
    out=Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(im,g1),g2),txt)
    d=ImageDraw.Draw(out); random.seed(3)
    for sx,sy,r in [(x+6,y-6,22),(x+sz*6,y+sz*2-4,18),(x+sz*3,y-14,14)]:
        d.polygon([(sx,sy-r),(sx+r*.3,sy-r*.3),(sx+r,sy),(sx+r*.3,sy+r*.3),(sx,sy+r),(sx-r*.3,sy+r*.3),(sx-r,sy),(sx-r*.3,sy-r*.3)],fill=(255,255,255,235))
    out.convert("RGB").save(a[2],quality=93)
main()
