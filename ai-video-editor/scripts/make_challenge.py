"""Build a daily "Papa Ki Auto" challenge video (HyperFrames project) from data.json + the voice lines.

Usage (from ai-video-editor/):
    python3 scripts/make_challenge.py channels/papa-ki-auto/projects/day01

The folder needs: data.json, assets/audio/line-NN.wav (voice), assets/audio/music.wav.
This is a NEW builder for the second channel; make_reel.py (Bhagwan + Sagar) is not touched.
Writes index.html and copies sfx + the QR into assets/. Then run HyperFrames check / snapshot / render in that folder.

data.json: {"day","hashtag","goal","collected","next_day","lines":[{"id","hi","cap":[l1,l2],"face":{eyes,mouth,brows,arms},"beat"}]}
beats: title, auto_lost, smile, goal, jar, name_card, crown, qr, tomorrow
(more beats for Day 2+ -- podium, supporters, battle, totals -- are added below as they are needed).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
CH = HERE / "channels" / "papa-ki-auto"
sys.path.insert(0, str(CH / "characters"))
from girl3 import girl_svg  # noqa: E402  (final character: girl v3)

GAP, LEAD, TAIL = 0.0, 0.3, 1.7
INR = lambda n: "₹" + format(int(n), ",") if int(n) < 1000 else "₹" + _indian(int(n))


def _indian(n):
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def wav_info(f):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32)
    hop = 16000 // 12
    rms = np.array([np.sqrt((x[i:i + hop] ** 2).mean()) for i in range(0, len(x), hop)]) if len(x) else np.zeros(1)
    thr = max(rms.max() * 0.30, 0.004)
    return dur, [bool(v > thr) for v in rms]


def talk_pair(m):
    return {"smile": ("smile", "open"), "sad": ("sad", "o"), "cat": ("cat", "open"), "wobble": ("wobble", "o"), "grin": ("grin", "open"), "open": ("smile", "open"), "o": ("smile", "o")}[m]


CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; overflow:hidden; background:#bfe5df; }
#root { position:relative; width:1080px; height:1920px; font-family:"Poppins",sans-serif; overflow:hidden; }
#world { position:absolute; inset:0; transform-origin:70% 62%; }
#wall { position:absolute; left:0; top:0; width:1080px; height:1280px;
  background: radial-gradient(ellipse at 50% 30%, rgba(255,255,255,0.35), rgba(255,255,255,0) 70%),
              repeating-linear-gradient(90deg,#cdeee8 0 70px,#bfe5df 70px 140px); }
#floor { position:absolute; left:0; top:1280px; width:1080px; height:640px;
  background: repeating-linear-gradient(180deg,#c68a5c 0 86px,#b97c50 86px 90px), #c68a5c; }
#base { position:absolute; left:0; top:1264px; width:1080px; height:26px; background:#f4efe6; border-top:4px solid #d9d1c2; border-bottom:4px solid #a86f46; }
.bgs { position:absolute; }
#char { position:absolute; left:515px; top:560px; width:580px; height:773px; transform-origin:50% 100%; }
.st { position:absolute; inset:0; opacity:0; }
.st svg { width:100%; height:100%; overflow:visible; }
.gfx { position:absolute; left:0; top:0; width:1080px; height:1920px; pointer-events:none; }
.gfx .in { position:absolute; inset:0; transform-origin:50% 50%; }
.card { position:absolute; background:#fff; border:6px solid #1d2b3a; border-radius:30px; box-shadow:0 10px 0 rgba(29,43,58,0.22); text-align:center; color:#1d2b3a; }
.lab { font-weight:700; font-size:30px; letter-spacing:.06em; color:#5b6b7a; }
.big { font-weight:900; line-height:1.05; }
.chip { display:inline-block; font-weight:800; border:5px solid #1d2b3a; border-radius:60px; padding:6px 26px; }
.stroke { -webkit-text-stroke:12px #1d2b3a; paint-order:stroke fill; }
#top { position:absolute; left:0; top:0; width:1080px; height:460px; z-index:30; }
#hash { position:absolute; left:0; top:150px; width:1080px; text-align:center; font-weight:800; font-size:34px; color:#1d2b3a; letter-spacing:.03em; }
#daytxt { position:absolute; left:0; top:186px; width:1080px; text-align:center; font-weight:900; font-size:140px; line-height:1.1; color:#ffd23f; }
#track { position:absolute; left:100px; top:340px; width:880px; height:42px; background:#fff; border:6px solid #1d2b3a; border-radius:30px; overflow:hidden; }
#fill { position:absolute; left:0; top:0; height:100%; background:linear-gradient(90deg,#27ae60,#6be38a); border-radius:30px; }
#amt { position:absolute; left:0; top:392px; width:1080px; text-align:center; font-weight:800; font-size:44px; color:#1d2b3a; }
.cap { position:absolute; left:0; top:1325px; width:1080px; padding:0 90px; text-align:center; z-index:40; }
.cap .c1 { font-weight:800; font-size:62px; line-height:1.18; color:#ffd23f; -webkit-text-stroke:11px #1d2b3a; paint-order:stroke fill; }
.cap .c2 { font-weight:800; font-size:62px; line-height:1.18; color:#ffffff; -webkit-text-stroke:11px #1d2b3a; paint-order:stroke fill; }
.cf { position:absolute; width:16px; height:26px; border-radius:4px; opacity:0; }
"""


def svg_auto(gray=False):
    y, k = ("#9aa3ad", "#7b8794") if gray else ("#ffc928", "#1f2937")
    ws = "#dfe5ea" if gray else "#bfe9ff"
    return f'''<svg viewBox="0 0 460 340" xmlns="http://www.w3.org/2000/svg" width="460" height="340">
<ellipse cx="230" cy="322" rx="200" ry="14" fill="#000" opacity="0.18"/>
<path d="M60 250 L60 132 Q60 104 100 100 L300 100 Q330 100 340 122 L376 192 L376 250 Z" fill="{y}" stroke="#1d2b3a" stroke-width="7" stroke-linejoin="round"/>
<path d="M44 108 Q54 48 120 46 L300 46 Q350 46 360 104 Z" fill="{k}" stroke="#1d2b3a" stroke-width="7" stroke-linejoin="round"/>
<rect x="88" y="114" width="156" height="72" rx="12" fill="#6b4a35" stroke="#1d2b3a" stroke-width="5"/>
<rect x="100" y="150" width="132" height="26" rx="8" fill="#8a6247"/>
<path d="M262 114 L322 114 L352 180 L262 180 Z" fill="{ws}" stroke="#1d2b3a" stroke-width="6" stroke-linejoin="round"/>
<rect x="60" y="214" width="316" height="14" fill="{k}"/>
<circle cx="376" cy="204" r="12" fill="#fff7b0" stroke="#1d2b3a" stroke-width="4"/>
<circle cx="138" cy="270" r="44" fill="#1d2b3a"/><circle cx="138" cy="270" r="22" fill="#cfd6dd" stroke="#1d2b3a" stroke-width="4"/>
<circle cx="366" cy="272" r="40" fill="#1d2b3a"/><circle cx="366" cy="272" r="19" fill="#cfd6dd" stroke="#1d2b3a" stroke-width="4"/>
</svg>'''


SVG_HEART = '''<svg viewBox="0 0 200 180" width="260" height="234" xmlns="http://www.w3.org/2000/svg"><path d="M100 168 C20 110 4 70 30 38 C54 12 92 22 100 52 C108 22 146 12 170 38 C196 70 180 110 100 168Z" fill="#ff4d79" stroke="#1d2b3a" stroke-width="9" stroke-linejoin="round"/><path d="M52 58 C60 48 74 46 82 54" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0.7"/></svg>'''
SVG_CROWN = '''<svg viewBox="0 0 220 150" width="250" height="170" xmlns="http://www.w3.org/2000/svg"><path d="M16 130 L8 40 L58 84 L110 14 L162 84 L212 40 L204 130 Z" fill="#ffd23f" stroke="#1d2b3a" stroke-width="9" stroke-linejoin="round"/><rect x="16" y="118" width="188" height="22" rx="8" fill="#f4a300" stroke="#1d2b3a" stroke-width="7"/><circle cx="110" cy="14" r="11" fill="#ff4d79" stroke="#1d2b3a" stroke-width="5"/><circle cx="8" cy="40" r="10" fill="#4cc9f0" stroke="#1d2b3a" stroke-width="5"/><circle cx="212" cy="40" r="10" fill="#4cc9f0" stroke="#1d2b3a" stroke-width="5"/></svg>'''
SVG_JAR = '''<svg viewBox="0 0 260 330" width="260" height="330" xmlns="http://www.w3.org/2000/svg"><rect x="62" y="6" width="136" height="40" rx="12" fill="#ff7a59" stroke="#1d2b3a" stroke-width="8"/><path d="M50 52 Q20 74 20 120 L20 280 Q20 318 60 318 L200 318 Q240 318 240 280 L240 120 Q240 74 210 52 Z" fill="#e6f7ff" fill-opacity="0.85" stroke="#1d2b3a" stroke-width="9" stroke-linejoin="round"/><rect x="48" y="92" width="164" height="60" rx="12" fill="#fff" stroke="#1d2b3a" stroke-width="5"/><text x="130" y="132" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="25" fill="#1d2b3a">AUTO FUND</text><path d="M44 96 C42 130 42 200 44 250" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0.8" fill="none"/></svg>'''


def coin(i, x, y):
    return (f'<div class="coin" data-layout-allow-occlusion style="position:absolute;left:{x}px;top:{y}px;width:64px;height:64px;border-radius:50%;background:#ffd23f;border:6px solid #1d2b3a;'
            f'font-weight:900;font-size:32px;line-height:52px;text-align:center;color:#1d2b3a">₹</div>')


def build(proj: Path):
    d = json.load(open(proj / "data.json"))
    audio = proj / "assets" / "audio"
    L = []
    t = LEAD
    for ln in d["lines"]:
        dur, env = wav_info(audio / f"line-{ln['id']:02d}.wav")
        L.append(dict(ln, start=round(t, 3), dur=round(dur, 3), env=env))
        t += dur + GAP
    total = round(L[-1]["start"] + L[-1]["dur"] + TAIL, 2)

    # --- character states (lip sync + blinks) ---
    keys, ev = [], []

    def kidx(st):
        k = "|".join(st)
        if k not in keys:
            keys.append(k)
        return keys.index(k)

    grid = 1 / 12
    nxt_blink = 2.6
    last = None
    for i, ln in enumerate(L):
        end_i = L[i + 1]["start"] if i + 1 < len(L) else total
        f = ln["face"]; base, talk = talk_pair(f["mouth"])
        tt = ln["start"] if i else 0.0
        while tt < end_i - 1e-6:
            rel = tt - ln["start"]
            speaking = 0 <= rel < ln["dur"] and ln["env"][min(int(rel / grid), len(ln["env"]) - 1)]
            eyes = f["eyes"]
            if tt >= nxt_blink and eyes in ("open", "sad", "star") and tt < nxt_blink + 0.14:
                eyes = "closed"
            if tt >= nxt_blink + 0.14:
                nxt_blink = tt + 3.3
            st = (eyes, talk if speaking else base, f["brows"], f["arms"])
            if st != last:
                ev.append((round(tt, 3), kidx(st))); last = st
            tt += grid
    svgs = []
    for k in keys:
        e, m, b, a = k.split("|")
        svgs.append(girl_svg(eyes=e, mouth=m, brows=b, arms=a, sweat=False))
    states_html = "".join(f'<div class="st" id="st-{i}">{s}</div>' for i, s in enumerate(svgs))

    # --- graphics beats ---
    gfx, js_beats, caps = [], [], []
    shutil.copy(CH / "assets" / "qr.jpg", proj / "assets" / "qr.jpg")
    shutil.copy(CH / "assets" / "gsap.min.js", proj / "assets" / "gsap.min.js")  # local copy: the cloud proxy blocks the CDN
    goal, coll = d["goal"], d["collected"]
    for i, ln in enumerate(L):
        s, nxt = ln["start"], (L[i + 1]["start"] if i + 1 < len(L) else total)
        dd = round(nxt - s, 3)
        bid, b = f"g{i + 1}", ln["beat"]
        hold = b == "qr" and d.get("qr_hold", True)  # qr card stays until the end unless "qr_hold": false
        keep = hold
        if hold:
            dd = round(total - s, 3)
        inner = ""
        if b == "title":
            inner = ('<div style="position:absolute;left:40px;top:600px;width:450px;text-align:center">'
                     '<div class="big stroke" style="font-size:104px;color:#ffd23f;transform:rotate(-4deg)">PAPA KI</div>'
                     '<div class="big stroke" style="font-size:150px;color:#ffd23f;transform:rotate(-4deg);margin-top:-8px">AUTO</div>'
                     '<div style="margin-top:30px"><span class="chip" style="background:#ff4d79;color:#fff;font-size:36px;transform:rotate(-3deg)">100 DAYS CHALLENGE</span></div></div>')
        elif b == "auto_lost":
            inner = ('<div id="auto-wrap" style="position:absolute;left:70px;top:760px;width:470px">'
                     f'<div id="auto-color" style="position:absolute;left:0;top:0">{svg_auto(False)}</div>'
                     f'<div id="auto-gray" style="position:absolute;left:0;top:0;opacity:0">{svg_auto(True)}</div>'
                     '<div id="chip-pehle" style="position:absolute;left:100px;top:-70px"><span class="chip" style="background:#fff;font-size:44px;color:#1d2b3a">PEHLE</span></div>'
                     '<div id="chip-aaj" style="position:absolute;left:100px;top:-70px;opacity:0"><span class="chip" style="background:#ff4d4d;font-size:44px;color:#fff">AAJ?</span></div>'
                     '<div id="qmark" class="big stroke" style="position:absolute;left:180px;top:70px;font-size:190px;color:#ff4d4d;opacity:0">?</div></div>')
        elif b == "smile":
            inner = ('<div id="heart" style="position:absolute;left:110px;top:640px">' + SVG_HEART + '</div>'
                     '<div style="position:absolute;left:20px;top:910px;width:500px;text-align:center"><span class="chip" style="background:#fff;font-size:46px;color:#1d2b3a">Papa ki muskaan</span></div>')
        elif b == "goal":
            inner = ('<div class="card" style="left:70px;top:620px;width:470px;height:430px;padding:26px 10px">'
                     '<div class="lab">GOAL</div><div class="big" style="font-size:74px;margin-top:14px;color:#16a34a">' + INR(goal) + '</div>'
                     '<div style="margin-top:20px"><span class="chip" style="background:#ffd23f;font-size:44px">100 DIN MEIN</span></div>'
                     '<div style="margin-top:14px;transform:scale(.52);transform-origin:50% 0;height:160px">' + svg_auto(False) + '</div></div>')
        elif b == "jar":
            coins = "".join(coin(k, 40 + (k % 3) * 56 + (k // 3) * 10, 252 - (k // 3) * 38) for k in range(6))
            inner = ('<div class="card" style="left:70px;top:560px;width:470px;height:210px;padding:22px 10px">'
                     '<div class="lab">ABHI JAR MEIN</div><div id="amt1" class="big" style="font-size:96px;color:#16a34a">₹0</div></div>'
                     '<div style="position:absolute;left:150px;top:790px">' + SVG_JAR + '</div>'
                     '<div style="position:absolute;left:150px;top:790px;width:260px;height:330px;overflow:hidden">' + coins + '</div>')
        elif b == "name_card":
            inner = ('<div class="card" style="left:70px;top:620px;width:470px;height:470px;padding:30px 10px">'
                     '<div class="big" style="font-size:84px;color:#16a34a">₹1 bhi do</div>'
                     '<div class="big" style="font-size:50px;margin-top:6px">=</div>'
                     '<div class="big" style="font-size:50px;margin-top:6px">naam kal ki video mein!</div>'
                     '<div id="nm" style="margin-top:26px"><span class="chip" style="background:#fff3c4;font-size:40px;color:#7a5b00">(Aapka naam yahan)</span></div></div>')
        elif b == "crown":
            inner = ('<div id="crown" style="position:absolute;left:150px;top:600px">' + SVG_CROWN + '</div>'
                     '<div id="podium" style="position:absolute;left:100px;top:770px;width:330px;height:300px;background:linear-gradient(#ffe27a,#ffc928);border:6px solid #1d2b3a;border-radius:26px 26px 0 0;text-align:center;transform-origin:50% 100%">'
                     '<div class="big" style="font-size:150px;margin-top:6px;color:#1d2b3a">1</div>'
                     '<div style="margin-top:6px"><span class="chip" style="background:#fff;font-size:34px">Aapka naam?</span></div></div>')
        elif b == "qr":
            inner = ('<div id="qrcard" class="card" style="left:70px;top:610px;width:470px;height:640px;padding:22px 20px">'
                     '<div class="big" style="font-size:46px">SCAN &amp; PAY</div>'
                     '<div style="margin:14px auto 0;width:380px;height:380px;border:5px solid #1d2b3a;border-radius:18px;overflow:hidden;background:#fff"><img src="assets/qr.jpg" style="width:100%;height:100%;object-fit:contain"></div>'
                     '<div class="big" style="font-size:50px;color:#e11d48;margin-top:20px">₹1 bhi chalega!</div></div>')
        elif b == "tomorrow":
            inner = ('<div id="tmw" style="position:absolute;left:0;top:478px;width:1080px;display:flex;justify-content:center;align-items:center;gap:22px">'
                     '<div class="big stroke" style="font-size:70px;color:#ffd23f;transform:rotate(-2deg)">KAL MILTE HAIN!</div>'
                     f'<span class="chip" style="background:#ff4d4d;color:#fff;font-size:44px">DAY {d["next_day"]}</span></div>')
        elif b == "hook":
            coins = "".join(coin(k, 8 + k * 76, 0) for k in range(6))
            inner = ('<div class="card" style="left:70px;top:560px;width:470px;height:300px;padding:22px 10px">'
                     '<div class="lab">AAPNE BHEJE</div><div id="amt1" class="big pulse" style="font-size:140px;color:#16a34a">₹0</div></div>'
                     '<div style="position:absolute;left:70px;top:890px;width:470px;height:80px">' + coins + '</div>')
        elif b == "people":
            amts = d.get("payments", [])
            chips = "".join(f'<span class="chip pulse" style="background:#fff3c4;font-size:44px;color:#1d2b3a;margin:7px">{INR(a)}</span>' for a in amts)
            inner = ('<div class="card" style="left:70px;top:600px;width:470px;height:470px;padding:26px 10px">'
                     f'<div class="big" style="font-size:78px;color:#e11d48">{len(amts)} LOG</div>'
                     '<div class="lab" style="margin-top:6px">PAPA KE AUTO KE LIYE</div>'
                     f'<div style="margin-top:24px;line-height:1.1">{chips}</div></div>')
        elif b in ("thanks", "papa_love"):
            label = "SHUKRIYA!" if b == "thanks" else "Papa se pyaar?"
            inner = (f'<div class="pulse" style="position:absolute;left:110px;top:640px">' + SVG_HEART + '</div>'
                     f'<div style="position:absolute;left:20px;top:910px;width:500px;text-align:center"><span class="chip" style="background:#fff;font-size:50px;color:#1d2b3a">{label}</span></div>')
        elif b == "names_tmw":
            inner = ('<div class="card" style="left:70px;top:620px;width:470px;height:430px;padding:30px 10px">'
                     '<div class="big" style="font-size:60px">NAAM</div>'
                     '<div class="big" style="font-size:52px;margin-top:6px;color:#16a34a">kal ki video mein</div>'
                     '<div style="margin-top:30px"><span class="chip pulse" style="background:#fff3c4;font-size:44px;color:#7a5b00">Aapka naam!</span></div></div>')
        elif b in ("msg", "msg2"):
            inner = ('<div class="card" style="left:70px;top:620px;width:470px;height:430px;padding:30px 10px">'
                     '<div class="lab">PAYMENT KIYA?</div>'
                     '<div class="big pulse" style="font-size:78px;margin-top:14px;color:#e11d48">MESSAGE KARO</div>'
                     '<div style="margin-top:26px"><span class="chip" style="background:#ffd23f;font-size:40px">naam dikhaunga</span></div></div>')
        elif b == "one_rupee":
            inner = ('<div class="card" style="left:70px;top:600px;width:470px;height:470px;padding:30px 10px">'
                     '<div class="lab">BAS EK</div><div class="big pulse" style="font-size:190px;color:#16a34a">₹1</div>'
                     '<div class="big" style="font-size:46px;margin-top:6px">papa ke auto ke liye</div></div>')
        elif b == "challenge":
            inner = ('<div class="card" style="left:70px;top:590px;width:470px;height:560px;padding:26px 14px">'
                     '<div class="lab" style="color:#e11d48">KAL KI CHALLENGE</div>'
                     '<div class="big" style="font-size:54px;margin-top:16px">Sirf wahi pay karo jo</div>'
                     '<div class="big pulse" style="font-size:60px;margin-top:10px;color:#16a34a">papa se SABSE zyada pyaar</div>'
                     '<div class="big" style="font-size:54px;margin-top:10px">karte hain</div></div>')
        else:
            raise SystemExit(f"unknown beat {b}")
        gfx.append(f'<div id="{bid}" class="clip gfx" data-start="{s}" data-duration="{dd}" data-track-index="2"><div class="in" id="{bid}in">{inner}</div></div>')
        js_beats.append(dict(id=bid, beat=b, start=s, dur=dd, keep=keep))
        c1, c2 = ln["cap"]
        caps.append(f'<div id="cap{i + 1}" class="clip cap" data-start="{s}" data-duration="{round(nxt - s - 0.02, 3)}" data-track-index="5"><div class="in" id="cap{i + 1}in"><div class="c1">{c1}</div><div class="c2">{c2}</div></div></div>')

    # --- audio / sfx ---
    sfxdir = proj / "assets" / "audio"
    for n in ("pop", "whoosh-short", "ding", "shimmer", "whoosh"):
        shutil.copy(HERE / "sfx" / f"{n}.wav", sfxdir / f"sfx-{n}.wav")
    au = []
    for i, ln in enumerate(L):
        au.append(f'<audio id="vo{i + 1}" class="clip" src="assets/audio/line-{ln["id"]:02d}.wav" data-start="{ln["start"]}" data-duration="{ln["dur"]}" data-track-index="3" data-volume="{d.get('voice_volume', 1)}"></audio>')
    au.append(f'<audio id="music" class="clip" src="assets/audio/{d.get("music", "music.wav")}" data-start="0" data-duration="{total}" data-track-index="6" data-volume="{d.get("music_volume", 0.3)}"></audio>')
    sfx_plan = {"title": [("whoosh-short", 0.0, 0.5), ("shimmer", 0.15, 0.4)], "auto_lost": [("pop", 0.0, 0.5)], "smile": [("pop", 0.0, 0.4)], "goal": [("pop", 0.0, 0.5)],
                "jar": [("pop", 0.0, 0.4), ("ding", 0.9, 0.5)], "name_card": [("pop", 0.0, 0.5)], "crown": [("shimmer", 0.35, 0.5), ("pop", 0.0, 0.4)],
                "qr": [("whoosh-short", 0.0, 0.5), ("ding", 0.3, 0.4)], "tomorrow": [("pop", 0.0, 0.5)], "hook": [("pop", 0.0, 0.5), ("ding", 0.9, 0.5)], "people": [("pop", 0.0, 0.5)], "thanks": [("pop", 0.0, 0.4)], "names_tmw": [("pop", 0.0, 0.5)], "msg": [("pop", 0.0, 0.5)], "msg2": [("pop", 0.0, 0.5)], "papa_love": [("pop", 0.0, 0.4)], "one_rupee": [("pop", 0.0, 0.5), ("ding", 0.3, 0.4)], "challenge": [("pop", 0.0, 0.5)]}
    k = 0
    for bt in js_beats:
        for name, off, vol in sfx_plan.get(bt["beat"], []):
            k += 1
            au.append(f'<audio id="sfx{k}" class="clip" src="assets/audio/sfx-{name}.wav" data-start="{round(bt["start"] + off, 3)}" data-duration="0.9" data-track-index="7" data-volume="{round(vol * d.get('sfx_gain', 1), 3)}"></audio>')

    # confetti (deterministic)
    cols = ["#ff4d79", "#ffd23f", "#4cc9f0", "#6be38a", "#a78bfa"]
    cf = "".join(f'<div class="cf" data-layout-allow-occlusion id="cf{i}" style="left:{(i * 67) % 1000 + 30}px;top:{480 + (i * 41) % 90}px;background:{cols[i % 5]}"></div>' for i in range(26))

    fill_px = max(10, round(868 * coll / goal, 1))
    data = dict(today=d.get("today", d["collected"]), total=total, ev=ev, beats=js_beats, fill=fill_px, coll=coll, nlines=len(L), starts=[l["start"] for l in L], durs=[l["dur"] for l in L])
    js = JS.replace("__DATA__", json.dumps(data))
    html = f'''<!doctype html>
<html lang="hi" data-resolution="portrait">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
  <div id="scene" class="clip" data-start="0" data-duration="{total}" data-track-index="0" data-layout-allow-overlap>
    <div id="world">
      <div id="wall"></div>
      <svg class="bgs" style="left:760px;top:470px" width="250" height="300" viewBox="0 0 250 300"><rect x="10" y="10" width="230" height="280" rx="14" fill="#9fd8f2" stroke="#f4efe6" stroke-width="14"/><path d="M125 10 V290 M10 150 H240" stroke="#f4efe6" stroke-width="10"/><circle cx="190" cy="70" r="26" fill="#ffe27a"/><path d="M10 250 Q80 200 150 240 T240 220 V290 H10Z" fill="#8fd69a" opacity="0.9"/></svg>
      <div id="floor"></div><div id="base"></div>
      <svg class="bgs" style="left:20px;top:1010px" width="190" height="270" viewBox="0 0 190 270"><path d="M50 270 L62 200 H128 L140 270Z" fill="#c9674a" stroke="#1d2b3a" stroke-width="6"/><path d="M95 200 C60 150 20 130 12 60 C60 70 90 120 95 200Z M95 200 C100 130 130 80 178 40 C170 110 130 160 95 200Z" fill="#45b36b" stroke="#1d2b3a" stroke-width="6" stroke-linejoin="round"/></svg>
      {''.join(gfx)}
      <div id="char">{states_html}</div>
    </div>
    {cf}
    <div id="top" class="clip" data-start="0" data-duration="{total}" data-track-index="9"><div id="hash">{d["hashtag"]}</div><div id="daytxt" class="stroke">DAY {d["day"]}</div>
      <div id="track"><div id="fill" style="width:{fill_px}px"></div></div><div id="amt">{INR(coll)} / {INR(goal)}</div></div>
    {''.join(caps)}
    {''.join(au)}
  </div>
</div>
<script>
{js}
</script>
</body></html>'''
    (proj / "index.html").write_text(html)
    print(f"built {proj/'index.html'}  total {total}s  lines {len(L)}  states {len(keys)}  html {len(html)//1024} KB")


JS = r"""
window.__timelines = window.__timelines || {};
const D = __DATA__;
const tl = gsap.timeline({ paused: true });
let cur = null;
for (const [t, i] of D.ev) { if (cur !== null) tl.set("#st-" + cur, { opacity: 0 }, t); tl.set("#st-" + i, { opacity: 1 }, t); cur = i; }
tl.from("#char", { y: 70, opacity: 0, duration: 0.5, ease: "back.out(1.4)" }, 0.05);
tl.to("#char", { scaleY: 1.012, duration: 1.7, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(D.total / 1.7) - 1) }, 0.6);
tl.from("#daytxt", { scale: 0.5, opacity: 0, duration: 0.55, ease: "back.out(2.2)" }, 0.05);
tl.from("#hash", { y: -30, opacity: 0, duration: 0.4 }, 0.1);
tl.from("#track", { scaleX: 0.2, opacity: 0, duration: 0.45, ease: "power3.out" }, 0.2);
tl.from("#fill", { width: 0, duration: 0.9, ease: "power2.out" }, 0.5);
tl.from("#amt", { y: 20, opacity: 0, duration: 0.4 }, 0.5);
const cp = (n) => D.starts.map((s, i) => [s, i]);
D.starts.forEach((s, i) => {
  const e = "#cap" + (i + 1) + "in", dur = (D.starts[i + 1] || D.total) - s;
  tl.fromTo(e, { scale: 0.86, opacity: 0, y: 24 }, { scale: 1, opacity: 1, y: 0, duration: 0.28, ease: "back.out(1.8)" }, s);
});
function confetti(t0, n, x0) {
  for (let i = 0; i < n; i++) {
    const id = "#cf" + i;
    tl.fromTo(id, { opacity: 1, y: 0, x: (i % 2 ? 1 : -1) * 20, rotation: 0 }, { y: 520 + (i * 37) % 300, x: ((i * 53) % 260) - 130, rotation: 200 + i * 40, duration: 1.7, ease: "power1.in" }, t0 + i * 0.03);
    tl.to(id, { opacity: 0, duration: 0.3 }, t0 + 1.5 + i * 0.03);
  }
}
for (const b of D.beats) {
  const g = "#" + b.id + "in", s = b.start;
  tl.fromTo(g, { scale: 0.6, opacity: 0, y: 40 }, { scale: 1, opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.7)" }, s);
  if (!b.keep) tl.to(g, { opacity: 0, y: -24, scale: 0.96, duration: 0.25, ease: "power2.in" }, s + b.dur - 0.3);
  if (b.beat === "title") { confetti(s + 0.1, 26); tl.to("#world", { scale: 1.04, duration: 0.5, ease: "power2.out" }, s); tl.to("#world", { scale: 1, duration: 0.6, ease: "power2.inOut" }, s + 0.7); }
  if (b.beat === "auto_lost") {
    const m = s + b.dur * 0.55;
    tl.to("#auto-color", { opacity: 0, duration: 0.5 }, m); tl.to("#auto-gray", { opacity: 1, y: 6, duration: 0.5 }, m);
    tl.to("#chip-pehle", { opacity: 0, duration: 0.2 }, m); tl.fromTo("#chip-aaj", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, m + 0.1);
    tl.fromTo("#qmark", { opacity: 0, scale: 0.3, rotation: -20 }, { opacity: 1, scale: 1, rotation: 8, duration: 0.5, ease: "back.out(2.4)" }, m + 0.2);
  }
  if (b.beat === "smile") { tl.to("#heart", { scale: 1.12, duration: 0.55, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 50%" }, s + 0.4); tl.to("#world", { scale: 1.05, duration: b.dur - 0.2, ease: "sine.inOut" }, s); tl.to("#world", { scale: 1, duration: 0.5, ease: "power2.inOut" }, s + b.dur - 0.15); }
  tl.to("#" + b.id + " .pulse", { scale: 1.07, duration: 0.5, yoyo: true, repeat: Math.max(1, Math.floor(b.dur / 0.5) - 1), ease: "sine.inOut", transformOrigin: "50% 50%" }, s + 0.6);
  if (b.beat === "hook") {
    tl.fromTo("#" + b.id + " .coin", { y: -160, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, stagger: 0.1, ease: "bounce.out" }, s + 0.4);
    const o = { v: 0 }; tl.to(o, { v: D.today, duration: 0.9, ease: "power2.out", onUpdate: () => { document.getElementById("amt1").textContent = "₹" + Math.round(o.v).toLocaleString("en-IN"); } }, s + 0.45);
    tl.to("#fill", { backgroundColor: "#ffd23f", duration: 0.2, yoyo: true, repeat: 1 }, s + 0.5);
  }
  if (b.beat === "goal") { tl.from("#" + b.id + " .card .big", { scale: 0.5, duration: 0.5, ease: "back.out(2.2)" }, s + 0.25); }
  if (b.beat === "jar") {
    tl.fromTo("#" + b.id + " .coin", { y: -160, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, stagger: 0.1, ease: "bounce.out" }, s + 0.4);
    const o = { v: 0 }; tl.to(o, { v: D.coll, duration: 0.9, ease: "power2.out", onUpdate: () => { document.getElementById("amt1").textContent = "₹" + Math.round(o.v).toLocaleString("en-IN"); } }, s + 0.45);
    tl.to("#amt", { scale: 1.12, duration: 0.25, yoyo: true, repeat: 1, transformOrigin: "50% 50%" }, s + 0.5);
    tl.to("#fill", { backgroundColor: "#ffd23f", duration: 0.2, yoyo: true, repeat: 1 }, s + 0.5);
  }
  if (b.beat === "name_card") { tl.to("#nm", { scale: 1.08, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 50%" }, s + 0.7); }
  if (b.beat === "crown") {
    tl.fromTo("#podium", { scaleY: 0 }, { scaleY: 1, duration: 0.5, ease: "back.out(1.6)" }, s + 0.05);
    tl.fromTo("#crown", { y: -260, rotation: -25, opacity: 0 }, { y: 0, rotation: 0, opacity: 1, duration: 0.7, ease: "bounce.out" }, s + 0.35);
    tl.to("#crown", { y: -10, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut" }, s + 1.2); confetti(s + 0.6, 26);
  }
  if (b.beat === "qr") { tl.to("#qrcard", { scale: 1.035, duration: 0.6, yoyo: true, repeat: Math.floor((b.dur - 1) / 0.6), ease: "sine.inOut", transformOrigin: "50% 50%" }, s + 0.8); }
  if (b.beat === "tomorrow") { tl.to("#tmw", { scale: 1.05, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 50%" }, s + 0.6); }
}
window.__timelines["main"] = tl;
tl.seek(0);
"""

if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
