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
SKIP_VIDEO = '--skip-video' in sys.argv   # reuse assets/game.mp4, pip.mp4, outro.mp4 (audio is still rebuilt)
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
DUR=round(t,2); DUR_MAIN=DUR; OUT=plan.get("outro") if LIMIT is None else None; ES=0; OUT_L=0
if OUT:
    oa_,ob_=OUT["face"]; OUT_L=round(ob_-oa_,3); dd_=OUT.get("disp",[oa_,oa_]); segs.append(dict(d=[dd_[0],dd_[0]+OUT_L],f=[oa_,ob_],o=DUR,L=OUT_L,gv=0,outro=True))
    DUR=round(DUR+OUT_L,2); ES=OUT.get("end_screen",20)
TOT=round(DUR+ES,2)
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
if not SKIP_MEDIA and not SKIP_VIDEO:
    enc="-c:v libx264 -preset veryfast -crf 17 -g 30"
    run_segments(f"{OBS}/display.mkv","d","","game",enc)
    run_segments(f"{OBS}/facecam.mkv","f",",crop=1440:1080:240:0,scale=960:720","pip",enc)
    if OUT: sh(f'ffmpeg -y -v error -ss {OUT["face"][0]} -t {OUT_L} -i "{OBS}/facecam.mkv" -an -vf "fps=30,scale=1920:1080" {enc} -r 30 -pix_fmt yuv420p {A}/outro.mp4')
# ---- captions ----
CARDS_T=[(c['t'],c['t']+c['d']) for c in plan.get('intro_cards',[])]
CAP=[]
for a,b,txt,hl in plan.get("captions",[]):
    oa,ob=out_of_face(a),out_of_face(b-0.02)
    if oa is None or ob is None: continue
    ws=txt.split(); n=len(ws)
    if n<=1: CAP.append((oa,round(ob+0.02,2),txt,hl)); continue
    parts=n; per=1; tot=sum(len(w) for w in ws)+n; pos=oa
    for p in range(parts):
        sub=ws[p*per:(p+1)*per]
        if not sub: continue
        dur=(ob+0.02-oa)*(sum(len(w) for w in sub)+len(sub))/tot
        CAP.append((round(pos,2),round(pos+dur,2),' '.join(sub),[j-p*per for j in hl if p*per<=j<(p+1)*per])); pos+=dur
RED=set(plan.get("red_words",[]))
CAP=[c for c in CAP if not any(c[0]<b_-0.05 and c[1]>a_+0.05 for a_,b_ in CARDS_T)]   # no caption under a big intro word
PAL=[("#FFD21A","255,210,26"),("#FF8A1F","255,138,31"),("#27E1FF","39,225,255"),("#3DFF8A","61,255,138"),("#FF4FA3","255,79,163"),("#FF4B3A","255,75,58"),("#B26BFF","178,107,255")]
els=[];anim=[]
for i,(s,e,tx,hl) in enumerate(CAP):
    col,rgb=PAL[(i*3+i//7)%len(PAL)]
    sp=html.escape(tx.upper())
    els.append(f'    <div id="cp{i}" class="clip cap" data-start="{s}" data-duration="{round(e-s,2)}"><div id="cp{i}-i" class="ci" style="color:{col};text-shadow:0 0 14px rgba({rgb},.95),0 0 38px rgba({rgb},.7),0 7px 0 rgba(0,0,0,.55)">{sp}</div></div>')
    anim.append(f'    tl.fromTo("#cp{i}-i", {{ y: 26, opacity: 0, scale: 0.55 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.14, ease: "back.out(3)" }}, {s});\n    tl.set("#cp{i}-i", {{ opacity: 0 }}, {round(e-0.01,2)});')
# captions split in files of <=40 elements to keep scenes small
CH=40; capfiles=[]
for k in range(0,max(1,len(els)),CH):
    name=f"captions{k//CH}"; capfiles.append(name)
    open(f"{P}/compositions/{name}.html","w").write("""<template>
  <style>
    #root { position: absolute; inset: 0; }
    .cap { position: absolute; left: 0; width: 1920px; bottom: 120px; text-align: center; }
    .ci { display: inline-block; font-family: 'Archivo Black', sans-serif; font-size: 118px; color: #fff; line-height: 1.05; letter-spacing: 2px;
      -webkit-text-stroke: 10px #0b0b12; paint-order: stroke fill; max-width: 1750px; }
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
# ---- intro: big 3D kinetic text (few cards, letter by letter, extruded, tumbling in) ----
cards=[c for c in plan.get("intro_cards",[]) if c["t"]<DUR]
EXT={"w":("#ffffff","#2b3a8c"),"y":("#FFD21A","#b04a00"),"o":("#FF7A1A","#7a1500"),"c":("#27E1FF","#04566b"),"g":("#3DFF8A","#0a6a33"),"p":("#FF4FA3","#7a1050"),"r":("#FF4B3A","#7a0f08")}
def extr(cc): return ",".join(f"{i}px {i}px 0 {cc[1]}" for i in range(1,15))+f",0 0 46px {cc[0]},0 0 90px {cc[0]}66,0 30px 36px rgba(0,0,0,.6)"
def letters(txt,pre):
    out=[]
    for j,ch in enumerate(txt):
        out.append('<span class="sp"> </span>' if ch==" " else f'<span class="L {pre}">{html.escape(ch)}</span>')
    return "".join(out)
ie=[];ia=[]
for i,c in enumerate(cards):
    t0,d=c["t"],c["d"]
    c2=c.get("c2","y"); EE=EXT[c2]
    ie.append(f'    <div id="x{i}b" class="clip ln" style="top:{c.get("top",420)}px" data-start="{t0}" data-duration="{d}"><div id="x{i}bi" class="t" style="font-size:{c.get("size",230)}px;color:{EE[0]};text-shadow:{extr(EE)}">{letters(c["l2"],f"b{i}")}</div></div>')
    ia.append(f'    tl.fromTo(".b{i}", {{ y: -320, z: -900, rotationX: -120, rotationY: -30, scale: 2.8, opacity: 0 }}, {{ y: 0, z: 0, rotationX: 0, rotationY: 0, scale: 1, opacity: 1, duration: 0.55, ease: "back.out(1.7)", stagger: 0.05 }}, {t0});')
    ia.append(f'    tl.fromTo("#x{i}bi", {{ rotationY: 8 }}, {{ rotationY: -8, y: 8, duration: {round(d-0.4,2)}, ease: "sine.inOut" }}, {t0});')
    x=round(t0+d-0.38,2)
    ia.append(f'    tl.to(".b{i}", {{ y: 220, rotationX: 95, scale: 0.5, opacity: 0, duration: 0.3, ease: "power3.in", stagger: 0.025 }}, {x});')
    if c.get("chip"):
        ie.append(f'    <div id="x{i}c" class="clip" style="left:40px;top:40px;width:300px;height:120px" data-start="{t0+0.1}" data-duration="{round(d-0.1,2)}"><div id="x{i}ci" class="chip">{html.escape(c["chip"][0])}<b>{html.escape(c["chip"][1])}</b></div></div>')
        ia.append(f'    tl.fromTo("#x{i}ci", {{ x: -500, rotation: -25, opacity: 0 }}, {{ x: 0, rotation: -6, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }}, {t0+0.1}); tl.to("#x{i}ci", {{ x: -600, opacity: 0, duration: 0.25, ease: "power3.in" }}, {x});')
INTRO_END=max([c["t"]+c["d"] for c in cards] or [1])
open(f"{P}/compositions/intro.html","w").write("""<template>
  <style>
    #root { position: absolute; inset: 0; }
    .ln { position: absolute; left: 0; width: 1920px; text-align: center; white-space: nowrap; perspective: 1100px; }
    .t { display: inline-block; font-family: 'Archivo Black', sans-serif; text-transform: uppercase; line-height: 1; letter-spacing: 2px; transform-style: preserve-3d; }
    .L { display: inline-block; transform-style: preserve-3d; transform-origin: 50% 100%; }
    .sp { display: inline-block; width: .32em; }
    .w { color: #fff; } .y { color: #FFD21A; } .o { color: #FF5A24; }
    .chip { position: absolute; left: 0; top: 0; font-family: 'Archivo Black', sans-serif; color: #fff; font-size: 64px; line-height: 1; padding: 10px 26px 12px;
      border-radius: 18px; border: 5px solid #fff; background: linear-gradient(135deg, #ff3d8b 0%, #ff8a00 100%); box-shadow: 0 8px 0 rgba(0,0,0,.45); }
    .chip b { font-size: 80px; margin-left: 10px; color: #2a0e00; }
  </style>
  <div id="root" data-composition-id="intro" data-width="1920" data-height="1080">
"""+"\n".join(ie)+"""
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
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
    for i in range(int(INTRO_END+6),int(DUR_MAIN-12)-L):
        seg=lv[i:i+L]
        if (seg>-45).mean()>=0.8: cands.append((seg.mean(),i))   # mostly speech, loud
    cands.sort(reverse=True); chosen=[]
    for sc,i in cands:
        if len(chosen)>=max(1,int(DUR_MAIN/55)): break
        if all(abs(i-j)>=45 for j in chosen): chosen.append(i)
    return [(i+0.2,i+L) for i in sorted(chosen)]
# ---- popup (own scene file copied from ep01) ----
import shutil
shutil.copy(f"{HERE}/../projects/ep01-sample-v2/compositions/popup.html", f"{P}/compositions/popup.html")
POP_T=round(DUR_MAIN-6.5,2)
POPS=[]   # (index, time, scale, bottom)
if plan.get("popup_at_end",True) and DUR>20 and not OUT: POPS.append((0,POP_T,1.0,210))
for j_,tt in enumerate(plan.get("popup_at",[])): POPS.append((10+j_,tt,1.0,210))
if OUT: POPS.append((99,round(DUR_MAIN+0.8,2),1.5,150))
_pp=open(f"{P}/compositions/popup.html").read()
for ix,tt,sc_,bt in POPS:
    open(f"{P}/compositions/popup{ix}.html","w").write(_pp.replace('composition-id="popup"',f'composition-id="popup{ix}"').replace('__timelines["popup"]',f'__timelines["popup{ix}"]').replace("bottom: 210px;",f"bottom: {bt}px; transform: scale({sc_}); transform-origin: 50% 100%;"))
# ---- end screen (own design): dark brand background, big glowing word, two empty frames for YouTube end-screen videos, round space for the subscribe icon ----
if OUT:
    open(f"{P}/compositions/endscreen.html","w").write(f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: radial-gradient(ellipse at 50% 35%, #2a1166 0%, #120a2e 55%, #07050f 100%); }}
    .orb {{ position: absolute; border-radius: 50%; filter: blur(70px); opacity: .55; }}
    #es-t {{ position: absolute; left: 0; width: 1920px; top: 70px; text-align: center; font-family: 'Archivo Black', sans-serif; font-size: 190px; line-height: 1; color: #FFD21A;
      text-shadow: 1px 1px 0 #b04a00,2px 2px 0 #b04a00,3px 3px 0 #b04a00,4px 4px 0 #b04a00,5px 5px 0 #b04a00,6px 6px 0 #b04a00,7px 7px 0 #b04a00,8px 8px 0 #b04a00,0 0 40px #FFD21A,0 0 90px #FF8A1F99,0 24px 30px rgba(0,0,0,.6); }}
    .fr {{ position: absolute; width: 640px; height: 360px; top: 400px; border-radius: 22px; border: 5px solid; box-shadow: 0 0 30px currentColor, inset 0 0 30px rgba(255,255,255,.06); background: rgba(255,255,255,.04); }}
    #fl {{ left: 190px; color: #27E1FF; border-color: #27E1FF; }} #fr {{ right: 190px; color: #FF4FA3; border-color: #FF4FA3; }}
    #fc {{ position: absolute; left: 860px; top: 785px; width: 200px; height: 200px; border-radius: 50%; border: 5px solid #3DFF8A; color: #3DFF8A; box-shadow: 0 0 30px currentColor; background: rgba(255,255,255,.04); }}
  </style>
  <div id="root" data-composition-id="endscreen" data-width="1920" data-height="1080">
    <div class="orb clip" id="o1" data-start="0" data-duration="{ES}" style="left:80px;top:120px;width:520px;height:520px;background:#7a2cff"></div>
    <div class="orb clip" id="o2" data-start="0" data-duration="{ES}" style="right:60px;top:380px;width:560px;height:560px;background:#ff3d8b"></div>
    <div id="es-t" class="clip" data-start="0.2" data-duration="{ES-0.2}">THANKS!</div>
    <div id="fl" class="fr clip" data-start="0.9" data-duration="{ES-0.9}"></div>
    <div id="fr" class="fr clip" data-start="1.1" data-duration="{ES-1.1}"></div>
    <div id="fc" class="clip" data-start="1.3" data-duration="{ES-1.3}"></div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#root", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0);
    tl.fromTo("#es-t", {{ y: -300, rotationX: -100, scale: 2.2, opacity: 0, transformPerspective: 1000 }}, {{ y: 0, rotationX: 0, scale: 1, opacity: 1, duration: 0.7, ease: "back.out(1.6)" }}, 0.2);
    tl.fromTo("#fl", {{ x: -500, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.55, ease: "power3.out" }}, 0.9);
    tl.fromTo("#fr", {{ x: 500, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.55, ease: "power3.out" }}, 1.1);
    tl.fromTo("#fc", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }}, 1.3);
    tl.to("#es-t", {{ y: -10, rotationY: 6, duration: 4, ease: "sine.inOut", yoyo: true, repeat: {max(1,int(ES//4))} }}, 1.0);
    window.__timelines["endscreen"] = tl;
  </script>
</template>
''')
GROWS=pick_grow()
GROW_JS="\n ".join(f'tl.to("#pip", {{ scale: 1.62, duration: 0.45, ease: "power3.inOut" }}, {a}); tl.to("#pip", {{ scale: 1, duration: 0.45, ease: "power3.inOut" }}, {b});' for a,b in GROWS)
print("pip grows at",GROWS)
hosts=[f'  <div id="h-intro" class="clip host" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="{round(INTRO_END,2)}" data-track-index="5" data-width="1920" data-height="1080"></div>']
for i,(o,st) in enumerate(stamps):
    hosts.append(f'  <div id="h-st{i}" class="clip host" data-composition-id="stamp{i}" data-composition-src="compositions/stamp{i}.html" data-start="{o}" data-duration="2.1" data-track-index="{9+i%2}" data-width="1920" data-height="1080"></div>')
for ix,tt,_sc,_bt in POPS:
    hosts.append(f'  <div id="h-popup{ix}" class="clip host" data-composition-id="popup{ix}" data-composition-src="compositions/popup{ix}.html" data-start="{tt}" data-duration="3.7" data-track-index="{6+ix%3}" data-width="1920" data-height="1080"></div>')
if OUT:
    hosts.append(f'  <div id="h-end" class="clip host" data-composition-id="endscreen" data-composition-src="compositions/endscreen.html" data-start="{round(DUR,2)}" data-duration="{ES}" data-track-index="12" data-width="1920" data-height="1080"></div>')
for k,name in enumerate(capfiles):
    hosts.append(f'  <div id="h-{name}" data-track-kind="captions" class="clip host" data-composition-id="{name}" data-composition-src="compositions/{name}.html" data-start="0" data-duration="{DUR_MAIN}" data-track-index="{20+k}" data-width="1920" data-height="1080"></div>')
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
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="1920" data-height="1080">
  <video id="vdisp" class="clip vid" src="assets/game.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-media-start="0" data-track-index="0"></video>
  <div id="pip"><video id="vpip" class="clip" src="assets/pip.mp4" muted playsinline data-start="0" data-duration="{DUR_MAIN}" data-media-start="0" data-track-index="2"></video></div>
{('  <video id="vout" class="clip vid" src="assets/outro.mp4" muted playsinline data-start="'+str(DUR_MAIN)+'" data-duration="'+str(OUT_L)+'" data-media-start="0" data-track-index="3"></video>') if OUT else ''}
{chr(10).join(hosts)}
  <audio id="amix" src="assets/audio/mix.wav" data-start="0" data-duration="{round(TOT-0.2,2)}" data-track-index="8"></audio>
</div>
<script>
 const tl = gsap.timeline({{ paused: true }});
 tl.fromTo("#pip", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.7)", transformOrigin: "100% 0" }}, 0.05);
 {GROW_JS}
 {('tl.to("#pip", { opacity: 0, duration: 0.2 }, '+str(DUR_MAIN-0.2)+');') if OUT else ''}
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
# Sagar's own SFX pack (private, gitignored): sfx-pack/*.wav + info.json (peak_t = the moment of the hit inside the file).
SFXP=f"{HERE}/../sfx-pack"; SINFO=json.load(open(f"{SFXP}/info.json"))
sfx=[]   # (file, output time of the hit, vol 0..1)  - only where it fits; peak of every pack sound is normalised to PEAK_LVL below
for i,c in enumerate(cards):
    k=c.get("sfx",["swoosh","short_pluck_hit"])
    sfx.append((k[0],c["t"]+0.06,0.70))
    if len(k)>1 and k[1]: sfx.append((k[1],c["t"]+0.30,0.85))
    if c.get("chip"): sfx.append(("pop2",c["t"]+0.30,0.7))
for o,st in stamps: sfx += [("camera_and_shutter_combined",o,0.8),("low_hit",o+0.05,0.85)]
for a_,b_ in GROWS: sfx += [("woop",a_+0.10,0.75),("woop_2",b_,0.6)]
for ix,tt,_sc,_bt in POPS: sfx += [("swoosh",tt,0.5),("pop2",tt+0.35,0.6),("mouse_click",tt+2.2,0.7),("ding",tt+2.45,0.65),("shine",tt+2.5,0.45)]
if OUT: sfx += [("shine",DUR+0.6,0.5)]
for t_,nm,v_ in plan.get("sfx_extra",[]):   # [out_time, name, vol] hand-placed
    sfx.append((nm,t_,v_))
beeps=[]
for a,b in plan.get("beeps",[]):
    oa,ob=out_of_face(a),out_of_face(b)
    if oa is not None: beeps.append((oa,ob)); sfx.append(("g-beep",oa,0.22))
ins=[f'-i "{A}/audio/mic_raw.wav"',f'-i "{A}/audio/game_raw.wav"',(f'-i "{mus}"' if USE_MUSIC else '-f lavfi -t 1 -i anullsrc=r=48000:cl=mono')]+[(f'-i "{SFXP}/{n}.wav"' if n in SINFO else f'-i "{SFX}/{n}.wav"') for n,_,_v in sfx]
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
PEAK_LVL=0.40   # = -8 dBFS: below Sagar's voice peaks (about -3 dBFS) but clearly audible
for k,(n,t,v) in enumerate(sfx):
    if n in SINFO: g_=PEAK_LVL*v/max(SINFO[n]["peak"],1e-3); st=t-SINFO[n]["peak_t"]
    else: g_=v; st=t
    trim=f"atrim=start={round(-st,3)},asetpts=PTS-STARTPTS," if st<0 else ""
    f.append(f"[{k+3}:a]aformat=sample_rates=48000:channel_layouts=mono,{trim}volume={round(g_,3)},adelay={int(max(0,st)*1000)}:all=1[s{k}]"); sl.append(f"[s{k}]")
f.append("".join(sl)+f"amix=inputs={len(sl)}:normalize=0:duration=longest,atrim=0:{TOT}[sfxraw]")
f.append("[sfxraw][sc3]sidechaincompress=threshold=0.04:ratio=2:attack=10:release=250[sfxd]")
labels.append("[sfxd]")
f.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0:duration=longest,atrim=0:{TOT},loudnorm=I=-14:TP=-1.5:LRA=9,aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur={TOT},atrim=0:{TOT}[out]")
open(f"{P}/audio-filter.txt","w").write(";\n".join(f))
if not SKIP_MEDIA:
    sh(f'ffmpeg -y -v error {" ".join(ins)} -filter_complex_script {P}/audio-filter.txt -map "[out]" -ar 48000 -c:a pcm_s16le {A}/audio/mix_raw.wav')
    sh(f'ffmpeg -y -v error -i {A}/audio/mix_raw.wav -af "volume=2.0dB,alimiter=limit=0.89:level=disabled" {A}/audio/mix.wav && rm {A}/audio/mix_raw.wav')
json.dump(dict(dur=TOT,main=DUR_MAIN,segments=segs,captions=len(CAP),stamps=[(o,s["l1"]) for o,s in stamps],beeps=beeps),open(f"{P}/build-info.json","w"),ensure_ascii=False,indent=1)
print("built",DUR,"s;",len(CAP),"captions;",len(stamps),"stamps;",len(beeps),"beeps")
