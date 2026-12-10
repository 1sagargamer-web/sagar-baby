"""Short 5 ("YouTuber in 30 s" tutorial list): Sagar's face cam in a framed window + premium purple motion graphics above it,
thumbnail of the video he mentions slides in/out at the top. Face stays visible all the time.
Usage: python3 scripts/make_short5.py projects/short5   (reads data/cuts.json, writes index.html + data/sfx.json)"""
import json, sys
from pathlib import Path

P = Path(sys.argv[1]); CUTS = json.load(open(P / "data" / "cuts.json"))
DUR = round(sum(c["len"] for c in CUTS), 2)
FT, FH = 545, 900          # video frame top / height (source 1920x1080 scaled to height FH)
VW = round(1920 * FH / 1080); VLEFT = round(540 - 0.47 * VW)
def rt(i, src): c = CUTS[i]; return round(c["at"] + (src - c["in"]), 3)

ICONS = {
 "camera": '<path d="M3 8a2 2 0 0 1 2-2h2l1.5-2h7L17 6h2a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="3.5"/>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6"/>',
 "film": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16M17 4v16M3 9h4M3 15h4M17 9h4M17 15h4"/>',
 "cube": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
 "text": '<path d="M5 6V4h14v2M12 4v16M9 20h6"/>',
 "spark": '<path d="M12 2l2 7 7 2-7 2-2 7-2-7-7-2 7-2z"/>',
 "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 "play": '<path d="M8 5v14l11-7z"/>',
 "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "check": '<path d="M4 12.5l5 5L20 6.5"/>',
 "up": '<path d="M12 20V5M6 11l6-6 6 6"/>',
 "bell": '<path d="M12 2a6 6 0 0 0-6 6v3.6c0 .8-.3 1.5-.8 2.1L4 15.2V17h16v-1.8l-1.2-1.5a3.3 3.3 0 0 1-.8-2.1V8a6 6 0 0 0-6-6zM9.5 20a2.6 2.6 0 0 0 5 0"/>',
 "heart": '<path d="M12 21s-7.5-4.7-9.6-9.3C.9 8.3 2.8 4.5 6.5 4.5c2 0 3.7 1.1 5.5 3.2 1.8-2.1 3.5-3.2 5.5-3.2 3.7 0 5.6 3.8 4.1 7.2C19.5 16.3 12 21 12 21z"/>',
 "chat": '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',
 "plus": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v10M7 12h10"/>',
 "crown": '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/>',
}
def svg(n, s, c="#d9a8ff", sw=1.7):
    p = ICONS[n].replace("<path ", '<path pathLength="1" ').replace("<circle ", '<circle pathLength="1" ').replace("<rect ", '<rect pathLength="1" ')
    return f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

H, JS, SFX = [], [], []
def T(s): JS.append(s)
def sfx(t, kind, gain=0.5, **kw): SFX.append({"t": round(t, 3), "kind": kind, "gain": gain, **kw})
n = [0]
def nid(p): n[0] += 1; return f"{p}{n[0]}"
def appear(i, a, b, rise=40, d=0.6):
    T(f'tl.fromTo("#{i}", {{opacity:0, y:{rise}, scale:0.92, filter:"blur(14px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:{d}, ease:"expo.out"}}, {a:.3f});')
    T(f'tl.to("#{i}", {{opacity:0, y:-26, scale:0.97, filter:"blur(10px)", duration:0.32, ease:"power2.in"}}, {b:.3f}); tl.set("#{i}", {{opacity:0, visibility:"hidden"}}, {b + 0.34:.3f});')
def shine(i, a):
    T(f'tl.set("#{i} .shine", {{opacity:1, x:-460}}, {a + 0.25:.3f}); tl.to("#{i} .shine", {{x:1300, duration:0.9, ease:"power2.inOut"}}, {a + 0.25:.3f}); tl.set("#{i} .shine", {{opacity:0}}, {a + 1.18:.3f});')
def draw(i, a): T(f'tl.fromTo("#{i} .ic path, #{i} .ic circle, #{i} .ic rect", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.7, ease:"power2.out"}}, {a + 0.1:.3f});')

TOP = 250      # y of top-zone chips

def chip(a, b, icon, text, sub=None, y=TOP, color="#d9a8ff", snd="pop"):
    i = nid("c")
    H.append(f'<div class="wrap" style="top:{y}px"><div class="chip" id="{i}" style="--c:{color};opacity:0"><span class="ci">{svg(icon, 70, color, 1.8)}</span>'
             f'<span class="ct"><b>{text}</b>{f"<u>{sub}</u>" if sub else ""}</span><i class="shine"></i></div></div>')
    appear(i, a, b); shine(i, a); draw(i, a); sfx(a, snd, 0.45, f=800 + (n[0] * 53) % 400, seed=n[0])
    return i

def thumb(a, b, k, label="YE WALI VIDEO"):
    i = nid("t")
    H.append(f'<div class="wrap persp" style="top:80px"><div class="thumb" id="{i}" style="opacity:0"><img src="assets/thumb{k}.jpg"/>'
             f'<div class="tl"><span>{svg("play", 30, "#fff", 2)}</span><b>{label}</b></div><i class="shine"></i></div></div>')
    T(f'tl.fromTo("#{i}", {{opacity:0, y:-120, scale:0.82, rotationX:32, filter:"blur(16px)"}}, {{opacity:1, y:0, scale:1, rotationX:0, filter:"blur(0px)", duration:0.75, ease:"expo.out"}}, {a:.3f});')
    T(f'tl.to("#{i}", {{scale:1.035, duration:{max(b - a - 0.9, 0.3):.2f}, ease:"sine.inOut"}}, {a + 0.75:.3f});')
    T(f'tl.to("#{i}", {{opacity:0, y:-90, scale:0.9, rotationX:-24, filter:"blur(12px)", duration:0.42, ease:"power3.in"}}, {b:.3f}); tl.set("#{i}", {{opacity:0, visibility:"hidden"}}, {b + 0.44:.3f});')
    shine(i, a + 0.1)
    sfx(a, "whoosh", 0.55, seed=k); sfx(a + 0.55, "pop", 0.4, f=620); sfx(b, "swipe", 0.45, seed=k + 20)

def tap_ring(t, x, y, color="#d9a8ff"):
    i = nid("r"); H.append(f'<div class="rip" id="{i}" style="left:{x - 70}px;top:{y - 70}px;border-color:{color}"></div>')
    T(f'tl.set("#{i}", {{opacity:0.9, scale:0.3}}, {t:.3f}); tl.to("#{i}", {{opacity:0, scale:2.0, duration:0.7, ease:"expo.out"}}, {t:.3f});')

# ------------------------------------------------------------------ graphics per segment
# 0 intro: "30 SECOND MEIN YOUTUBER BANATA HOON"
a0, b0 = CUTS[0]["at"] + 0.1, CUTS[0]["at"] + CUTS[0]["len"] + 0.05
i0 = nid("h")
H.append(f'<div class="wrap" style="top:130px"><div class="hero" id="{i0}" style="opacity:0">'
         f'<div class="ring"><svg width="250" height="250" viewBox="0 0 250 250"><circle cx="125" cy="125" r="108" stroke="rgba(190,130,255,0.22)" stroke-width="12" fill="none"/>'
         f'<circle id="{i0}rg" cx="125" cy="125" r="108" stroke="url(#gr0)" stroke-width="12" fill="none" stroke-linecap="round" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:0" transform="rotate(-90 125 125)"/>'
         f'<defs><linearGradient id="gr0" x1="0" x2="1"><stop offset="0" stop-color="#b57cff"/><stop offset="1" stop-color="#ffe600"/></linearGradient></defs></svg><b id="{i0}n">30</b></div>'
         f'<div class="ht"><span class="mw"><i id="{i0}w1">30 SECOND MEIN</i></span><span class="mw big"><i id="{i0}w2">YOUTUBER</i></span></div><i class="shine"></i></div></div>')
appear(i0, a0, b0, rise=60); shine(i0, a0)
T(f'tl.fromTo("#{i0}w1", {{yPercent:110}}, {{yPercent:0, duration:0.6, ease:"expo.out"}}, {a0 + 0.15:.3f}); tl.fromTo("#{i0}w2", {{yPercent:110}}, {{yPercent:0, duration:0.7, ease:"expo.out"}}, {a0 + 0.45:.3f});')
T(f'(function(){{ var o={{v:30}}; tl.to(o, {{v:0, duration:1.9, ease:"power2.inOut", onUpdate:function(){{ document.getElementById("{i0}n").textContent=String(Math.round(o.v)).padStart(2,"0"); }}}}, {a0 + 0.2:.3f}); }})();')
T(f'tl.to("#{i0}rg", {{strokeDashoffset:1, duration:1.9, ease:"power2.inOut"}}, {a0 + 0.2:.3f});')
sfx(a0, "whoosh", 0.5, seed=1)
for k in range(8): sfx(a0 + 0.3 + k * 0.22, "tick", 0.3, f=1400 + k * 80)
sfx(a0 + 2.1, "hit", 0.6, f=90)

# 1 record -> thumb 3
c = CUTS[1]; at, ln = c["at"], c["len"]
chip(at + 0.5, rt(1, 48.5), "camera", "STEP 1", sub="RECORD KARO", color="#d9a8ff")
thumb(rt(1, 48.55), at + ln + 0.35, 3)
# 2 voice -> thumb 4
c = CUTS[2]; at, ln = c["at"], c["len"]
chip(at + 0.1, rt(2, 76.0), "mic", "STEP 2", sub="VOICE / BOLNA", color="#9fd4ff")
thumb(rt(2, 76.05), at + ln + 0.35, 4)
# 3 edit -> thumb 1
c = CUTS[3]; at, ln = c["at"], c["len"]
chip(at + 0.15, rt(3, 108.7), "film", "STEP 3", sub="EDIT KAISE KARO", color="#ffd75e")
thumb(rt(3, 108.75), at + ln + 0.35, 1)
# 4 normal edit X  ->  3D edit, thumb 5
c = CUTS[4]; at, ln = c["at"], c["len"]
i4 = nid("n")
H.append(f'<div class="wrap" style="top:{TOP - 100}px"><div class="vs" id="{i4}" style="opacity:0"><div class="bad"><b>NORMAL EDIT</b><s id="{i4}s"></s></div>'
         f'<div class="good" id="{i4}g" style="opacity:0"><span>{svg("cube", 76, "#fff", 1.8)}</span><b>3D EDIT</b></div><i class="shine"></i></div></div>')
appear(i4, at + 0.1, rt(4, 138.6)); shine(i4, at + 0.1)
T(f'tl.fromTo("#{i4}s", {{scaleX:0}}, {{scaleX:1, duration:0.35, ease:"power3.out"}}, {rt(4, 135.7):.3f}); tl.to("#{i4} .bad", {{opacity:0.45, duration:0.3}}, {rt(4, 135.9):.3f});')
T(f'tl.fromTo("#{i4}g", {{opacity:0, scale:0.7, y:30}}, {{opacity:1, scale:1, y:0, duration:0.55, ease:"back.out(2)"}}, {rt(4, 137.5):.3f});')
sfx(at + 0.1, "whoosh", 0.4, seed=7); sfx(rt(4, 135.7), "hit", 0.45, f=150); sfx(rt(4, 137.5), "chime", 0.6, f=1046); sfx(rt(4, 137.55), "hit", 0.55, f=70)
thumb(rt(4, 138.75), at + ln + 0.35, 5, label="3D EDITING")
# 5 captions -> thumb 2
c = CUTS[5]; at, ln = c["at"], c["len"]
chip(at + 0.1, rt(5, 218.9), "text", "STEP 4", sub="CAPTIONS / TEXT", color="#7dffb0")
thumb(rt(5, 218.95), at + ln + 0.35, 2)
# 6 animated text > normal text
c = CUTS[6]; at, ln = c["at"], c["len"]
i6 = nid("a")
H.append(f'<div class="wrap" style="top:{TOP - 150}px"><div class="vs t6" id="{i6}" style="opacity:0"><div class="bad"><b>NORMAL TEXT</b><s id="{i6}s"></s></div>'
         f'<div class="good" id="{i6}g" style="opacity:0"><span>{svg("text", 70, "#fff", 2)}</span><b id="{i6}ty"></b></div><div class="prem" id="{i6}p" style="opacity:0">{svg("crown", 36, "#ffd75e", 2)}<b>PREMIUM</b></div><i class="shine"></i></div></div>')
appear(i6, at + 0.1, at + ln + 0.2); shine(i6, at + 0.1)
T(f'tl.fromTo("#{i6}s", {{scaleX:0}}, {{scaleX:1, duration:0.35, ease:"power3.out"}}, {rt(6, 246.5):.3f}); tl.to("#{i6} .bad", {{opacity:0.45, duration:0.3}}, {rt(6, 246.8):.3f});')
T(f'tl.fromTo("#{i6}g", {{opacity:0, scale:0.8, y:24}}, {{opacity:1, scale:1, y:0, duration:0.5, ease:"back.out(2)"}}, {rt(6, 247.35):.3f});')
T(f'(function(){{ var o={{k:0}}, s="ANIMATED TEXT"; tl.to(o, {{k:13, duration:0.9, ease:"none", onUpdate:function(){{ document.getElementById("{i6}ty").textContent=s.slice(0, Math.round(o.k)); }}}}, {rt(6, 247.5):.3f}); }})();')
T(f'tl.fromTo("#{i6}p", {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.5, ease:"back.out(2.4)"}}, {rt(6, 249.2):.3f});')
sfx(at + 0.1, "whoosh", 0.4, seed=8); sfx(rt(6, 246.5), "hit", 0.4, f=140)
for k in range(13): sfx(rt(6, 247.5) + k * 0.07, "click", 0.25, f=1500 + (k % 5) * 90)
sfx(rt(6, 249.2), "chime", 0.6, f=1175)
# 7 motion graphics tadka -> viral
c = CUTS[7]; at, ln = c["at"], c["len"]
i7 = nid("m")
H.append(f'<div class="wrap" style="top:{TOP - 130}px"><div class="card mg" id="{i7}" style="opacity:0"><div class="lab">MOTION GRAPHICS KA TADKA</div>'
         f'<svg width="740" height="190" viewBox="0 0 740 190" fill="none"><g stroke="rgba(190,130,255,0.15)"><path d="M0 40H740M0 100H740M0 160H740"/></g>'
         f'<path id="{i7}p" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1" d="M8 170 C 160 165, 260 150, 380 110 S 600 30, 732 14" stroke="url(#gm)" stroke-width="9" stroke-linecap="round"/>'
         f'<defs><linearGradient id="gm" x1="0" x2="1"><stop offset="0" stop-color="#b57cff"/><stop offset="1" stop-color="#ffe600"/></linearGradient></defs></svg>'
         f'<div class="vir" id="{i7}v" style="opacity:0">{svg("up", 40, "#7dffb0", 2.4)}<b>VIRAL</b></div><i class="shine"></i></div></div>')
appear(i7, at + 0.1, at + ln + 0.1); shine(i7, at + 0.1)
T(f'tl.to("#{i7}p", {{strokeDashoffset:0, duration:2.6, ease:"power2.inOut"}}, {rt(7, 297.0):.3f});')
T(f'tl.fromTo("#{i7}v", {{opacity:0, scale:0.6, y:20}}, {{opacity:1, scale:1, y:0, duration:0.55, ease:"back.out(2.4)"}}, {rt(7, 297.9):.3f});')
sfx(at + 0.1, "whoosh", 0.4, seed=9); sfx(rt(7, 295.3), "pop", 0.4, f=700); sfx(rt(7, 297.0), "riser", 0.3, dur=1.0); sfx(rt(7, 297.9), "chime", 0.65, f=1318)
# 8 comment / link + CTA
c = CUTS[8]; at, ln = c["at"], c["len"]
i8 = nid("k")
H.append(f'<div class="wrap" style="top:{TOP - 130}px"><div class="card cmt" id="{i8}" style="opacity:0"><div class="lab">COMMENT ME LIKHO</div>'
         f'<div class="typed"><span id="{i8}t"></span><em id="{i8}c">|</em></div><div class="lnk">{svg("link", 34, "#9fd4ff", 2)}<b>SAARE VIDEOS KA LINK</b></div><i class="shine"></i></div></div>')
appear(i8, at + 0.1, at + ln + 0.1); shine(i8, at + 0.1)
T(f'(function(){{ var o={{k:0}}, s="YOUTUBER"; tl.to(o, {{k:8, duration:0.9, ease:"none", onUpdate:function(){{ document.getElementById("{i8}t").textContent=s.slice(0, Math.round(o.k)); }}}}, {rt(8, 354.7):.3f}); }})();')
T(f'tl.to("#{i8}c", {{opacity:0, duration:0.28, yoyo:true, repeat:9}}, {at + 0.5:.3f});')
sfx(at + 0.1, "whoosh", 0.4, seed=10)
for k in range(8): sfx(rt(8, 354.7) + k * 0.11, "click", 0.3, f=1500 + (k % 4) * 110)
sfx(rt(8, 356.7), "chime", 0.55, f=988)
ca = round(DUR - 3.15, 2)
cta = ('<div class="cta" id="cta"><div class="sbtn" id="cta1" style="opacity:0">' + svg("bell", 44, "#fff", 2.2) + '<b>SUBSCRIBE</b></div>'
       '<div class="sbtn done" id="cta2" style="opacity:0">' + svg("check", 44, "#fff", 2.6) + '<b>SUBSCRIBED</b></div>'
       '<div class="crow" id="ctac" style="opacity:0"><span>' + svg("heart", 34, "#ff7ad9", 2) + '<b>LIKE</b></span><span>' + svg("chat", 34, "#9fd4ff", 2) + '<b>COMMENT</b></span><span>' + svg("plus", 34, "#d9a8ff", 2) + '<b>FOLLOW</b></span></div></div>')
T(f'tl.fromTo("#cta1", {{opacity:0, y:36, scale:0.85, filter:"blur(10px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:0.7, ease:"expo.out"}}, {ca:.3f});')
T(f'tl.to("#cta1", {{scale:0.93, duration:0.12, ease:"power2.in"}}, {ca + 1.0:.3f}); tl.to("#cta1", {{opacity:0, scale:1, duration:0.15}}, {ca + 1.12:.3f});')
T(f'tl.fromTo("#cta2", {{opacity:0, scale:0.92}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}}, {ca + 1.12:.3f});')
T(f'tl.fromTo("#cta2 path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.45, ease:"power2.out"}}, {ca + 1.2:.3f});')
T(f'tl.set("#ctac", {{opacity:1}}, {ca + 1.35:.3f}); tl.fromTo("#ctac span", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.6, ease:"expo.out", stagger:0.12}}, {ca + 1.4:.3f});')
sfx(ca, "whoosh", 0.4, seed=11); sfx(ca + 1.05, "click", 0.5, f=1700); sfx(ca + 1.17, "chime", 0.6, f=1175)
for k in range(3): sfx(ca + 1.45 + k * 0.12, "pop", 0.35, f=800 + k * 120)

# cut punch + whoosh at every cut
for i, c in enumerate(CUTS):
    if i == 0: continue
    T(f'tl.fromTo("#zoom", {{scale:1.07}}, {{scale:1.0, duration:0.75, ease:"expo.out"}}, {c["at"]:.3f});')
    T(f'tl.set("#sweep", {{opacity:1, x:-700}}, {c["at"]:.3f}); tl.to("#sweep", {{x:1700, duration:0.7, ease:"power2.inOut"}}, {c["at"]:.3f}); tl.set("#sweep", {{opacity:0}}, {c["at"] + 0.72:.3f});')
    sfx(c["at"] - 0.02, "swipe", 0.35, seed=40 + i)
T(f'tl.fromTo("#prog", {{scaleX:0}}, {{scaleX:1, duration:{DUR}, ease:"none"}}, 0);')

# ------------------------------------------------------------------ captions (Hinglish)
CAPS = {  # segment index: [(source time, text)]
 0: [(4.7, "CHALO TO MAIN"), (5.16, "30 SECOND MEIN"), (5.7, "*YOUTUBER"), (6.12, "BANATA HOON")],
 1: [(46.1, "SABSE PEHLE TUMHE"), (46.84, "VIDEO KO EKDAM"), (47.42, "ACHHE SE *RECORD"), (48.06, "KARNA HOGA"), (48.54, "USKE LIYE TO"), (49.02, "YE WALI *VIDEO"), (49.62, "DEKHO")],
 2: [(74.5, "AB *RECORDING MEIN"), (75.3, "TUM BOLOGE KAISE"), (76.06, "USKE LIYE TO"), (76.56, "YE WALI *VIDEO"), (77.28, "DEKHO")],
 3: [(105.8, "AB TUMHARI VIDEO"), (106.64, "BAN KE READY"), (107.26, "HO GAYI"), (107.6, "TO USE *EDIT"), (108.3, "KAISE KAROGE"), (108.86, "USKE LIYE TUM"), (109.26, "YE WALI *VIDEO"), (109.88, "DEKHO")],
 4: [(134.2, "AUR HAAN TUMHE"), (134.9, "NORMAL EDIT"), (135.56, "NAHI KARNA"), (135.98, "AAJ KE ZAMANE MEIN"), (136.74, "USE KOI"), (137.1, "NAHI DEKHTA"), (137.52, "TO MAIN *3D EDIT"), (138.3, "KARNA HAI"), (138.72, "JAISE VIDEO MEIN"), (139.52, "DIKHAYA GAYA HAI")],
 5: [(214.6, "AB TUMHARI VIDEO"), (215.46, "BAN KE EDIT"), (216.14, "BHI HO GAYI"), (216.64, "TO USKE ANDAR"), (217.2, "*CAPTIONS"), (217.7, "MATLAB *TEXT"), (218.2, "KAISE DALOGE"), (218.96, "USKE LIYE TUM"), (219.42, "YE WALI"), (219.8, "DEKHO")],
 6: [(245.2, "AUR HAAN TUMHE"), (245.98, "NORMAL *TEXT"), (246.66, "NAHI DALNA"), (247.12, "TO MAIN"), (247.38, "*ANIMATION WALA"), (248.18, "TEXT DALNA"), (248.74, "TABHI ZYADA"), (249.22, "*PREMIUM LAGEGA")],
 7: [(292.7, "AB TUMHARI VIDEO"), (293.62, "BAN KE EDIT"), (294.24, "HO GAYI"), (294.48, "LEKIN USKE ANDAR"), (295.26, "TUMHE *MOTION"), (295.58, "GRAPHIC KA"), (296.1, "*TADKA LAGANA HAI"), (296.76, "KYUNKI ISSE"), (297.22, "TUMHARI VIDEO"), (297.74, "AUR ZYADA *VIRAL"), (298.46, "HONE KA"), (298.76, "*CHANCES"), (299.0, "BADH JATE HAIN")],
 8: [(352.3, "AUR AGAR TUMHE"), (353.02, "SAARE VIDEO KA"), (353.72, "*LINK EK SAATH"), (354.22, "CHAHIYE TO"), (354.66, "BAS *COMMENT MEIN"), (355.26, "LIKH DO"), (355.52, "*YOUTUBER"), (355.8, "MAIN TUMHE"), (356.3, "SAARE LINK"), (357.0, "*BHEJ DUNGA")],
}
cap_html = ""; gi = 0
for si in range(len(CUTS)):
    items = CAPS[si]; c = CUTS[si]; seg_end = c["at"] + c["len"]
    for k, (st, tx) in enumerate(items):
        t0 = max(rt(si, st), c["at"] + 0.02)
        nxt = rt(si, items[k + 1][0]) if k + 1 < len(items) else seg_end
        t1 = min(nxt, t0 + 1.8) if k + 1 < len(items) else min(seg_end, t0 + 1.8)
        ws = tx.split()
        inner = "".join(f'<span class="cw{" hl" if w.startswith("*") else ""}">{w.lstrip("*")}</span>' for w in ws)
        sz = 66 if len(tx) <= 16 else (58 if len(tx) <= 20 else 52)
        cap_html += f'<div class="grp" id="g{gi}" style="opacity:0;font-size:{sz}px">{inner}</div>'
        T(f'tl.fromTo("#g{gi}", {{opacity:0, y:16, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.18, ease:"expo.out"}}, {t0:.3f}); tl.set("#g{gi}", {{opacity:0, visibility:"hidden"}}, {t1:.3f});')
        gi += 1

css = f"""
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:radial-gradient(ellipse at 50% 18%, #1c0b3a 0%, #07030f 55%, #000 100%); }}
#glow {{ position:absolute; left:0; top:0; width:1080px; height:620px; background:radial-gradient(ellipse at 50% 0%, rgba(150,80,255,0.38), rgba(0,0,0,0) 70%); }}
#card {{ position:absolute; left:0; top:{FT}px; width:1080px; height:{FH}px; overflow:hidden; background:#000; border-radius:30px; box-shadow:0 0 60px rgba(150,80,255,0.4); }}
#zoom {{ position:absolute; inset:0; transform-origin:47% 0%; }}
#vid {{ position:absolute; left:{VLEFT}px; top:0; width:{VW}px; height:{FH}px; }}
#shade {{ position:absolute; left:0; top:{FT + FH - 300}px; width:1080px; height:300px; z-index:2; background:linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,0.5)); border-radius:0 0 30px 30px; }}
#sweep {{ position:absolute; left:0; top:-120px; width:380px; height:2200px; transform:rotate(14deg); opacity:0; z-index:9; pointer-events:none; mix-blend-mode:screen; background:linear-gradient(90deg, rgba(190,120,255,0), rgba(205,160,255,0.35), rgba(190,120,255,0)); }}
#progt {{ position:absolute; left:90px; width:900px; top:{FT + FH + 22}px; height:4px; border-radius:2px; background:rgba(200,150,255,0.18); }}
#prog {{ position:absolute; left:90px; width:900px; top:{FT + FH + 22}px; height:4px; border-radius:2px; transform-origin:0 50%; background:linear-gradient(90deg,#8b3cff,#d9a8ff,#ffe600); box-shadow:0 0 14px rgba(190,120,255,0.9); }}
.wrap {{ position:absolute; left:0; width:1080px; display:flex; justify-content:center; z-index:6; pointer-events:none; }}
.persp {{ perspective:1200px; }}
.shine {{ position:absolute; top:0; bottom:0; left:0; width:45%; background:linear-gradient(100deg, rgba(255,255,255,0), rgba(255,255,255,0.18), rgba(255,255,255,0)); opacity:0; pointer-events:none; }}
.chip, .card, .thumb, .vs, .hero {{ position:relative; overflow:hidden; }}
.chip {{ display:flex; align-items:center; gap:24px; height:150px; padding:0 58px 0 34px; border-radius:75px; background:linear-gradient(150deg, rgba(44,28,82,0.94), rgba(12,8,28,0.96)); border:2.5px solid var(--c); box-shadow:0 0 56px color-mix(in srgb, var(--c) 50%, transparent), inset 0 0 30px rgba(255,255,255,0.05); }}
.ci {{ width:96px; height:96px; border-radius:50%; display:flex; align-items:center; justify-content:center; border:2px solid var(--c); background:radial-gradient(circle, rgba(255,255,255,0.1), rgba(255,255,255,0)); }}
.ct {{ display:flex; flex-direction:column; }} .ct b {{ font-weight:800; font-size:62px; color:#fff; letter-spacing:0.06em; line-height:1.05; text-shadow:0 0 24px color-mix(in srgb, var(--c) 60%, transparent); white-space:nowrap; }}
.ct u {{ text-decoration:none; font-weight:700; font-size:30px; letter-spacing:0.16em; color:var(--c); margin-top:6px; white-space:nowrap; }}
.thumb {{ width:800px; height:455px; border-radius:30px; border:3px solid rgba(217,168,255,0.85); box-shadow:0 0 70px rgba(150,80,255,0.7), 0 30px 60px rgba(0,0,0,0.6); background:#000; transform-style:preserve-3d; }}
.thumb img {{ width:100%; height:100%; object-fit:cover; display:block; }}
.tl {{ position:absolute; left:22px; top:20px; display:flex; align-items:center; gap:12px; padding:10px 22px 10px 14px; border-radius:40px; background:rgba(14,6,34,0.82); border:2px solid rgba(217,168,255,0.8); }}
.tl span {{ width:46px; height:46px; border-radius:50%; background:linear-gradient(135deg,#a45cff,#5a2bff); display:flex; align-items:center; justify-content:center; }}
.tl b {{ font-weight:800; font-size:30px; letter-spacing:0.1em; color:#fff; }}
.hero {{ width:960px; height:300px; border-radius:48px; display:flex; align-items:center; gap:40px; padding:0 50px; background:linear-gradient(150deg, rgba(44,28,82,0.94), rgba(12,8,28,0.96)); border:2.5px solid rgba(217,168,255,0.8); box-shadow:0 0 70px rgba(150,80,255,0.55); }}
.ring {{ position:relative; width:250px; height:250px; flex:none; }} .ring svg {{ position:absolute; inset:0; }}
.ring b {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:104px; color:#fff; text-shadow:0 0 30px rgba(190,120,255,0.8); }}
.ht {{ display:flex; flex-direction:column; }} .mw {{ display:block; overflow:hidden; padding-bottom:0.08em; }} .mw i {{ display:inline-block; font-style:normal; font-weight:800; color:#fff; font-size:62px; letter-spacing:0.04em; white-space:nowrap; }}
.mw.big i {{ font-size:88px; color:#ffe600; text-shadow:0 0 40px rgba(255,214,0,0.45); }}
.vs {{ width:900px; height:330px; border-radius:48px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:30px; background:linear-gradient(150deg, rgba(44,28,82,0.94), rgba(12,8,28,0.96)); border:2.5px solid rgba(217,168,255,0.75); box-shadow:0 0 60px rgba(150,80,255,0.5); }}
.vs.t6 {{ height:390px; gap:20px; }}
.bad {{ position:relative; }} .bad b {{ font-weight:800; font-size:74px; color:#fff; letter-spacing:0.05em; }}
.bad s {{ position:absolute; left:-14px; right:-14px; top:50%; height:10px; border-radius:5px; background:#ff4d6d; box-shadow:0 0 22px #ff4d6d; transform-origin:0 50%; transform:scaleX(0); text-decoration:none; }}
.good {{ display:flex; align-items:center; gap:22px; padding:16px 44px 16px 26px; border-radius:60px; background:linear-gradient(135deg,#a45cff,#5a2bff); box-shadow:0 0 56px rgba(130,70,255,0.8); }}
.good b {{ font-weight:800; font-size:76px; color:#fff; letter-spacing:0.06em; white-space:nowrap; min-width:80px; }} .good span {{ display:flex; }}
.prem {{ display:flex; align-items:center; gap:12px; padding:8px 26px; border-radius:30px; border:2px solid #ffd75e; background:rgba(40,28,6,0.7); }} .prem b {{ font-weight:800; font-size:34px; letter-spacing:0.18em; color:#ffd75e; }}
.card {{ width:860px; padding:34px 40px 36px; border-radius:48px; text-align:center; background:linear-gradient(150deg, rgba(44,28,82,0.94), rgba(12,8,28,0.96)); border:2.5px solid rgba(217,168,255,0.75); box-shadow:0 0 60px rgba(150,80,255,0.5); }}
.lab {{ font-weight:700; font-size:30px; letter-spacing:0.22em; color:#d9a8ff; }}
.mg svg {{ margin-top:14px; }} .vir {{ position:absolute; right:44px; top:96px; display:flex; align-items:center; gap:10px; padding:10px 24px; border-radius:36px; border:2px solid #7dffb0; background:rgba(8,40,26,0.8); }} .vir b {{ font-weight:800; font-size:42px; letter-spacing:0.1em; color:#7dffb0; }}
.typed {{ margin-top:14px; font-weight:800; font-size:104px; color:#fff; letter-spacing:0.04em; text-shadow:0 0 36px rgba(190,120,255,0.6); min-height:128px; white-space:nowrap; }} .typed em {{ font-style:normal; color:#ffe600; }}
.lnk {{ display:flex; justify-content:center; align-items:center; gap:12px; margin-top:6px; }} .lnk b {{ font-weight:700; font-size:30px; letter-spacing:0.14em; color:#9fd4ff; }}
.rip {{ position:absolute; width:140px; height:140px; border-radius:50%; border:6px solid #d9a8ff; opacity:0; z-index:7; }}
.grp {{ position:absolute; left:0; width:1080px; top:{FT + FH - 190}px; text-align:center; white-space:nowrap; z-index:8; }}
.cw {{ display:inline-block; margin:0 0.14em; font-weight:800; color:#fff; -webkit-text-stroke:0.14em #0b0418; paint-order:stroke fill; text-shadow:0 6px 18px rgba(8,2,24,0.7); }}
.cw.hl {{ color:#ffe600; }}
.cta {{ position:absolute; left:0; width:1080px; top:{FT + FH + 28}px; height:170px; z-index:7; }}
.sbtn {{ position:absolute; left:250px; top:0px; width:580px; height:84px; border-radius:44px; display:flex; align-items:center; justify-content:center; gap:16px; background:linear-gradient(135deg,#a45cff,#5a2bff); box-shadow:0 0 40px rgba(130,70,255,0.7); }}
.sbtn b {{ font-weight:800; font-size:42px; color:#fff; letter-spacing:0.06em; }}
.sbtn.done {{ background:rgba(20,10,44,0.85); border:2px solid rgba(217,168,255,0.85); box-shadow:0 0 36px rgba(150,80,255,0.6); }}
.crow {{ position:absolute; left:0; width:1080px; top:100px; display:flex; justify-content:center; gap:44px; opacity:0; }}
.crow span {{ display:flex; align-items:center; gap:10px; }} .crow b {{ font-weight:800; font-size:30px; color:#fff; letter-spacing:0.08em; text-shadow:0 0 18px rgba(190,120,255,0.6); }}
"""
html = f"""<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <div id="glow"></div>
  <div id="card"><div id="zoom"><video id="vid" class="clip" src="assets/video.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video></div></div>
  <div id="shade"></div>
  <audio id="aud" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="1"></audio>
  <div id="sweep"></div><div id="progt"></div><div id="prog"></div>
  {"".join(H)}
  {cap_html}
  {cta}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(JS)}
window.__timelines["main"] = tl;
</script></body></html>"""
(P / "index.html").write_text(html)
json.dump(SFX, open(P / "data" / "sfx.json", "w"))
print("dur", DUR, "graphics", n[0], "captions", gi, "sfx", len(SFX))
