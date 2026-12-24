"""Builds the Confident English Kit interview ad (HyperFrames project, 1080x1920) from voices/<x>/timeline.json.
Usage (from the channel dir):  python3 tools/build_cek.py projects/cek1/ad.json
ad.json: {"name", "voice_dir", "music", "music_gain"}
All art is original (CSS/SVG). Text on cards is exactly the text of Sagar's brief (section 4).
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

CH = Path(__file__).resolve().parents[1]
spec_path = Path(sys.argv[1]); S = json.load(open(spec_path)); proj = spec_path.parent
assets = proj / "assets"; (assets / "audio").mkdir(parents=True, exist_ok=True); (assets / "fonts").mkdir(exist_ok=True)
TL = json.load(open(CH / S["voice_dir"] / "timeline.json"))
UN = {u["id"]: u for u in TL["units"]}
D = round(TL["total"] + 1.8, 2)
for f in ("tick", "click", "swoosh", "impact", "ting"):
    shutil.copy(CH / "assets" / "audio" / f"{f}.wav", assets / "audio" / f"{f}.wav")
for f in ("Mukta-Bold.ttf", "Mukta-ExtraBold.ttf"):
    shutil.copy(CH / "assets" / "fonts" / f, assets / "fonts" / f)
shutil.copy(CH / S["voice_dir"] / "voice.wav", assets / "audio" / "voice.wav")

def T(i): return UN[i]["speech_start"]
def E(i): return UN[i]["speech_end"]
def ST(i): return UN[i]["start"]
def wt(i, sub, default=None):
    for w in UN[i]["words"]:
        if sub.lower() in w["t"].lower(): return w["s"]
    return default if default is not None else T(i)
# scene starts: hook, pain, promise, demo, more, warning, offer, cta
st = [0.0, ST("u3"), ST("u7"), ST("u10"), ST("u16"), ST("u27"), ST("u31"), ST("u34")]
en = st[1:] + [D]

# ---------------------------------------------------------------- captions (word by word, up to 3 words)
KEY = re.compile(r"\d|free|fee|deposit|confident|kit|download|ruk|blank|fresher|salary|naukri|99", re.I)
cap_data = []
for u in TL["units"]:
    words = u["cap"].split(); Wd = u["words"]; M, N = len(words), len(Wd)
    starts = [Wd[min(N - 1, int(i * N / M))]["s"] for i in range(M)]
    for i in range(1, M): starts[i] = max(starts[i], starts[i - 1] + 0.05)
    ends = starts[1:] + [u["speech_end"]]
    for i, x in enumerate(words):
        cap_data.append({"t": x, "s": round(starts[i], 3), "e": round(max(ends[i], starts[i] + 0.14), 3), "k": "g" if KEY.search(x) else "", "u": u["id"]})
chunks, cur = [], []
for c in cap_data:
    if cur and (len(cur) >= 3 or cur[-1]["u"] != c["u"]): chunks.append(cur); cur = []
    cur.append(c)
if cur: chunks.append(cur)
cap_html = ""
for ci, ch in enumerate(chunks):
    cap_html += f'<div class="cap" id="cap{ci}">' + "".join(f'<span class="w {w["k"]}" id="w{ci}_{wi}">{w["t"]}</span>' for wi, w in enumerate(ch)) + "</div>\n"
cap_js = json.dumps([[{"s": w["s"], "e": w["e"]} for w in ch] for ch in chunks])

# ---------------------------------------------------------------- characters
def person(p, who):
    if who == "hr":
        skin, hair, suit, shirt, tie = "#d9a066", "#2b2b33", "#36445f", "#f3f3f3", "#c0392b"
    else:
        skin, hair, suit, shirt, tie = "#e8b27a", "#15121a", "#2f7bd6", "#ffffff", ""
    extra = ""; face = ""
    if who == "hr":
        face = ('<g fill="none" stroke="#1b1b22" stroke-width="7"><circle cx="158" cy="236" r="31" fill="rgba(255,255,255,.22)"/><circle cx="242" cy="236" r="31" fill="rgba(255,255,255,.22)"/><path d="M189 236H211"/></g>'
                 '<path d="M146 282 C170 262 230 262 254 282 C238 300 162 300 146 282Z" fill="#2b2b33"/>')
        extra = f'<path d="M200 380 L214 392 L222 480 L200 500 L178 480 L186 392Z" fill="{tie}"/>'
        brows = '<path d="M130 196 L186 208" stroke="#2b2b33" stroke-width="9" stroke-linecap="round"/><path d="M270 196 L214 208" stroke="#2b2b33" stroke-width="9" stroke-linecap="round"/>'
        mouths = '<g class="{p}m-n"><path d="M176 308 Q200 318 224 308" stroke="#7a3b2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    else:
        extra = ('<path d="M150 372 L200 430 L250 372" fill="#e9edf5"/><rect x="186" y="395" width="28" height="70" rx="6" fill="#ffd23d"/>')
        brows = ('<path class="{p}brow" d="M132 190 Q158 176 186 192" stroke="#15121a" stroke-width="9" fill="none" stroke-linecap="round"/>'
                 '<path class="{p}brow" d="M268 190 Q242 176 214 192" stroke="#15121a" stroke-width="9" fill="none" stroke-linecap="round"/>')
        mouths = ('<g class="{p}m-n"><path d="M176 296 Q200 312 224 296" stroke="#8a3a2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
                  '<g class="{p}m-w" opacity="0"><path d="M174 304 Q187 292 200 304 Q213 316 226 304" stroke="#8a3a2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
                  '<g class="{p}m-o" opacity="0"><ellipse cx="200" cy="304" rx="20" ry="15" fill="#5a1f18"/><ellipse cx="200" cy="311" rx="11" ry="6" fill="#d35a5a"/></g>')
    mouths = mouths.replace("{p}", p); brows = brows.replace("{p}", p)
    hairp = (f'<path d="M108 226 C98 112 158 98 200 98 S302 112 292 226 C284 158 252 140 200 140 S116 158 108 226Z" fill="{hair}"/>' if who == "hr" else
             f'<path d="M106 222 C96 100 160 84 204 86 S306 104 294 224 C290 150 262 126 204 130 S112 150 106 222Z" fill="{hair}"/><path d="M118 150 C150 122 210 120 282 150 C250 110 150 108 118 150Z" fill="{hair}"/>')
    return (f'<svg viewBox="0 0 400 520" class="ppl">'
            f'<path d="M14 520 C14 410 84 366 200 366 S386 410 386 520Z" fill="{suit}"/>'
            f'<path d="M150 366 L200 440 L250 366Z" fill="{shirt}"/>{extra}'
            f'<rect x="168" y="304" width="64" height="76" rx="14" fill="{skin}"/>'
            f'<ellipse cx="108" cy="240" rx="14" ry="26" fill="{skin}"/><ellipse cx="292" cy="240" rx="14" ry="26" fill="{skin}"/>'
            f'<ellipse cx="200" cy="232" rx="90" ry="102" fill="{skin}"/>{hairp}'
            f'<g id="{p}eyes"><ellipse cx="160" cy="236" rx="17" ry="20" fill="#fff"/><ellipse cx="240" cy="236" rx="17" ry="20" fill="#fff"/>'
            f'<circle id="{p}pl" cx="160" cy="240" r="9" fill="#1b1b22"/><circle id="{p}pr" cx="240" cy="240" r="9" fill="#1b1b22"/></g>'
            f'{brows}{mouths}{face}'
            f'<g id="{p}sweat" opacity="0"><path d="M300 168 C290 188 290 204 300 208 C310 204 310 188 300 168Z" fill="#7fd4ff"/><path d="M104 182 C97 198 97 210 104 214 C111 210 111 198 104 182Z" fill="#7fd4ff"/></g>'
            f'</svg>')

def check_svg(c="#04210f", w=52):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def x_svg(w=64):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 64 64"><path d="M12 12L52 52M52 12L12 52" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg>'

# ---------------------------------------------------------------- sfx
sfx = []
t_ = 0.3
while t_ < E("u1") + 0.2:
    sfx.append(("tick", round(t_, 2), 0.4)); t_ += 0.55
for t in st[1:]: sfx.append(("swoosh", round(t - 0.05, 2), 0.45))
POPS = []
def pop(t, v=0.5): POPS.append(round(t, 2)); sfx.append(("click", round(t, 2), v))

R3 = [T("u8"), wt("u8", "सालरी", T("u8") + (E("u8") - T("u8")) * 0.55), T("u9")]
for t in R3: pop(t)
pop(T("u1"), 0.5); pop(T("u2"), 0.5)
pop(T("u11a")); pop(T("u11b")); pop(T("u12")); pop(T("u13"))
GAPS = [(E("u11a"), UN["u11a"]["gap_after"]), (E("u11b"), UN["u11b"]["gap_after"]), (E("u14"), UN["u14"]["gap_after"])]
sfx.append(("ting", round(T("u15"), 2), 0.8))
pop(T("u17")); pop(T("u18")); pop(T("u20")); pop(T("u21")); pop(T("u22")); pop(T("u23")); pop(T("u24")); pop(T("u26"))
sfx.append(("impact", round(st[5] + 0.05, 2), 0.5))
REG = [wt("u28", "registration", T("u28") + 1.9), wt("u28", "security", T("u28") + 3.2), wt("u28", "training", T("u28") + 4.6)]
for t in REG: pop(t, 0.6)
pop(T("u30"))
pop(T("u31")); pop(T("u32")); sfx.append(("ting", round(T("u33"), 2), 0.7)); sfx.append(("impact", round(T("u33"), 2), 0.35))
BTN = T("u35") - 0.1
sfx.append(("swoosh", round(BTN, 2), 0.6)); sfx.append(("ting", round(BTN + 0.3, 2), 0.5))

def adur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(assets / "audio" / f"{f}.wav")], capture_output=True, text=True).stdout)

# music: soft beat, ducked under the voice (sidechain), a bit lower in the demo
demo_a, demo_b = ST("u10"), ST("u16")
gain = S.get("music_gain", 0.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CH / "assets" / "audio" / S["music"]), "-i", str(CH / S["voice_dir"] / "voice.wav"), "-filter_complex",
                f"[0:a]volume={gain},volume=enable='between(t,{demo_a},{demo_b})':volume=0.6,apad,atrim=0:{D}[m];"
                f"[m][1:a]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=500[d];[d]afade=t=out:st={D - 2}:d=2[o]", "-map", "[o]", "-ar", "48000", str(assets / "audio" / "music.wav")], check=True)
audio_html = (f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{TL["total"]:.2f}" data-track-index="3" data-volume="1"></audio>\n'
              f'<audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="{min(D, adur("music")):.2f}" data-track-index="4" data-volume="1"></audio>\n')
for i, (f, t, v) in enumerate(sfx):
    audio_html += (f'<audio id="sfx{i}" class="clip" src="assets/audio/{f}.wav" data-start="{max(0, t):.2f}" data-duration="{adur(f):.2f}" '
                   f'data-track-index="{5 + i % 4}" data-volume="{v}"></audio>\n')

# ---------------------------------------------------------------- html
html = r"""<!doctype html>
<html lang="hi" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{font-family:"MuktaB";src:url("assets/fonts/Mukta-Bold.ttf")}
@font-face{font-family:"MuktaX";src:url("assets/fonts/Mukta-ExtraBold.ttf")}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#05070f}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Poppins","MuktaB",sans-serif;color:#fff;
  --gold:#ffc83d;--green:#22e27a;--red:#ff3b4e;--navy:#0e1738;--orange:#ff8a1f}
.hi{font-family:"MuktaB","Poppins",sans-serif}.hx{font-family:"MuktaX","Poppins",sans-serif}
.disp{font-family:"Archivo Black","Poppins",sans-serif}
#bg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 28%,#16285a 0%,#0a1230 48%,#04060e 100%)}
#glow1{position:absolute;left:-200px;top:200px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(255,200,61,.22),transparent 65%)}
#glow2{position:absolute;right:-250px;top:900px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(34,226,122,.14),transparent 65%)}
#warnbg{position:absolute;inset:0;background:radial-gradient(100% 60% at 50% 35%,rgba(255,90,30,.38),rgba(120,10,10,.45) 60%,rgba(20,0,0,.6));opacity:0}
.scene{position:absolute;inset:0;opacity:0}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:40;pointer-events:none}
.ppl{display:block;width:100%;height:auto}
#wall{position:absolute;left:0;top:0;width:1080px;height:1100px;background:linear-gradient(180deg,#1c2b57,#142046)}
#win{position:absolute;left:60px;top:300px;width:220px;height:300px;border-radius:14px;border:8px solid #2a3a73;background:linear-gradient(180deg,#5aa6e6,#1b3b7a);opacity:.55}
#desk{position:absolute;left:-20px;top:1130px;width:1120px;height:800px;border-radius:30px 30px 0 0;background:linear-gradient(180deg,#8a5a2e,#5c3a1c);border-top:10px solid #b07a42;z-index:3}
.big{position:absolute;left:30px;width:1020px;text-align:center;line-height:1.05;-webkit-text-stroke:10px #000;paint-order:stroke fill;font-weight:800}
#t1{top:315px;font-size:112px;color:var(--gold)}
#t1b{top:340px;font-size:120px;color:#ff6b4a;opacity:0}
.bub{position:absolute;background:#fff;color:#1a1a2a;border-radius:46px;border:6px solid #cfd6ff;box-shadow:0 10px 0 rgba(0,0,0,.3)}
.card{position:absolute;left:70px;width:940px;border-radius:44px;background:linear-gradient(180deg,#1b2a5c,#0e1738);border:5px solid rgba(255,200,61,.7);box-shadow:0 16px 0 rgba(0,0,0,.35),0 0 60px rgba(255,200,61,.22)}
.pill{display:inline-block;padding:10px 30px;border-radius:40px;background:linear-gradient(180deg,#ffe27a,#ffb300);color:#1a1100;font-weight:800;letter-spacing:.06em}
.lab{font-size:32px;letter-spacing:.14em;font-weight:800;color:#8fa4ff}
.row{position:absolute;left:90px;width:900px;height:195px;border-radius:40px;background:linear-gradient(180deg,#1b2a5c,#0e1738);
  border:4px solid rgba(255,200,61,.65);display:flex;align-items:center;gap:34px;padding:0 40px;box-shadow:0 14px 0 rgba(0,0,0,.35),0 0 50px rgba(255,200,61,.22)}
.row .n{width:120px;height:120px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font-size:74px;background:linear-gradient(180deg,#ffe27a,#ffb300);color:#1a1100;box-shadow:0 0 30px rgba(255,190,0,.7)}
.row .tx{font-size:64px;line-height:1.05}
.row .tx small{display:block;font-size:38px;color:#9fb2ff;margin-top:6px}
.chip{position:absolute;left:90px;width:900px;height:190px;border-radius:40px;background:linear-gradient(180deg,#143a2b,#0a2018);border:4px solid rgba(34,226,122,.8);
  display:flex;align-items:center;gap:30px;padding:0 36px;box-shadow:0 12px 0 rgba(0,0,0,.35),0 0 40px rgba(34,226,122,.3);font-weight:800;font-size:54px;line-height:1.1}
.chip .ck{width:90px;height:90px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;flex:none}
.rc{position:absolute;left:70px;width:940px;height:270px;border-radius:40px;background:linear-gradient(180deg,#1b2a5c,#0e1738);border:5px solid rgba(255,200,61,.7);padding:26px 40px;
  box-shadow:0 14px 0 rgba(0,0,0,.35);display:flex;flex-direction:column;justify-content:center}
.rc .h{font-size:40px;color:#9fb2ff;margin-bottom:6px}.rc .q{font-size:68px;font-weight:800;line-height:1.08}
.warn{position:absolute;left:70px;width:940px;border-radius:44px;background:linear-gradient(180deg,#3a1208,#1d0804);border:6px solid var(--orange);box-shadow:0 0 70px rgba(255,120,30,.6),0 16px 0 rgba(0,0,0,.4)}
.wr{position:absolute;left:130px;width:820px;height:122px;border-radius:30px;background:rgba(0,0,0,.45);border:4px solid rgba(255,138,31,.8);display:flex;align-items:center;gap:26px;padding:0 30px;font-weight:800;font-size:56px}
.wr .x{width:76px;height:76px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center;flex:none}
.cover{position:absolute;border-radius:18px;overflow:hidden;box-shadow:0 18px 0 rgba(0,0,0,.4),0 0 50px rgba(0,0,0,.5);border:6px solid rgba(255,255,255,.85)}
.cover .ct{position:absolute;left:0;width:100%;text-align:center;font-weight:800}
.free{position:absolute;right:-8px;bottom:16px;background:var(--red);padding:6px 24px;font-weight:800;font-size:34px;transform:rotate(8deg);box-shadow:0 6px 0 rgba(0,0,0,.35)}
#ribbon{position:absolute;left:100px;top:930px;width:880px;height:84px;border-radius:14px;background:linear-gradient(180deg,#34f08a,#12b560);color:#04210f;text-align:center;font-weight:800;font-size:56px;line-height:84px;letter-spacing:.06em;box-shadow:0 8px 0 rgba(0,0,0,.35)}
#coin{position:absolute;left:455px;top:1018px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b0,#ffc83d 55%,#c98200);border:8px solid #fff1b8;box-shadow:0 0 60px rgba(255,190,0,.8);
  display:flex;align-items:center;justify-content:center;font-size:62px;color:#3a2500;font-family:"Archivo Black"}
#brand{position:absolute;left:0;top:295px;width:1080px;text-align:center;font-size:66px;font-weight:800;color:var(--gold);-webkit-text-stroke:8px #000;paint-order:stroke fill}
#price{position:absolute;left:0;top:470px;width:1080px;text-align:center;font-size:360px;line-height:1;background:linear-gradient(180deg,#fff7c0,#ffc83d 55%,#d98a00);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 12px 0 rgba(0,0,0,.75)) drop-shadow(0 0 30px rgba(0,0,0,.6))}
#dlbtn{position:absolute;left:150px;top:1340px;width:780px;height:170px;border-radius:90px;background:linear-gradient(180deg,#34f08a,#12b560);border:8px solid #fff;box-shadow:0 0 80px rgba(34,226,122,.85),0 14px 0 rgba(0,0,0,.35);
  display:flex;align-items:center;justify-content:center;gap:26px;font-weight:800;font-size:76px;color:#04210f}
.cap{position:absolute;left:0;top:1170px;width:1080px;text-align:center;opacity:0;font-weight:800;font-size:80px;line-height:1.1;z-index:30}
.cap .w{display:inline-block;margin:0 20px;-webkit-text-stroke:11px #000;paint-order:stroke fill;filter:drop-shadow(0 6px 0 rgba(0,0,0,.55))}
.cap .w.g{color:var(--gold)}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%D%%" data-width="1080" data-height="1920">
<div id="bg"></div><div id="glow1"></div><div id="glow2"></div><div id="warnbg"></div>
%%AUDIO%%

<!-- 1 HOOK -->
<div class="scene" id="s1">
 <div id="wall"></div>
 <svg id="clock" style="position:absolute;left:470px;top:600px" width="140" height="140" viewBox="0 0 140 140"><circle cx="70" cy="70" r="62" fill="#fff" stroke="#2a3a73" stroke-width="10"/><line id="hand" x1="70" y1="70" x2="70" y2="26" stroke="#c0392b" stroke-width="7" stroke-linecap="round"/><circle cx="70" cy="70" r="7" fill="#222"/></svg>
 <div style="position:absolute;left:-10px;top:560px;width:570px;height:700px">%%HR1%%</div>
 <div style="position:absolute;left:520px;top:575px;width:570px;height:700px">%%RO1%%</div>
 <div id="desk"></div>
 <div class="big disp" id="t1">Tell me<br>about yourself?</div>
 <div class="big hi" id="t1b">दिमाग... BLANK?</div>
 <div class="bub" id="dots" style="left:700px;top:660px;width:260px;height:100px;opacity:0"><svg width="260" height="100"><circle id="d1" cx="70" cy="50" r="13" fill="#1a1a2a"/><circle id="d2" cx="130" cy="50" r="13" fill="#1a1a2a"/><circle id="d3" cx="190" cy="50" r="13" fill="#1a1a2a"/></svg></div>
</div>

<!-- 2 PAIN -->
<div class="scene" id="s2">
 <div class="wallb" style="position:absolute;left:0;top:0;width:1080px;height:1100px;background:linear-gradient(180deg,#1c2b57,#142046);opacity:.55"></div>
 <div class="bub hi" id="cloud" style="left:50px;top:300px;width:980px;height:330px;padding:46px 56px;font-size:60px;line-height:1.3;font-weight:700">
   <span class="w1">मेरा</span> <span class="w1">नाम</span> <span class="w1">रोहन</span> <span class="w1">है।</span> <span class="w1">मैंने</span> <span class="w1">पढ़ाई</span> <span class="w1">पूरी</span> <span class="w1">की</span> <span class="w1">है,</span> <span class="w1">और</span> <span class="w1">मुझे</span> <span class="w1">ये</span> <span class="w1">काम</span> <span class="w1">आता</span> <span class="w1">है।</span>
 </div>
 <div id="ro2" style="position:absolute;left:280px;top:650px;width:520px;height:520px;overflow:hidden">%%RO2%%</div>
 <div class="bub hx" id="umm" style="left:610px;top:640px;width:430px;height:130px;font-size:68px;line-height:130px;text-align:center;color:#c0392b;opacity:0">umm... uhh...</div>
 <div id="vs" style="position:absolute;left:0;top:0;width:1080px;height:1200px;opacity:0">
  <div class="card" style="left:50px;top:420px;width:450px;height:430px;text-align:center;padding-top:60px"><svg width="170" height="150" viewBox="0 0 170 150"><path d="M85 30C60 14 30 14 8 24V132C30 122 60 122 85 138C110 122 140 122 162 132V24C140 14 110 14 85 30Z" fill="#ffc83d"/><path d="M85 30V138" stroke="#7a4a00" stroke-width="6"/></svg><div class="hx" style="font-size:100px;margin-top:14px;color:#fff">पढ़ना</div></div>
  <div class="card" id="vsr" style="left:580px;top:420px;width:450px;height:430px;text-align:center;padding-top:60px"><svg width="170" height="150" viewBox="0 0 170 150"><rect x="60" y="8" width="50" height="86" rx="25" fill="#22e27a"/><path d="M36 76C36 112 134 112 134 76M85 112V138" stroke="#22e27a" stroke-width="10" fill="none" stroke-linecap="round"/></svg><div class="hx" style="font-size:100px;margin-top:14px;color:#fff">बोलना</div></div>
  <div class="disp" id="neq" style="position:absolute;left:0;top:540px;width:1080px;text-align:center;font-size:160px;color:var(--red);-webkit-text-stroke:8px #000;paint-order:stroke fill">≠</div>
 </div>
</div>

<!-- 3 PROMISE -->
<div class="scene" id="s3">
 <div class="big hx" id="p3t" style="top:330px;font-size:110px;color:#fff">3 चीज़ें</div>
 <div class="row" id="pr1" style="top:470px"><div class="n disp">1</div><div class="tx hx">एक line<small>जो अभी सीखोगे</small></div></div>
 <div class="row" id="pr2" style="top:695px"><div class="n disp">2</div><div class="tx hx">Salary का जवाब<small>जो HR को पसंद आए</small></div></div>
 <div class="row" id="pr3" style="top:920px;border-color:#8fa4ff"><div class="n disp" style="background:linear-gradient(180deg,#c7d2ff,#8fa4ff)">?</div><div class="tx hx">एक ज़रूरी बात<small>सबसे end में</small></div>
   <svg id="lock" style="position:absolute;right:40px;top:60px" width="90" height="100" viewBox="0 0 90 100"><rect x="8" y="42" width="74" height="54" rx="12" fill="#8fa4ff"/><path d="M24 44V30C24 4 66 4 66 30V44" stroke="#8fa4ff" stroke-width="10" fill="none"/><circle cx="45" cy="68" r="8" fill="#0e1738"/></svg></div>
</div>

<!-- 4 DEMO -->
<div class="scene" id="s4">
 <div class="card" id="dcard" style="top:290px;height:850px">
  <div style="text-align:center;margin-top:30px"><span class="pill" style="font-size:36px">LESSON 1 · Tell me about yourself</span></div>
  <div id="e1" class="disp" style="position:absolute;left:0;top:135px;width:100%;text-align:center;font-size:72px;line-height:1.1;white-space:nowrap;font-family:Poppins;font-weight:800">I am a fresher,</div>
  <div id="e2" class="disp" style="position:absolute;left:0;top:235px;width:100%;text-align:center;font-size:66px;line-height:1.1;white-space:nowrap;font-family:Poppins;font-weight:800;color:var(--green)">but I am a quick learner.</div>
  <div style="position:absolute;left:60px;top:345px;width:820px;height:4px;background:rgba(255,200,61,.5)"></div>
  <div id="m1" style="position:absolute;left:0;top:365px;width:100%;text-align:center"><div class="lab hi">मतलब</div><div class="hx" style="font-size:58px;color:var(--gold);line-height:1.2;margin-top:4px">मैं फ्रेशर हूँ, पर जल्दी सीखता हूँ।</div></div>
  <div id="m2" style="position:absolute;left:0;top:520px;width:100%;text-align:center;padding:0 30px"><div class="lab hi">बोलने का तरीका</div><div class="hx" style="font-size:50px;color:#fff;line-height:1.2;margin-top:4px">आई एम अ फ्रेशर, बट आई एम अ क्विक लर्नर।</div></div>
  <div id="say" style="position:absolute;left:150px;top:700px;width:640px;height:84px;border-radius:44px;background:rgba(34,226,122,.16);border:4px solid var(--green);overflow:hidden;opacity:0">
    <i id="sayfill" style="position:absolute;left:0;top:0;height:100%;width:0;background:rgba(34,226,122,.55)"></i><div class="hx" style="position:relative;text-align:center;line-height:78px;font-size:48px">आप बोलिए</div></div>
  <div id="tick" style="position:absolute;left:375px;top:690px;width:110px;height:110px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;box-shadow:0 0 60px rgba(34,226,122,.9);opacity:0">%%CK1%%</div>
 </div>
</div>

<!-- 5 MORE -->
<div class="scene" id="s5">
 <div id="g1">
  <div class="card" style="top:290px;height:840px">
   <div style="text-align:center;margin-top:30px"><span class="pill" style="font-size:36px">SALARY KA JAWAB</span></div>
   <div id="sq" style="position:absolute;left:0;top:120px;width:100%;text-align:center;padding:0 30px"><div class="lab hi">सवाल</div><div style="font-size:66px;font-weight:800;line-height:1.1;margin-top:6px">What is your expected salary?</div><div class="hi" style="font-size:42px;color:#9fb2ff;margin-top:6px">आपकी अपेक्षित सैलरी क्या है?</div></div>
   <div id="sa" style="position:absolute;left:0;top:440px;width:100%;text-align:center;padding:0 30px"><div class="lab hi">जवाब</div><div style="font-size:62px;font-weight:800;line-height:1.1;margin-top:6px;color:var(--green)">As a fresher, I am open to discussion.</div><div class="hi" style="font-size:42px;color:var(--gold);margin-top:8px">फ्रेशर होने के नाते मैं बात करने को तैयार हूँ।</div><div class="hi" style="font-size:38px;color:#fff;margin-top:4px">एज़ अ फ्रेशर, आई एम ओपन टू डिस्कशन।</div></div>
  </div>
 </div>
 <div id="g2" style="opacity:0">
  <div style="position:absolute;left:0;top:285px;width:1080px;text-align:center"><span class="pill hx" style="font-size:52px">आपको खुद पूछने हैं</span></div>
  <div class="chip" id="qc1" style="top:410px"><div class="ck">%%CK2%%</div><div>What are the<br>working hours?</div></div>
  <div class="chip" id="qc2" style="top:640px"><div class="ck">%%CK2%%</div><div>Is there any training?</div></div>
  <div class="chip" id="qc3" style="top:870px"><div class="ck">%%CK2%%</div><div>On which date is the<br>salary paid?</div></div>
 </div>
 <div id="g3" style="opacity:0">
  <div class="rc" id="rc1" style="top:300px"><div class="q">Why should we hire you?</div></div>
  <div class="rc" id="rc2" style="top:600px"><div class="h hi">सवाल समझ न आए तो?</div><div class="q" style="font-size:60px">Sorry, could you repeat that, please?</div></div>
  <div class="rc" id="rc3" style="top:900px;height:230px"><div class="q">HR ka phone call</div>
    <div style="display:flex;gap:26px;margin-top:10px;align-items:center">
     <svg width="64" height="64" viewBox="0 0 64 64"><path d="M14 8H26L30 22L22 28C26 38 32 44 40 48L46 40L58 44V54C58 58 54 60 50 60C26 58 6 38 6 14C6 10 10 8 14 8Z" fill="#22e27a"/></svg>
     <svg width="72" height="56" viewBox="0 0 72 56"><rect x="4" y="6" width="64" height="44" rx="8" fill="#8fa4ff"/><path d="M6 10L36 34L66 10" stroke="#0e1738" stroke-width="5" fill="none"/></svg>
     <svg width="64" height="64" viewBox="0 0 64 64"><path d="M8 10H56V44H30L16 56V44H8Z" fill="#ffc83d"/></svg>
     <span class="hi" style="font-size:40px;color:#9fb2ff">Email · WhatsApp reply</span></div></div>
  <div id="pdfline" class="hx" style="position:absolute;left:0;top:1160px;width:1080px;text-align:center;font-size:0px"></div>
 </div>
</div>

<!-- 6 WARNING -->
<div class="scene" id="s6">
 <div class="warn" style="top:290px;height:800px">
  <svg id="tri" style="position:absolute;left:50%;margin-left:-60px;top:28px" width="120" height="108" viewBox="0 0 120 108"><path d="M60 6L114 100H6Z" fill="#ffb000" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><rect x="54" y="38" width="12" height="34" rx="6" fill="#3a1208"/><circle cx="60" cy="84" r="7" fill="#3a1208"/></svg>
  <div class="big disp" id="wt" style="top:145px;left:0;width:940px;font-size:72px;color:#ffb000;-webkit-text-stroke:8px #000;line-height:1.1">Naukri ke liye<br>paise?</div>
 </div>
 <div class="wr" id="w1" style="top:650px"><div class="x">%%X%%</div>Registration fee</div>
 <div class="wr" id="w2" style="top:795px"><div class="x">%%X%%</div>Security deposit</div>
 <div class="wr" id="w3" style="top:940px"><div class="x">%%X%%</div>Training fee</div>
 <div id="idpill" style="position:absolute;left:60px;top:1108px;width:960px;text-align:center;opacity:0"><span class="pill" style="background:linear-gradient(180deg,#34f08a,#12b560);color:#04210f;font-size:38px;padding:14px 30px">Interview book: naqli job offer ki pehchaan</span></div>
</div>

<!-- 7 OFFER -->
<div class="scene" id="s7">
 <div id="brand7" class="big" style="top:290px;font-size:62px;color:var(--gold);-webkit-text-stroke:8px #000">Confident English Kit</div>
 <div class="cover" id="cvL" style="left:40px;top:480px;width:270px;height:380px;background:linear-gradient(180deg,#1f9d63,#0b5a38)"><div class="ct hx" style="top:34px;font-size:46px;line-height:1">बच्चों की<br>Book</div><div class="ct" style="top:250px;font-size:30px;color:#caffdf">English Kit</div><div class="free">FREE</div></div>
 <div class="cover" id="cvR" style="left:770px;top:480px;width:270px;height:380px;background:linear-gradient(180deg,#e8811f,#8f4208)"><div class="ct hx" style="top:34px;font-size:46px;line-height:1">माँ-बाप की<br>Book</div><div class="ct" style="top:250px;font-size:30px;color:#ffe3c2">English Kit</div><div class="free">FREE</div></div>
 <div class="cover" id="cvC" style="left:350px;top:395px;width:380px;height:510px;background:linear-gradient(180deg,#2a4fb0,#0e1c4f);border-color:var(--gold)"><div class="ct hx" style="top:34px;font-size:58px;line-height:1;color:var(--gold)">Interview के<br>Sawal-Jawab</div>
   <svg style="position:absolute;left:105px;top:210px" width="170" height="150" viewBox="0 0 170 150"><rect x="10" y="40" width="150" height="100" rx="14" fill="#ffc83d"/><path d="M58 40V24C58 14 66 8 76 8H94C104 8 112 14 112 24V40" stroke="#ffc83d" stroke-width="12" fill="none"/><rect x="10" y="82" width="150" height="10" fill="#7a4a00"/></svg>
   <div class="ct" style="top:400px;font-size:30px;color:#cfd8ff">10 lessons</div></div>
 <div id="ribbon" class="disp">2 BOOKS FREE</div>
 <div id="coin">₹99</div>
 <div class="hx" id="once" style="position:absolute;left:60px;top:1070px;width:370px;text-align:right;font-size:50px">Ek baar ka</div>
 <div class="hx" id="three" style="position:absolute;left:650px;top:1070px;width:370px;text-align:left;font-size:50px;color:var(--gold)">3 Books</div>
</div>

<!-- 8 CTA -->
<div class="scene" id="s8">
 <div id="brand">Confident English Kit</div>
 <div id="sub" style="position:absolute;left:0;top:385px;width:1080px;text-align:center"><span class="pill" style="font-size:50px;background:linear-gradient(180deg,#34f08a,#12b560);color:#04210f">3 Books · 2 FREE</span></div>
 <div id="price" class="disp">₹99</div>
 <div class="hx" id="once8" style="position:absolute;left:0;top:830px;width:1080px;text-align:center;font-size:52px;color:#cfd8ff">Ek baar ka</div>
 <svg id="arrow" style="position:absolute;left:470px;top:930px" width="140" height="190" viewBox="0 0 140 190"><path d="M70 10V130M20 90L70 160L120 90" stroke="#22e27a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div id="dlbtn"><svg width="84" height="84" viewBox="0 0 84 84"><path d="M42 8V52M22 34L42 56L62 34M14 74H70" stroke="#04210f" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>Download Now</div>
 <div class="hi" id="mail" style="position:absolute;left:0;top:1525px;width:1080px;text-align:center;font-size:36px;color:#9fb2ff">खरीदने के बाद PDF का link email पर आएगा</div>
</div>

%%CAPS%%
<div id="flash"></div>
</div>
<script>
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const D = %%D%%, ST = %%ST%%, EN = %%EN%%;
const CAPS = %%CAPJS%%;
const P = %%P%%; const R3 = P.R3, GAPS = P.gaps;
// scenes
for (let i = 0; i < 8; i++) {
  const s = "#s" + (i + 1);
  tl.set(s, { opacity: 1 }, ST[i]);
  if (i < 7) tl.set(s, { opacity: 0 }, EN[i] + 0.12);
  if (i > 0) tl.fromTo(s, { x: 90, scale: 1.04 }, { x: 0, scale: 1, duration: 0.3, ease: "power3.out" }, ST[i]);
  if (i > 0) tl.fromTo("#flash", { opacity: 0.35 }, { opacity: 0, duration: 0.2, immediateRender: false }, ST[i]);
}
tl.fromTo("#glow1", { x: 0, y: 0 }, { x: 120, y: 80, duration: D, ease: "sine.inOut" }, 0);
tl.fromTo("#glow2", { x: 0 }, { x: -140, duration: D, ease: "sine.inOut" }, 0);
const pop = (sel, t, o) => tl.fromTo(sel, Object.assign({ scale: 0.5, opacity: 0 }, o && o.from || {}), Object.assign({ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }, o && o.to || {}), t);
const slideIn = (sel, t, x) => tl.fromTo(sel, { x: x || 700, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "back.out(1.5)" }, t);
const blink = (id, t) => { tl.to(id, { scaleY: 0.1, svgOrigin: "200 238", duration: 0.07 }, t); tl.to(id, { scaleY: 1, svgOrigin: "200 238", duration: 0.09 }, t + 0.09); };

// S1 hook
tl.fromTo("#t1", { scale: 0.8, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2)" }, 0);
tl.fromTo("#hand", { rotation: 0, svgOrigin: "70 70" }, { rotation: 360, svgOrigin: "70 70", duration: P.u2 + 1.5, ease: "none" }, 0);
tl.to(".ro1m-n", { opacity: 0, duration: 0.01 }, P.u2);
tl.to(".ro1m-w", { opacity: 1, duration: 0.01 }, P.u2);
tl.to("#ro1sweat", { opacity: 1, duration: 0.3 }, P.u2);
tl.to("#t1", { opacity: 0, scale: 0.8, duration: 0.2 }, P.u2 - 0.02);
tl.fromTo("#t1b", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, P.u2);
tl.fromTo("#dots", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3 }, P.u2 + 0.4);
["#d1", "#d2", "#d3"].forEach((d, i) => tl.fromTo(d, { scale: 0.4, svgOrigin: (70 + i * 60) + " 50" }, { scale: 1.2, svgOrigin: (70 + i * 60) + " 50", duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }, P.u2 + 0.5 + i * 0.15));
[10, -9, 6, -3, 0].forEach((x, i) => tl.to("#t1", { x, duration: 0.04, ease: "none" }, 0.05 + i * 0.04));
blink("#ro1eyes", 1.2); blink("#hr1eyes", 2.4);

// S2 pain
tl.fromTo("#cloud", { scale: 0.4, opacity: 0, y: 60 }, { scale: 1, opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }, ST[1]);
tl.fromTo(".w1", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.14, stagger: (P.u3e - P.u3 - 0.3) / 15 }, P.u3 + 0.1);
tl.fromTo("#ro2", { y: 200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, ST[1]);
tl.to(".ro2m-n", { opacity: 0, duration: 0.01 }, P.u4);
tl.to(".ro2m-o", { opacity: 1, duration: 0.01 }, P.u4);
tl.to("#ro2sweat", { opacity: 1, duration: 0.3 }, P.u4);
for (let k = 0; k < 6; k++) { tl.to(".ro2m-o", { opacity: 0, duration: 0.01 }, P.u4 + 0.3 + k * 0.5); tl.to(".ro2m-w", { opacity: 1, duration: 0.01 }, P.u4 + 0.3 + k * 0.5); tl.to(".ro2m-w", { opacity: 0, duration: 0.01 }, P.u4 + 0.55 + k * 0.5); tl.to(".ro2m-o", { opacity: 1, duration: 0.01 }, P.u4 + 0.55 + k * 0.5); }
tl.fromTo("#umm", { scale: 0.3, opacity: 0, rotation: -10 }, { scale: 1, opacity: 1, rotation: 4, duration: 0.3, ease: "back.out(2.4)" }, P.u4 + 0.4);
tl.to("#umm", { x: 8, duration: 0.08, yoyo: true, repeat: 7 }, P.u4 + 0.8);
tl.to(["#cloud", "#ro2", "#umm"], { opacity: 0, scale: 0.8, duration: 0.2 }, P.u5 - 0.05);
tl.set("#vs", { opacity: 1 }, P.u5 - 0.05);
tl.fromTo("#vs .card:first-child", { x: -700 }, { x: 0, duration: 0.35, ease: "back.out(1.5)" }, P.u5 - 0.05);
tl.fromTo("#vsr", { x: 700 }, { x: 0, duration: 0.35, ease: "back.out(1.5)" }, P.u6 - 0.05);
tl.fromTo("#neq", { scale: 0, rotation: -40 }, { scale: 1, rotation: 0, duration: 0.35, ease: "back.out(3)" }, P.u6 + 0.1);
blink("#ro2eyes", ST[1] + 1.4); blink("#ro2eyes", ST[1] + 3.6);

// S3 promise
tl.fromTo("#p3t", { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.4)" }, ST[2]);
R3.forEach((t, i) => tl.fromTo("#pr" + (i + 1), { x: -1100, rotation: -6 }, { x: 0, rotation: 0, duration: 0.35, ease: "back.out(1.6)" }, t));
tl.fromTo("#lock", { rotation: -14, svgOrigin: "45 60" }, { rotation: 14, svgOrigin: "45 60", duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }, R3[2] + 0.3);

// S4 demo
tl.fromTo("#dcard", { y: 600, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, ease: "back.out(1.4)" }, ST[3]);
tl.fromTo("#e1", { scale: 0.7, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }, P.u11a);
tl.fromTo("#e2", { scale: 0.7, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }, P.u11b);
tl.fromTo("#m1", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35 }, P.u12);
tl.fromTo("#m2", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35 }, P.u13);
GAPS.forEach(([a, g], i) => {
  tl.set("#say", { opacity: 1 }, a + 0.1);
  tl.fromTo("#sayfill", { width: "0%" }, { width: "100%", duration: g - 0.15, ease: "none" }, a + 0.1);
  tl.set("#say", { opacity: 0 }, a + g);
});
tl.fromTo("#tick", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(3)" }, P.u15);
tl.to("#tick", { scale: 1.12, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, P.u15 + 0.5);

// S5 more
tl.fromTo("#g1 .card", { y: 500, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "back.out(1.4)" }, ST[4]);
tl.fromTo("#sq", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.3 }, P.u17);
tl.fromTo("#sa", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.3 }, P.u18);
tl.set("#sq", { opacity: 0 }, 0); tl.set("#sa", { opacity: 0 }, 0);
tl.to("#g1", { x: -1100, duration: 0.3, ease: "power2.in" }, P.u19 - 0.05);
tl.set("#g2", { opacity: 1 }, P.u19 - 0.05);
tl.fromTo("#g2", { x: 900 }, { x: 0, duration: 0.35, ease: "back.out(1.4)" }, P.u19 - 0.05);
["#qc1", "#qc2", "#qc3"].forEach((id, i) => tl.fromTo(id, { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }, [P.u20, P.u21, P.u22][i]));
tl.to("#g2", { x: -1100, duration: 0.3, ease: "power2.in" }, P.u23 - 0.05);
tl.set("#g3", { opacity: 1 }, P.u23 - 0.05);
["#rc1", "#rc2", "#rc3"].forEach((id, i) => tl.fromTo(id, { x: 1100, rotation: 5 }, { x: 0, rotation: 0, duration: 0.35, ease: "back.out(1.5)" }, [P.u23 - 0.05, P.u24 - 0.05, P.u26 - 0.05][i]));
tl.to("#rc2", { scale: 1.04, duration: 0.25, yoyo: true, repeat: 1 }, P.u25);

// S6 warning
tl.to("#warnbg", { opacity: 1, duration: 0.4 }, ST[5]);
tl.to("#warnbg", { opacity: 0, duration: 0.4 }, EN[5] + 0.05);
tl.fromTo("#s6 .warn", { scale: 0.7, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }, ST[5]);
tl.fromTo("#tri", { scale: 0.5, svgOrigin: "60 60" }, { scale: 1.2, svgOrigin: "60 60", duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }, ST[5] + 0.2);
P.reg.forEach((t, i) => { tl.fromTo("#w" + (i + 1), { x: -900, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }, t - 0.05); tl.fromTo("#w" + (i + 1) + " .x", { scale: 0 }, { scale: 1, duration: 0.25, ease: "back.out(3)" }, t + 0.15); });
tl.fromTo("#idpill", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "back.out(1.6)" }, P.u30);

// S7 offer
tl.fromTo("#brand7", { y: -40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35 }, ST[6]);
tl.fromTo("#cvC", { scale: 0.3, y: 500, opacity: 0 }, { scale: 1, y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.5)" }, P.u31);
tl.fromTo("#cvL", { x: -600, opacity: 0, rotation: -12 }, { x: 0, opacity: 1, rotation: -5, duration: 0.45, ease: "back.out(1.4)" }, P.u32);
tl.fromTo("#cvR", { x: 600, opacity: 0, rotation: 12 }, { x: 0, opacity: 1, rotation: 5, duration: 0.45, ease: "back.out(1.4)" }, P.u32 + 0.15);
tl.fromTo("#ribbon", { x: 1200 }, { x: 0, duration: 0.4, ease: "power3.out" }, P.u32 + 0.5);
tl.fromTo("#coin", { scale: 0, rotation: -180 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2)" }, P.u33);
tl.fromTo("#once", { x: -80, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3 }, P.u33 + 0.4);
tl.fromTo("#three", { x: 80, opacity: 0 }, { x: 0, opacity: 1, duration: 0.3 }, P.u33 + 0.4);
tl.to("#coin", { scale: 1.08, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }, P.u33 + 0.6);

// S8 CTA
tl.fromTo("#brand", { y: -40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35 }, ST[7]);
tl.fromTo("#sub", { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }, ST[7] + 0.15);
tl.fromTo("#price", { scale: 2.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.35, ease: "power4.out" }, ST[7] + 0.3);
tl.fromTo("#once8", { opacity: 0 }, { opacity: 1, duration: 0.3 }, ST[7] + 0.7);
tl.fromTo("#arrow", { opacity: 0, y: -20 }, { opacity: 1, y: 30, duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor((D - P.u35) / 0.9) - 1) }, P.u35 - 0.3);
tl.fromTo("#dlbtn", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2.2)" }, P.btn);
tl.to("#dlbtn", { scale: 1.05, duration: 0.35, yoyo: true, repeat: 9, ease: "sine.inOut" }, P.btn + 0.6);
tl.fromTo("#mail", { opacity: 0 }, { opacity: 1, duration: 0.4 }, P.btn + 0.5);

// captions
CAPS.forEach((words, ci) => {
  const a = words[0].s, b = words[words.length - 1].e - 0.01;
  tl.set("#cap" + ci, { opacity: 1 }, a); tl.set("#cap" + ci, { opacity: 0 }, b);
  words.forEach((w, wi) => {
    const id = "#w" + ci + "_" + wi;
    tl.fromTo(id, { scale: 1, y: 0 }, { scale: 1.14, y: -4, duration: 0.12, ease: "back.out(2.5)" }, w.s);
    tl.to(id, { scale: 1, y: 0, duration: 0.12 }, Math.min(w.s + 0.16, w.e));
  });
});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
Pj = {k: round(T(k), 3) for k in ("u2", "u3", "u4", "u5", "u6", "u11a", "u11b", "u12", "u13", "u15", "u17", "u18", "u19", "u20", "u21", "u22", "u23", "u24", "u25", "u26", "u30", "u31", "u32", "u33", "u35")}
Pj["u3e"] = round(E("u3"), 3); Pj["reg"] = [round(x, 3) for x in REG]; Pj["btn"] = round(BTN, 3); Pj["R3"] = [round(x, 3) for x in R3]; Pj["gaps"] = [[round(a, 3), round(g, 3)] for a, g in GAPS]
rep = {"%%D%%": str(D), "%%AUDIO%%": audio_html, "%%CAPS%%": cap_html, "%%CAPJS%%": cap_js, "%%ST%%": json.dumps([round(x, 3) for x in st]),
       "%%EN%%": json.dumps([round(x, 3) for x in en]), "%%P%%": json.dumps(Pj), "%%HR1%%": person("hr1", "hr"), "%%RO1%%": person("ro1", "ro"),
       "%%RO2%%": person("ro2", "ro"), "%%CK1%%": check_svg("#04210f", 90), "%%CK2%%": check_svg("#04210f", 56), "%%X%%": x_svg(44)}
for k, v in rep.items(): html = html.replace(k, v)
assert "%%" not in html, re.findall(r"%%\w+%%", html)
(proj / "index.html").write_text(html)
print("built", proj / "index.html", "D", D, "scenes", [round(x, 1) for x in st])
