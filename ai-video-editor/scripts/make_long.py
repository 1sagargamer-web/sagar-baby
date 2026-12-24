"""Landscape 1920x1080 long cartoon video builder (Krishna ji + Radha ji + animal friend), from projects/<n>/timing.json
(made by scripts/long_audio.py). Usage: python3 scripts/make_long.py projects/<n>/timing.json"""
import json, sys, random
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "scripts"))
from make_duo import MOODS  # noqa
FPS = 30
CW, CH = 420, 798  # character size (400x760 viewBox)
FEET = 990
KX, RX, MX = 430, 960, 1530  # centre x for krishna, radha, monkey


def tree(x, base, h, w, canopy="#3f9a45", trunk="#7a4a26"):
    return (f'<rect x="{x - w * .09}" y="{base - h * .55}" width="{w * .18}" height="{h * .55}" fill="{trunk}"/>'
            f'<circle cx="{x}" cy="{base - h * .7}" r="{w * .42}" fill="{canopy}"/><circle cx="{x - w * .3}" cy="{base - h * .55}" r="{w * .3}" fill="{canopy}"/>'
            f'<circle cx="{x + w * .3}" cy="{base - h * .55}" r="{w * .3}" fill="{canopy}"/>')


def scene(kind):
    r = random.Random({"meadow": 1, "tree": 2, "pond": 3}[kind])
    sky = {"meadow": "linear-gradient(#58bff2,#bfeaff 65%,#e8f8ff)", "tree": "linear-gradient(#6ec6f5,#cdeeff 65%,#eefaff)",
           "pond": "linear-gradient(#ff9d5c 0%,#ffd08a 45%,#fff0c8 70%)"}[kind]
    g1, g2 = ("#7fd36b", "#5cbf55") if kind != "pond" else ("#9ad66a", "#6fbf4e")
    back = [f'<svg class="bg" viewBox="0 0 1920 1080" style="top:0">']
    if kind == "pond":
        back.append('<circle cx="1500" cy="330" r="130" fill="#fff3c4" opacity=".9"/>')
    else:
        back.append('<circle cx="1620" cy="170" r="85" fill="#fff6b0"/>')
    back.append('<g id="clouds-%s" fill="#fff" opacity=".95"><ellipse cx="330" cy="170" rx="170" ry="52"/><ellipse cx="430" cy="140" rx="100" ry="58"/>'
                '<ellipse cx="1180" cy="250" rx="190" ry="55"/><ellipse cx="1270" cy="222" rx="105" ry="60"/></g>' % kind)
    back.append(f'<path d="M0 640 C300 470 620 520 900 610 C1200 480 1560 500 1920 620 L1920 1080 L0 1080Z" fill="{g1}"/>')
    back.append(f'<path d="M0 760 C500 690 1100 720 1920 750 L1920 1080 L0 1080Z" fill="{g2}"/>')
    if kind == "tree":
        back.append('<rect x="1560" y="250" width="150" height="640" rx="40" fill="#7a4a26"/><path d="M1600 520 C1450 470 1360 430 1300 360" stroke="#7a4a26" stroke-width="46" fill="none" stroke-linecap="round"/>'
                    '<circle cx="1630" cy="230" r="230" fill="#3f9a45"/><circle cx="1420" cy="320" r="150" fill="#4aa84a"/><circle cx="1830" cy="300" r="160" fill="#4aa84a"/>')
        back.append(tree(250, 720, 420, 330) + tree(760, 700, 300, 240))
    elif kind == "meadow":
        back.append(tree(300, 720, 430, 340) + tree(1500, 700, 380, 300) + tree(1010, 690, 260, 210))
    else:
        back.append('<ellipse cx="1620" cy="940" rx="400" ry="75" fill="#4aa8e6"/><ellipse cx="1620" cy="940" rx="350" ry="55" fill="#7fcdf5"/><ellipse cx="1540" cy="930" rx="120" ry="14" fill="#fff" opacity=".35"/>')
        back.append(tree(230, 730, 420, 330, "#3b9040") + tree(800, 700, 290, 230, "#3b9040"))
    cols = ["#ff6fa5", "#ffd93d", "#ffffff", "#ff8a3d"]
    fl = "".join(f'<g transform="translate({r.randint(20,1900)},{r.randint(760,1060)})"><circle r="9" fill="{r.choice(cols)}"/><circle r="3.5" fill="#fff6a0"/></g>' for _ in range(46))
    back.append(fl + "</svg>")
    front = ('<svg class="bg" data-layout-allow-overflow viewBox="0 0 1920 1080" style="top:0"><path d="M0 1010 C300 970 700 1040 1100 1000 C1500 960 1700 1030 1920 995 L1920 1080 L0 1080Z" fill="#3fa34a"/>'
             + "".join(f'<path d="M{x} 1080 l8 -48 l8 48z M{x+14} 1080 l12 -60 l8 60z" fill="#2d8a3a"/>' for x in range(10, 1920, 95)) + "</svg>")
    return sky, "".join(back), front


MONKEY = """<svg viewBox="0 0 340 360" id="mk-svg" style="width:100%;height:100%;overflow:visible">
<path id="mk-tail" d="M240 280 C320 270 330 190 290 170" stroke="#8a5a30" stroke-width="22" fill="none" stroke-linecap="round"/>
<ellipse cx="170" cy="260" rx="85" ry="85" fill="#9b6a3a"/><ellipse cx="170" cy="275" rx="52" ry="58" fill="#ecc896"/>
<ellipse cx="95" cy="318" rx="34" ry="20" fill="#8a5a30"/><ellipse cx="245" cy="318" rx="34" ry="20" fill="#8a5a30"/>
<g id="mk-head"><circle cx="75" cy="115" r="34" fill="#9b6a3a"/><circle cx="265" cy="115" r="34" fill="#9b6a3a"/><circle cx="75" cy="115" r="20" fill="#ecc896"/><circle cx="265" cy="115" r="20" fill="#ecc896"/>
<circle cx="170" cy="120" r="102" fill="#9b6a3a"/><ellipse cx="170" cy="150" rx="74" ry="62" fill="#ecc896"/>
<g id="mk-eyes-open"><circle cx="135" cy="118" r="17" fill="#fff"/><circle cx="205" cy="118" r="17" fill="#fff"/><circle cx="138" cy="121" r="9" fill="#222"/><circle cx="202" cy="121" r="9" fill="#222"/></g>
<g id="mk-eyes-happy" opacity="0" stroke="#222" stroke-width="8" fill="none" stroke-linecap="round"><path d="M117 124 Q135 100 153 124"/><path d="M187 124 Q205 100 223 124"/></g>
<g id="mk-brows-sad" stroke="#4a2a10" stroke-width="8" stroke-linecap="round"><path d="M115 106 L152 90"/><path d="M225 106 L188 90"/></g>
<ellipse cx="170" cy="150" rx="12" ry="8" fill="#6a3a1a"/>
<path id="mk-mouth-sad" d="M140 190 Q170 168 200 190" stroke="#6a2a1a" stroke-width="7" fill="none" stroke-linecap="round"/>
<path id="mk-mouth-happy" opacity="0" d="M135 172 Q170 215 205 172 Z" fill="#7a2a22" stroke="#6a2a1a" stroke-width="6" stroke-linejoin="round"/>
<g id="mk-tears"><ellipse cx="118" cy="150" rx="7" ry="12" fill="#8fd4ff"/><ellipse cx="222" cy="150" rx="7" ry="12" fill="#8fd4ff"/></g></g></svg>"""
LADOO = ('<svg viewBox="0 0 150 90" style="width:100%;height:100%;overflow:visible"><ellipse cx="75" cy="68" rx="62" ry="16" fill="#e8e0d0" stroke="#a89878" stroke-width="3"/>'
         '<circle cx="42" cy="48" r="24" fill="#f2a520" stroke="#b36b00" stroke-width="3"/><circle cx="82" cy="40" r="26" fill="#f6b52c" stroke="#b36b00" stroke-width="3"/>'
         '<circle cx="114" cy="52" r="22" fill="#f2a520" stroke="#b36b00" stroke-width="3"/></svg>')


def build(tp: Path):
    spec = json.loads(tp.read_text()); L = spec["lines"]; total = spec["total"]; proj = tp.parent
    vo, sr = sf.read(str(proj / "assets/audio/vo.wav"))
    hop = sr // FPS
    n = int(total * FPS) + 2
    # per-speaker loudness from each line wav
    lv = {w: np.zeros(n) for w in ("krishna", "radha", "bandar", "n")}
    for i, ln in enumerate(L):
        d, _ = sf.read(str(proj / f"assets/audio/line{i}.wav"))
        f0 = int(ln["t0"] * FPS)
        r = np.array([np.sqrt(np.mean(d[k * hop:(k + 1) * hop] ** 2)) if (k + 1) * hop <= len(d) else 0 for k in range(int(len(d) / hop) + 1)])
        ref = np.percentile(r[r > 0], 90) if (r > 0).any() else 1
        for k, v in enumerate(np.clip(r / ref, 0, 1.5)):
            if f0 + k < n: lv[ln["who"]][f0 + k] = v
    seg_end = [L[i + 1]["t0"] - 0.35 if i + 1 < len(L) else total for i in range(len(L))]
    for i, ln in enumerate(L): ln["end"] = seg_end[i]; ln["start"] = ln["t0"] - 0.35 if i else 0
    keys = {"radha": [], "krishna": []}
    for who in keys:
        last = None
        for f in range(int(total * FPS)):
            ft = f / FPS
            si = next((i for i, s in enumerate(L) if s["start"] <= ft < s["end"]), len(L) - 1)
            s = L[si]
            mood = (s.get("mood") or {}).get(who, "neutral")
            eyes, brows, idle, style = MOODS[mood]
            talk = s["who"] == who and s["t0"] <= ft <= s["t1"]
            lev = lv[who][f]; mouth = idle
            if talk and lev > 0.28:
                mouth = "aa" if lev > 0.75 else ("o" if (lev < 0.45 or (f // 2) % 3 == 0) else "aa")
                if style == "grin" and lev > 0.6: mouth = "grin"
            if eyes == "open" and ((ft - (1.3 if who == "radha" else 2.4)) % (3.4 if who == "radha" else 3.9)) < 0.13 and ft > 1: eyes = "closed"
            arms = (s.get("arms") or {}).get(who, "down")
            prop = ""
            if who == "radha" and s.get("ladoo") == "radha": prop = ""  # plate drawn separately
            st = (eyes, brows, mouth, arms, False, prop)
            if st != last: keys[who].append([round(ft, 3), *st]); last = st
    # monkey keys
    mk = []; last = None
    for f in range(int(total * FPS)):
        ft = f / FPS
        si = next((i for i, s in enumerate(L) if s["start"] <= ft < s["end"]), len(L) - 1); s = L[si]
        m = s.get("monkey") or {"show": False}
        show = m.get("show", False); mood = m.get("mood", "sad")
        talking = bool(s["who"] == "bandar" and s["t0"] <= ft <= s["t1"] and lv["bandar"][f] > 0.3)
        st = (show, mood, talking)
        if st != last: mk.append([round(ft, 3), show, mood, talking]); last = st
    scenes = list(dict.fromkeys(s["scene"] for s in L))
    sc_html, fr_html = [], []
    for sn in scenes:
        sky, back, front = scene(sn)
        sc_html.append(f'<div id="sc-{sn}" class="scene" style="background:{sky}">{back}</div>')
        fr_html.append(f'<div id="scf-{sn}" class="scenef">{front}</div>')
    sc_times = [[s["start"], s["scene"]] for s in L]
    caps = "\n".join(f'<div id="cap-{i}" class="clip cap cap-{ln["who"]}" data-start="{round(max(0.05, ln["t0"] - .05), 2)}" data-duration="{round(ln["t1"] - ln["t0"] + .35, 2)}" data-track-index="5"><span>{ln["cap"]}</span></div>' for i, ln in enumerate(L))
    ladoo = [{"t": ln["t0"], "mode": ln["ladoo"], "end": ln["end"]} for ln in L if ln.get("ladoo")]
    nods = [[ln["t0"], round(ln["t1"] - ln["t0"], 2), ln["who"]] for ln in L if ln["who"] in ("krishna", "radha", "bandar")]
    data = dict(total=total, keys=keys, scenes=sc_times, snames=scenes, mk=mk, ladoo=ladoo, nods=nods,
                pos=dict(k=[KX - CW // 2, FEET - CH], r=[RX - CW // 2, FEET - CH], m=[MX - 170, 500]))
    props = ""
    krishna = (HERE / "characters/krishna_full.svg").read_text(); radha = (HERE / "characters/radha_full.svg").read_text()
    html = TEMPLATE
    for k, v in {"__TOTAL__": str(total), "__WM__": spec.get("watermark", "Made By Sagar Mishra"), "__TITLE__": spec["title"],
                 "__SCENES__": "\n".join(sc_html), "__FRONTS__": "\n".join(fr_html), "__KRISHNA__": krishna, "__RADHA__": radha,
                 "__MONKEY__": MONKEY, "__LADOO__": LADOO, "__CAPS__": caps, "__DATA__": json.dumps(data), "__CW__": str(CW), "__CH__": str(CH)}.items():
        html = html.replace(k, v)
    (proj / "index.html").write_text(html)
    print("built", proj / "index.html", total)


TEMPLATE = """<!doctype html>
<html lang="hi" data-resolution="landscape"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;background:#8fd6ff}
#root{position:relative;width:1920px;height:1080px;font-family:"Poppins",sans-serif}#world{position:absolute;inset:0}
.scene,.scenef{position:absolute;inset:0;opacity:0}.scenef{z-index:6;pointer-events:none}.bg{position:absolute;left:0;width:1920px;height:1080px}
#char-radha,#char-krishna{position:absolute;z-index:3;width:__CW__px;height:__CH__px;filter:drop-shadow(0 14px 14px rgba(0,0,0,.3))}
#char-radha svg,#char-krishna svg{width:100%;height:100%;overflow:visible;display:block}
#monkey{position:absolute;z-index:3;width:340px;height:360px;opacity:0;filter:drop-shadow(0 12px 12px rgba(0,0,0,.3))}
#ladoo{position:absolute;z-index:8;width:150px;height:90px;opacity:0}
.cap{position:absolute;left:0;top:915px;width:1920px;padding:0 180px;text-align:center;z-index:30}
.cap span{display:inline-block;background:#fff;color:#141414;font-weight:700;font-size:50px;line-height:1.25;padding:14px 34px;border-radius:26px;border:5px solid #141414;box-shadow:0 8px 0 rgba(0,0,0,.18)}
.cap-krishna span{background:#dbe9ff;border-color:#2a4a8c}.cap-radha span{background:#ffe3ef;border-color:#a02f5c}.cap-bandar span{background:#ffe9c2;border-color:#8a5a1a}.cap-n span{background:#fff6c8;border-color:#8a6a1a}
#title{position:absolute;left:0;top:70px;width:1920px;text-align:center;z-index:40}
#title span{display:inline-block;font-weight:800;font-size:66px;color:#fff;padding:18px 50px 20px;border-radius:40px;background:linear-gradient(135deg,rgba(20,16,40,.85),rgba(60,24,70,.8));border:3px solid rgba(255,214,102,.9);text-shadow:0 3px 8px rgba(0,0,0,.55)}
#title b{color:#ffd666}
#watermark{position:absolute;left:34px;top:24px;z-index:60}
#watermark span{display:inline-block;font-weight:700;font-size:28px;letter-spacing:.06em;color:#fff;background:linear-gradient(135deg,rgba(20,16,40,.55),rgba(60,24,70,.5));border:2px solid rgba(255,214,102,.7);padding:7px 20px;border-radius:40px}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1920" data-height="1080">
<div id="scene" class="clip" data-start="0" data-duration="__TOTAL__" data-track-index="0" data-layout-allow-overlap><div id="world">
__SCENES__
<div id="monkey">__MONKEY__</div>
<div id="char-krishna">__KRISHNA__</div><div id="char-radha">__RADHA__</div>
<div id="ladoo">__LADOO__</div>
__FRONTS__
</div></div>
<div id="captions" class="clip" data-start="0" data-duration="__TOTAL__" data-track-index="2" data-layout-allow-overlap>__CAPS__</div>
<div id="title" class="clip" data-start="0" data-duration="5.5" data-track-index="9"><span>__TITLE__</span></div>
<div id="watermark" class="clip" data-start="0" data-duration="__TOTAL__" data-track-index="8"><span>__WM__</span></div>
<audio id="vo" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="__TOTAL__" data-track-index="3" data-volume="1"></audio>
</div>
<script>
const D=__DATA__;const tl=gsap.timeline({paused:true});
const P={radha:"rf",krishna:"kf"},SEL={radha:"#char-radha",krishna:"#char-krishna"};
const EYES=["open","closed","happy","half","sad","wide"],BROWS=["neutral","up","sad","angry"],MOUTH=["smile","flat","aa","o","grin","frown"],ARMS=["down","pray","wave"];
tl.set("#char-krishna",{left:D.pos.k[0],top:D.pos.k[1]},0);tl.set("#char-radha",{left:D.pos.r[0],top:D.pos.r[1]},0);
tl.set("#monkey",{left:D.pos.m[0],top:D.pos.m[1]},0);tl.set("#ladoo",{left:D.pos.r[0]+300,top:D.pos.r[1]+380},0);
for(const who of["radha","krishna"]){const p=P[who];
 for(const[t,eyes,brows,mouth,arms,tears,prop]of D.keys[who]){
  for(const e of EYES)tl.set(`#${p}-eyes-${e}`,{opacity:e===eyes?1:0},t);
  for(const b of BROWS)if(b!=="neutral")tl.set(`#${p}-brows-${b}`,{opacity:b===brows?1:0},t);
  for(const m of MOUTH)tl.set(`#${p}-mouth-${m}`,{opacity:m===mouth?1:0},t);
  for(const a of ARMS)tl.set(`#${p}-arms-${a}`,{opacity:a===arms?1:0},t);
  tl.set(`#${p}-tears`,{opacity:tears?1:0},t);}
 const per=who==="radha"?2.6:3.1;
 tl.fromTo(`#${p}-body`,{scaleY:1},{scaleY:1.012,duration:per/2,ease:"sine.inOut",yoyo:true,repeat:Math.floor(D.total/per)*2,transformOrigin:"50% 100%"},0);
 tl.to(`#${p}-wavearm`,{rotation:14,duration:.3,ease:"sine.inOut",yoyo:true,repeat:Math.floor(D.total/.3),svgOrigin:who==="radha"?"260 450":"268 440"},0);}
for(const[s,d,who]of D.nods){
 if(who==="bandar"){tl.to("#monkey",{y:-16,duration:.2,yoyo:true,repeat:Math.floor(d/.2),ease:"sine.inOut"},s);tl.set("#monkey",{y:0},s+d+.05);continue;}
 const head=`#${P[who]}-head`;let t=s,dir=who==="radha"?1:-1,i=0;
 while(t+.36<s+d){tl.to(head,{rotation:dir*(i%2?1.6:3.2),y:i%2?0:-5,duration:.36,ease:"sine.inOut",svgOrigin:"200 380"},t);t+=.36;dir*=-1;i++;}
 tl.to(head,{rotation:0,y:0,duration:.25,ease:"sine.out",svgOrigin:"200 380"},s+d);}
// monkey
for(const[t,show,mood,talk]of D.mk){
 tl.set("#monkey",{opacity:show?1:0},t);
 const sad=mood==="sad";
 tl.set("#mk-eyes-open",{opacity:sad?1:0},t);tl.set("#mk-eyes-happy",{opacity:sad?0:1},t);tl.set("#mk-brows-sad",{opacity:sad?1:0},t);
 tl.set("#mk-mouth-sad",{opacity:sad?1:0},t);tl.set("#mk-mouth-happy",{opacity:sad?0:1},t);tl.set("#mk-tears",{opacity:sad?1:0},t);
 if(show&&!sad)tl.fromTo("#monkey",{scale:.9,transformOrigin:"50% 100%"},{scale:1,duration:.25,ease:"back.out(3)"},t);}
tl.fromTo("#mk-tail",{rotation:-8},{rotation:10,duration:.7,ease:"sine.inOut",yoyo:true,repeat:Math.floor(D.total/.7),svgOrigin:"240 280"},0);
// happy monkey jumps
for(const[t,show,mood]of D.mk){if(show&&mood==="happy")for(let i=0;i<3;i++)tl.to("#monkey",{y:-40,duration:.22,yoyo:true,repeat:1,ease:"power2.out"},t+.3+i*.6);}
// laddoo plate
for(const l of D.ladoo){
 const rx=D.pos.r[0]+300,ry=D.pos.r[1]+380;
 if(l.mode==="radha"){tl.set("#ladoo",{opacity:1,scale:.2,transformOrigin:"50% 100%"},l.t);tl.to("#ladoo",{scale:1,duration:.4,ease:"back.out(2)"},l.t);tl.to("#ladoo",{y:-8,duration:.5,yoyo:true,repeat:Math.floor((l.end-l.t)/.5),ease:"sine.inOut"},l.t+.4);}
 else{tl.set("#ladoo",{y:0},l.t);tl.to("#ladoo",{x:D.pos.m[0]+120-rx,y:D.pos.m[1]+210-ry,duration:1.1,ease:"power2.inOut"},l.t+.2);tl.to("#ladoo",{opacity:0,duration:.4},l.t+2.0);}}
// scenes
D.scenes.forEach(([st,sn],i)=>{const end=i+1<D.scenes.length?D.scenes[i+1][0]:D.total;
 for(const n of D.snames){tl.set(`#sc-${n}`,{opacity:n===sn?1:0},st);tl.set(`#scf-${n}`,{opacity:n===sn?1:0},st);}
 tl.fromTo(`#sc-${sn}`,{scale:1,transformOrigin:"50% 60%"},{scale:1.03,duration:end-st,ease:"none"},st);});
for(const n of D.snames)tl.fromTo(`#clouds-${n}`,{x:0},{x:90,duration:D.total,ease:"none"},0);
document.querySelectorAll(".cap").forEach(el=>{const s=parseFloat(el.dataset.start);tl.fromTo(el.querySelector("span"),{scale:.7,opacity:0},{scale:1,opacity:1,duration:.22,ease:"back.out(2.2)"},s);});
tl.fromTo("#title span",{y:-60,opacity:0},{y:0,opacity:1,duration:.5,ease:"back.out(2)"},0.2);tl.to("#title span",{opacity:0,duration:.4},5.1);
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>
"""

if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
