"""Build a HyperFrames project (index.html) for a Sagarnewshortavideomotion Short: Sagar's face card + dark/purple-glow
motion graphics + Hinglish captions. No music, no sound effects (Sagar's rule).
Usage: python3 channels/sagarnewshortavideomotion/scripts/make_motion_short.py projects/<name>/short.json
short.json: {"duration": 10.8, "cut": "assets/cut", "lines": [{"id","tokens":[...hinglish...],"take_words":[{start,end}..raw..]}],
 "zoom": {"L1": [1.0, 0.05]},            # base zoom, push during the line
 "scenes": [{"type":"versus","start":1.3,"end":3.4,"top":"MATURE","bottom":"IMMATURE"}, ...],
 "keywords": [{"text":"BEWAKOOF","line":"L4","word":8,"dur":1.5}] }"""
import json, sys, shutil
from pathlib import Path
spec_path = Path(sys.argv[1]); proj = spec_path.parent
S = json.loads(spec_path.read_text())
segs = {s["id"]: s for s in json.loads((proj / S["cut"] / "segments.json").read_text())}
D = S["duration"]
# ---- caption groups (word times on the edited timeline)
groups, words_all = [], {}
for ln in S["lines"]:
    sg = segs[ln["id"]]; tw = ln["take_words"]; tk = ln["tokens"]
    assert len(tw) == len(tk), f"{ln['id']}: {len(tw)} timed words vs {len(tk)} tokens"
    ws = [{"t": tk[i], "s": round(sg["start"] + max(0, tw[i]["start"] - sg["a"]), 3), "e": round(sg["start"] + min(sg["b"] - sg["a"], tw[i]["end"] - sg["a"]), 3)} for i in range(len(tk))]
    words_all[ln["id"]] = ws
    n = len(ws); ng = -(-n // 3); base, extra = divmod(n, ng); i = 0   # balanced groups of 2-3 words (never a lone word)
    for k in range(ng):
        c = base + (1 if k < extra else 0); groups.append(ws[i:i + c]); i += c
for k, g in enumerate(groups):
    nxt = groups[k + 1][0]["s"] if k + 1 < len(groups) else D
    g_end = min(g[-1]["e"] + 0.12, nxt - 0.02) if nxt - g[-1]["e"] < 0.3 else g[-1]["e"] + 0.12
    for w in g: w["ge"] = g_end
cap_html = "".join(
    f'<div class="grp" id="g{k}" style="opacity:0;font-size:{62 if sum(len(w["t"]) for w in g) + len(g) <= 17 else 52}px">' + "".join(f'<span class="cw" id="g{k}w{i}">{w["t"].upper()}</span>' for i, w in enumerate(g)) + "</div>"
    for k, g in enumerate(groups))
# ---- scenes
scene_html = ""
for n, sc in enumerate(S.get("scenes", [])):
    if sc["type"] == "versus":
        scene_html += f'''<div class="scene" id="sc{n}" style="opacity:0"><div class="glow"></div>
  <div class="gcard" id="sc{n}a" style="top:430px"><span>{sc["top"]}</span></div>
  <div class="vs" id="sc{n}v">VS</div>
  <div class="gcard lil" id="sc{n}b" style="top:830px"><span>{sc["bottom"]}</span></div></div>'''
kw_html = "".join(f'<div class="kw" id="kw{n}" style="opacity:0"><span>{k["text"]}</span></div>' for n, k in enumerate(S.get("keywords", [])))
JS = []
for ln in S["lines"]:
    sg = segs[ln["id"]]; z0, push = S["zoom"].get(ln["id"], [1.0, 0.04])
    JS.append(f'tl.set("#zoom", {{scale:{z0}}}, {sg["start"]});')
    JS.append(f'tl.to("#zoom", {{scale:{round(z0 + push, 3)}, duration:{round(sg["end"] - sg["start"], 3)}, ease:"none"}}, {sg["start"]});')
for k, g in enumerate(groups):
    s0 = max(0.1, g[0]["s"] - 0.02)
    JS.append(f'tl.fromTo("#g{k}", {{opacity:0, scale:0.9, y:10}}, {{opacity:1, scale:1, y:0, duration:0.14, ease:"back.out(2)"}}, {s0});')
    for i, w in enumerate(g):
        JS.append(f'tl.set("#g{k}w{i}", {{color:"#d9a8ff"}}, {w["s"]}); tl.set("#g{k}w{i}", {{color:"#ffffff"}}, {max(w["s"], w["e"])});')
    JS.append(f'tl.to("#g{k}", {{opacity:0, duration:0.1, ease:"power2.in"}}, {round(g[0]["ge"] - 0.1, 3)}); tl.set("#g{k}", {{opacity:0, visibility:"hidden"}}, {g[0]["ge"]});')
for n, sc in enumerate(S.get("scenes", [])):
    a, b = sc["start"], sc["end"]
    JS.append(f'tl.fromTo("#sc{n}", {{opacity:0}}, {{opacity:1, duration:0.3, ease:"power2.out"}}, {a});')
    JS.append(f'tl.fromTo("#sc{n}a", {{scale:0.4, opacity:0, y:40}}, {{scale:1, opacity:1, y:0, duration:0.5, ease:"back.out(1.6)"}}, {a + 0.15});')
    JS.append(f'tl.fromTo("#sc{n}v", {{scale:0, rotate:-120}}, {{scale:1, rotate:0, duration:0.45, ease:"back.out(1.8)"}}, {a + 0.45});')
    JS.append(f'tl.fromTo("#sc{n}b", {{scale:0.4, opacity:0, y:-40}}, {{scale:1, opacity:1, y:0, duration:0.5, ease:"back.out(1.6)"}}, {a + 0.65});')
    JS.append(f'tl.to("#sc{n}a, #sc{n}b, #sc{n}v", {{scale:1.03, duration:{round(b - a - 1.3, 2)}, ease:"none"}}, {a + 1.2});')
    JS.append(f'tl.to("#sc{n}", {{opacity:0, duration:0.3, ease:"power2.in"}}, {round(b - 0.3, 3)}); tl.set("#sc{n}", {{opacity:0, visibility:"hidden"}}, {b});')
for n, k in enumerate(S.get("keywords", [])):
    w = words_all[k["line"]][k["word"]]; a = w["s"]; d = k.get("dur", 1.5)
    JS.append(f'tl.fromTo("#kw{n}", {{opacity:0, scale:0.6, y:30}}, {{opacity:1, scale:1, y:0, duration:0.32, ease:"back.out(2.2)"}}, {a});')
    JS.append(f'tl.to("#kw{n}", {{opacity:0, scale:0.96, duration:0.2, ease:"power2.in"}}, {round(a + d, 3)}); tl.set("#kw{n}", {{opacity:0, visibility:"hidden"}}, {round(a + d + 0.2, 3)});')
html = f'''<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#04020a; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:#04020a; }}
#bg {{ position:absolute; inset:0; background:
  radial-gradient(ellipse 85% 30% at 50% 104%, rgba(214,170,255,0.95) 0%, rgba(150,70,255,0.9) 22%, rgba(80,26,190,0.55) 48%, rgba(4,2,10,0) 78%),
  radial-gradient(ellipse 40% 55% at -6% 100%, rgba(120,50,230,0.45) 0%, rgba(4,2,10,0) 70%),
  radial-gradient(ellipse 40% 55% at 106% 100%, rgba(120,50,230,0.45) 0%, rgba(4,2,10,0) 70%); }}
#card {{ position:absolute; left:0; top:190px; width:1080px; height:1250px; border-radius:46px; overflow:hidden;
  border:2px solid rgba(200,150,255,0.65); box-shadow:0 0 50px rgba(150,70,255,0.55), 0 0 140px rgba(120,50,230,0.35); background:#000; }}
#zoom {{ position:absolute; inset:0; transform-origin:50% 38%; }}
#face {{ position:absolute; left:-595px; top:-100px; width:2400px; height:1350px; }}
.scene {{ position:absolute; inset:0; background:#04020a; z-index:5; }}
.scene .glow {{ position:absolute; inset:0; background:
  radial-gradient(ellipse 85% 32% at 50% 104%, rgba(214,170,255,0.95) 0%, rgba(150,70,255,0.9) 22%, rgba(80,26,190,0.55) 48%, rgba(4,2,10,0) 78%),
  radial-gradient(ellipse 40% 55% at -6% 100%, rgba(120,50,230,0.45) 0%, rgba(4,2,10,0) 70%),
  radial-gradient(ellipse 40% 55% at 106% 100%, rgba(120,50,230,0.45) 0%, rgba(4,2,10,0) 70%); }}
.gcard {{ position:absolute; left:140px; width:800px; height:250px; border-radius:42px; display:flex; align-items:center; justify-content:center;
  background:linear-gradient(145deg, rgba(40,26,72,0.95), rgba(14,9,28,0.97)); border:2px solid rgba(200,150,255,0.6);
  box-shadow:0 0 45px rgba(150,70,255,0.5), inset 0 0 40px rgba(150,80,255,0.18); }}
.gcard span {{ font-weight:800; font-size:96px; letter-spacing:0.02em; color:#fff; text-shadow:0 0 24px rgba(200,150,255,0.55); }}
.gcard.lil span {{ color:#dcb0ff; text-shadow:0 0 22px rgba(190,120,255,0.9), 0 0 60px rgba(150,70,255,0.7); }}
.vs {{ position:absolute; left:485px; top:702px; width:110px; height:110px; border-radius:55px; display:flex; align-items:center; justify-content:center;
  font-weight:800; font-size:40px; color:#fff; background:radial-gradient(circle, #9b4dff, #5a1fd0); box-shadow:0 0 40px rgba(170,90,255,0.9); z-index:2; }}
.kw {{ position:absolute; left:0; width:1080px; top:960px; text-align:center; z-index:6; }}
.kw span {{ display:inline-block; padding:18px 42px; border-radius:60px; font-weight:800; font-size:62px; letter-spacing:0.03em; color:#e6c4ff;
  background:linear-gradient(145deg, rgba(40,26,72,0.92), rgba(14,9,28,0.94)); border:2px solid rgba(200,150,255,0.7);
  text-shadow:0 0 22px rgba(190,120,255,0.95), 0 0 60px rgba(150,70,255,0.7); box-shadow:0 0 40px rgba(150,70,255,0.55); }}
.grp {{ position:absolute; left:0; width:1080px; top:1130px; text-align:center; white-space:nowrap; z-index:8; }}
.cw {{ display:inline-block; margin:0 0.14em; font-weight:800; font-size:1em; color:#fff; -webkit-text-stroke:0.14em #12062b; paint-order:stroke fill;
  text-shadow:0 6px 18px rgba(8,2,24,0.7); }}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
  <div id="bg"></div>
  <div id="card"><div id="zoom"><video id="face" class="clip" src="{S["cut"]}/face.mp4" data-start="0" data-duration="{D}" data-track-index="0" muted playsinline></video></div></div>
  {scene_html}
  {kw_html}
  {cap_html}
  <audio id="voice" class="clip" src="{S["cut"]}/voice.wav" data-start="0" data-duration="{D}" data-track-index="1" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#bg", {{ scale: 1 }}, {{ scale: 1.08, duration: {D}, ease: "none" }}, 0);
{chr(10).join(JS)}
window.__timelines["main"] = tl;
</script></body></html>'''
(proj / "index.html").write_text(html)
for f in ("hyperframes.json", "package.json"):
    if not (proj / f).exists():
        src = Path(__file__).resolve().parents[2] / "main-channel/projects/demo-intro" / f
        t = src.read_text().replace("demo-intro", proj.name); (proj / f).write_text(t)
if not (proj / "meta.json").exists():
    (proj / "meta.json").write_text(json.dumps({"id": proj.name, "name": proj.name}))
print("wrote", proj / "index.html", "groups", len(groups))
