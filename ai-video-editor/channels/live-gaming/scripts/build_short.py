#!/usr/bin/env python3
"""Builds a YouTube Short (1080x1920): facecam on TOP, gameplay BELOW, one-word glowing captions at the seam.
usage: build_short.py <project_dir> <obs_dir> --start S --end E [--beep a-b,..] [--sfx name:t:vol,..]
S/E are recording seconds (face time = display time). Needs obs/mic_clean.wav + mic_gain.txt (made by build_ep.py).
Output: <project>/index.html + assets; then run HyperFrames check/render inside the project."""
import subprocess, sys, os, json, html, shutil
P=os.path.abspath(sys.argv[1]); OBS=os.path.abspath(sys.argv[2]); H=os.path.dirname(os.path.abspath(__file__))
def arg(k,d=None): return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
S=float(arg('--start')); E=float(arg('--end')); L=round(E-S,2)
beeps=[tuple(float(x)-S for x in b.split('-')) for b in arg('--beep','').split(',') if b]
extra=[(n,float(t),float(v)) for n,t,v in (x.split(':') for x in arg('--sfx','').split(',') if x)]
A=f"{P}/assets"; os.makedirs(f"{A}/audio",exist_ok=True); os.makedirs(f"{P}/compositions",exist_ok=True)
def sh(c): subprocess.run(c,shell=True,check=True)
FH=880; GH=1920-FH
enc="-c:v libx264 -preset veryfast -crf 17 -g 30 -r 30 -pix_fmt yuv420p"
# face: crop around the face, game: centre crop
sh(f'ffmpeg -y -v error -ss {S} -t {L} -i "{OBS}/facecam.mkv" -an -vf "fps=30,crop=1325:1080:368:0,scale=1080:{FH}" {enc} {A}/face.mp4')
sh(f'ffmpeg -y -v error -ss {S} -t {L} -i "{OBS}/display.mkv" -an -vf "fps=30,crop=1121:1080:400:0,scale=1080:{GH}" {enc} {A}/game.mp4')
# captions (one word, glowing, colour changes)
shutil.copy(f"{OBS}/tr.json",f"{A}/_tr.json")
sh(f'python3 {H}/make_captions.py {OBS} {A}/_caps.json --ranges {S-0.3}-{E}')
caps=[c for c in json.load(open(f"{A}/_caps.json")) if S<=c[0]<E-0.2]
caps=[[round(a-S,2),round(min(b,E)-S,2),t,h] for a,b,t,h in caps]
caps=[c for c in caps if not any(c[0]<bb[1]+0.05 and c[1]>bb[0]-0.05 for bb in beeps)]
PAL=[("#FFD21A","255,210,26"),("#FF8A1F","255,138,31"),("#27E1FF","39,225,255"),("#3DFF8A","61,255,138"),("#FF4FA3","255,79,163"),("#FF4B3A","255,75,58"),("#B26BFF","178,107,255")]
els=[];an=[]
for i,(s,e,t,_) in enumerate(caps):
    col,rgb=("#FFFFFF","255,255,255"); fs=112 if len(t)<=5 else 98 if len(t)<=8 else 84 if len(t)<=11 else 70   # Sagar: text only WHITE and a bit smaller
    els.append(f'    <div id="c{i}" class="clip cap" data-start="{s}" data-duration="{round(e-s,2)}"><div id="c{i}i" class="ci" style="font-size:{fs}px;color:{col};text-shadow:0 0 10px rgba(255,255,255,.55),0 7px 0 rgba(0,0,0,.65)">{html.escape(t)}</div></div>')
    an.append(f'    tl.fromTo("#c{i}i",{{y:30,opacity:0,scale:0.55}},{{y:0,opacity:1,scale:1,duration:0.14,ease:"back.out(3)"}},{s}); tl.set("#c{i}i",{{opacity:0}},{round(e-0.01,2)});')
open(f"{P}/compositions/caps.html","w").write("""<template>
  <style>
    #root{position:absolute;inset:0}
    .cap{position:absolute;left:0;width:1080px;top:%dpx;text-align:center;transform:translateY(-50%%)}
    .ci{display:inline-block;font-family:'Archivo Black',sans-serif;text-transform:uppercase;line-height:1.05;letter-spacing:2px;-webkit-text-stroke:9px #0b0b12;paint-order:stroke fill;white-space:nowrap}
  </style>
  <div id="root" data-composition-id="caps" data-width="1080" data-height="1920">
%s
  </div>
  <script>
    const tl=gsap.timeline({paused:true});
%s
    window.__timelines["caps"]=tl;
  </script>
</template>
""" % (FH,"\n".join(els),"\n".join(an)))
# audio
MIC_GAIN=float(open(f"{OBS}/mic_gain.txt").read())
sh(f'ffmpeg -y -v error -ss {S} -t {L} -i "{OBS}/mic_clean.wav" -ac 1 -ar 48000 {A}/audio/mic.wav')
sh(f'ffmpeg -y -v error -ss {S} -t {L} -i "{OBS}/display.mkv" -vn -af "aformat=sample_rates=48000:channel_layouts=stereo,pan=mono|c0=0.5*c0+0.5*c1,volume=0.4" -ac 1 -ar 48000 {A}/audio/game.wav')
SFXP=f"{H}/../sfx-pack"; SFXG=f"{H}/../../../sfx"; SI=json.load(open(f"{SFXP}/info.json"))
sfx=[("swoosh",0.05,0.6)]+extra+[("g-beep",a,0.22) for a,b in beeps]
ins=[f'-i {A}/audio/mic.wav',f'-i {A}/audio/game.wav']+[(f'-i "{SFXP}/{n}.wav"' if n in SI else f'-i "{SFXG}/{n}.wav"') for n,_,_ in sfx]
mute="".join(f",volume=enable='between(t,{a},{b})':volume=0" for a,b in beeps)
f=[f"[0:a]aformat=sample_rates=48000:channel_layouts=mono,highpass=f=80,agate=threshold=0.0126:ratio=5:range=0.04:attack=4:release=160:knee=2{mute},volume={MIC_GAIN}dB,alimiter=limit=0.9:level=disabled[mic0]",
 "[mic0]asplit=3[mic][sc1][sc3]","[1:a]aformat=sample_rates=48000:channel_layouts=mono[g0]","[g0][sc1]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[gd]"]
sl=[]
for k,(n,t,v) in enumerate(sfx):
    if n in SI: g=0.4*v/max(SI[n]["peak"],1e-3); st=t-SI[n]["peak_t"]
    else: g=v; st=t
    trim=f"atrim=start={round(-st,3)},asetpts=PTS-STARTPTS," if st<0 else ""
    f.append(f"[{k+2}:a]aformat=sample_rates=48000:channel_layouts=mono,{trim}volume={round(g,3)},adelay={int(max(0,st)*1000)}:all=1[s{k}]"); sl.append(f"[s{k}]")
f.append("".join(sl)+f"amix=inputs={len(sl)}:normalize=0:duration=longest,atrim=0:{L}[sfxraw]")
f.append("[sfxraw][sc3]sidechaincompress=threshold=0.04:ratio=2:attack=10:release=250[sfxd]")
f.append(f"[mic][gd][sfxd]amix=inputs=3:normalize=0:duration=longest,atrim=0:{L},loudnorm=I=-14:TP=-1.5:LRA=9,aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={L},atrim=0:{L}[out]")
open(f"{P}/audio-filter.txt","w").write(";\n".join(f))
sh(f'ffmpeg -y -v error {" ".join(ins)} -filter_complex_script {P}/audio-filter.txt -map "[out]" -ar 48000 -c:a pcm_s16le {A}/audio/mix_raw.wav')
sh(f'ffmpeg -y -v error -i {A}/audio/mix_raw.wav -af "volume=2.3dB,alimiter=limit=0.89:level=disabled" {A}/audio/mix.wav && rm {A}/audio/mix_raw.wav')
open(f"{P}/index.html","w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
 #root{{position:relative;width:1080px;height:1920px;background:#000;overflow:hidden}}
 .v{{position:absolute;left:0;width:1080px;object-fit:cover}} .host{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
 #seam{{position:absolute;left:0;top:{FH-3}px;width:1080px;height:6px;background:#fff;box-shadow:0 0 18px rgba(255,255,255,.8)}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{L}" data-width="1080" data-height="1920">
  <video id="vface" class="clip v" style="top:0;height:{FH}px" src="assets/face.mp4" muted playsinline data-start="0" data-duration="{L}" data-media-start="0" data-track-index="0"></video>
  <video id="vgame" class="clip v" style="top:{FH}px;height:{GH}px" src="assets/game.mp4" muted playsinline data-start="0" data-duration="{L}" data-media-start="0" data-track-index="1"></video>
  <div id="seam" class="clip" data-start="0" data-duration="{L}" data-track-index="2"></div>
  <div id="h-caps" data-track-kind="captions" class="clip host" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{L}" data-track-index="5" data-width="1080" data-height="1920"></div>
  <audio id="amix" src="assets/audio/mix.wav" data-start="0" data-duration="{round(L-0.2,2)}" data-track-index="8"></audio>
</div>
<script>const tl=gsap.timeline({{paused:true}}); window.__timelines["main"]=tl;</script></body></html>
""")
print("short built",L,"s;",len(caps),"caption words; beeps",beeps)
