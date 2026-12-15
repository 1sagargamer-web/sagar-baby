#!/usr/bin/env python3
"""EP01 sample v2: intro (facecam full, source 0.9-11.1 s) -> mosaic -> full-screen gameplay (source 154-263.8 s) with facecam top-right.
Usage: python3 build_v2.py <project_dir> <obs_dir>"""
import subprocess, sys, os, html
P, OBS = sys.argv[1], sys.argv[2]
A = f"{P}/assets"; SFX = os.path.abspath(f"{P}/../../../../sfx")
def sh(c): subprocess.run(c, shell=True, check=True)
DUR = 120.0; T_IN = 10.2; T_GAME = 11.7        # intro end / full game start (output time)
G0 = 154.0                                       # source second shown at output T_IN
INTRO_SRC0 = 0.9
# captions: (out_start, out_end, text, [yellow word idx]); game part: out = source - 143.8
def g(s,e,t,h): return (round(s-143.8,2), round(e-143.8,2), t, h)
CAP = [
(0.15,1.6,"welcome back to another",[]),(1.85,2.85,"toh aaj ke video mein",[]),
(2.9,4.1,"hum dobaare se GTA 6",[3,4]),(4.1,4.9,"khelne wale hain",[]),(4.9,6.1,"aur aaj bahut",[]),
(6.1,7.2,"badi DEAL hone wali hai",[1]),(7.2,8.4,"kyunki aaj hamara",[]),(8.5,9.65,"600 CRORE ka deal",[0,1]),(9.7,10.2,"hone wala",[]),
g(155.6,156.5,"lagta hai PLANE",[2]),g(156.55,157.45,"aa rahi hai",[]),g(157.5,158.45,"mera DOST aa raha hai",[1]),g(158.5,160.0,"at least RADAR par",[2]),
g(167.5,169.3,"mujhe chalna padega ab yahan",[]),
g(171.4,172.8,"ye mera DOST hai bhai",[3]),g(172.9,174.0,"ye NASHA karta hai",[1]),g(174.1,175.4,"ye kya hai",[]),g(175.4,177.5,"HERO kuch hai",[0]),
g(180.2,181.6,"mera DOST hai ab",[1]),
g(192.0,193.6,"isko abhi DEAL karna",[3]),g(193.65,195.1,"jaa raha hai toh",[]),g(195.3,197.55,"iske PEECHHE PEECHHE",[1,2]),g(197.6,198.9,"mein jaana padega",[]),
g(200.7,201.65,"PEECHHE PEECHHE mein",[0,1]),g(201.7,202.85,"chalo bhai pehli baar",[0]),g(202.9,203.6,"main chala raha hoon",[]),
g(203.65,204.6,"matlab pehle chala chuka hoon",[]),g(204.65,206.0,"SPEED mein",[0]),g(206.1,207.3,"chalte hain bhai",[]),
g(212.3,213.15,"bahut hi chal rahi hai",[]),g(213.2,214.4,"LITERALLY LITERALLY",[0,1]),
g(226.8,228.0,"agar ye DEAL ho jaata hai",[3]),g(228.1,229.0,"bhai bhai",[]),g(230.6,231.3,"DEAL ho jaayega toh",[0]),g(231.35,232.8,"bahut PAISA kamaayenge",[2]),
g(235.9,237.3,"nahi nahi nahi",[]),
g(246.5,247.9,"woh dekho wahan par",[]),g(247.95,249.0,"jaana hai",[]),
g(252.6,253.45,"DEAL hone wala hai",[0]),g(253.5,255.0,"idhar hi idhar hi",[]),g(255.7,257.0,"hamara DEAL hone wala hai",[1]),
g(261.4,263.6,"agar woh koi CHAALAAKI dikhaaye",[3]),
]
KEY = {}  # keyword colours: yellow default; red for danger words
RED = {"NASHA","CHAALAAKI"}
els=[]; anim=[]
for i,(s,e,t,hl) in enumerate(CAP):
    sp=""
    for j,w in enumerate(t.split()):
        cls = "hl" if j in hl else ""
        if w.strip("!?,.").upper() in RED: cls="rd"
        sp += f'<span class="{cls}">{html.escape(w.upper())}</span> '
    els.append(f'    <div id="cp{i}" class="clip cap" data-start="{s}" data-duration="{round(e-s,2)}"><div id="cp{i}-i" class="ci">{sp}</div></div>')
    anim.append(f'    tl.fromTo("#cp{i}-i", {{ y: 18, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.12, ease: "back.out(2)" }}, {s});\n    tl.set("#cp{i}-i", {{ opacity: 0 }}, {round(e-0.01,2)});')
open(f"{P}/compositions/captions.html","w").write("""<template>
  <style>
    #root { position: absolute; inset: 0; }
    .cap { position: absolute; left: 0; width: 1920px; bottom: 135px; text-align: center; }
    .ci { display: inline-block; font-family: 'Archivo Black', sans-serif; font-size: 62px; color: #fff; line-height: 1.1; letter-spacing: 1px;
      -webkit-text-stroke: 11px #0b0b12; paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.5); max-width: 1750px; }
    .hl { color: #FFD21A; font-size: 74px; } .rd { color: #FF4B1F; font-size: 74px; }
  </style>
  <div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
"""+"\n".join(els)+"""
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
"""+"\n".join(anim)+"""
    window.__timelines["captions"] = tl;
  </script>
</template>
""")

# mosaic: display source G0..G0+1.5 pixelated coarse->fine
if not os.path.exists(f"{A}/mosaic.mp4"):
    fc=[];parts=[]
    for k,n in enumerate([48,24,12,6,3]):
        fc.append(f"[0:v]trim=start={G0+0.3*k}:duration=0.3,setpts=PTS-STARTPTS,fps=30,scale=iw/{n}:ih/{n}:flags=area,scale=1920:1080:flags=neighbor[m{k}]"); parts.append(f"[m{k}]")
    fc.append("".join(parts)+"concat=n=5:v=1:a=0,format=yuv420p[v]")
    sh(f'ffmpeg -y -v error -i "{OBS}/display.mkv" -filter_complex "{";".join(fc)}" -map "[v]" -c:v libx264 -crf 14 -g 30 -r 30 {A}/mosaic.mp4')

GROW = [(25.5,31.0),(46.0,52.0),(102.0,110.0)]
grow = "\n".join(f' tl.to("#pip", {{ scale: 1.64, duration: 0.45, ease: "power3.inOut" }}, {a});\n tl.to("#pip", {{ scale: 1, duration: 0.45, ease: "power3.inOut" }}, {b});' for a,b in GROW)
open(f"{P}/index.html","w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
 *{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
 #root{{position:relative;width:1920px;height:1080px;background:#000;overflow:hidden}}
 .vid{{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover}}
 #pip{{position:absolute;right:28px;top:28px;width:420px;height:315px;border:4px solid #fff;border-radius:22px;overflow:hidden;transform-origin:100% 0;opacity:0;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
 #pip video{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}}
 .host{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">
  <video id="vface" class="clip vid" src="assets/facecam_intro.mp4" muted playsinline data-start="0" data-duration="{T_IN}" data-media-start="{INTRO_SRC0}" data-track-index="0"></video>
  <video id="vdisp" class="clip vid" src="assets/display.mp4" muted playsinline data-start="{T_GAME}" data-duration="{round(DUR-T_GAME,2)}" data-media-start="{round(T_GAME-T_IN,2)}" data-track-index="0"></video>
  <video id="vmos" class="clip vid" src="assets/mosaic.mp4" muted playsinline data-start="{T_IN}" data-duration="1.5" data-track-index="1"></video>
  <div id="pip"><video id="vpip" class="clip" src="assets/facecam_pip.mp4" muted playsinline data-start="{T_IN}" data-duration="{round(DUR-T_IN,2)}" data-track-index="2"></video></div>
  <div id="h-intro" class="clip host" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="{T_IN}" data-track-index="4" data-width="1920" data-height="1080"></div>
  <div id="h-popup" class="clip host" data-composition-id="popup" data-composition-src="compositions/popup.html" data-start="113.5" data-duration="3.7" data-track-index="6" data-width="1920" data-height="1080"></div>
  <div id="h-caps" data-track-kind="captions" class="clip host" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="7" data-width="1920" data-height="1080"></div>
  <audio id="amix" src="assets/audio/mix.wav" data-start="0" data-duration="{DUR}" data-track-index="8"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 tl.fromTo("#pip", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.7)" }}, {T_IN});
{grow}
 window.__timelines["main"] = tl;
</script></body></html>
""")

# audio
sfx=[("whoosh-short",0.15),("g-slam",0.2),("whoosh-short",2.6),("whoosh",3.2),("g-slam",3.3),("pop",3.4),("pop",3.5),("whoosh-short",5.05),
     ("g-slam",5.4),("g-slam",6.5),("whoosh-short",8.0),("g-slam",8.5),("g-riser",9.1),("whoosh",10.2),("pop",10.2)]
sfx += [("whoosh-short",t) for a,b in GROW for t in (a,b)]
sfx += [("whoosh",113.4),("pop",113.6),("g-click",115.5),("ding",115.7)]
ins=[f'-i "{OBS}/facecam.mkv"',f'-i "{OBS}/display.mkv"',f'-i "{A}/audio/music.wav"']+[f'-i "{SFX}/{n}.wav"' for n,_ in sfx]
S1=G0+DUR-T_IN   # source end of game part
f=[]
f.append(f"[0:a]aformat=sample_rates=48000:channel_layouts=mono,asplit=2[ma][mb]")
f.append(f"[ma]atrim={INTRO_SRC0}:{INTRO_SRC0+T_IN},asetpts=PTS-STARTPTS,afade=t=out:st={T_IN-0.04}:d=0.04[m1]")
f.append(f"[mb]atrim={G0}:{S1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.04[m2]")
f.append("[m1][m2]concat=n=2:v=0:a=1,highpass=f=90,afftdn=nr=12:nf=-40,acompressor=threshold=-30dB:ratio=3:attack=10:release=150:makeup=12,loudnorm=I=-16:TP=-2:LRA=7[mic0]")
f.append("[mic0]asplit=3[mic][sc1][sc2]")
f.append(f"[1:a]atrim={G0+(T_GAME-T_IN)}:{S1},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,pan=mono|c0=0.5*c0+0.5*c1,afade=t=in:st=0:d=0.6,volume=0.45,adelay={int(T_GAME*1000)}:all=1[g0]")
f.append("[g0][sc1]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[gd]")
f.append(f"[2:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=mono,volume=0.3[m0]")
f.append("[m0][sc2]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=500[md]")
labels=["[mic]","[gd]","[md]"]
for k,(n,t) in enumerate(sfx):
    f.append(f"[{k+3}:a]aformat=sample_rates=48000:channel_layouts=mono,volume=0.5,adelay={int(t*1000)}:all=1[s{k}]"); labels.append(f"[s{k}]")
f.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=9,aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[out]")
sh(f'ffmpeg -y -v error {" ".join(ins)} -filter_complex "{";".join(f)}" -map "[out]" -ar 48000 -c:a pcm_s16le {A}/audio/mix.wav')
sh(f'ffmpeg -y -v error -i {A}/audio/mix.wav -af "volume=2dB,alimiter=limit=0.89:level=disabled" {A}/audio/mix2.wav && mv {A}/audio/mix2.wav {A}/audio/mix.wav')
print("built")
