#!/usr/bin/env python3
"""Builds ep01-sample: captions scene, index.html, mosaic/replay clips, audio premix.
Usage: python3 build_sample.py <project_dir> <obs_dir>   (obs_dir has display.mkv, facecam.mkv)"""
import subprocess, sys, os, json, html
P, OBS = sys.argv[1], sys.argv[2]
A = f"{P}/assets"; SFX = os.path.abspath(f"{P}/../../../../sfx")
def sh(c): subprocess.run(c, shell=True, check=True)

# ---------- captions (Hinglish Roman; only confident Sagar speech) ----------
# (start, end, text, [yellow word indexes])
CAP = [
(2.75,3.75,"toh aaj ke video mein",[]),
(3.8,5.0,"hum dobaare se GTA",[3]),(5.0,5.8,"6 khelne wale hain",[0]),
(5.8,7.0,"aur aaj bahut",[]),(7.0,8.1,"badi DEAL hone wali hai",[1]),
(8.1,9.35,"kyunki aaj hamara",[]),(11.3,12.1,"jo ki main khud",[]),
(12.1,13.0,"nahi jaane wala",[]),(13.0,14.1,"mera dost jaayega",[1]),
(14.15,15.25,"kyunki agar uske saath",[]),(15.3,16.35,"kuch PROBLEM hoti hai",[1]),
(16.4,17.75,"toh main usko SOLVE karunga",[3]),(17.8,19.25,"kyunki agar woh KIDNAP",[3]),
(19.3,20.3,"ho jaata hai toh",[]),(20.35,21.25,"woh mujhe bachane aayega",[]),
(21.3,21.95,"isliye agar woh",[]),(22.0,22.65,"KIDNAP hota hai",[0]),
(22.7,23.95,"toh main usko bacha sakta hoon",[]),(24.0,25.4,"aur saath mein saamne",[]),
(25.45,26.85,"wali party ARAB se",[3]),(26.9,27.85,"aane wali hai jo ki",[]),
(27.9,29.0,"INDIA mein aakar humse",[0]),(29.05,30.4,"DEAL karegi",[0]),
(30.5,31.15,"toh dekhte hain",[]),(31.2,31.95,"agar uski deal",[]),
(32.0,32.95,"PERFECTLY ho jaata hai",[0]),(33.0,33.65,"toh theek hai",[]),
(33.7,35.15,"agar PERFECTLY nahi hota hai",[1]),(35.2,36.35,"toh humein use bachana padega",[]),
(36.4,38.1,"aur paise ka maamla hai",[1]),(38.15,39.75,"saath mein hamara PAISA jaayega",[3]),
(39.8,40.95,"jo deal ho raha hai",[]),(41.0,42.2,"woh bhi jaayega toh",[]),
(42.3,43.3,"CHALO!",[0]),
(91.1,92.1,"bahut bolta hai",[]),(92.1,93.0,"saala ****",[1]),
(94.2,95.55,"pata nahi kyun usko chhod gaya",[]),(95.6,97.0,"CHUP HO JA",[0,1,2]),
]
cd = []; dur = 120
for i,(s,e,t,hl) in enumerate(CAP):
    words = t.split()
    spans = "".join(f'<span class="{"hl" if j in hl else ""}">{html.escape(w)}</span> ' for j,w in enumerate(words))
    cd.append((i,s,e,spans))
els = "\n".join(f'    <div id="cp{i}" class="clip cap" data-start="{s}" data-duration="{round(e-s,2)}"><div id="cp{i}-i" class="ci">{sp}</div></div>' for i,s,e,sp in cd)
anim = "\n".join(f'    tl.fromTo("#cp{i}-i", {{ y: 22, opacity: 0, scale: 0.9 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.12, ease: "power3.out" }}, {s});\n    tl.set("#cp{i}-i", {{ opacity: 0 }}, {round(e-0.01,2)});' for i,s,e,sp in cd)
open(f"{P}/compositions/captions.html","w").write(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    .cap {{ position: absolute; left: 0; width: 1920px; bottom: 150px; text-align: center; }}
    .ci {{ display: inline-block; font-family: 'Poppins', sans-serif; font-weight: 700; font-size: 66px; color: #fff; line-height: 1.1;
      -webkit-text-stroke: 10px #0b0b12; paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.45); max-width: 1700px; }}
    .hl {{ color: #FFC31A; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
{els}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{anim}
    window.__timelines["captions"] = tl;
  </script>
</template>
""")

# ---------- mosaic + replay ----------
if not os.path.exists(f"{A}/mosaic.mp4"):
    parts=[]; fc=[]
    for k,n in enumerate([48,24,12,6,3]):
        fc.append(f"[0:v]trim=start={59.0+0.3*k}:duration=0.3,setpts=PTS-STARTPTS,fps=30,scale=iw/{n}:ih/{n}:flags=area,scale=1920:1080:flags=neighbor[m{k}]")
        parts.append(f"[m{k}]")
    fc.append("".join(parts)+"concat=n=5:v=1:a=0,format=yuv420p[v]")
    sh(f'ffmpeg -y -v error -i "{OBS}/display.mkv" -filter_complex "{";".join(fc)}" -map "[v]" -c:v libx264 -crf 14 -g 30 -r 30 {A}/mosaic.mp4')
if not os.path.exists(f"{A}/replay1.mp4"):
    sh(f'ffmpeg -y -v error -ss 108.3 -t 2.2 -i "{OBS}/display.mkv" -vf "fps=30,format=gray,scale=1728:972,pad=1920:1080:96:54:black,setpts=PTS/0.7,format=yuv420p" -an -c:v libx264 -crf 14 -g 30 -r 30 {A}/replay1.mp4')

# ---------- index.html ----------
open(f"{P}/index.html","w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
 *{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
 #root{{position:relative;width:1920px;height:1080px;background:#000;overflow:hidden}}
 .vid{{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover}}
 #pip{{position:absolute;left:28px;top:28px;width:420px;height:315px;border:4px solid #fff;border-radius:22px;overflow:hidden;transform-origin:0 0;opacity:0;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
 #pip video{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}}
 #rp{{opacity:0;position:absolute;left:0;top:0;width:1920px;height:1080px;background:#000}}
 #rp video{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
 #rptag{{position:absolute;left:60px;top:60px;font-family:'Archivo Black',sans-serif;font-size:64px;color:#fff;background:#e11d2e;padding:6px 28px;border-radius:14px;letter-spacing:3px}}
 .host{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1920" data-height="1080">
  <video id="vface" class="clip vid" src="assets/facecam_full.mp4" muted playsinline data-start="0" data-duration="59" data-track-index="0"></video>
  <video id="vmos" class="clip vid" src="assets/mosaic.mp4" muted playsinline data-start="59" data-duration="1.5" data-track-index="1"></video>
  <video id="vdisp" class="clip vid" src="assets/display.mp4" muted playsinline data-start="60.5" data-duration="59.5" data-media-start="3" data-track-index="0"></video>
  <div id="pip"><video id="vpip" class="clip" src="assets/facecam_pip.mp4" muted playsinline data-start="59" data-duration="61" data-media-start="59" data-track-index="2"></video></div>
  <div id="rp"><video id="vrp" class="clip" src="assets/replay1.mp4" muted playsinline data-start="112.8" data-duration="3.2" data-track-index="0"></video><div id="rptag">REPLAY</div></div>
  <div id="h-intro" class="clip host" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="12.7" data-track-index="4" data-width="1920" data-height="1080"></div>
  <div id="h-stamp" class="clip host" data-composition-id="stamp" data-composition-src="compositions/stamp.html" data-start="111.0" data-duration="2.1" data-track-index="5" data-width="1920" data-height="1080"></div>
  <div id="h-popup" class="clip host" data-composition-id="popup" data-composition-src="compositions/popup.html" data-start="116.3" data-duration="3.7" data-track-index="6" data-width="1920" data-height="1080"></div>
  <div id="h-caps" data-track-kind="captions" class="clip host" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{dur}" data-track-index="7" data-width="1920" data-height="1080"></div>
  <audio id="amix" src="assets/audio/mix.wav" data-start="0" data-duration="119.5" data-track-index="8"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 // facecam box pops in when real gameplay starts
 tl.fromTo("#pip", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.7)" }}, 59.0);
 // grows while Sagar explains, then shrinks back
 tl.to("#pip", {{ scale: 1.64, duration: 0.45, ease: "power3.inOut" }}, 90.5);
 tl.to("#pip", {{ scale: 1, duration: 0.45, ease: "power3.inOut" }}, 106.5);
 // replay slides in (zoom-out feel)
 tl.fromTo("#rp", {{ scale: 1.12, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power2.out" }}, 112.8);
 tl.to("#rp", {{ opacity: 0, duration: 0.2 }}, 115.8);
 window.__timelines["main"] = tl;
</script></body></html>
""")

# ---------- audio premix ----------
sfx = [("whoosh-short",0.3,0),("g-slam",0.35,0),("whoosh-short",1.9,0),("pop",4.4,0),("pop",4.5,0),("g-slam",9.5,0),
       ("whoosh",12.3,0),("g-riser",57.8,0),("whoosh",59.0,0),("pop",59.0,0),("whoosh-short",90.5,0),("whoosh-short",106.5,0),
       ("g-stamp",111.0,0),("g-rewind",112.6,0),("whoosh",116.0,0),("pop",117.0,0),("g-click",118.2,0),("ding",118.4,0),
       ("g-beep",92.2,0)]
ins = [f'-i "{OBS}/facecam.mkv"', f'-i "{OBS}/display.mkv"', f'-i "{A}/audio/music.wav"'] + [f'-i "{SFX}/{n}.wav"' for n,_,_ in sfx]
f = []
f.append(f"[0:a]atrim=0:{dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=mono,highpass=f=90,afftdn=nr=12:nf=-40,"
         f"volume=enable='between(t,92.2,92.7)':volume=0,acompressor=threshold=-30dB:ratio=3:attack=10:release=150:makeup=12,loudnorm=I=-16:TP=-2:LRA=7[mic0]")
f.append("[mic0]asplit=3[mic][micsc][micsc2]")
f.append(f"[1:a]atrim=59.4:{dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,pan=mono|c0=0.5*c0+0.5*c1,"
         f"afade=t=in:st=0:d=1,volume=0.45,adelay=59400:all=1[g0]")
f.append("[g0][micsc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[gd]")
f.append(f"[2:a]atrim=0:{dur},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=mono,volume=0.32[m0]")
f.append("[m0][micsc2]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=500[md]")
labels=["[mic]","[gd]","[md]"]
for k,(n,t,_) in enumerate(sfx):
    vol = 0.5 if n!="g-beep" else 0.4
    f.append(f"[{k+3}:a]aformat=sample_rates=48000:channel_layouts=mono,volume={vol},adelay={int(t*1000)}:all=1[s{k}]")
    labels.append(f"[s{k}]")
f.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{dur},loudnorm=I=-14:TP=-1.5:LRA=9,aformat=sample_rates=48000:channel_layouts=stereo[out]")
fc = ";".join(f)
sh(f'ffmpeg -y -v error {" ".join(ins)} -filter_complex "{fc}" -map "[out]" -ar 48000 -c:a pcm_s16le {A}/audio/mix.wav')
print("built")
