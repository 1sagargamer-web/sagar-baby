"""(v2: new hook, retention flashes, bg clips, sticky price tag) Builds one "bundle ad" HyperFrames project (vertical 1080x1920) for SAGAR DIGITAL SELLER.

Usage (from the channel dir):
    python3 tools/build_ad.py projects/ad1/ad.json

ad.json keys: name, voice_dir (has timeline.json + voice.wav), music, clips {name: file in Raw/}, price_old, price_new,
bundle {count, title_1, title_2}, customers, hook_badge. Scene order is fixed (7 beats = 7 voice lines):
 l1 hook, l2 "no shoot/edit/idea", l3 box reveal, l4 phone + checklist, l5 customers, l6 price, l7 BUY NOW.
Everything on screen is original art (CSS/SVG). The customer's own reel clips are shown inside the phone/box.
"""
import json
import re
import shutil
import sys
from pathlib import Path

CH = Path(__file__).resolve().parents[1]
spec_path = Path(sys.argv[1])
S = json.load(open(spec_path))
proj = spec_path.parent
assets = proj / "assets"
assets.mkdir(parents=True, exist_ok=True)
(assets / "audio").mkdir(exist_ok=True)
TL = json.load(open(CH / S["voice_dir"] / "timeline.json"))
L = TL["lines"]
D = round(TL["total"] + 1.6, 2)  # voice + short tail
shutil.copy(CH / S["voice_dir"] / "voice.wav", assets / "audio" / "voice.wav")
for f in ("music.wav", "tick.wav", "click.wav", "cash.wav", "swoosh.wav", "impact.wav", "ting.wav"):
    shutil.copy(CH / "assets" / "audio" / f, assets / "audio" / f)
for name, f in S["clips"].items():
    if not (assets / f).exists():
        shutil.copy(CH / "Raw" / f, assets / f)

# ---------------------------------------------------------------- timing
st = [e["start"] for e in L]
en = [st[i + 1] if i + 1 < len(L) else D for i in range(len(L))]  # scene i runs until the next one starts
sc = [(st[i], en[i] + (0.12 if i + 1 < len(L) else 0)) for i in range(len(L))]

# word-by-word captions: Roman Hinglish words spread over the real speech window of each line
KEY_GOLD = re.compile(r"\d|^rs$|sheru|bhai|bundle|buy|49|499|free|full|quality", re.I)
KEY_GREEN = re.compile(r"neeche|click|download|upload|turant|seedha|grow", re.I)
cap_data = []
for e in L:
    words = e["cap"].split()
    W = e.get("words") or []
    M, N = len(words), len(W)
    if N:
        # map the i-th Roman caption word to the Whisper word at the same relative place (exact 1:1 when counts match)
        starts = [W[min(N - 1, int(i * N / M))]["s"] for i in range(M)]
        for i in range(1, M):  # strictly increasing
            starts[i] = max(starts[i], starts[i - 1] + 0.05)
        ends = starts[1:] + [e["speech_end"]]
    else:
        w = [len(x) + 2 for x in words]
        a, b = e["speech_start"], e["speech_end"] + 0.05
        cum, starts, ends = 0, [], []
        for i in range(M):
            starts.append(a + (b - a) * cum / sum(w)); cum += w[i]; ends.append(a + (b - a) * cum / sum(w))
    for i, x in enumerate(words):
        k = "g" if KEY_GOLD.search(x) else ("n" if KEY_GREEN.search(x) else "")
        cap_data.append({"t": x, "s": round(starts[i], 3), "e": round(max(ends[i], starts[i] + 0.12), 3), "k": k, "line": e["id"], "exact": N == M})
# chunks of up to 3 words (never across lines)
chunks, cur = [], []
for c in cap_data:
    if cur and (len(cur) >= 3 or cur[-1]["line"] != c["line"]):
        chunks.append(cur)
        cur = []
    cur.append(c)
if cur:
    chunks.append(cur)
cap_html = ""
for ci, ch in enumerate(chunks):
    spans = "".join(f'<span class="w {w["k"]}" id="w{ci}_{wi}">{w["t"]}</span>' for wi, w in enumerate(ch))
    cap_html += f'<div class="cap" id="cap{ci}">{spans}</div>\n'
cap_js = json.dumps([[{"s": w["s"], "e": w["e"]} for w in ch] for ch in chunks])

# ---------------------------------------------------------------- media
def vid(idn, clip, start, dur, cls="", track=2, style=""):
    f = S["clips"][clip]
    return (f'<video id="{idn}" class="clip {cls}" muted playsinline src="assets/{f}" data-start="{start:.2f}" '
            f'data-duration="{dur:.2f}" data-media-start="{S["clips_start"][clip]:.2f}" data-track-index="{track}" style="{style}"></video>')

phone_tiles = ""
tile_src = [("c1", 0), ("c2", 0), ("c3", 0), ("c4", 0), ("c1", 4), ("c2", 5)]
for i, (c, off) in enumerate(tile_src):
    f = S["clips"][c]
    ms = S["clips_start"][c] + off
    phone_tiles += (f'<div class="tile t{i % 2}" style="top:{56 + (i // 2) * 372}px"><video id="pt{i}" class="clip" muted playsinline src="assets/{f}" '
                    f'data-start="{st[3]:.2f}" data-duration="{sc[3][1] - st[3]:.2f}" data-media-start="{ms:.2f}" '
                    f'data-track-index="{10 + i}"></video></div>')

# sfx: (file, absolute time, volume)
sfx = [("impact", 0.0, 0.9), ("swoosh", 0.0, 0.5), ("cash", 0.25, 0.45)]
rows_t = [st[1] + 0.15 + (sc[1][1] - st[1]) * f for f in (0.0, 0.3, 0.6)]
for t in rows_t:
    sfx.append(("tick", t, 0.8))
sfx += [("swoosh", st[2] - 0.05, 0.55), ("ting", st[2] + 0.35, 0.6)]
chk_t = [st[3] + 0.5 + (sc[3][1] - st[3]) * f for f in (0.0, 0.28, 0.56)]
for t in chk_t:
    sfx.append(("ting", t, 0.45))
sfx += [("swoosh", st[3] - 0.05, 0.5), ("swoosh", st[4] - 0.05, 0.5), ("ting", st[4] + 0.5, 0.6),
        ("swoosh", st[5] - 0.05, 0.5), ("cash", st[5] + (sc[5][1] - st[5]) * 0.45, 0.8),
        ("impact", st[5] + (sc[5][1] - st[5]) * 0.45, 0.6), ("swoosh", st[6] - 0.05, 0.6)]
tap_t = round(st[6] + (sc[6][1] - st[6]) * 0.42, 2)
sfx += [("click", tap_t, 0.9), ("impact", tap_t, 0.7), ("ting", tap_t + 0.1, 0.7)]
import subprocess
def adur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(assets / "audio" / f"{f}.wav")], capture_output=True, text=True).stdout)
audio_html = (f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{TL["total"]:.2f}" '
              f'data-track-index="3" data-volume="1"></audio>\n'
              f'<audio id="music" class="clip" src="assets/audio/{S["music"]}" data-start="0" data-duration="{D:.2f}" '
              f'data-track-index="4" data-volume="{S.get("music_volume", 0.2)}"></audio>\n')
for i, (f, t, v) in enumerate(sfx):
    audio_html += (f'<audio id="sfx{i}" class="clip" src="assets/audio/{f}.wav" data-start="{max(0, t):.2f}" '
                   f'data-duration="{adur(f):.2f}" data-track-index="{5 + i % 3}" data-volume="{v}"></audio>\n')

B = S["bundle"]
html = r"""<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#05070f}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Poppins",sans-serif;color:#fff;
  --gold:#ffc83d;--gold2:#ff9d00;--green:#22e27a;--red:#ff3b4e}
.disp{font-family:"Archivo Black","Poppins",sans-serif}
#bg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 28%,#14244d 0%,#0a1230 45%,#04060e 100%)}
#grid{position:absolute;left:-200px;top:900px;width:1480px;height:1400px;
  background:repeating-linear-gradient(90deg,rgba(255,200,61,.22) 0 2px,transparent 2px 100px),
             repeating-linear-gradient(0deg,rgba(255,200,61,.22) 0 2px,transparent 2px 100px);
  transform-origin:50% 0%;transform:perspective(700px) rotateX(62deg);opacity:.55}
#glow1{position:absolute;left:-200px;top:200px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(255,200,61,.28),transparent 65%)}
#glow2{position:absolute;right:-250px;top:900px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(34,226,122,.18),transparent 65%)}
.spark{position:absolute;width:14px;height:14px;background:var(--gold);border-radius:50%;box-shadow:0 0 18px 6px rgba(255,200,61,.6);opacity:.0}
.scene{position:absolute;inset:0;opacity:0}
.bgv{position:absolute;inset:0;opacity:.24}.bgv video{width:1080px;height:1920px;object-fit:cover}
#flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:40;pointer-events:none}
#tag{position:absolute;left:50%;top:262px;width:560px;margin-left:-280px;text-align:center;padding:12px 0;border-radius:50px;font-size:44px;letter-spacing:.04em;
  background:linear-gradient(180deg,#ffe27a,#ffb300);color:#1a1100;border:5px solid #fff4c2;box-shadow:0 0 40px rgba(255,190,0,.7);opacity:0;z-index:25}
#h-top{position:absolute;left:50%;top:272px;width:900px;margin-left:-450px;text-align:center;padding:16px 0 12px;border-radius:30px;font-size:52px;line-height:1.1;
  background:linear-gradient(180deg,#ffe27a,#ffb300);color:#1a1100;border:6px solid #fff4c2;box-shadow:0 0 60px 8px rgba(255,190,0,.65),0 10px 0 #a86a00}
#h-top small{display:block;font-family:Poppins;font-weight:800;font-size:30px;letter-spacing:.14em;margin-top:2px}
#h-price{position:absolute;left:0;top:740px;width:1080px;text-align:center}
#h-old{position:relative;display:inline-block;font-size:120px;line-height:1.05;color:#d7dcff;-webkit-text-stroke:8px #000;paint-order:stroke fill}
#h-strike{position:absolute;left:-14px;top:52%;height:20px;width:0;background:var(--red);border-radius:10px;transform:rotate(-7deg)}
#h-new{font-size:330px;line-height:1;margin-top:-6px;background:linear-gradient(180deg,#fff7c0,#ffc83d 55%,#d98a00);-webkit-background-clip:text;color:transparent;
  filter:drop-shadow(0 12px 0 rgba(0,0,0,.75)) drop-shadow(0 0 30px rgba(0,0,0,.6))}
.fullv{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,6,14,.55) 0%,rgba(4,6,14,0) 28%,rgba(4,6,14,0) 55%,rgba(4,6,14,.88) 100%)}
.badge{position:absolute;left:50%;top:900px;margin-left:-440px;width:880px;text-align:center;padding:26px 20px;border-radius:30px;
  background:linear-gradient(180deg,#ffe27a,#ffb300);color:#1a1100;font-size:70px;line-height:1.05;border:6px solid #fff4c2;
  box-shadow:0 0 60px 10px rgba(255,190,0,.65),0 12px 0 #a86a00}
.badge small{display:block;font-family:Poppins;font-weight:800;font-size:38px;letter-spacing:.12em;margin-bottom:6px}
.row{position:absolute;left:90px;width:900px;height:200px;border-radius:40px;background:linear-gradient(180deg,#1b2a5c,#0e1738);
  border:4px solid rgba(255,200,61,.65);display:flex;align-items:center;gap:36px;padding:0 44px;box-shadow:0 14px 0 rgba(0,0,0,.35),0 0 50px rgba(255,200,61,.25)}
.row .x{width:112px;height:112px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 0 30px rgba(255,59,78,.8)}
.row .tx{font-size:92px;line-height:1;font-family:"Archivo Black"}
.row .tx b{color:var(--gold);font-weight:400}
#rays{position:absolute;left:50%;top:790px;margin:-900px 0 0 -900px;width:1800px;height:1800px;border-radius:50%;
  background:repeating-conic-gradient(from 0deg,rgba(255,200,61,.20) 0 6deg,transparent 6deg 18deg);
  -webkit-mask-image:radial-gradient(circle,#000 8%,transparent 62%);mask-image:radial-gradient(circle,#000 8%,transparent 62%)}
#boxwrap{position:absolute;left:260px;top:385px;width:560px;height:760px;perspective:1800px}
#box{position:absolute;inset:0;transform-style:preserve-3d}
.face{position:absolute;backface-visibility:hidden}
#front{inset:0;transform:translateZ(36px);border-radius:16px;overflow:hidden;
  background:linear-gradient(165deg,#241a05 0%,#0a0a10 55%,#000 100%);border:7px solid var(--gold);box-shadow:0 0 80px rgba(255,190,0,.5)}
#spine{left:-36px;top:0;width:72px;height:760px;transform:rotateY(-90deg);background:linear-gradient(90deg,#ffb300,#7a4a00);border-radius:6px}
#rside{left:524px;top:0;width:72px;height:760px;transform:rotateY(90deg);background:linear-gradient(90deg,#7a4a00,#ffb300)}
#back{inset:0;transform:translateZ(-36px) rotateY(180deg);background:#161208;border-radius:16px}
#front .tagline{position:absolute;top:26px;left:0;width:100%;text-align:center;font-weight:800;font-size:26px;letter-spacing:.2em;color:var(--gold)}
#front .shot{position:absolute;left:40px;top:70px;width:480px;height:300px;border-radius:18px;overflow:hidden;border:4px solid rgba(255,200,61,.9)}
#front .shot video{width:100%;height:100%;object-fit:cover}
#front .count{position:absolute;top:372px;left:0;width:100%;text-align:center;font-size:150px;line-height:1.05;
  background:linear-gradient(180deg,#fff2a8,#ffb300 60%,#c47a00);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 6px 0 rgba(0,0,0,.6))}
#front .t1{position:absolute;top:524px;left:0;width:100%;text-align:center;font-size:56px;line-height:1.05}
#front .t2{position:absolute;top:592px;left:50px;width:460px;text-align:center;font-size:44px;line-height:1;color:#1a1100;
  background:linear-gradient(180deg,#ffe27a,#ffb300);border-radius:12px;padding:12px 0}
#front .foot{position:absolute;bottom:22px;left:0;width:100%;text-align:center;font-weight:700;font-size:28px;letter-spacing:.08em;color:#cfd6ff}
#phone{position:absolute;left:60px;top:350px;width:450px;height:780px;border-radius:70px;background:#0b0d14;border:10px solid #2c3350;
  box-shadow:0 0 70px rgba(80,120,255,.45),0 30px 0 rgba(0,0,0,.25);overflow:hidden}
#phone .notch{position:absolute;left:50%;top:14px;width:130px;height:30px;margin-left:-65px;border-radius:20px;background:#000;z-index:5}
#scr{position:absolute;left:0;top:0;width:100%;}
.tile{position:absolute;width:200px;height:356px;border-radius:16px;overflow:hidden;border:3px solid rgba(255,200,61,.7)}
.tile video{width:100%;height:100%;object-fit:cover}
.t0{left:16px}.t1{left:228px}
#dl{position:absolute;left:24px;right:24px;bottom:26px;height:84px;border-radius:42px;background:#0c1a12;border:3px solid var(--green);z-index:6;overflow:hidden}
#dl i{position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,#14a85a,var(--green))}
#dl span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:32px;letter-spacing:.08em}
.chip{position:absolute;left:545px;width:480px;height:190px;border-radius:36px;background:linear-gradient(180deg,#143a28,#0a1f16);border:4px solid var(--green);
  display:flex;align-items:center;gap:22px;padding:0 26px;box-shadow:0 0 44px rgba(34,226,122,.35),0 12px 0 rgba(0,0,0,.3)}
.chip .ck{width:84px;height:84px;border-radius:50%;background:var(--green);flex:none;display:flex;align-items:center;justify-content:center}
.chip .tx{font-size:44px;line-height:1.02;font-family:"Archivo Black"}
.chip .tx small{display:block;font-family:Poppins;font-weight:700;font-size:28px;color:#e6fff1;margin-top:6px}
#num{position:absolute;left:0;top:410px;width:1080px;text-align:center;font-size:330px;line-height:1;
  background:linear-gradient(180deg,#fff2a8,#ffb300 60%,#c47a00);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 10px 0 rgba(0,0,0,.55))}
#numlab{position:absolute;left:0;top:750px;width:1080px;text-align:center;font-size:96px;line-height:1}
#avs{position:absolute;left:0;top:950px;width:1080px;display:flex;justify-content:center;gap:0}
.av{width:150px;height:150px;border-radius:50%;border:6px solid #0a1230;margin:0 -14px;position:relative;overflow:hidden;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.av svg{width:100%;height:100%}
#avbadge{position:absolute;left:0;top:1140px;width:1080px;text-align:center;font-weight:800;font-size:44px;color:var(--green)}
#old{position:absolute;left:0;top:270px;width:1080px;text-align:center}
#old .l1{font-weight:800;font-size:44px;letter-spacing:.2em;color:#aab4e8}
#old .p{position:relative;display:inline-block;font-size:230px;line-height:1.1;color:#8d97c9}
#old .strike{position:absolute;left:-20px;top:50%;height:26px;width:0;margin-top:-6px;background:var(--red);border-radius:14px;transform:rotate(-8deg);box-shadow:0 0 30px rgba(255,59,78,.9)}
#burst{position:absolute;left:50%;top:1000px;margin:-620px 0 0 -620px;width:1240px;height:1240px;border-radius:50%;
  background:repeating-conic-gradient(from 0deg,rgba(255,200,61,.34) 0 7deg,transparent 7deg 20deg);
  -webkit-mask-image:radial-gradient(circle,#000 5%,transparent 64%);mask-image:radial-gradient(circle,#000 5%,transparent 64%)}
#aaj{position:absolute;left:0;top:620px;width:1080px;text-align:center;font-size:84px;line-height:1;letter-spacing:.06em}
#new{position:absolute;left:0;top:690px;width:1080px;text-align:center;font-size:420px;line-height:1.05;
  background:linear-gradient(180deg,#fff7c0,#ffc83d 55%,#d98a00);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 14px 0 rgba(0,0,0,.6))}
#off{position:absolute;left:805px;top:545px;width:200px;height:200px;border-radius:50%;background:var(--red);display:flex;flex-direction:column;
  align-items:center;justify-content:center;font-size:62px;line-height:.95;border:7px solid #fff;box-shadow:0 0 50px rgba(255,59,78,.9)}
#off small{font-family:Poppins;font-weight:800;font-size:30px}
#ribbon{position:absolute;left:90px;top:1070px;width:690px;padding:14px 0;text-align:center;font-size:42px;letter-spacing:.06em;
  background:linear-gradient(90deg,#1b2a5c,#27408f,#1b2a5c);border-top:4px solid var(--gold);border-bottom:4px solid var(--gold)}
#brand{position:absolute;left:0;top:270px;width:1080px;text-align:center;font-weight:800;font-size:34px;letter-spacing:.32em;color:var(--gold)}
#brand::after{content:"";display:block;width:260px;height:4px;background:var(--gold);margin:14px auto 0;border-radius:3px}
#minibox{position:absolute;left:50%;top:360px;width:300px;height:400px;margin-left:-150px}
#minibox .mf{position:absolute;inset:0;border-radius:12px;background:linear-gradient(165deg,#241a05,#000);border:5px solid var(--gold);box-shadow:0 0 60px rgba(255,190,0,.55)}
#minibox .mc{position:absolute;top:160px;left:0;width:100%;text-align:center;font-size:86px;line-height:1;background:linear-gradient(180deg,#fff2a8,#ffb300);-webkit-background-clip:text;color:transparent}
#minibox .mt{position:absolute;top:262px;left:0;width:100%;text-align:center;font-size:30px;line-height:1.1}
#minibox .mshot{position:absolute;left:18px;top:18px;width:264px;height:130px;border-radius:10px;background:#000;overflow:hidden}
#minibox .mshot video{width:100%;height:100%;object-fit:cover}
#buy{position:absolute;left:110px;top:770px;width:860px;height:200px;border-radius:100px;background:linear-gradient(180deg,#3cff95,#10b45a);
  border:8px solid #d9ffe9;display:flex;align-items:center;justify-content:center;font-size:104px;letter-spacing:.03em;color:#04210f;
  box-shadow:0 14px 0 #0a7a3d,0 0 90px 20px rgba(34,226,122,.65)}
#ring{position:absolute;left:110px;top:770px;width:860px;height:200px;border-radius:100px;border:8px solid var(--green);opacity:0}
#hand{position:absolute;left:830px;top:1480px;width:200px;height:260px;z-index:20;filter:drop-shadow(0 10px 12px rgba(0,0,0,.55))}
#neeche{position:absolute;left:0;top:990px;width:1080px;text-align:center;font-size:58px;line-height:1.1}
#neeche b{color:var(--green);font-weight:400}
.arr{position:absolute;left:50%;width:120px;height:80px;margin-left:-60px}
#vign{position:absolute;inset:0;background:radial-gradient(130% 90% at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%);pointer-events:none}
.cap{position:absolute;left:0;top:1190px;width:1080px;text-align:center;padding:0 40px;opacity:0;z-index:30}
.cap .w{display:inline-block;margin:0 24px;font-family:"Poppins";font-weight:800;font-size:70px;line-height:1.12;color:#fff;
  -webkit-text-stroke:11px #000;paint-order:stroke fill;text-shadow:0 6px 0 rgba(0,0,0,.6)}
.cap .w.g{color:var(--gold)}.cap .w.n{color:var(--green)}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%D%%" data-width="1080" data-height="1920">
 <div id="bg"></div><div id="glow1"></div><div id="glow2"></div><div id="grid"></div>
 %%SPARKS%%

 <!-- 1 HOOK -->
 <div class="scene" id="s1">
  %%V_HOOK%%
  <div class="shade"></div>
  <div id="h-top" class="disp">%%COUNT%%+ AI SHERU BHAI REELS<small>SIRF AAJ KE LIYE</small></div>
  <div id="h-price"><div id="h-old" class="disp">%%OLD%%<div id="h-strike"></div></div><div id="h-new" class="disp">%%NEW%%</div></div>
 </div>

 <!-- 2 NO SHOOT / EDIT / IDEA -->
 <div class="scene" id="s2">
  %%BG2%%
  <div class="row" id="r1" style="top:430px"><div class="x"><svg width="64" height="64" viewBox="0 0 64 64"><path d="M12 12L52 52M52 12L12 52" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg></div><div class="tx"><b>NO</b> SHOOT</div></div>
  <div class="row" id="r2" style="top:700px"><div class="x"><svg width="64" height="64" viewBox="0 0 64 64"><path d="M12 12L52 52M52 12L12 52" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg></div><div class="tx"><b>NO</b> EDIT</div></div>
  <div class="row" id="r3" style="top:970px"><div class="x"><svg width="64" height="64" viewBox="0 0 64 64"><path d="M12 12L52 52M52 12L12 52" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg></div><div class="tx"><b>NO</b> IDEA</div></div>
 </div>

 <!-- 3 BOX REVEAL -->
 <div class="scene" id="s3">
  <div id="rays"></div>
  <div id="boxwrap"><div id="box">
   <div class="face" id="back"></div><div class="face" id="spine"></div><div class="face" id="rside"></div>
   <div class="face" id="front">
    <div class="tagline">PREMIUM  DIGITAL  BUNDLE</div>
    <div class="shot">%%V_BOX%%</div>
    <div class="count disp">%%COUNT%%+</div>
    <div class="t1 disp">%%T1%%</div>
    <div class="t2 disp">%%T2%%</div>
    <div class="foot">INSTANT DOWNLOAD</div>
   </div>
  </div></div>
 </div>

 <!-- 4 PHONE + CHECKLIST -->
 <div class="scene" id="s4">
  <div id="phone"><div class="notch"></div><div id="scr">%%TILES%%</div>
   <div id="dl"><i id="dlfill"></i><span id="dltxt">DOWNLOAD</span></div></div>
  <div class="chip" id="k1" style="top:400px"><div class="ck"><svg width="52" height="52" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="#04210f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="tx">FULL QUALITY<small>Poori quality reels</small></div></div>
  <div class="chip" id="k2" style="top:620px"><div class="ck"><svg width="52" height="52" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="#04210f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="tx">TURANT DOWNLOAD<small>Payment ke turant baad</small></div></div>
  <div class="chip" id="k3" style="top:840px"><div class="ck"><svg width="52" height="52" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="#04210f" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="tx">SEEDHA UPLOAD<small>Seedha post karo</small></div></div>
 </div>

 <!-- 5 CUSTOMERS -->
 <div class="scene" id="s5">
  %%BG5%%
  <div id="num" class="disp">0+</div>
  <div id="numlab" class="disp">CUSTOMERS</div>
  <div id="avs">%%AVATARS%%</div>
 </div>

 <!-- 6 PRICE -->
 <div class="scene" id="s6">
  %%BG6%%
  <div id="burst"></div>
  <div id="old"><div class="l1">ASLI DAAM</div><div class="p disp" id="oldp">%%OLD%%<div class="strike" id="strike"></div></div></div>
  <div id="aaj" class="disp">AAJ SIRF</div>
  <div id="new" class="disp">%%NEW%%</div>
  <div id="off" class="disp"><span>90%</span><small>OFF</small></div>
  <div id="ribbon" class="disp">SIRF AAJ KE LIYE</div>
 </div>

 <!-- 7 CTA -->
 <div class="scene" id="s7">
  <div id="brand">SAGAR DIGITAL SELLER</div>
  <div id="minibox"><div class="mf"></div><div class="mshot">%%V_MINI%%</div><div class="mc disp">%%COUNT%%+</div><div class="mt disp">AI SHERU BHAI<br>REELS BUNDLE</div></div>
  <div id="buy" class="disp">BUY NOW</div><div id="ring"></div>
  <div id="neeche" class="disp">NEECHE CLICK KARKE<br><b>BUY KARO</b></div>
  <svg class="arr" id="a1" style="top:1100px;width:90px;height:60px;margin-left:-45px" viewBox="0 0 120 80"><path d="M10 12L60 62L110 12" stroke="#22e27a" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <svg id="hand" viewBox="0 0 30 40"><path d="M10 2C10 0 14 0 14 2L14 14L16 12C17 10 21 11 20 14C21 11 25 12 24 15C25 13 28 14 27 17L27 26C27 32 23 36 17 36L14 36C10 36 8 34 6 30L1 20C0 18 3 16 5 18L10 22Z" fill="#fff" stroke="#111" stroke-width="1.3" stroke-linejoin="round"/></svg>
 </div>

 <div id="tag" class="disp">AAJ SIRF %%NEW%%</div>
 <div id="flash"></div>
 <div id="vign"></div>
 %%CAPS%%
 %%AUDIO%%
</div>
<script>
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
const CUT = %%CUT%%, ST = %%ST%%, EN = %%EN%%, D = %%D%%, TAP = %%TAP%%, ROWS = %%ROWS%%, CHK = %%CHK%%;
const CAPS = %%CAPJS%%;
// scenes in/out
for (let i = 0; i < 7; i++) {
  const s = "#s" + (i + 1);
  tl.set(s, { opacity: 1 }, ST[i]);
  tl.set(s, { opacity: 0 }, EN[i] + (i < 6 ? 0.12 : 0));
  if (i > 0) tl.fromTo(s, { x: 90, scale: 1.04 }, { x: 0, scale: 1, duration: 0.3, ease: "power3.out" }, ST[i]);
}
// background life
tl.fromTo("#grid", { y: 0 }, { y: 100, duration: D, ease: "none" }, 0);
tl.fromTo("#glow1", { x: 0, y: 0 }, { x: 120, y: 80, duration: D, ease: "sine.inOut" }, 0);
tl.fromTo("#glow2", { x: 0 }, { x: -140, duration: D, ease: "sine.inOut" }, 0);
document.querySelectorAll(".spark").forEach((el, i) => {
  const t0 = (i * 1.7) % (D - 2);
  tl.fromTo(el, { opacity: 0, y: 40 }, { opacity: 0.9, y: -60, duration: 1.0, ease: "sine.out" }, t0);
  tl.to(el, { opacity: 0, y: -140, duration: 1.0, ease: "sine.in" }, t0 + 1.0);
});
// S1 hook: 3 quick cuts + price slam
for (let k = 0; k < 3; k++) tl.fromTo("#vhook" + (k + 1), { scale: 1.0 }, { scale: 1.13, duration: CUT[k + 1] - CUT[k] + 0.15, ease: "none" }, CUT[k]);
tl.fromTo("#h-top", { y: -40, scale: 1.15 }, { y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }, 0);
tl.fromTo("#h-old", { x: -260 }, { x: 0, duration: 0.28, ease: "power3.out" }, 0);
tl.fromTo("#h-strike", { width: 0 }, { width: 300, duration: 0.25, ease: "power2.out" }, 0.3);
tl.fromTo("#h-new", { scale: 1.6 }, { scale: 1, duration: 0.3, ease: "power4.out" }, 0.05);
tl.to("#h-new", { scale: 1.06, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 5 }, 0.6);
[16, -14, 10, -6, 3, 0].forEach((x, i) => tl.to("#s1", { x, duration: 0.04, ease: "none" }, 0.28 + i * 0.04));
[CUT[1], CUT[2]].forEach((t) => { tl.fromTo("#flash", { opacity: 0.45 }, { opacity: 0, duration: 0.18, immediateRender: false }, t); });
// sticky price tag while the product is explained
tl.set("#tag", { opacity: 1 }, ST[1] + 0.1);
tl.set("#tag", { opacity: 0 }, EN[4] + 0.12);
tl.fromTo("#tag", { scale: 0.6 }, { scale: 1, duration: 0.3, ease: "back.out(2.5)" }, ST[1] + 0.1);
tl.to("#tag", { scale: 1.06, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 9 }, ST[1] + 0.5);
// flash at every scene cut
for (let i = 1; i < 7; i++) tl.fromTo("#flash", { opacity: 0.5 }, { opacity: 0, duration: 0.2, ease: "power1.out", immediateRender: false }, ST[i]);
// S2 rows
["#r1", "#r2", "#r3"].forEach((id, i) => {
  tl.fromTo(id, { x: -1100, rotation: -6 }, { x: 0, rotation: 0, duration: 0.35, ease: "back.out(1.6)" }, ROWS[i]);
  tl.fromTo(id + " .x", { scale: 0 }, { scale: 1, duration: 0.25, ease: "back.out(3)" }, ROWS[i] + 0.2);
});
// S3 box
tl.fromTo("#rays", { rotation: 0 }, { rotation: 50, duration: EN[2] - ST[2] + 0.4, ease: "none" }, ST[2]);
tl.fromTo("#boxwrap", { scale: 0.2, y: 500, opacity: 0 }, { scale: 1, y: 0, opacity: 1, duration: 0.55, ease: "back.out(1.5)" }, ST[2]);
tl.fromTo("#box", { rotationY: -80 }, { rotationY: -16, duration: 0.9, ease: "power3.out" }, ST[2]);
tl.to("#box", { rotationY: 16, duration: EN[2] - ST[2] - 0.9, ease: "sine.inOut" }, ST[2] + 0.9);
// S4 phone
tl.fromTo("#phone", { y: 800, rotation: 8 }, { y: 0, rotation: 0, duration: 0.5, ease: "back.out(1.4)" }, ST[3]);
tl.fromTo("#scr", { y: 0 }, { y: -330, duration: EN[3] - ST[3], ease: "none" }, ST[3] + 0.2);
tl.fromTo("#dlfill", { width: "0%" }, { width: "100%", duration: EN[3] - ST[3] - 0.9, ease: "power1.inOut" }, ST[3] + 0.6);
CHK.forEach((t, i) => {
  tl.fromTo("#k" + (i + 1), { x: 700, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "back.out(1.6)" }, t);
  tl.fromTo("#k" + (i + 1) + " .ck", { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(3)" }, t + 0.25);
});
// S5 customers
const cnt = { v: 0 };
tl.fromTo("#num", { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)" }, ST[4]);
tl.to(cnt, { v: %%CUST%%, duration: 1.1, ease: "power2.out", onUpdate: () => { document.getElementById("num").textContent = Math.round(cnt.v) + "+"; } }, ST[4] + 0.1);
tl.fromTo("#numlab", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }, ST[4] + 0.35);
tl.fromTo(".av", { scale: 0, y: 40 }, { scale: 1, y: 0, duration: 0.3, ease: "back.out(2.5)", stagger: 0.1 }, ST[4] + 0.6);
// S6 price
const P = (ST[5] + EN[5]) / 2 - 0.05 + 0.0;
tl.fromTo("#old", { y: -300, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "back.out(1.6)" }, ST[5]);
tl.fromTo("#strike", { width: 0 }, { width: 420, duration: 0.3, ease: "power2.out" }, ST[5] + 0.8);
tl.fromTo("#burst", { scale: 0.3, opacity: 0, rotation: 0 }, { scale: 1, opacity: 1, rotation: 40, duration: EN[5] - P + 1.2, ease: "none" }, P - 0.1);
tl.fromTo("#aaj", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.3 }, P - 0.35);
tl.fromTo("#new", { scale: 3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.28, ease: "power4.out" }, P);
[18, -16, 12, -8, 4, 0].forEach((x, i) => tl.to("#s6", { x, duration: 0.04, ease: "none" }, P + 0.28 + i * 0.04));
tl.fromTo("#off", { scale: 0, rotation: -40 }, { scale: 1, rotation: -12, duration: 0.4, ease: "back.out(2.5)" }, P + 0.3);
tl.fromTo("#ribbon", { x: 1200 }, { x: 0, duration: 0.35, ease: "power3.out" }, P + 0.45);
tl.to("#new", { scale: 1.05, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 3 }, P + 0.5);
// S7 CTA
tl.fromTo("#brand", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.35 }, ST[6]);
tl.fromTo("#minibox", { scale: 0, rotation: -20 }, { scale: 1, rotation: -4, duration: 0.45, ease: "back.out(2)" }, ST[6] + 0.1);
tl.fromTo("#buy", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.2)" }, ST[6] + 0.25);
tl.to("#buy", { scale: 1.05, duration: 0.35, ease: "sine.inOut", yoyo: true, repeat: 3 }, ST[6] + 0.7);
tl.fromTo("#neeche", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35 }, ST[6] + 0.5);
tl.fromTo("#a1", { opacity: 0, y: -20 }, { opacity: 1, y: 20, duration: 0.4, ease: "sine.inOut", yoyo: true, repeat: 7 }, ST[6] + 0.9);
tl.fromTo("#hand", { x: 260, y: 460, opacity: 0 }, { x: 0, y: -640, opacity: 1, duration: TAP - ST[6] - 0.5 > 0.4 ? TAP - ST[6] - 0.5 : 0.4, ease: "power2.inOut" }, ST[6] + 0.3);
tl.to("#hand", { scale: 0.86, duration: 0.09, ease: "power1.in" }, TAP - 0.03);
tl.to("#buy", { scale: 0.95, duration: 0.09 }, TAP - 0.03);
tl.to("#buy", { scale: 1.08, duration: 0.2, ease: "back.out(3)" }, TAP + 0.06);
tl.to("#hand", { scale: 1, duration: 0.12 }, TAP + 0.08);
tl.to("#hand", { x: 160, y: -300, opacity: 0, duration: 0.45, ease: "power2.in" }, TAP + 0.35);
tl.fromTo("#ring", { scale: 1, opacity: 0.9 }, { scale: 1.35, opacity: 0, duration: 0.6, ease: "power2.out" }, TAP);
tl.fromTo("#ring", { scale: 1, opacity: 0.9 }, { scale: 1.5, opacity: 0, duration: 0.7, ease: "power2.out" }, TAP + 0.65);
tl.to("#buy", { scale: 1.04, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 5 }, TAP + 0.4);
// captions: chunk shows from first word start to last word end, current word pops
CAPS.forEach((words, ci) => {
  const a = words[0].s, b = words[words.length - 1].e - 0.01;
  tl.set("#cap" + ci, { opacity: 1 }, a);
  tl.set("#cap" + ci, { opacity: 0 }, b);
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
# ---------------------------------------------------------------- fill placeholders
sparks = "".join(f'<div class="spark" style="left:{(i * 173 + 90) % 1000}px;top:{(i * 233 + 260) % 1300 + 200}px"></div>' for i in range(10))
avs_colors = [("#ffb36b", "#2c4a9a"), ("#d99a6c", "#9a2c4a"), ("#f1c27d", "#2c9a6a"), ("#c68642", "#9a7a2c"), ("#e0ac69", "#6a2c9a")]
avatars = ""
for skin, shirt in avs_colors:
    avatars += (f'<div class="av"><svg viewBox="0 0 100 100"><rect width="100" height="100" fill="#1b2a5c"/>'
                f'<circle cx="50" cy="38" r="19" fill="{skin}"/><path d="M12 100C14 70 30 62 50 62S86 70 88 100Z" fill="{shirt}"/></svg></div>')
C1, C2 = round(sc[0][1] * 0.36, 2), round(sc[0][1] * 0.68, 2)
CUT = [0, C1, C2, round(sc[0][1], 2)]
vh = "".join(vid(f"vhook{k + 1}", ["hook", "hook2", "hook3"][k], CUT[k], CUT[k + 1] - CUT[k], "fullv", 2 + k) for k in range(3))
def bgv(idn, clip, i, tr):
    f = S["clips"][clip]
    return (f'<div class="bgv"><video id="{idn}" class="clip" muted playsinline src="assets/{f}" data-start="{st[i]:.2f}" '
            f'data-duration="{sc[i][1] - st[i]:.2f}" data-media-start="{S["clips_start"][clip]:.2f}" data-track-index="{tr}"></video></div>')
BG2, BG5, BG6 = bgv("bg2", "bg2", 1, 30), bgv("bg5", "bg5", 4, 31), bgv("bg6", "bg6", 5, 32)
vb = (f'<video id="vbox" class="clip" muted playsinline src="assets/{S["clips"]["box"]}" data-start="{st[2]:.2f}" '
      f'data-duration="{sc[2][1] - st[2]:.2f}" data-media-start="{S["clips_start"]["box"]:.2f}" data-track-index="9"></video>')
vm = (f'<video id="vmini" class="clip" muted playsinline src="assets/{S["clips"]["box"]}" data-start="{st[6]:.2f}" '
      f'data-duration="{sc[6][1] - st[6]:.2f}" data-media-start="{S["clips_start"]["box"] + 1:.2f}" data-track-index="20"></video>')
rep = {
    "%%D%%": str(D), "%%SPARKS%%": sparks, "%%V_HOOK%%": vh, "%%V_BOX%%": vb, "%%V_MINI%%": vm, "%%TILES%%": phone_tiles,
    "%%AVATARS%%": avatars, "%%COUNT%%": str(B["count"]), "%%T1%%": B["title_1"], "%%T2%%": B["title_2"],
    "%%OLD%%": S["price_old"], "%%NEW%%": S["price_new"], "%%CAPS%%": cap_html, "%%AUDIO%%": audio_html,
    "%%ST%%": json.dumps([round(x, 3) for x in st]), "%%EN%%": json.dumps([round(x, 3) for x in en]),
    "%%TAP%%": str(tap_t), "%%ROWS%%": json.dumps([round(x, 3) for x in rows_t]), "%%CHK%%": json.dumps([round(x, 3) for x in chk_t]),
    "%%CAPJS%%": cap_js, "%%CUT%%": json.dumps(CUT), "%%BG2%%": BG2, "%%BG5%%": BG5, "%%BG6%%": BG6, "%%CUST%%": str(S["customers"]),
}
for k, v in rep.items():
    html = html.replace(k, v)
assert "%%" not in html, re.findall(r"%%\w+%%", html)
(proj / "index.html").write_text(html)
print("built", proj / "index.html", "duration", D, "s; scenes", [round(x, 2) for x in st])
