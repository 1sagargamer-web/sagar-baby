"""Premium "desktop editor" look for a Sagarnewshortavideomotion talking Short (no cuts, no music, no sound effects).
No boxes: kinetic typography (masked word reveals, gradient + glow), stroke-drawn icons, thin lines, corner brackets,
progress line, eased camera push-ins, word-by-word captions with a lilac active word, follow end card.
Usage: python3 channels/sagarnewshortavideomotion/scripts/make_motion_premium.py projects/<name>/talk.json
talk.json: duration, video, audio, title ("*word" = white), captions ["tok@idx ..."], zooms [[t, scale, dur]], callouts, cta."""
import json, re, sys
from pathlib import Path
spec_path = Path(sys.argv[1]); proj = spec_path.parent
S = json.loads(spec_path.read_text()); D = S["duration"]
W = json.loads((proj / "data/words.json").read_text())
FT, FH, VW, VH = 400, 1060, 1080, 952      # frame top / height in canvas, source picture size
VS = FH / VH; VWD = round(VW * VS); VLEFT = -round((VWD - 1080) / 2)

# ---- captions
words = []
for ph in S["captions"]:
    for tok in ph.split():
        t, ref = tok.rsplit("@", 1); t = t.replace("_", " ")
        if re.fullmatch(r"\d+(\.\d+)?-\d+(\.\d+)?", ref): s, e = map(float, ref.split("-"))
        else: w = W[int(ref)]; s, e = w[1], w[2]
        words.append({"t": t, "s": s, "e": max(e, s + 0.1)})
runs, cur = [], [words[0]]
for a, b in zip(words, words[1:]):
    if b["s"] - a["e"] > 0.6: runs.append(cur); cur = []
    cur.append(b)
runs.append(cur)
groups = []
for r in runs:
    n = len(r); ng = max(1, round(n / 2.6)); base, extra = divmod(n, ng); i = 0
    for k in range(ng):
        c = base + (1 if k < extra else 0); groups.append(r[i:i + c]); i += c
for k, g in enumerate(groups):
    mx = max(w["e"] for w in g); nxt = groups[k + 1][0]["s"] if k + 1 < len(groups) else D + 1
    ge = min(mx + 0.16, nxt - 0.02) if nxt - mx < 0.4 else mx + 0.16
    ge = max(ge, g[0]["s"] + 0.3)
    for w in g: w["ge"] = ge
cap_html = "".join(f'<div class="grp" id="g{k}" style="opacity:0;font-size:{62 if sum(len(w["t"]) for w in g) + len(g) <= 17 else 52}px">' +
                   "".join(f'<span class="cw" id="g{k}w{i}">{w["t"].upper()}</span>' for i, w in enumerate(g)) + "</div>" for k, g in enumerate(groups))

# ---- icons (stroke drawn)
ICONS = {
 "ban": '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "swap": '<path d="M4 8h14M14 4l4 4-4 4M20 16H6M10 12l-4 4 4 4"/>',
 "alert": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
 "q": '<circle cx="12" cy="12" r="9"/><path d="M9.3 9.2a2.8 2.8 0 1 1 4.2 2.4c-.9.6-1.5 1.1-1.5 2.2M12 17.2v.3"/>',
 "down": '<path d="M12 4v15M6 13l6 6 6-6"/>',
 "up": '<path d="M12 20V5M6 11l6-6 6 6"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.4 8-8 9-4.6-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L16 9.5"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3M12 15v2"/>',
 "bell": '<path d="M12 2a6 6 0 0 0-6 6v3.6c0 .8-.3 1.5-.8 2.1L4 15.2V17h16v-1.8l-1.2-1.5a3.3 3.3 0 0 1-.8-2.1V8a6 6 0 0 0-6-6zM9.5 20a2.6 2.6 0 0 0 5 0"/>',
 "check": '<path d="M4 12.5l5 5L20 6.5"/>',
 "heart": '<path d="M12 21s-7.5-4.7-9.6-9.3C.9 8.3 2.8 4.5 6.5 4.5c2 0 3.7 1.1 5.5 3.2 1.8-2.1 3.5-3.2 5.5-3.2 3.7 0 5.6 3.8 4.1 7.2C19.5 16.3 12 21 12 21z"/>',
 "chat": '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',
 "plus": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v10M7 12h10"/>',
}
def svg(name, size, color="#d9a8ff", sw=1.8, ident=None):
    p = ICONS[name].replace("<path ", '<path pathLength="1" ').replace("<circle ", '<circle pathLength="1" ').replace("<rect ", '<rect pathLength="1" ')
    return f'<svg class="ic" {"id=" + chr(34) + ident + chr(34) if ident else ""} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

JS = []
def T(s): JS.append(s)
# ---- callouts
co_html = ""
for n, c in enumerate(S["callouts"]):
    a, b = c["a"], c["b"]; ws = c["text"].split()
    inner = " ".join("<br>" if w == "|" else f'<span class="mw"><i class="{"hl" if w.startswith("*") else ""}">{w.lstrip("*")}</i></span>' for w in ws)
    fs = c.get("fs", 56 if len(c["text"]) <= 24 else 48)
    co_html += f'<div class="co" id="co{n}" style="font-size:{fs}px"><div class="cico">{svg(c["icon"], 76, ident=f"co{n}i")}<u id="co{n}r"></u></div><div class="ctx">{inner}</div><div class="ul" id="co{n}u"></div></div>'
    T(f'tl.set("#co{n}", {{opacity:1}}, {a:.3f});')
    T(f'tl.fromTo("#co{n}i path, #co{n}i circle, #co{n}i rect", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.7, ease:"power2.out", stagger:0.08}}, {a + 0.05:.3f});')
    T(f'tl.fromTo("#co{n}r", {{scale:0.4, opacity:0}}, {{scale:1, opacity:1, duration:0.6, ease:"expo.out"}}, {a:.3f});')
    T(f'tl.fromTo("#co{n} .mw i", {{yPercent:115, opacity:0}}, {{yPercent:0, opacity:1, duration:0.65, ease:"expo.out", stagger:0.06}}, {a + 0.08:.3f});')
    T(f'tl.fromTo("#co{n}u", {{scaleX:0}}, {{scaleX:1, duration:0.8, ease:"expo.out"}}, {a + 0.2:.3f});')
    T(f'tl.to("#co{n} .mw i", {{yPercent:-115, opacity:0, duration:0.4, ease:"power3.in", stagger:0.03}}, {b - 0.4:.3f});')
    T(f'tl.to("#co{n}i, #co{n}r, #co{n}u", {{opacity:0, duration:0.3, ease:"power2.in"}}, {b - 0.35:.3f}); tl.set("#co{n}", {{opacity:0, visibility:"hidden"}}, {b:.3f});')
# ---- CTA
cta = S["cta"]; ca = cta["a"]
cta_html = (f'<div class="cta" id="cta"><div class="sbtn" id="cta1" style="opacity:0">{svg("bell", 44, "#fff", 2.2)}<b>SUBSCRIBE</b></div>'
            f'<div class="sbtn done" id="cta2" style="opacity:0">{svg("check", 44, "#fff", 2.6)}<b>SUBSCRIBED</b></div>'
            f'<div class="crow" id="ctac" style="opacity:0"><span>{svg("heart", 34, "#ff7ad9", 2)}<b>LIKE</b></span><span>{svg("chat", 34, "#9fd4ff", 2)}<b>COMMENT</b></span><span>{svg("plus", 34, "#d9a8ff", 2)}<b>FOLLOW</b></span></div></div>')
T(f'tl.fromTo("#cta1", {{opacity:0, y:36, scale:0.85, filter:"blur(10px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:0.7, ease:"expo.out"}}, {ca:.3f});')
T(f'tl.fromTo("#cta1", {{boxShadow:"0 0 30px rgba(130,70,255,0.5)"}}, {{boxShadow:"0 0 60px rgba(150,90,255,0.95)", duration:0.5, yoyo:true, repeat:1, ease:"sine.inOut"}}, {ca + 0.5:.3f});')
T(f'tl.to("#cta1", {{scale:0.93, duration:0.12, ease:"power2.in"}}, {ca + 1.15:.3f}); tl.to("#cta1", {{opacity:0, scale:1, duration:0.15}}, {ca + 1.27:.3f});')
T(f'tl.fromTo("#cta2", {{opacity:0, scale:0.92}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}}, {ca + 1.27:.3f});')
T(f'tl.fromTo("#cta2 path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.45, ease:"power2.out"}}, {ca + 1.35:.3f});')
T(f'tl.fromTo("#ctac span", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.6, ease:"expo.out", stagger:0.12}}, {ca + 1.55:.3f}); tl.set("#ctac", {{opacity:1}}, {ca + 1.5:.3f});')

# ---- title, brackets, progress, camera, captions
T('tl.fromTo("#title .tw i", {yPercent:115}, {yPercent:0, duration:0.9, ease:"expo.out", stagger:0.1}, 0.15);')
T('tl.fromTo("#tline", {scaleX:0}, {scaleX:1, duration:1.1, ease:"expo.out"}, 0.35);')
T('tl.fromTo(".br path", {strokeDashoffset:1}, {strokeDashoffset:0, duration:0.9, ease:"power3.out", stagger:0.08}, 0.1);')
T('tl.fromTo("#card", {scale:1.045, opacity:0.0}, {scale:1, opacity:1, duration:0.9, ease:"expo.out"}, 0.0);')
T(f'tl.fromTo("#prog", {{scaleX:0}}, {{scaleX:1, duration:{D}, ease:"none"}}, 0);')
prev = 1.0
for (t0, sc, du) in S["zooms"]:
    T(f'tl.fromTo("#zoom", {{scale:{prev}}}, {{scale:{sc}, duration:{du}, ease:"power2.inOut"}}, {t0:.3f});'); prev = sc
for k, g in enumerate(groups):
    s0 = max(0.12, g[0]["s"] - 0.03)
    T(f'tl.fromTo("#g{k}", {{opacity:0, y:18, scale:0.94}}, {{opacity:1, y:0, scale:1, duration:0.22, ease:"expo.out"}}, {s0:.3f});')
    for i, w in enumerate(g):
        T(f'tl.set("#g{k}w{i}", {{color:"#d9a8ff"}}, {w["s"]:.3f}); tl.set("#g{k}w{i}", {{color:"#ffffff"}}, {max(w["s"] + 0.05, w["e"]):.3f});')
    ge = g[0]["ge"]
    T(f'tl.to("#g{k}", {{opacity:0, y:-6, duration:0.12, ease:"power2.in"}}, {ge - 0.12:.3f}); tl.set("#g{k}", {{opacity:0, visibility:"hidden"}}, {ge:.3f});')
title_html = '<div class="title" id="title">' + " ".join(f'<span class="tw {"w" if w.startswith("*") else "y"}"><i>{w.lstrip("*")}</i></span>' for w in S["title"].split()) + '</div><div class="tline" id="tline"></div>'
BR = '<svg class="br {c}" width="70" height="70" viewBox="0 0 70 70" fill="none" stroke="#d9a8ff" stroke-width="3.5" stroke-linecap="round"><path pathLength="1" style="stroke-dasharray:1" d="M4 66V22Q4 4 22 4H66"/></svg>'
brackets = "".join(BR.replace("{c}", c) for c in ("tl", "tr", "bl", "br"))

CSS = f'''
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:#000; }}
#card {{ position:absolute; left:0; top:{FT}px; width:1080px; height:{FH}px; overflow:hidden; background:#000; transform-origin:50% 50%; }}
#zoom {{ position:absolute; inset:0; transform-origin:50% 38%; }}
#vid {{ position:absolute; left:{VLEFT}px; top:0; width:{VWD}px; height:{FH}px; }}
#shade {{ position:absolute; left:0; top:{FT + FH - 300}px; width:1080px; height:300px; z-index:4; background:linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,0.5)); pointer-events:none; }}
.br {{ position:absolute; z-index:6; opacity:0.95; filter:drop-shadow(0 0 8px rgba(170,100,255,0.9)); }}
.br path {{ stroke-dasharray:1; }}
.br.tl {{ left:14px; top:{FT - 14}px; }} .br.tr {{ right:14px; top:{FT - 14}px; transform:scaleX(-1); }}
.br.bl {{ left:14px; top:{FT + FH - 56}px; transform:scaleY(-1); }} .br.br {{ right:14px; top:{FT + FH - 56}px; transform:scale(-1,-1); }}
#progt {{ position:absolute; left:90px; width:900px; top:{FT + FH + 18}px; height:4px; border-radius:2px; background:rgba(200,150,255,0.18); z-index:6; }}
#prog {{ position:absolute; left:90px; width:900px; top:{FT + FH + 18}px; height:4px; border-radius:2px; transform-origin:0 50%; z-index:7; background:linear-gradient(90deg,#8b3cff,#d9a8ff,#ffe600); box-shadow:0 0 14px rgba(190,120,255,0.9); }}
.title {{ position:absolute; left:0; width:1080px; top:206px; text-align:center; white-space:nowrap; z-index:9; font-weight:800; font-size:104px; letter-spacing:0.01em; line-height:1.15; }}
.title .tw {{ display:inline-block; overflow:hidden; vertical-align:top; padding:0 0.1em 0.06em; }}
.title .tw i {{ display:inline-block; font-style:normal; }}
.title .y {{ color:#ffe600; text-shadow:0 0 36px rgba(255,214,0,0.35); }} .title .w {{ color:#fff; }}
.tline {{ position:absolute; left:290px; width:500px; top:{FT - 26}px; height:3px; z-index:9; transform-origin:50% 50%; background:linear-gradient(90deg, rgba(217,168,255,0), #d9a8ff, rgba(217,168,255,0)); box-shadow:0 0 18px rgba(190,120,255,0.9); }}
.grp {{ position:absolute; left:0; width:1080px; top:{FT + FH - 150}px; text-align:center; white-space:nowrap; z-index:8; }}
.cw {{ display:inline-block; margin:0 0.14em; font-weight:800; font-size:1em; color:#fff; -webkit-text-stroke:0.14em #0b0418; paint-order:stroke fill; text-shadow:0 6px 18px rgba(8,2,24,0.7); }}
.co {{ position:absolute; left:50px; width:980px; top:{FT + FH + 52}px; height:122px; display:flex; align-items:center; justify-content:center; gap:26px; opacity:0; z-index:7; }}
.cico {{ position:relative; width:92px; height:92px; flex:none; display:flex; align-items:center; justify-content:center; }}
.cico u {{ position:absolute; inset:0; border-radius:50%; border:2px solid rgba(217,168,255,0.7); background:radial-gradient(circle, rgba(139,60,255,0.28), rgba(139,60,255,0)); box-shadow:0 0 28px rgba(150,80,255,0.55); text-decoration:none; }}
.ic {{ position:relative; z-index:1; stroke-dasharray:1; }} .ic path, .ic circle, .ic rect {{ stroke-dasharray:1; }}
.ctx {{ max-width:860px; text-align:left; line-height:1.06; font-weight:800; color:#fff; letter-spacing:0.01em; text-shadow:0 0 30px rgba(190,120,255,0.45); }}
.mw {{ display:inline-block; overflow:hidden; vertical-align:top; padding:0 0.06em 0.08em; }} .mw i {{ display:inline-block; font-style:normal; }}
.mw i.hl {{ background:linear-gradient(180deg,#fff7a8,#ffe600 55%,#ffb800); -webkit-background-clip:text; background-clip:text; color:transparent; text-shadow:none; filter:drop-shadow(0 0 16px rgba(255,214,0,0.45)); }}
.ul {{ position:absolute; left:140px; right:140px; bottom:-2px; height:3px; transform-origin:50% 50%; background:linear-gradient(90deg, rgba(217,168,255,0), #d9a8ff 30%, #ffe600 70%, rgba(255,230,0,0)); box-shadow:0 0 14px rgba(190,120,255,0.8); }}
.cta {{ position:absolute; left:0; width:1080px; top:{FT + FH + 40}px; height:170px; z-index:7; }}
.sbtn {{ position:absolute; left:250px; top:6px; width:580px; height:88px; border-radius:44px; display:flex; align-items:center; justify-content:center; gap:16px; background:linear-gradient(135deg,#a45cff,#5a2bff); box-shadow:0 0 30px rgba(130,70,255,0.5); }}
.sbtn b {{ font-weight:800; font-size:42px; color:#fff; letter-spacing:0.06em; }}
.sbtn.done {{ background:rgba(20,10,44,0.85); border:2px solid rgba(217,168,255,0.85); box-shadow:0 0 36px rgba(150,80,255,0.6); }}
.crow {{ position:absolute; left:0; width:1080px; top:108px; display:flex; justify-content:center; gap:44px; opacity:0; }}
.crow span {{ display:flex; align-items:center; gap:10px; }} .crow b {{ font-weight:800; font-size:30px; color:#fff; letter-spacing:0.08em; text-shadow:0 0 18px rgba(190,120,255,0.6); }}
'''
html = f'''<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
  <div id="card"><div id="zoom"><video id="vid" class="clip" src="{S["video"]}" data-start="0" data-duration="{D}" data-track-index="0" muted playsinline></video></div></div>
  <div id="shade"></div>
  {brackets}
  <div id="progt"></div><div id="prog"></div>
  {title_html}
  {co_html}
  {cta_html}
  {cap_html}
  <audio id="voice" class="clip" src="{S["audio"]}" data-start="0" data-duration="{D}" data-track-index="1" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(JS)}
window.__timelines["main"] = tl;
</script></body></html>'''
(proj / "index.html").write_text(html)
for f in ("hyperframes.json", "package.json"):
    if not (proj / f).exists():
        src = Path(__file__).resolve().parents[2] / "main-channel/projects/demo-intro" / f
        (proj / f).write_text(src.read_text().replace("demo-intro", proj.name))
if not (proj / "meta.json").exists():
    (proj / "meta.json").write_text(json.dumps({"id": proj.name, "name": proj.name}))
print("wrote", proj / "index.html", "caption groups", len(groups), "callouts", len(S["callouts"]))
