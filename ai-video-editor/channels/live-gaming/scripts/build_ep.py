#!/usr/bin/env python3
"""Generic builder for a live-gaming episode (full-screen game, small facecam top-right, intro cards, captions, popup).
usage: python3 build_ep.py <project_dir> <obs_dir> <plan.json> [--limit SECONDS] [--skip-media]
plan.json:
 segments: [{"disp":[a,b], "face":[c,d] (default = disp), "gamevol":0.4}]   source seconds; disp length == face length
 intro_cards: [{"t":out_start,"d":dur,"l1":"WELCOME","l2":"BACK!","c1":"w|y|o","c2":"y"}]   (output time)
 captions: [[face_src_start, face_src_end, "text with KEYWORD", [yellow idx]]]    (source time of the facecam/mic)
 beeps: [[face_src_start, face_src_end]]     (soft beep over mic)
 stamps: [{"src":t,"l1":"..","l2":".."}]    popup_at_end: true
 music: {"hype":[[0,10]]}
"""
import subprocess, sys, os, html, json
P, OBS, PLAN = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
LIMIT = float(sys.argv[sys.argv.index('--limit')+1]) if '--limit' in sys.argv else None
SKIP_MEDIA = '--skip-media' in sys.argv
plan = json.load(open(PLAN))
A = f"{P}/assets"; os.makedirs(f"{A}/audio", exist_ok=True); os.makedirs(f"{P}/compositions", exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.abspath(f"{HERE}/../../../sfx")
def sh(c): subprocess.run(c, shell=True, check=True)
# ---- cut map ----
segs=[]; t=0.0
for s in plan["segments"]:
    d=s["disp"]; f=s.get("face",d); L=d[1]-d[0]
    assert abs((f[1]-f[0])-L)<0.05, ("segment length mismatch", s)
    if LIMIT is not None and t>=LIMIT: break
    if LIMIT is not None and t+L>LIMIT: L=LIMIT-t; d=[d[0],d[0]+L]; f=[f[0],f[0]+L]
    segs.append(dict(d=d,f=f,o=round(t,3),L=L,gv=s.get("gamevol",0.4))); t+=L
DUR=round(t,2)
def out_of_face(x):
    for s in segs:
        if s["f"][0]-0.01<=x<=s["f"][1]+0.01: return round(s["o"]+x-s["f"][0],2)
    return None
# ---- media ----
def run_segments(src, key, vf, name, extra):
    parts=[]
    for i,sg in enumerate(segs):
        o=f"{A}/_{name}{i}.mp4"
        sh(f'ffmpeg -y -v error -ss {sg[key][0]} -t {round(sg["L"],3)} -i "{src}" -an -vf "fps=30{vf}" {extra} -r 30 -pix_fmt yuv420p {o}')
        parts.append(o)
    with open(f"{A}/_{name}.txt","w") as fh:
        for o in parts: fh.write(f"file '{o}'\n")
    sh(f'ffmpeg -y -v error -f concat -safe 0 -i {A}/_{name}.txt -c copy {A}/{name}.mp4')
    for o in parts: os.remove(o)
if not SKIP_MEDIA:
    enc="-c:v libx264 -preset veryfast -crf 17 -g 30"
    run_segments(f"{OBS}/display.mkv","d","","game",enc)
    run_segments(f"{OBS}/facecam.mkv","f",",crop=1440:1080:240:0,scale=960:720","pip",enc)
# ---- captions ----
CAP=[]
for a,b,txt,hl in plan.get("captions",[]):
    oa,ob=out_of_face(a),out_of_face(b-0.02)
    if oa is None or ob is None: continue
    CAP.append((oa,round(ob+0.02,2),txt,hl))
RED=set(plan.get("red_words",[]))
els=[];anim=[]
for i,(s,e,tx,hl) in enumerate(CAP):
    sp="".join(f'<span class="{"hl" if j in hl else ""}{" rd" if w.strip("!?,.").upper() in RED else ""}">{html.escape(w.upper())}</span> ' for j,w in enumerate(tx.split()))
    els.append(f'    <div id="cp{i}" class="clip cap" data-start="{s}" data-duration="{round(e-s,2)}"><div id="cp{i}-i" class="ci">{sp}</div></div>')
    anim.append(f'    tl.fromTo("#cp{i}-i", {{ y: 18, opacity: 0, scale: 0.85 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.12, ease: "back.out(2)" }}, {s});\n    tl.set("#cp{i}-i", {{ opacity: 0 }}, {round(e-0.01,2)});')
# captions split in files of <=40 elements to keep scenes small
CH=40; capfiles=[]
for k in range(0,max(1,len(els)),CH):
    name=f"captions{k//CH}"; capfiles.append(name)
    open(f"{P}/compositions/{name}.html","w").write("""<template>
  <style>
    #root { position: absolute; inset: 0; }
    .cap { position: absolute; left: 0; width: 1920px; bottom: 135px; text-align: center; }
    .ci { display: inline-block; font-family: 'Archivo Black', sans-serif; font-size: 54px; color: #fff; line-height: 1.1; letter-spacing: 1px;
      -webkit-text-stroke: 9px #0b0b12; paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.5); max-width: 1750px; }
    .hl { color: #FFD21A; font-size: 62px; } .rd { color: #FF4B1F; font-size: 62px; }
  </style>
  <div id="root" data-composition-id="%s" data-width="1920" data-height="1080">
%s
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
%s
    window.__timelines["%s"] = tl;
  </script>
</template>
""" % (name,"\n".join(els[k:k+CH]),"\n".join(anim[k:k+CH]),name))
# ---- intro ----
cards=[c for c in plan.get("intro_cards",[]) if c["t"]<DUR]
CL={"w":"w","y":"y","o":"o"}
ie=[];ia=[]
for i,c in enumerate(cards):
    t0,d=c["t"],c["d"]; r=1 if i%2==0 else -1
    ie.append(f'    <div id="x{i}a" class="clip ln" style="top:430px" data-start="{t0}" data-duration="{d}"><div id="x{i}ai" class="t {CL[c.get("c1","w")]}" style="font-size:100px">{html.escape(c["l1"])}</div></div>')
    ie.append(f'    <div id="x{i}b" class="clip ln" style="top:535px" data-start="{t0+0.2}" data-duration="{round(d-0.2,2)}"><div id="x{i}bi" class="t {CL[c.get("c2","y")]}" style="font-size:130px">{html.escape(c["l2"])}</div></div>')
    ia.append(f'    IN("#x{i}ai", {t0}, {-2*r}, {-r}); IN("#x{i}bi", {t0+0.2}, {2*r}, {r}); OUT("#x{i}ai", {round(t0+d-0.3,2)}, {r}); OUT("#x{i}bi", {round(t0+d-0.3,2)}, {-r});')
    if c.get("chip"):
        ie.append(f'    <div id="x{i}c" class="clip" style="left:40px;top:40px;width:300px;height:120px" data-start="{t0+0.1}" data-duration="{round(d-0.1,2)}"><div id="x{i}ci" class="chip">{html.escape(c["chip"][0])}<b>{html.escape(c["chip"][1])}</b></div></div>')
        ia.append(f'    tl.fromTo("#x{i}ci", {{ x: -500, rotation: -25, opacity: 0 }}, {{ x: 0, rotation: -6, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }}, {t0+0.1}); tl.to("#x{i}ci", {{ x: -600, opacity: 0, duration: 0.25, ease: "power3.in" }}, {round(t0+d-0.3,2)});')
INTRO_END=max([c["t"]+c["d"] for c in cards] or [1])
open(f"{P}/compositions/intro.html","w").write("""<template>
  <style>
    #root { position: absolute; inset: 0; }
    .ln { position: absolute; left: 0; width: 1920px; text-align: center; white-space: nowrap; }
    .t { display: inline-block; font-family: 'Archivo Black', sans-serif; text-transform: uppercase; line-height: .95; letter-spacing: 1px;
         -webkit-text-stroke: 10px #0b0b12; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0,0,0,.45); }
    .w { color: #fff; } .y { color: #FFD21A; } .o { color: #FF4B1F; }
    .chip { position: absolute; left: 0; top: 0; font-family: 'Archivo Black', sans-serif; color: #fff; font-size: 64px; line-height: 1; padding: 10px 26px 12px;
      border-radius: 18px; border: 5px solid #fff; background: linear-gradient(135deg, #ff3d8b 0%, #ff8a00 100%); box-shadow: 0 8px 0 rgba(0,0,0,.45); }
    .chip b { font-size: 80px; margin-left: 10px; color: #2a0e00; }
  </style>
  <div id="root" data-composition-id="intro" data-width="1920" data-height="1080">
"""+"\n".join(ie)+"""
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const IN = (id, t, rot, dir) => tl.fromTo(id, { x: dir * 900, rotation: rot * 2, scale: 1.3, opacity: 0 }, { x: 0, rotation: rot, scale: 1, opacity: 1, duration: 0.22, ease: "power4.out" }, t);
    const OUT = (id, t, dir) => tl.to(id, { x: -dir * 1400, rotation: dir * 6, opacity: 0, duration: 0.25, ease: "power3.in" }, t);
"""+"\n".join(ia)+"""
    window.__timelines["intro"] = tl;
  </script>
</template>
""")
# ---- stamps ----
stamps=[]
for st in plan.get("stamps",[]):
    o=out_of_face(st["src"])
    if o is not None and o+2.2<DUR: stamps.append((o,st))
for i,(o,st) in enumerate(stamps):
    open(f"{P}/compositions/stamp{i}.html","w").write(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    .blk {{ position: absolute; left: 0; width: 1920px; text-align: center; }}
    .inner {{ display: inline-block; font-family: 'Archivo Black', sans-serif; text-transform: uppercase; line-height: .95; color: #fff; -webkit-text-stroke: 10px #0b0b12; paint-order: stroke fill; text-shadow: 0 8px 0 rgba(0,0,0,.5); }}
    .y {{ color: #FFC31A; }}
  </style>
  <div id="root" data-composition-id="stamp{i}" data-width="1920" data-height="1080">
    <div id="s{i}a" class="clip blk" style="top:380px" data-start="0" data-duration="2.1"><div id="s{i}ai" class="inner" style="font-size:130px">{html.escape(st["l1"])}</div></div>
    <div id="s{i}b" class="clip blk" style="top:520px" data-start="0.12" data-duration="1.98"><div id="s{i}bi" class="inner y" style="font-size:110px">{html.escape(st["l2"])}</div></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#s{i}ai", {{ scale: 2.2, opacity: 0, rotation: -6 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.18, ease: "power4.out" }}, 0);
    tl.fromTo("#s{i}bi", {{ scale: 2.2, opacity: 0, rotation: 6 }}, {{ scale: 1, opacity: 1, rotation: -3, duration: 0.18, ease: "power4.out" }}, 0.12);
    [[0.55,0.7],[0.82,0.97],[1.09,1.24]].forEach(([off,on]) => {{ tl.set(["#s{i}ai","#s{i}bi"], {{ opacity: 0 }}, off); tl.set(["#s{i}ai","#s{i}bi"], {{ opacity: 1 }}, on); }});
    tl.to(["#s{i}ai","#s{i}bi"], {{ scale: 1.2, opacity: 0, duration: 0.25, ease: "power2.in" }}, 1.8);
    window.__timelines["stamp{i}"] = tl;
  </script>
</template>
""")
def audio_cat(src, key, name, gain_key=None):
    parts=[]
    for i,sg in enumerate(segs):
        o=f"{A}/audio/_{name}{i}.wav"; g=f",volume={sg['gv']}" if gain_key else ""
        pan=",pan=mono|c0=0.5*c0+0.5*c1" if gain_key else ""
        sh(f'ffmpeg -y -v error -ss {sg[key][0]} -t {round(sg["L"],3)} -i "{src}" -vn -af "aformat=sample_rates=48000:channel_layouts={"stereo" if gain_key else "mono"}{pan}{g},afade=t=in:st=0:d=0.03,afade=t=out:st={round(sg["L"]-0.03,3)}:d=0.03" -ac 1 -ar 48000 {o}')
        parts.append(o)
    with open(f"{A}/audio/_{name}.txt","w") as fh:
        for o in parts: fh.write(f"file '{o}'\n")
    sh(f'ffmpeg -y -v error -f concat -safe 0 -i {A}/audio/_{name}.txt -c copy {A}/audio/{name}.wav')
    for o in parts: os.remove(o)
MIC_SRC=f"{OBS}/mic_clean.wav"
if not os.path.exists(MIC_SRC):
    sh(f'ffmpeg -y -v error -i "{OBS}/facecam.mkv" -vn -ac 1 -ar 48000 {OBS}/_mic48.wav')
    sh(f'ffmpeg -y -v error -i "{OBS}/display.mkv" -vn -ac 1 -ar 48000 {OBS}/_game48.wav')
    sh(f'python3 {HERE}/echo_cancel.py {OBS}/_mic48.wav {OBS}/_game48.wav {MIC_SRC} --report')
    os.remove(f"{OBS}/_mic48.wav"); os.remove(f"{OBS}/_game48.wav")
if not os.path.exists(f"{OBS}/mic_gain.txt"):
    r=subprocess.run(f'ffmpeg -nostats -hide_banner -i {MIC_SRC} -af ebur128 -f null - 2>&1 | grep -E "^\\s+I:" | tail -1',shell=True,capture_output=True,text=True).stdout
    I=float(r.split()[1]); open(f"{OBS}/mic_gain.txt","w").write(str(round(max(0,min(30,-18-I)),1))); print("mic loudness",I)
MIC_GAIN=float(open(f"{OBS}/mic_gain.txt").read())
if not SKIP_MEDIA:
    audio_cat(MIC_SRC,"f","mic_raw"); audio_cat(f"{OBS}/display.mkv","d","game_raw",True)
# --- picture-in-picture grows now and then while he talks loud (auto, or plan["grow"]) ---
def pick_grow():
    if "grow" in plan: return [tuple(x) for x in plan["grow"]]
    import wave, numpy as np
    w=wave.open(f"{A}/audio/mic_raw.wav"); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768; sr=w.getframerate()
    step=int(sr*1.0); k=len(x)//step
    lv=np.array([20*np.log10(np.sqrt((x[i*step:(i+1)*step]**2).mean())+1e-6) for i in range(k)])
    L=6; cands=[]
    for i in range(int(INTRO_END+6),int(DUR-12)-L):
        seg=lv[i:i+L]
        if (seg>-45).mean()>=0.8: cands.append((seg.mean(),i))   # mostly speech, loud
    cands.sort(reverse=True); chosen=[]
    for sc,i in cands:
        if len(chosen)>=max(1,int(DUR/55)): break
        if all(abs(i-j)>=45 for j in chosen): chosen.append(i)
    return [(i+0.2,i+L) for i in sorted(chosen)]
# ---- popup (own scene file copied from ep01) ----
import shutil
shutil.copy(f"{HERE}/../projects/ep01-sample-v2/compositions/popup.html", f"{P}/compositions/popup.html")
POP_T=round(DUR-6.5,2)
GROWS=pick_grow()
GROW_JS="\n ".join(f'tl.to("#pip", {{ scale: 1.62, duration: 0.45, ease: "power3.inOut" }}, {a}); tl.to("#pip", {{ scale: 1, duration: 0.45, ease: "power3.inOut" }}, {b});' for a,b in GROWS)
print("pip grows at",GROWS)
hosts=[f'  <div id="h-intro" class="clip host" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="{round(INTRO_END,2)}" data-track-index="5" data-width="1920" data-height="1080"></div>']
for i,(o,st) in enumerate(stamps):
    hosts.append(f'  <div id="h-st{i}" class="clip host" data-composition-id="stamp{i}" data-composition-src="compositions/stamp{i}.html" data-start="{o}" data-duration="2.1" data-track-index="{9+i%2}" data-width="1920" data-height="1080"></div>')
if plan.get("popup_at_end",True) and DUR>20:
    hosts.append(f'  <div id="h-popup" class="clip host" data-composition-id="popup" data-composition-src="compositions/popup.html" data-start="{POP_T}" data-duration="3.7" data-track-index="6" data-width="1920" data-height="1080"></div>')
for k,name in enumerate(capfiles):
    hosts.append(f'  <div id="h-{name}" data-track-kind="captions" class="clip host" data-composition-id="{name}" data-composition-src="compositions/{name}.html" data-start="0" data-duration="{DUR}" data-track-index="{20+k}" data-width="1920" data-height="1080"></div>')
open(f"{P}/index.html","w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
 *{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
 #root{{position:relative;width:1920px;height:1080px;background:#000;overflow:hidden}}
 .vid{{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover}}
 #pip{{position:absolute;right:28px;top:28px;width:420px;height:315px;border:4px solid #fff;border-radius:22px;overflow:hidden;opacity:0;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
 #pip video{{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}}
 .host{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">
  <video id="vdisp" class="clip vid" src="assets/game.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
  <div id="pip"><video id="vpip" class="clip" src="assets/pip.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="2"></video></div>
{chr(10).join(hosts)}
  <audio id="amix" src="assets/audio/mix.wav" data-start="0" data-duration="{round(DUR-0.2,2)}" data-track-index="8"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 tl.fromTo("#pip", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.7)", transformOrigin: "100% 0" }}, 0.05);
 {GROW_JS}
 window.__timelines["main"] = tl;
</script></body></html>
""")
# ---- music ----
mus=f"{A}/audio/music.wav"
hype=",".join(f"{a}:{b}" for a,b in plan.get("music",{}).get("hype",[[0,INTRO_END]]))
USE_MUSIC=plan.get("music",{}).get("on",False)   # Sagar: NO background music (it hid the game sound)
if USE_MUSIC and (not SKIP_MEDIA or not os.path.exists(mus)):
    sh(f'python3 {HERE}/../../../scripts/make_music_gaming.py {mus} --seconds {int(DUR)+2} --bpm 92 --seed 7 --hype {hype}')
# ---- audio ----
sfx=[]   # (file, output time, volume): CC0 "SFX Kit" (wyzowl) sounds, each placed so its sync point meets the on-screen moment
for i,c in enumerate(cards):
    sfx += [("w-whoosh-fast",c["t"]-0.10,0.30),("w-hit",c["t"]+0.03,0.26)]
    if c.get("chip"): sfx.append(("w-pop",c["t"]+0.25,0.30))
for o,st in stamps: sfx += [("w-riser",o-1.0,0.25),("w-hit-big",o,0.30)]
for a_,b_ in GROWS: sfx += [("w-zoom-in",a_-0.10,0.32),("w-zoom-out",b_-0.10,0.28)]
if plan.get("popup_at_end",True) and DUR>20: sfx += [("w-whoosh-med",POP_T-0.2,0.28),("w-pop",POP_T+0.3,0.30),("w-click",POP_T+2.2,0.35),("w-ding",POP_T+2.4,0.45),("w-shimmer",POP_T+2.4,0.18)]
beeps=[]
for a,b in plan.get("beeps",[]):
    oa,ob=out_of_face(a),out_of_face(b)
    if oa is not None: beeps.append((oa,ob)); sfx.append(("g-beep",oa,0.45))
ins=[f'-i "{A}/audio/mic_raw.wav"',f'-i "{A}/audio/game_raw.wav"',(f'-i "{mus}"' if USE_MUSIC else '-f lavfi -t 1 -i anullsrc=r=48000:cl=mono')]+[f'-i "{SFX}/{n}.wav"' for n,_,_v in sfx]
f=[]
mute="".join(f",volume=enable='between(t,{a},{b})':volume=0" for a,b in beeps)
f.append(f"[0:a]aformat=sample_rates=48000:channel_layouts=mono,highpass=f=80,agate=threshold=0.0126:ratio=5:range=0.04:attack=4:release=160:knee=2{mute},volume={MIC_GAIN}dB,alimiter=limit=0.9:level=disabled[mic0]")
f.append("[mic0]asplit=4[mic][sc1][sc2][sc3]" if USE_MUSIC else "[mic0]asplit=3[mic][sc1][sc3]")
f.append("[1:a]aformat=sample_rates=48000:channel_layouts=mono[g0]")
f.append("[g0][sc1]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[gd]")
if USE_MUSIC: f.append(f"[2:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=mono,volume=0.3[m0]")
if USE_MUSIC: f.append("[m0][sc2]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=500[md]")
labels=["[mic]","[gd]"]+(["[md]"] if USE_MUSIC else [])
sl=[]
for k,(n,t,v) in enumerate(sfx):
    f.append(f"[{k+3}:a]aformat=sample_rates=48000:channel_layouts=mono,volume={v},adelay={int(max(0,t)*1000)}:all=1[s{k}]"); sl.append(f"[s{k}]")
f.append("".join(sl)+f"amix=inputs={len(sl)}:normalize=0:duration=longest,atrim=0:{DUR}[sfxraw]")
f.append("[sfxraw][sc3]sidechaincompress=threshold=0.02:ratio=4:attack=10:release=250[sfxd]")
labels.append("[sfxd]")
f.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=9,aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={DUR},atrim=0:{DUR}[out]")
open(f"{P}/audio-filter.txt","w").write(";\n".join(f))
if not SKIP_MEDIA:
    sh(f'ffmpeg -y -v error {" ".join(ins)} -filter_complex_script {P}/audio-filter.txt -map "[out]" -ar 48000 -c:a pcm_s16le {A}/audio/mix_raw.wav')
    sh(f'ffmpeg -y -v error -i {A}/audio/mix_raw.wav -af "volume=2.0dB,alimiter=limit=0.89:level=disabled" {A}/audio/mix.wav && rm {A}/audio/mix_raw.wav')
json.dump(dict(dur=DUR,segments=segs,captions=len(CAP),stamps=[(o,s["l1"]) for o,s in stamps],beeps=beeps),open(f"{P}/build-info.json","w"),ensure_ascii=False,indent=1)
print("built",DUR,"s;",len(CAP),"captions;",len(stamps),"stamps;",len(beeps),"beeps")
