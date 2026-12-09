"""Short 4 ("paisa wala" money / daily-streak video): full-frame talking video + money-style motion graphics.
Usage: python3 scripts/make_money.py projects/short4   (writes index.html + data/sfx.json)
Gold / green glass chips and cards in the top zone, Hinglish captions in the lower zone, ending CTA at the bottom.
Everything is original (no logos of the app, no copied assets)."""
import json, sys, re
from pathlib import Path

P = Path(sys.argv[1]); DUR = 82.3
ICONS = {
 "coin": '<circle cx="12" cy="12" r="9"/><path d="M14.8 9.2c-.5-1-1.5-1.5-2.8-1.5-1.6 0-2.8.8-2.8 2s1 1.7 2.8 2c1.8.3 2.8.9 2.8 2.1s-1.2 2.1-2.8 2.1c-1.4 0-2.4-.6-2.9-1.6M12 6v1.7M12 16.3V18"/>',
 "q": '<circle cx="12" cy="12" r="9"/><path d="M9.3 9.2a2.8 2.8 0 1 1 4.2 2.4c-.9.6-1.5 1.1-1.5 2.2M12 17.2v.3"/>',
 "swap": '<path d="M4 8h14M14 4l4 4-4 4M20 16H6M10 12l-4 4 4 4"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3M12 15v2"/>',
 "check": '<path d="M4 12.5l5 5L20 6.5"/>',
 "heart": '<path d="M12 21s-7.5-4.7-9.6-9.3C.9 8.3 2.8 4.5 6.5 4.5c2 0 3.7 1.1 5.5 3.2 1.8-2.1 3.5-3.2 5.5-3.2 3.7 0 5.6 3.8 4.1 7.2C19.5 16.3 12 21 12 21z"/>',
 "chat": '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',
 "plus": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v10M7 12h10"/>',
 "bell": '<path d="M12 2a6 6 0 0 0-6 6v3.6c0 .8-.3 1.5-.8 2.1L4 15.2V17h16v-1.8l-1.2-1.5a3.3 3.3 0 0 1-.8-2.1V8a6 6 0 0 0-6-6zM9.5 20a2.6 2.6 0 0 0 5 0"/>',
 "up": '<path d="M12 20V5M6 11l6-6 6 6"/>',
 "flame": '<path d="M12 2c1 4 5 5.5 5 11a5 5 0 0 1-10 0c0-2 1-3.2 2-4 0 1.6.8 2.4 1.6 2.4C10 8 10.5 4.5 12 2z"/>',
 "wallet": '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M16 13.5h2.5"/>',
 "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 "tap": '<path d="M9 11V5a1.8 1.8 0 0 1 3.6 0v5l4.4.8a2 2 0 0 1 1.6 2.3L17.7 19a2 2 0 0 1-2 1.6H11a2 2 0 0 1-1.6-.8L5.5 14.5a1.7 1.7 0 0 1 2.6-2.2L9 13"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.4 8-8 9-4.6-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L16 9.5"/>',
 "spark": '<path d="M12 2l2 7 7 2-7 2-2 7-2-7-7-2 7-2z"/>',
}
def svg(n, s, c="#ffd75e", sw=1.7):
    p = ICONS[n].replace("<path ", '<path pathLength="1" ').replace("<circle ", '<circle pathLength="1" ').replace("<rect ", '<rect pathLength="1" ')
    return f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

H, JS, SFX = [], [], []
def T(s): JS.append(s)
def sfx(t, kind, gain=0.5, **kw): SFX.append({"t": round(t, 3), "kind": kind, "gain": gain, **kw})
def appear(i, a, b, rise=34):
    T(f'tl.fromTo("#{i}", {{opacity:0, y:{rise}, scale:0.93, filter:"blur(12px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:0.55, ease:"expo.out"}}, {a:.3f});')
    T(f'tl.to("#{i}", {{opacity:0, y:-20, scale:0.97, filter:"blur(8px)", duration:0.3, ease:"power2.in"}}, {b:.3f}); tl.set("#{i}", {{opacity:0, visibility:"hidden"}}, {b + 0.32:.3f});')
def shine(i, a):
    T(f'tl.set("#{i} .shine", {{opacity:1, x:-420}}, {a + 0.2:.3f}); tl.to("#{i} .shine", {{x:1200, duration:0.9, ease:"power2.inOut"}}, {a + 0.2:.3f}); tl.set("#{i} .shine", {{opacity:0}}, {a + 1.12:.3f});')
def float_(i, a, b):
    T(f'tl.fromTo("#{i}", {{rotation:-0.6}}, {{rotation:0.6, duration:{max(b - a, 0.5):.2f}, ease:"sine.inOut"}}, {a:.3f});') if False else None

n = [0]
def nid(p="e"): n[0] += 1; return f"{p}{n[0]}"

def chip(a, b, icon, text, y=250, sub=None, color="#ffd75e", snd="pop"):
    i = nid("c")
    H.append(f'<div class="wrap" style="top:{y}px"><div class="chip" id="{i}" style="--c:{color};opacity:0"><span class="ci">{svg(icon, 64, color, 1.8)}</span>'
             f'<span class="ct"><b>{text}</b>{f"<u>{sub}</u>" if sub else ""}</span><i class="shine"></i></div></div>')
    appear(i, a, b); shine(i, a)
    T(f'tl.fromTo("#{i} .ic path, #{i} .ic circle, #{i} .ic rect", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.7, ease:"power2.out"}}, {a + 0.1:.3f});')
    sfx(a, snd, 0.45, f=900 + (n[0] * 37) % 300, seed=n[0])

def stat(a, b, label, pre, val, dec, suf, sub=None, y=230, count=(0.2, 1.5), sub2=None, sub2_at=None, big_color="#ffd75e"):
    i = nid("s")
    H.append(f'<div class="wrap" style="top:{y}px"><div class="card" id="{i}" style="opacity:0"><div class="lab">{label}</div>'
             f'<div class="big" style="color:{big_color}"><span class="pre">{pre}</span><span id="{i}v">{(0):.{dec}f}</span><span class="suf">{suf}</span></div>'
             f'<div class="sub" id="{i}sub">{sub or ""}</div><div class="sub sub2" id="{i}sub2" style="opacity:0">{sub2 or ""}</div><i class="shine"></i></div></div>')
    appear(i, a, b); shine(i, a)
    c0, c1 = a + count[0], a + count[1]
    T(f'(function(){{ var o={{v:0}}; tl.to(o, {{v:{val}, duration:{c1 - c0:.2f}, ease:"power2.out", onUpdate:function(){{ document.getElementById("{i}v").textContent=o.v.toFixed({dec}); }}}}, {c0:.3f}); }})();')
    T(f'tl.fromTo("#{i} .big", {{scale:1.0}}, {{scale:1.07, duration:0.18, yoyo:true, repeat:1, ease:"power2.out"}}, {c1:.3f});')
    if sub2_at:
        T(f'tl.to("#{i}sub", {{opacity:0, duration:0.2}}, {sub2_at:.3f}); tl.fromTo("#{i}sub2", {{opacity:0, y:14}}, {{opacity:1, y:0, duration:0.5, ease:"expo.out"}}, {sub2_at + 0.1:.3f});')
    sfx(a, "whoosh", 0.4, seed=n[0])
    t = c0
    while t < c1: sfx(t, "tick", 0.3, f=1500 + 90 * int((t - c0) * 10)); t += 0.14
    sfx(c1, "chime", 0.5, f=1046)

def tap(t, x, y, color="#5dffa0"):
    i = nid("t")
    H.append(f'<div class="rip" id="{i}" style="left:{x - 60}px;top:{y - 60}px;border-color:{color}"></div>')
    T(f'tl.set("#{i}", {{opacity:0.9, scale:0.3}}, {t:.3f}); tl.to("#{i}", {{opacity:0, scale:1.9, duration:0.6, ease:"expo.out"}}, {t:.3f});')
    sfx(t, "click", 0.5, f=1800)

def button(a, b, text, done_text, press, y=300, color="#5dffa0"):
    i = nid("b")
    H.append(f'<div class="wrap" style="top:{y}px"><div class="btn" id="{i}" style="opacity:0"><span id="{i}a">{svg("tap", 54, "#06140c", 2.2)}<b>{text}</b></span>'
             f'<span id="{i}b" style="opacity:0;position:absolute">{svg("check", 54, "#06140c", 3)}<b>{done_text}</b></span><i class="shine"></i></div></div>')
    appear(i, a, b); shine(i, a)
    T(f'tl.to("#{i}", {{scale:0.92, duration:0.1, ease:"power2.in"}}, {press:.3f}); tl.to("#{i}", {{scale:1, duration:0.4, ease:"back.out(3)"}}, {press + 0.1:.3f});')
    T(f'tl.to("#{i}a", {{opacity:0, duration:0.12}}, {press + 0.05:.3f}); tl.to("#{i}b", {{opacity:1, duration:0.2}}, {press + 0.12:.3f});')
    tap(press, 540, y + 55, color)

def ladder(a, b):
    i = nid("l")
    H.append(f'<div class="wrap" style="top:230px"><div class="card chart" id="{i}" style="opacity:0"><div class="lab">STREAK KA CHAAL</div>'
             f'<svg width="820" height="300" viewBox="0 0 820 300" fill="none"><g stroke="rgba(255,215,94,0.12)"><path d="M0 60H820M0 140H820M0 220H820"/></g>'
             f'<path id="{i}p" pathLength="1" style="stroke-dasharray:1;stroke-dashoffset:1" d="M10 270 C 150 268, 220 262, 330 240 S 540 120, 810 24" stroke="url(#{i}g)" stroke-width="9" stroke-linecap="round"/>'
             f'<defs><linearGradient id="{i}g" x1="0" x2="1"><stop offset="0" stop-color="#5dffa0"/><stop offset="1" stop-color="#ffd75e"/></linearGradient></defs>'
             f'<circle id="{i}d" cx="10" cy="270" r="13" fill="#fff" style="opacity:0"/></svg>'
             f'<span class="dl" id="{i}l1" style="left:36px;top:226px">DAY 1 · $0.002</span><span class="dl" id="{i}l2" style="left:300px;top:196px">DAY 2</span>'
             f'<span class="dl" id="{i}l3" style="left:470px;top:158px">DAY 3</span><span class="dl big91" id="{i}l4" style="right:30px;top:20px">DAY 91+ · $5.5</span><i class="shine"></i></div></div>')
    appear(i, a, b); shine(i, a)
    T(f'tl.to("#{i}p", {{strokeDashoffset:0, duration:4.4, ease:"power1.inOut"}}, 20.2);')
    T(f'tl.set("#{i}d", {{opacity:1}}, {a + 0.4:.3f});')
    for k, t in ((1, a + 0.5), (2, 20.3 + 0.0), (3, 21.15)):
        pass
    return i

DEFAULT_L = None

# ------------------------------------------------------------------ graphics timeline (times = voice timings)
# hook
stat(0.15, 3.7, "FREE FIRE KE LIYE", "₹", 500, 0, " DAILY?", sub="DAILY FREE PAISA?", count=(0.25, 1.4))
chip(3.95, 6.6, "coin", "$5.5 DAILY", sub="DAY 91+ PAR", y=230)
chip(6.75, 9.5, "swap", "$1 ≈ ₹90", y=230, color="#5dffa0")
stat(9.8, 13.95, "SAADHE PAANCH DOLLAR", "≈ ₹", 500, 0, " / DAY", sub="DAILY FREE", count=(0.2, 1.3))
chip(14.05, 16.1, "swap", "DAILY KAM-ZYADA", y=240, color="#9fd4ff")
button(16.15, 19.6, "CHECK IN", "CHECKED IN", 16.95, y=260)
# ladder 19.8 - 25.8
lid = ladder(19.8, 25.8)
T(f'tl.fromTo("#{lid}l1", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.4, ease:"expo.out"}}, 20.0);'); sfx(20.0, "pop", 0.4, f=700)
T(f'tl.fromTo("#{lid}l2", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.4, ease:"expo.out"}}, 20.5);'); sfx(20.5, "pop", 0.4, f=800)
T(f'tl.fromTo("#{lid}l3", {{opacity:0, y:12}}, {{opacity:1, y:0, duration:0.4, ease:"expo.out"}}, 21.3);'); sfx(21.3, "pop", 0.4, f=900)
T(f'tl.fromTo("#{lid}l4", {{opacity:0, y:12, scale:0.8}}, {{opacity:1, y:0, scale:1, duration:0.5, ease:"back.out(2)"}}, 24.9);'); sfx(24.9, "chime", 0.55, f=988)
T(f'(function(){{ var o={{u:0}}, pa=document.getElementById("{lid}p"), L=pa.getTotalLength(), d=document.getElementById("{lid}d"); tl.to(o, {{u:1, duration:4.4, ease:"power1.inOut", onUpdate:function(){{ var q=pa.getPointAtLength(o.u*L); d.setAttribute("cx", q.x); d.setAttribute("cy", q.y); }}}}, 20.2); }})();')
stat(25.95, 33.9, "90 DIN KE BAAD", "$", 5.5, 1, " DAILY", sub="TAB TAK STREAK BANAO", count=(0.2, 1.3), sub2="PROMOTIONAL BONUS · RESULTS VARY", sub2_at=31.3)
chip(29.7, 33.9, "coin", "DAILY FREE MILTA RAHEGA", y=620, color="#5dffa0") if False else None
chip(34.4, 36.8, "q", "KYUN NAHI LETE?", y=250, color="#ff9fb4")
chip(36.9, 39.8, "user", "LOGIN KAISE KARE?", y=250, color="#9fd4ff")
chip(39.9, 44.0, "user", "STEP 1", sub="GOOGLE SE LOGIN", y=240)
# privacy blur over the account list
H.append('<div id="blur" style="opacity:0"></div>')
T('tl.set("#blur", {opacity:1, visibility:"visible"}, 43.6); tl.set("#blur", {opacity:0, visibility:"hidden"}, 51.9);')
chip(44.1, 47.2, "lock", "KOI BHI ACCOUNT", sub="PRIVATE — BLUR KIYA", y=240, color="#ffd75e")
chip(47.3, 50.2, "shield", "APNA GMAIL LAGAO", y=240, color="#5dffa0")
chip(50.3, 52.7, "check", "LOGIN DONE", y=240, color="#5dffa0")
chip(52.8, 56.3, "flame", "STEP 2", sub="DAILY STREAK PAR TAP", y=240, color="#ff9a3c")
chip(56.4, 59.9, "spark", "REWARD PAGE", sub="DAY-WISE EARNING", y=240, color="#ffd75e")
button(60.0, 63.4, "CHECK IN", "CHECKED IN", 61.8, y=260)
chip(63.5, 65.6, "flame", "FLAME ON", sub="STREAK START", y=240, color="#ff9a3c", snd="hit")
stat(65.7, 66.6, "", "", 0, 0, "") if False else None
chip(65.7, 69.2, "up", "BALANCE ADD HOTA JAYEGA", y=240, color="#5dffa0")
chip(69.3, 73.0, "wallet", "REDEEM", sub="WAHAN SE PAISA NIKALO", y=240, color="#ffd75e")
# comment typing
cid = nid("k")
H.append(f'<div class="wrap" style="top:240px"><div class="card cmt" id="{cid}" style="opacity:0"><div class="lab">COMMENT ME LIKHO</div>'
         f'<div class="typed"><span id="{cid}t"></span><em id="{cid}c">|</em></div><i class="shine"></i></div></div>')
appear(cid, 73.2, 76.7); shine(cid, 73.2); sfx(73.2, "whoosh", 0.4, seed=5)
T(f'(function(){{ var o={{n:0}}; tl.to(o, {{n:5, duration:0.9, ease:"none", onUpdate:function(){{ document.getElementById("{cid}t").textContent="money".slice(0, Math.round(o.n)); }}}}, 74.7); }})();')
for k in range(5): sfx(74.7 + k * 0.18, "click", 0.35, f=1500 + k * 90)
T(f'tl.to("#{cid}c", {{opacity:0, duration:0.3, yoyo:true, repeat:5}}, 73.8);')
chip(76.8, 79.2, "link", "LINK COMMENT ME", sub="WEBSITE KA LINK", y=240, color="#9fd4ff")
chip(79.3, 82.3, "coin", "JAO, PAISA KAMAO", y=240, color="#5dffa0", snd="hit")
# ending CTA
ca = 79.3
cta = ('<div class="cta" id="cta"><div class="sbtn" id="cta1" style="opacity:0">' + svg("bell", 44, "#fff", 2.2) + '<b>SUBSCRIBE</b></div>'
       '<div class="sbtn done" id="cta2" style="opacity:0">' + svg("check", 44, "#fff", 2.6) + '<b>SUBSCRIBED</b></div>'
       '<div class="crow" id="ctac" style="opacity:0"><span>' + svg("heart", 34, "#ff7ad9", 2) + '<b>LIKE</b></span><span>' + svg("chat", 34, "#9fd4ff", 2) + '<b>COMMENT</b></span><span>' + svg("plus", 34, "#ffd75e", 2) + '<b>FOLLOW</b></span></div></div>')
T(f'tl.fromTo("#cta1", {{opacity:0, y:36, scale:0.85, filter:"blur(10px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:0.7, ease:"expo.out"}}, {ca:.3f});')
T(f'tl.to("#cta1", {{scale:0.93, duration:0.12, ease:"power2.in"}}, {ca + 1.15:.3f}); tl.to("#cta1", {{opacity:0, scale:1, duration:0.15}}, {ca + 1.27:.3f});')
T(f'tl.fromTo("#cta2", {{opacity:0, scale:0.92}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}}, {ca + 1.27:.3f});')
T(f'tl.fromTo("#cta2 path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.45, ease:"power2.out"}}, {ca + 1.35:.3f});')
T(f'tl.set("#ctac", {{opacity:1}}, {ca + 1.5:.3f}); tl.fromTo("#ctac span", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.6, ease:"expo.out", stagger:0.12}}, {ca + 1.55:.3f});')
sfx(ca, "whoosh", 0.4, seed=9); sfx(ca + 1.2, "click", 0.5, f=1700); sfx(ca + 1.32, "chime", 0.6, f=1175)
for k in range(3): sfx(ca + 1.6 + k * 0.12, "pop", 0.35, f=800 + k * 120)

# ------------------------------------------------------------------ captions (Hinglish, hand-written from the transcript)
CAP = """0.0|BHAI TUMHE
0.3|FREE FIRE KA *500
1.2|*RUPAY MIL RAHA HAI
1.8|TUM LOG KYUN
2.2|NAHI LE RAHE?
2.8|YAHAN PAR DEKHO
3.9|*5.5 *DOLLAR
5.4|TUMHE DAILY
6.2|MIL RAHA HAI
6.6|EK DOLLAR APPROX
7.7|*90 RUPEES KA
8.3|TO SAMAJH LO
9.9|YE *SAADHE PAANCH
11.0|MATLAB *500 RUPAY
11.9|DAILY KA FREE
12.9|FIRE KA MIL RAHA
13.8|AUR YAHAN PAR
14.1|DAILY KAM-ZYADA
14.9|HOTA RAHTA
15.4|AUR YE DEKHO
16.1|MAIN *CHECK IN
16.7|PAR DABAUNGA
17.4|AUR DEKHO
18.1|YE MUJHE ITNA
18.7|DOLLAR MILEGA
19.4|AAPKO *PEHLE DIN
20.2|DUSRE DIN
21.0|TEESRE DIN
21.8|CHAUTHE DIN
22.4|AISE HOTE HOTE
23.5|LAST DIN PAR
25.3|AAPKO *5.5 DOLLAR
27.6|AAPKA SET
28.4|HO JAYEGA
28.8|PHIR ITNA HI
29.5|AAPKO *DAILY
30.1|FREE MEIN
30.6|MILTA RAHEGA
31.3|*90 DIN KE BAAD
32.4|AISE HI MILTA
33.0|RAHEGA BHAI
34.1|FREE FIRE
35.5|AAP LOG KYUN
36.2|NAHI LE RAHE?
36.9|AUR MAIN AAPKO
37.7|BATAATA HOON
38.0|KI ISME ACCOUNT
38.8|LOGIN KAISE
39.3|KARNA HAI
39.9|YAHAN PAR AAP
40.5|LOG DEKHO
41.3|YAHAN PAR AAPKO
42.1|AA JAANA HAI
43.0|APNE *GOOGLE SE
43.9|LOGIN KARTE HO
44.5|PHIR KOI SA BHI
45.3|EK ACCOUNT
45.9|USE KAR SAKTE HO
46.9|MAIN KOI SA BHI
47.8|APNA *GMAIL
48.9|LAGA RAHA HOON
49.4|THEEK HAI
49.7|USKE BAAD AAP
50.8|YAHAN PAR LOGIN
51.7|HO JAOGE TO
52.7|AAP LOG DEKHO
53.5|AAPKO YAHAN PAR
54.0|*DAILY STREAK
54.8|PAR DABA DENA HAI
55.9|AUR YAHAN PAR
56.3|YE DEKHO
58.2|JAB AAP AAOGE
59.5|TO YAHAN PAR
60.1|*CHECK IN AAYEGA
60.9|TO AAP LOG AISE
61.5|*CHECK IN PAR
62.0|DABA DO
62.3|KI AAPKA WO
62.7|*FLAME HO JAYEGA
63.3|FIR AAPKA WO
63.9|UTNA
64.4|*BALANCE ADD
65.1|HOTA JAYEGA
65.7|AUR YAHAN PAR
66.2|*REDEEM KA OPTION
66.9|HAI THEEK HAI
67.8|APNE WAHAN SE
69.0|DABAKAR YAHAN SE
69.8|APNA *PAISA
70.3|NIKAL SAKTE HO
71.0|BHAI HAR EK
72.1|CHEEZ KAR SAKTE HO
73.1|TO AGAR AAPKO
73.7|ISKA *LINK CHAHIYE
74.5|TO BAS AAP LOG
75.0|COMMENT MEIN
75.4|LIKH DO *MONEY
76.8|MAIN AAPKE
77.4|COMMENT SECTION MEIN
78.2|YE WALA WEBSITE
79.7|KA *LINK
80.0|BHEJ DUNGA
80.4|AUR AAP LOG
81.0|JAO *PAISA KAMAO
81.9|THEEK HAI"""
caps = []
for ln in CAP.splitlines():
    t, tx = ln.split("|"); caps.append((float(t), tx))
cap_html = ""
for k, (t, tx) in enumerate(caps):
    nxt = caps[k + 1][0] if k + 1 < len(caps) else DUR
    end = min(nxt, t + 1.9)
    if nxt - end > 0.05 and end < nxt - 0.0: end = min(nxt, t + 1.9)
    ws = tx.split()
    inner = "".join(f'<span class="cw{" hl" if w.startswith("*") else ""}">{w.lstrip("*")}</span>' for w in ws)
    sz = 64 if len(tx) <= 18 else 56
    cap_html += f'<div class="grp" id="g{k}" style="opacity:0;font-size:{sz}px">{inner}</div>'
    T(f'tl.fromTo("#g{k}", {{opacity:0, y:16, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.18, ease:"expo.out"}}, {t:.3f}); tl.set("#g{k}", {{opacity:0, visibility:"hidden"}}, {end:.3f});')

# ------------------------------------------------------------------ page
css = """
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; overflow:hidden; background:#000; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:#000; }
#vid { position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }
#top { position:absolute; left:0; top:0; width:1080px; height:760px; z-index:2; background:linear-gradient(180deg, rgba(0,0,0,0.62), rgba(0,0,0,0.30) 55%, rgba(0,0,0,0)); }
#bot { position:absolute; left:0; top:1150px; width:1080px; height:770px; z-index:2; background:linear-gradient(0deg, rgba(0,0,0,0.66), rgba(0,0,0,0.3) 55%, rgba(0,0,0,0)); }
#blur { position:absolute; left:0; top:0; width:1080px; height:1632px; z-index:3; backdrop-filter:blur(38px); -webkit-backdrop-filter:blur(38px); background:rgba(6,12,8,0.35); visibility:hidden; }
.wrap { position:absolute; left:0; width:1080px; display:flex; justify-content:center; z-index:6; pointer-events:none; }
.shine { position:absolute; top:0; bottom:0; left:0; width:45%; background:linear-gradient(100deg, rgba(255,255,255,0), rgba(255,255,255,0.18), rgba(255,255,255,0)); opacity:0; pointer-events:none; }
.chip, .card, .btn { position:relative; overflow:hidden; }
.chip { display:flex; align-items:center; gap:22px; height:136px; padding:0 52px 0 30px; border-radius:68px; background:linear-gradient(150deg, rgba(14,30,22,0.94), rgba(6,12,9,0.96)); border:2.5px solid var(--c); box-shadow:0 0 50px color-mix(in srgb, var(--c) 45%, transparent), inset 0 0 30px rgba(255,255,255,0.04); }
.ci { width:84px; height:84px; border-radius:50%; display:flex; align-items:center; justify-content:center; border:2px solid var(--c); background:radial-gradient(circle, rgba(255,255,255,0.09), rgba(255,255,255,0)); }
.ct { display:flex; flex-direction:column; justify-content:center; }
.ct b { font-weight:800; font-size:48px; color:#fff; letter-spacing:0.05em; white-space:nowrap; text-shadow:0 0 22px color-mix(in srgb, var(--c) 60%, transparent); line-height:1.1; }
.ct u { text-decoration:none; font-weight:700; font-size:26px; letter-spacing:0.14em; color:var(--c); margin-top:6px; white-space:nowrap; }
.card { width:900px; padding:34px 40px 36px; border-radius:48px; text-align:center; background:linear-gradient(150deg, rgba(14,30,22,0.94), rgba(6,12,9,0.96)); border:2.5px solid rgba(255,215,94,0.75); box-shadow:0 0 60px rgba(255,200,60,0.35), inset 0 0 40px rgba(255,255,255,0.04); }
.lab { font-weight:700; font-size:28px; letter-spacing:0.22em; color:#5dffa0; }
.big { font-weight:800; font-size:142px; line-height:1.15; text-shadow:0 0 42px rgba(255,200,60,0.5); white-space:nowrap; }
.big .suf { font-size:54px; color:#fff; letter-spacing:0.04em; margin-left:8px; } .big .pre { margin-right:4px; }
.sub { font-weight:700; font-size:30px; letter-spacing:0.16em; color:#fff; opacity:0.92; }
.sub2 { position:absolute; left:0; right:0; bottom:36px; color:#ffd75e; font-size:26px; }
.chart { height:480px; padding:28px 40px; text-align:left; } .chart svg { position:absolute; left:40px; top:100px; overflow:visible; }
.dl { position:absolute; opacity:0; font-weight:800; font-size:26px; letter-spacing:0.1em; color:#fff; padding:8px 16px; border-radius:20px; background:rgba(0,0,0,0.55); border:1.5px solid rgba(93,255,160,0.6); white-space:nowrap; }
.big91 { color:#ffd75e; border-color:#ffd75e; font-size:30px; }
.btn { display:flex; align-items:center; justify-content:center; width:640px; height:120px; border-radius:60px; background:linear-gradient(135deg,#5dffa0,#1fd170); box-shadow:0 0 54px rgba(60,255,150,0.6); }
.btn span { display:flex; align-items:center; gap:18px; } .btn b { font-weight:800; font-size:48px; color:#06140c; letter-spacing:0.08em; }
.rip { position:absolute; width:120px; height:120px; border-radius:50%; border:6px solid #5dffa0; opacity:0; z-index:7; pointer-events:none; }
.typed { margin-top:18px; font-weight:800; font-size:112px; color:#fff; letter-spacing:0.04em; text-shadow:0 0 36px rgba(255,215,94,0.5); min-height:140px; } .typed em { font-style:normal; color:#ffd75e; }
.cmt { padding-bottom:40px; }
.grp { position:absolute; left:0; width:1080px; top:1318px; text-align:center; white-space:nowrap; z-index:8; }
.cw { display:inline-block; margin:0 0.14em; font-weight:800; color:#fff; -webkit-text-stroke:0.14em #05110a; paint-order:stroke fill; text-shadow:0 6px 18px rgba(0,0,0,0.7); }
.cw.hl { color:#ffd75e; }
.cta { position:absolute; left:0; width:1080px; top:1450px; height:170px; z-index:7; }
.sbtn { position:absolute; left:250px; top:6px; width:580px; height:88px; border-radius:44px; display:flex; align-items:center; justify-content:center; gap:16px; background:linear-gradient(135deg,#ffd75e,#ff9a3c); box-shadow:0 0 40px rgba(255,170,60,0.7); }
.sbtn b { font-weight:800; font-size:42px; color:#fff; letter-spacing:0.06em; }
.sbtn.done { background:rgba(10,24,16,0.88); border:2px solid rgba(255,215,94,0.85); box-shadow:0 0 36px rgba(255,200,60,0.5); }
.crow { position:absolute; left:0; width:1080px; top:108px; display:flex; justify-content:center; gap:44px; opacity:0; }
.crow span { display:flex; align-items:center; gap:10px; } .crow b { font-weight:800; font-size:30px; color:#fff; letter-spacing:0.08em; text-shadow:0 0 18px rgba(255,215,94,0.6); }
"""
html = f"""<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <video id="vid" class="clip" src="assets/video.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video>
  <audio id="aud" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="1"></audio>
  <div id="top"></div><div id="bot"></div>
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
(P / "data").mkdir(parents=True, exist_ok=True)
(P / "index.html").write_text(html)
json.dump(SFX, open(P / "data" / "sfx.json", "w"), indent=0)
print("graphics", n[0], "captions", len(caps), "sfx", len(SFX))
