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
    mp = ln.get("map") or [[i, i] for i in range(len(tk))]
    if not ln.get("map"):
        assert len(tw) == len(tk), f"{ln['id']}: {len(tw)} timed words vs {len(tk)} tokens"
    ws = [{"t": tk[i], "s": round(sg["start"] + max(0, tw[mp[i][0]]["start"] - sg["a"]), 3), "e": round(sg["start"] + min(sg["b"] - sg["a"], tw[mp[i][1]]["end"] - sg["a"]), 3)} for i in range(len(tk))]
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
# ---- scenes (times: absolute "start"/"end", or "line" + pad_in/pad_out)
SC = []
for sc in S.get("scenes", []):
    sc = dict(sc)
    if "line" in sc:
        sg = segs[sc["line"]]; sc["start"] = round(sg["start"] + sc.get("pad_in", 0.15), 3); sc["end"] = round(sg["end"] - sc.get("pad_out", 0.1), 3)
    SC.append(sc)
CHECK = '<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg>'
BELL = '<svg width="64" height="64" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a6 6 0 0 0-6 6v3.6c0 .8-.3 1.5-.8 2.1L4 15.2V17h16v-1.8l-1.2-1.5a3.3 3.3 0 0 1-.8-2.1V8a6 6 0 0 0-6-6zm0 20a2.6 2.6 0 0 0 2.5-2h-5A2.6 2.6 0 0 0 12 22z"/></svg>'
HEART = '<svg width="64" height="64" viewBox="0 0 24 24" fill="#ff7ad9"><path d="M12 21s-7.5-4.7-9.6-9.3C.9 8.3 2.8 4.5 6.5 4.5c2 0 3.7 1.1 5.5 3.2 1.8-2.1 3.5-3.2 5.5-3.2 3.7 0 5.6 3.8 4.1 7.2C19.5 16.3 12 21 12 21z"/></svg>'
CHAT = '<svg width="64" height="64" viewBox="0 0 24 24" fill="#9fd4ff"><path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/></svg>'
PLUS = '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#d9a8ff" stroke-width="3.2" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/><path d="M12 7v10M7 12h10"/></svg>'
scene_html = ""
for n, sc in enumerate(SC):
    t = sc["type"]
    if t == "versus":
        scene_html += f'''<div class="scene" id="sc{n}" style="opacity:0"><div class="glow"></div>
  <div class="gcard" id="sc{n}a" style="top:430px"><span>{sc["top"]}</span></div>
  <div class="vs" id="sc{n}v">VS</div>
  <div class="gcard lil" id="sc{n}b" style="top:830px"><span>{sc["bottom"]}</span></div></div>'''
    elif t == "versus2":
        scene_html += f'''<div class="scene" id="sc{n}" style="opacity:0"><div class="glow"></div>
  <div class="gcard two" id="sc{n}a" style="top:400px"><small>{sc["top_label"]}</small><span>{sc["top"]}</span></div>
  <div class="vs" id="sc{n}v" style="top:672px">VS</div>
  <div class="gcard two lil" id="sc{n}b" style="top:800px"><small>{sc["bottom_label"]}</small><span>{sc["bottom"]}</span></div></div>'''
    elif t == "list3":
        rows = "".join(f'<div class="row" id="sc{n}r{i}" style="top:{300 + i * 250}px"><div class="num">{i + 1}</div><div class="rcard"><span id="sc{n}t{i}">{txt}</span></div></div>' for i, txt in enumerate(sc["items"]))
        scene_html += f'<div class="scene" id="sc{n}" style="opacity:0"><div class="glow"></div><div class="vline" id="sc{n}l"></div>{rows}</div>'
    elif t == "lock":
        scene_html += f'''<div class="scene" id="sc{n}" style="opacity:0"><div class="glow"></div>
  <div class="lock" id="sc{n}k"><div class="shackle" id="sc{n}s"></div><div class="lbody"><div class="hole"></div></div></div>
  <div class="locktxt" id="sc{n}x">{sc["text"]}</div></div>'''
    elif t == "ending":
        scene_html += f'''<div class="scene" id="sc{n}" style="opacity:0"><div class="glow"></div>
  <div class="sub" id="sc{n}b1"><span id="sc{n}bt">{BELL}<b>SUBSCRIBE</b></span></div>
  <div class="sub done" id="sc{n}b2" style="opacity:0"><span>{CHECK}<b>SUBSCRIBED</b></span></div>
  <div class="chips" id="sc{n}c"><div class="chip">{HEART}<b>LIKE</b></div><div class="chip">{CHAT}<b>COMMENT</b></div><div class="chip">{PLUS}<b>FOLLOW</b></div></div></div>'''
title_html = ""
if S.get("title"):
    title_html = '<div class="title" id="title" style="opacity:0">' + " ".join(f'<span class="{"w" if w.startswith("*") else "y"}">{w.lstrip("*")}</span>' for w in S["title"].split()) + '</div>'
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
for n, sc in enumerate(SC):
    a, b = sc["start"], sc["end"]; t = sc["type"]; dur = b - a
    JS.append(f'tl.fromTo("#sc{n}", {{opacity:0}}, {{opacity:1, duration:0.3, ease:"power2.out"}}, {a});')
    if t in ("versus", "versus2"):
        JS.append(f'tl.fromTo("#sc{n}a", {{scale:0.4, opacity:0, y:40}}, {{scale:1, opacity:1, y:0, duration:0.5, ease:"back.out(1.6)"}}, {a + 0.15});')
        JS.append(f'tl.fromTo("#sc{n}v", {{scale:0, rotate:-120}}, {{scale:1, rotate:0, duration:0.45, ease:"back.out(1.8)"}}, {round(a + 0.15 + dur * 0.2, 3)});')
        JS.append(f'tl.fromTo("#sc{n}b", {{scale:0.4, opacity:0, y:-40}}, {{scale:1, opacity:1, y:0, duration:0.5, ease:"back.out(1.6)"}}, {round(a + 0.15 + dur * 0.38, 3)});')
        JS.append(f'tl.to("#sc{n}a, #sc{n}b, #sc{n}v", {{scale:1.03, duration:{round(max(0.2, dur - 1.3), 2)}, ease:"none"}}, {round(a + 1.2, 3)});')
    elif t == "list3":
        fr = sc.get("at", [0.06, 0.28, 0.5])
        JS.append(f'tl.fromTo("#sc{n}l", {{scaleY:0}}, {{scaleY:1, duration:{round(dur * 0.6, 2)}, ease:"none"}}, {round(a + dur * 0.15, 3)});')
        for i, f in enumerate(fr):
            t0 = round(a + dur * f, 3)
            JS.append(f'tl.fromTo("#sc{n}r{i}", {{scale:0.3, opacity:0, x:-60}}, {{scale:1, opacity:1, x:0, duration:0.45, ease:"back.out(1.7)"}}, {t0});')
            JS.append(f'tl.from("#sc{n}t{i}", {{clipPath:"inset(0 100% 0 0)", duration:0.6, ease:"none"}}, {round(t0 + 0.3, 3)});')
    elif t == "lock":
        JS.append(f'tl.fromTo("#sc{n}k", {{scale:0.3, opacity:0}}, {{scale:1, opacity:1, duration:0.5, ease:"back.out(1.8)"}}, {a + 0.2});')
        JS.append(f'tl.fromTo("#sc{n}s", {{y:-46}}, {{y:0, duration:0.35, ease:"power3.in"}}, {a + 0.7});')
        JS.append(f'tl.fromTo("#sc{n}x", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:0.4, ease:"power2.out"}}, {a + 0.95});')
    elif t == "ending":
        JS.append(f'tl.fromTo("#sc{n}b1", {{scale:0.4, opacity:0, y:50}}, {{scale:1, opacity:1, y:0, duration:0.5, ease:"back.out(1.8)"}}, {a + 0.15});')
        JS.append(f'tl.to("#sc{n}b1", {{scale:0.94, duration:0.1, ease:"power2.in"}}, {a + 1.15}); tl.to("#sc{n}b1", {{opacity:0, duration:0.12}}, {a + 1.25});')
        JS.append(f'tl.fromTo("#sc{n}b2", {{scale:0.94, opacity:0}}, {{scale:1, opacity:1, duration:0.25, ease:"back.out(2.2)"}}, {a + 1.25});')
        JS.append(f'tl.fromTo("#sc{n}c", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.5, ease:"power2.out"}}, {a + 1.5});')
    if t != "ending":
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
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:#000; }}
#bg {{ position:absolute; inset:0; background:#000; }}
#card {{ position:absolute; left:0; top:330px; width:1080px; height:1280px; overflow:hidden; background:#000; }}
#zoom {{ position:absolute; inset:0; transform-origin:50% 38%; }}
#face {{ position:absolute; left:-535px; top:0px; width:2276px; height:1280px; }}
.scene {{ position:absolute; inset:0; background:#000; z-index:5; }}
.scene .glow {{ display:none; }}
.gcard {{ position:absolute; left:140px; width:800px; height:250px; border-radius:42px; display:flex; align-items:center; justify-content:center;
  background:linear-gradient(145deg, rgba(40,26,72,0.95), rgba(14,9,28,0.97)); border:2px solid rgba(200,150,255,0.6);
  box-shadow:0 0 45px rgba(150,70,255,0.5), inset 0 0 40px rgba(150,80,255,0.18); }}
.gcard span {{ font-weight:800; font-size:96px; letter-spacing:0.02em; color:#fff; text-shadow:0 0 24px rgba(200,150,255,0.55); }}
.gcard.lil span {{ color:#dcb0ff; text-shadow:0 0 22px rgba(190,120,255,0.9), 0 0 60px rgba(150,70,255,0.7); }}
.vs {{ position:absolute; left:485px; top:702px; width:110px; height:110px; border-radius:55px; display:flex; align-items:center; justify-content:center;
  font-weight:800; font-size:40px; color:#fff; background:radial-gradient(circle, #9b4dff, #5a1fd0); box-shadow:0 0 40px rgba(170,90,255,0.9); z-index:2; }}
.gcard.two {{ flex-direction:column; gap:6px; }}
.gcard.two small {{ font-weight:700; font-size:38px; letter-spacing:0.08em; color:#bfa0f0; }}
.gcard.two span {{ font-size:50px; white-space:nowrap; text-align:center; }}
.gcard.two {{ text-align:center; }}
.vline {{ position:absolute; left:149px; top:350px; width:6px; height:520px; border-radius:3px; background:linear-gradient(180deg,#d9a8ff,#8b3cff); transform-origin:50% 0%; box-shadow:0 0 22px rgba(170,90,255,0.9); z-index:1; }}
.row {{ position:absolute; left:80px; width:920px; height:180px; z-index:2; }}
.num {{ position:absolute; left:0; top:20px; width:140px; height:140px; border-radius:36px; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:76px; color:#fff;
  background:linear-gradient(145deg, rgba(40,26,72,0.97), rgba(14,9,28,0.98)); border:2px solid rgba(200,150,255,0.75); box-shadow:0 0 36px rgba(150,70,255,0.6); }}
.rcard {{ position:absolute; left:170px; top:10px; width:750px; height:160px; border-radius:36px; display:flex; align-items:center; padding:0 36px;
  background:linear-gradient(145deg, rgba(40,26,72,0.95), rgba(14,9,28,0.97)); border:2px solid rgba(200,150,255,0.55); box-shadow:0 0 36px rgba(150,70,255,0.45); }}
.rcard span {{ font-weight:800; font-size:50px; color:#fff; letter-spacing:0.02em; text-shadow:0 0 20px rgba(200,150,255,0.5); white-space:nowrap; }}
.lock {{ position:absolute; left:380px; top:430px; width:320px; height:380px; }}
.shackle {{ position:absolute; left:70px; top:10px; width:180px; height:190px; border:34px solid #dcb0ff; border-bottom:none; border-radius:90px 90px 0 0; box-shadow:0 0 40px rgba(190,120,255,0.8); }}
.lbody {{ position:absolute; left:0; top:180px; width:320px; height:200px; border-radius:44px; background:linear-gradient(160deg,#c58cff,#7b2fe0); box-shadow:0 0 60px rgba(170,90,255,0.9); }}
.hole {{ position:absolute; left:130px; top:62px; width:60px; height:60px; border-radius:30px; background:#1a0a38; }}
.hole::after {{ content:""; position:absolute; left:23px; top:44px; width:14px; height:70px; border-radius:7px; background:#1a0a38; }}
.locktxt {{ position:absolute; left:0; width:1080px; top:880px; text-align:center; font-weight:800; font-size:86px; color:#fff; letter-spacing:0.04em; text-shadow:0 0 30px rgba(200,150,255,0.8); }}
.sub {{ position:absolute; left:150px; top:700px; width:780px; height:190px; border-radius:95px; display:flex; align-items:center; justify-content:center;
  background:linear-gradient(145deg,#9b4dff,#5a1fd0); box-shadow:0 0 70px rgba(170,90,255,0.85); }}
.sub span {{ display:flex; align-items:center; gap:24px; }}
.sub b {{ font-weight:800; font-size:74px; color:#fff; letter-spacing:0.04em; }}
.sub.done {{ background:linear-gradient(145deg,#2c1b55,#150c2e); border:3px solid rgba(200,150,255,0.8); }}
.chips {{ position:absolute; left:0; width:1080px; top:970px; display:flex; justify-content:center; gap:26px; }}
.chip {{ width:300px; height:150px; border-radius:40px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:6px;
  background:linear-gradient(145deg, rgba(40,26,72,0.95), rgba(14,9,28,0.97)); border:2px solid rgba(200,150,255,0.6); box-shadow:0 0 40px rgba(150,70,255,0.5); }}
.chip svg {{ width:54px; height:54px; }} .chip b {{ font-weight:800; font-size:32px; color:#fff; letter-spacing:0.05em; }}
.title {{ position:absolute; left:0; width:1080px; top:232px; text-align:center; white-space:nowrap; z-index:9; font-weight:800; font-size:72px; letter-spacing:0.01em; }}
.title .y {{ color:#ffe600; }} .title .w {{ color:#fff; }}
.kw {{ position:absolute; left:0; width:1080px; top:1040px; text-align:center; z-index:6; }}
.kw span {{ display:inline-block; padding:18px 42px; border-radius:60px; font-weight:800; font-size:62px; letter-spacing:0.03em; color:#e6c4ff;
  background:linear-gradient(145deg, rgba(40,26,72,0.92), rgba(14,9,28,0.94)); border:2px solid rgba(200,150,255,0.7);
  text-shadow:0 0 22px rgba(190,120,255,0.95), 0 0 60px rgba(150,70,255,0.7); box-shadow:0 0 40px rgba(150,70,255,0.55); }}
.grp {{ position:absolute; left:0; width:1080px; top:1235px; text-align:center; white-space:nowrap; z-index:8; }}
.cw {{ display:inline-block; margin:0 0.14em; font-weight:800; font-size:1em; color:#fff; -webkit-text-stroke:0.14em #12062b; paint-order:stroke fill;
  text-shadow:0 6px 18px rgba(8,2,24,0.7); }}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
  <div id="bg"></div>
  <div id="card"><div id="zoom"><video id="face" class="clip" src="{S["cut"]}/face.mp4" data-start="0" data-duration="{S.get("speech", D)}" data-track-index="0" muted playsinline></video></div></div>
  {scene_html}
  {title_html}
  {kw_html}
  {cap_html}
  <audio id="voice" class="clip" src="{S["cut"]}/voice.wav" data-start="0" data-duration="{S.get("speech", D)}" data-track-index="1" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#title", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, 0.1);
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
