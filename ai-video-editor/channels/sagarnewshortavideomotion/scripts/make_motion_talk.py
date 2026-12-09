"""Build HyperFrames index.html + sfx.json for a Sagarnewshortavideomotion talking video WITHOUT cuts (whole recording kept).
Black layout (same as Short 1): title above, 1080x1280 video frame, Hinglish word captions inside the lower frame,
glass graphics in the zone under the captions, synthetic sound effects (scripts/synth_sfx.py).
Usage: python3 channels/sagarnewshortavideomotion/scripts/make_motion_talk.py projects/<name>/talk.json
Writes <project>/index.html and <project>/data/sfx.json (+ hyperframes.json/package.json/meta.json on first run)."""
import json, re, sys
from pathlib import Path
spec_path = Path(sys.argv[1]); proj = spec_path.parent
S = json.loads(spec_path.read_text()); D = S["duration"]
W = json.loads((proj / "data/words.json").read_text())   # [word, start, end, prob]

# ---------------------------------------------------------------- captions
def tm(x):
    return float(x)
words = []          # {t, s, e}
phr_breaks = []
for ph in S["captions"]:
    for tok in ph.split():
        t, ref = tok.rsplit("@", 1); t = t.replace("-", " ") if t == "guide-you" else t
        if re.fullmatch(r"\d+(\.\d+)?-\d+(\.\d+)?", ref):
            s, e = map(float, ref.split("-"))
        else:
            w = W[int(ref)]; s, e = w[1], w[2]
        words.append({"t": t, "s": s, "e": max(e, s + 0.08)})
    phr_breaks.append(len(words))
# groups: balanced 2-3 words inside a run of words (a break when the gap to the next word is > 0.7 s)
runs, cur = [], [words[0]]
for a, b in zip(words, words[1:]):
    if b["s"] - a["e"] > 0.7: runs.append(cur); cur = []
    cur.append(b)
runs.append(cur)
groups = []
for r in runs:
    n = len(r); ng = max(1, round(n / 2.6)); base, extra = divmod(n, ng); i = 0
    for k in range(ng):
        c = base + (1 if k < extra else 0); groups.append(r[i:i + c]); i += c
for k, g in enumerate(groups):
    g.sort(key=lambda w: w["s"])
    nxt = groups[k + 1][0]["s"] if k + 1 < len(groups) else D + 1
    g_end = min(max(w["e"] for w in g) + 0.14, nxt - 0.03) if nxt - max(w["e"] for w in g) < 0.35 else max(w["e"] for w in g) + 0.14
    g_end = max(g_end, g[0]["s"] + 0.25)
    for w in g: w["ge"] = g_end
cap_html = "".join(
    f'<div class="grp" id="g{k}" style="opacity:0;font-size:{62 if sum(len(w["t"]) for w in g) + len(g) <= 17 else 52}px">' +
    "".join(f'<span class="cw" id="g{k}w{i}">{w["t"].upper()}</span>' for i, w in enumerate(g)) + "</div>" for k, g in enumerate(groups))

# ---------------------------------------------------------------- icons (inline SVG, no emoji font needed)
def ic(name, c="#e6c4ff", s=46):
    p = {
     "up": '<path d="M4 18l6-6 4 4 7-8M15 8h6v6"/>', "back": '<path d="M9 7L4 12l5 5M4 12h11a5 5 0 0 1 0 10h-3"/>',
     "user": '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"/>',
     "gift": '<rect x="3" y="9" width="18" height="12" rx="2"/><path d="M12 9v12M3 13h18M12 9C9 9 7 7 8.5 5.5S12 6 12 9c0-3 2-4.5 3.5-3S15 9 12 9z"/>',
     "share": '<circle cx="6" cy="12" r="3"/><circle cx="18" cy="6" r="3"/><circle cx="18" cy="18" r="3"/><path d="M8.7 10.6l6.6-3.2M8.7 13.4l6.6 3.2"/>',
     "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>', "check": '<path d="M4 12.5l5 5L20 6.5"/>',
     "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
     "moon": '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/>',
     "chat": '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',
     "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
     "pc": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 21h8M12 16v5"/>',
     "heart": '<path d="M12 21s-7.5-4.7-9.6-9.3C.9 8.3 2.8 4.5 6.5 4.5c2 0 3.7 1.1 5.5 3.2 1.8-2.1 3.5-3.2 5.5-3.2 3.7 0 5.6 3.8 4.1 7.2C19.5 16.3 12 21 12 21z"/>',
     "plus": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v10M7 12h10"/>',
     "bell": '<path d="M12 2a6 6 0 0 0-6 6v3.6c0 .8-.3 1.5-.8 2.1L4 15.2V17h16v-1.8l-1.2-1.5a3.3 3.3 0 0 1-.8-2.1V8a6 6 0 0 0-6-6zM9.5 20a2.6 2.6 0 0 0 5 0"/>',
     "coin": '<circle cx="12" cy="12" r="9.5"/><path d="M9 7h6M9 10h6M9 7c4 0 5 5 0 5H8l5 5"/>',
     "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>', "send": '<path d="M3 11l18-8-8 18-2-8z"/>',
    }[name]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

# ---------------------------------------------------------------- graphics zone
html_cards, JS, SFX = [], [], []
def sfx(t, kind, f=None, gain=0.4, seed=None, **kw):
    SFX.append(dict(t=round(max(0, t), 3), kind=kind, gain=gain, seed=seed or (len(SFX) * 7 + 3), **({"f": f} if f else {}), **kw))
def enter(sel, t, d=0.7, y=60, s=0.93, blur=14, ease="expo.out"):
    JS.append(f'tl.fromTo("{sel}", {{opacity:0, y:{y}, scale:{s}, filter:"blur({blur}px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:{d}, ease:"{ease}"}}, {t:.3f});')
def leave(sel, t, d=0.35):
    JS.append(f'tl.to("{sel}", {{opacity:0, y:-28, scale:0.97, filter:"blur(8px)", duration:{d}, ease:"power3.in"}}, {t:.3f}); tl.set("{sel}", {{visibility:"hidden"}}, {t + d:.3f});')
def count(idv, t0, t1, val, prefix="₹", ticks=True, f0=1500, f1=2500):
    o = f"o{idv}"
    JS.append(f'const {o}={{v:0}}; tl.to({o}, {{v:{val}, duration:{t1 - t0:.3f}, ease:"power2.out", onUpdate:()=>{{document.getElementById("{idv}").textContent="{prefix}"+Math.round({o}.v).toLocaleString("en-IN");}}}}, {t0:.3f});')
    if ticks:
        n = max(4, int((t1 - t0) * 9))
        for i in range(n):
            sfx(t0 + (t1 - t0) * (1 - (1 - i / n) ** 1.8), "tick", f=f0 + (f1 - f0) * i / n, gain=0.16 + 0.05 * (i / n), seed=100 + i)

for n, c in enumerate(S["cards"]):
    a, b, t = c["a"], c["b"], c["type"]; cid = f"c{n}"
    if t == "stat":
        html_cards.append(f'<div class="zc gl" id="{cid}" style="opacity:0"><div class="ico">{ic("coin", "#ffe600", 64)}</div><div class="lab">{c["label"]}</div><div class="big gold" id="{cid}v">₹0</div><div class="bar"><i id="{cid}b"></i></div></div>')
        enter(f"#{cid}", a); sfx(a, "swipe", 3600, 0.3)
        count(f"{cid}v", c["count"][0], c["count"][1], c["value"])
        JS.append(f'tl.fromTo("#{cid}b", {{scaleX:0}}, {{scaleX:1, duration:{c["count"][1] - c["count"][0]:.2f}, ease:"power2.out"}}, {c["count"][0]:.3f});')
        sfx(c["count"][1] + 0.02, "chime", 988, 0.34); leave(f"#{cid}", b - 0.35)
    elif t == "duo":
        l, r = c["l"], c["r"]
        html_cards.append(f'<div class="zc duo" id="{cid}"><div class="gl half" id="{cid}l" style="opacity:0"><div class="lab">{l["label"]}</div><div class="big gold" id="{cid}lv">₹0</div></div><div class="gl half" id="{cid}r" style="opacity:0"><div class="lab">{r["label"]}</div><div class="big gold" id="{cid}rv">₹0</div></div></div>')
        enter(f"#{cid}l", a); sfx(a, "swipe", 3000, 0.3)
        enter(f"#{cid}r", r["at"]); sfx(r["at"], "swipe", 4200, 0.28, pan=0.3)
        count(f"{cid}lv", *l["count"], l["value"], ticks=True, f0=1300, f1=2200); sfx(l["count"][1], "chime", 784, 0.3, pan=-0.2)
        count(f"{cid}rv", *r["count"], r["value"], ticks=True, f0=1700, f1=2700); sfx(r["count"][1], "chime", 880, 0.3, pan=0.2)
        leave(f"#{cid}l", b - 0.35); leave(f"#{cid}r", b - 0.35)
    elif t == "chips":
        rows = [c["items"][:3], c["items"][3:]]; idx = 0; inner = ""
        for r_ in rows:
            inner += '<div class="crow">'
            for (txt, icn, at) in r_:
                inner += f'<div class="gl chip2" id="{cid}i{idx}" style="opacity:0">{ic(icn, "#e6c4ff", 44)}<b>{txt}</b></div>'; idx += 1
            inner += '</div>'
        html_cards.append(f'<div class="zc chipsz" id="{cid}">{inner}</div>')
        for i, (txt, icn, at) in enumerate(c["items"]):
            enter(f"#{cid}i{i}", at - 0.05, d=0.55, y=40, s=0.8, blur=10, ease="back.out(1.5)"); sfx(at - 0.04, "pop", 480 + i * 70, 0.34, pan=(-0.3, 0, 0.3, -0.15, 0.15)[i])
        for i in range(len(c["items"])): leave(f"#{cid}i{i}", b - 0.35 + i * 0.04)
    elif t == "range":
        html_cards.append(f'<div class="zc gl rng" id="{cid}" style="opacity:0"><div class="lab">{c["label"]}</div><div class="rv"><span class="big gold" id="{cid}1" style="opacity:0">{c["v1"][0]}</span><span class="sl" id="{cid}s" style="opacity:0">/</span><span class="big gold" id="{cid}2" style="opacity:0">{c["v2"][0]}</span></div></div>')
        enter(f"#{cid}", a); sfx(a, "swipe", 3300, 0.28)
        for k, key in ((1, "v1"), (2, "v2")):
            at = c[key][1]; JS.append(f'tl.fromTo("#{cid}{k}", {{opacity:0, scale:0.6, y:24}}, {{opacity:1, scale:1, y:0, duration:0.5, ease:"back.out(1.8)"}}, {at - 0.05:.3f});')
            sfx(at - 0.04, "pop", 560 if k == 1 else 760, 0.36)
        JS.append(f'tl.fromTo("#{cid}s", {{opacity:0}}, {{opacity:1, duration:0.3}}, {c["v2"][1] - 0.05:.3f});')
        leave(f"#{cid}", b - 0.35)
    elif t == "pill":
        html_cards.append(f'<div class="zc pillz" id="{cid}" style="opacity:0"><span class="pill">{ic(c["icon"], "#ffe600", 54)}<b>{c["text"]}</b></span></div>')
        enter(f"#{cid}", a, d=0.6, y=40, s=0.85, blur=12, ease="back.out(1.4)"); sfx(a, "pop", 520 + (n * 53) % 300, 0.36, pan=((n % 3) - 1) * 0.2)
        leave(f"#{cid}", b - 0.3, 0.3)
    elif t == "vs":
        html_cards.append(f'<div class="zc vsz" id="{cid}"><div class="gl vcard" id="{cid}l" style="opacity:0"><b>{c["l"][0]}</b><small>{c["l"][1]}</small></div><div class="vsb" id="{cid}v" style="opacity:0">VS</div><div class="gl vcard hl" id="{cid}r" style="opacity:0"><b>{c["r"][0]}</b><small>{c["r"][1]}</small></div></div>')
        enter(f"#{cid}l", c["l"][2] - 0.05, d=0.6, y=40, s=0.8, ease="back.out(1.5)"); sfx(c["l"][2] - 0.04, "pop", 420, 0.36, pan=-0.3)
        JS.append(f'tl.fromTo("#{cid}v", {{opacity:0, scale:0, rotate:-90}}, {{opacity:1, scale:1, rotate:0, duration:0.45, ease:"back.out(2)"}}, {c["r"][2] - 0.4:.3f});')
        enter(f"#{cid}r", c["r"][2] - 0.05, d=0.6, y=40, s=0.8, ease="back.out(1.5)"); sfx(c["r"][2] - 0.04, "hit", 90, 0.4, pan=0.3); sfx(c["r"][2] - 0.04, "pop", 640, 0.3, pan=0.3)
        for s_ in ("l", "v", "r"): leave(f"#{cid}{s_}", b - 0.35)
    elif t == "devices":
        inner = "".join(f'<div class="gl dev" id="{cid}i{i}" style="opacity:0">{ic(icn, "#e6c4ff", 70)}<b>{txt}</b></div>' for i, (txt, icn, at) in enumerate(c["items"]))
        html_cards.append(f'<div class="zc devz" id="{cid}">{inner}</div>')
        for i, (txt, icn, at) in enumerate(c["items"]):
            enter(f"#{cid}i{i}", at - 0.05, d=0.6, y=40, s=0.8, ease="back.out(1.5)"); sfx(at - 0.04, "pop", 600 + i * 120, 0.36, pan=(-0.25, 0.25)[i]); leave(f"#{cid}i{i}", b - 0.35)
    elif t == "comment":
        html_cards.append(f'<div class="zc comz" id="{cid}"><div class="gl inp" id="{cid}i" style="opacity:0">{ic("chat", "#9fd4ff", 56)}<span class="typed" id="{cid}t"></span><i class="cur" id="{cid}c"></i></div><div class="gl tag" id="{cid}g" style="opacity:0">{ic("arrow", "#ffe600", 44)}<b>{c["tag"][0]}</b></div></div>')
        enter(f"#{cid}i", a, d=0.7); sfx(a, "swipe", 3000, 0.28)
        w = c["word"]; ta = c["type_at"]; per = 0.11
        JS.append(f'const ty{n}={{k:0}}; tl.to(ty{n}, {{k:{len(w)}, duration:{per * len(w):.2f}, ease:"none", onUpdate:()=>{{document.getElementById("{cid}t").textContent="{w}".slice(0, Math.round(ty{n}.k));}}}}, {ta:.3f});')
        JS.append(f'tl.fromTo("#{cid}c", {{opacity:1}}, {{opacity:0, duration:0.4, repeat:{int((b - a) / 0.8)}, yoyo:true, ease:"steps(1)"}}, {a:.3f});')
        for i in range(len(w)): sfx(ta + per * i, "click", 1700 + 140 * i, 0.22, seed=200 + i)
        sfx(ta + per * len(w) + 0.1, "chime", 1175, 0.32)
        enter(f"#{cid}g", c["tag"][1] - 0.05, d=0.6, y=30, s=0.85, ease="back.out(1.5)"); sfx(c["tag"][1] - 0.04, "pop", 700, 0.34, pan=0.25)
        leave(f"#{cid}i", b - 0.35); leave(f"#{cid}g", b - 0.35)
    elif t == "flow":
        it = c["items"]
        inner = f'<div class="gl fl" id="{cid}0" style="opacity:0"><b>{it[0][0]}</b></div><div class="ar" id="{cid}a0" style="opacity:0">{ic("arrow", "#d9a8ff", 52)}</div><div class="gl fl" id="{cid}1" style="opacity:0"><b>{it[1][0]}</b></div><div class="ar" id="{cid}a1" style="opacity:0">{ic("arrow", "#d9a8ff", 52)}</div><div class="gl fl hl" id="{cid}2" style="opacity:0"><b>{it[2][0]}</b></div>'
        html_cards.append(f'<div class="zc flz" id="{cid}">{inner}</div>')
        for i, (txt, at) in enumerate(it):
            enter(f"#{cid}{i}", at - 0.05, d=0.6, y=40, s=0.8, ease="back.out(1.5)"); sfx(at - 0.04, "pop", 500 + i * 110, 0.36, pan=(-0.25, 0, 0.25)[i])
            if i < 2: JS.append(f'tl.fromTo("#{cid}a{i}", {{opacity:0, x:-14}}, {{opacity:1, x:0, duration:0.4, ease:"power2.out"}}, {it[i + 1][1] - 0.35:.3f});')
        for s_ in ("0", "a0", "1", "a1", "2"): leave(f"#{cid}{s_}", b - 0.35)
    elif t == "clock":
        html_cards.append(f'<div class="zc gl clk" id="{cid}" style="opacity:0"><svg width="150" height="150" viewBox="0 0 100 100"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(200,150,255,0.25)" stroke-width="8"/><circle id="{cid}r" cx="50" cy="50" r="42" fill="none" stroke="#d9a8ff" stroke-width="8" stroke-linecap="round" stroke-dasharray="264" stroke-dashoffset="264" transform="rotate(-90 50 50)"/><path id="{cid}h" d="M50 50V26" stroke="#fff" stroke-width="6" stroke-linecap="round" style="transform-origin:50px 50px"/></svg><div class="ct"><div class="big gold sm">{c["text"]}</div><div class="lab">{c["sub"]}</div></div></div>')
        enter(f"#{cid}", a); sfx(a, "swipe", 3000, 0.28)
        JS.append(f'tl.to("#{cid}r", {{strokeDashoffset:66, duration:{(b - a) - 0.5:.2f}, ease:"power2.inOut"}}, {a + 0.2:.3f}); tl.to("#{cid}h", {{rotate:360, duration:{(b - a) - 0.5:.2f}, ease:"power2.inOut"}}, {a + 0.2:.3f});')
        sfx(a + 0.35, "riser", 900, 0.2, dur=1.4); sfx(b - 0.55, "chime", 1318, 0.3); leave(f"#{cid}", b - 0.35)
    elif t == "toast":
        html_cards.append(f'<div class="zc gl toast" id="{cid}" style="opacity:0"><div class="tdot">{ic("check", "#0b0618", 40)}</div><div class="big gold">{c["amount"]}</div><div class="lab r">{c["label"]}</div></div>')
        JS.append(f'tl.fromTo("#{cid}", {{opacity:0, x:260, filter:"blur(12px)"}}, {{opacity:1, x:0, filter:"blur(0px)", duration:0.65, ease:"expo.out"}}, {a:.3f});')
        sfx(a, "swipe", 5000, 0.28, pan=0.3); sfx(a + 0.12, "chime", 1046 + (n % 4) * 90, 0.32, pan=0.2)
        JS.append(f'tl.to("#{cid}", {{opacity:0, x:-160, filter:"blur(8px)", duration:0.4, ease:"power3.in"}}, {b - 0.4:.3f}); tl.set("#{cid}", {{visibility:"hidden"}}, {b:.3f});')
    elif t == "ending":
        html_cards.append(f'<div class="zc endz" id="{cid}"><div class="subb" id="{cid}1" style="opacity:0">{ic("bell", "#fff", 56)}<b>SUBSCRIBE</b></div><div class="subb done" id="{cid}2" style="opacity:0">{ic("check", "#fff", 52)}<b>SUBSCRIBED</b></div><div class="echips" id="{cid}c" style="opacity:0"><div class="gl ech">{ic("heart", "#ff7ad9", 40)}<b>LIKE</b></div><div class="gl ech">{ic("chat", "#9fd4ff", 40)}<b>COMMENT</b></div><div class="gl ech">{ic("plus", "#d9a8ff", 40)}<b>FOLLOW</b></div></div></div>')
        JS.append(f'tl.fromTo("#{cid}1", {{opacity:0, y:50, scale:0.7}}, {{opacity:1, y:0, scale:1, duration:0.6, ease:"back.out(1.6)"}}, {a:.3f}); ')
        sfx(a, "swipe", 3400, 0.3)
        JS.append(f'tl.to("#{cid}1", {{scale:0.94, duration:0.1, ease:"power2.in"}}, {a + 1.05:.3f}); tl.to("#{cid}1", {{opacity:0, duration:0.1}}, {a + 1.15:.3f}); tl.fromTo("#{cid}2", {{opacity:0, scale:0.92}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(2)"}}, {a + 1.15:.3f});')
        sfx(a + 1.05, "click", 1300, 0.34); sfx(a + 1.17, "chime", 1397, 0.3)
        JS.append(f'tl.fromTo("#{cid}c", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.6, ease:"expo.out"}}, {a + 1.4:.3f});'); sfx(a + 1.45, "pop", 700, 0.3)

# ---------------------------------------------------------------- cuts, crops, captions, title
for t_, off in S["crops"]:
    JS.append(f'tl.set("#vid", {{y:{-off}}}, {t_});')
for i, ct in enumerate(S["cuts"]):
    JS.append(f'tl.fromTo("#zoom", {{scale:1.08}}, {{scale:1.0, duration:0.7, ease:"expo.out"}}, {ct:.3f});')
    JS.append(f'tl.fromTo("#sweep", {{x:-700, opacity:1}}, {{x:1700, duration:0.55, ease:"power2.inOut"}}, {ct - 0.2:.3f}); tl.set("#sweep", {{opacity:0}}, {ct + 0.4:.3f});')
    sfx(ct - 0.22, "whoosh", 1000 + i * 150, 0.5, dur=0.6, seed=900 + i); sfx(ct, "hit", 70 + i * 6, 0.32, seed=950 + i)
# slow push-in between cuts
edges = [0] + S["cuts"] + [D]
for a_, b_ in zip(edges, edges[1:]):
    JS.append(f'tl.fromTo("#zoom", {{scale:1.0}}, {{scale:1.035, duration:{b_ - a_ - (0.7 if a_ else 0):.2f}, ease:"none"}}, {a_ + (0.7 if a_ else 0):.3f});')
for k, g in enumerate(groups):
    s0 = max(0.1, g[0]["s"] - 0.03)
    JS.append(f'tl.fromTo("#g{k}", {{opacity:0, scale:0.92, y:14}}, {{opacity:1, scale:1, y:0, duration:0.2, ease:"back.out(1.7)"}}, {s0:.3f});')
    for i, w in enumerate(g):
        JS.append(f'tl.set("#g{k}w{i}", {{color:"#d9a8ff"}}, {w["s"]:.3f}); tl.set("#g{k}w{i}", {{color:"#ffffff"}}, {max(w["s"] + 0.05, w["e"]):.3f});')
    ge = g[0]["ge"]
    JS.append(f'tl.to("#g{k}", {{opacity:0, duration:0.1, ease:"power2.in"}}, {ge - 0.1:.3f}); tl.set("#g{k}", {{opacity:0, visibility:"hidden"}}, {ge:.3f});')
title_html = '<div class="title" id="title">' + " ".join(f'<span class="tw {"w" if w.startswith("*") else "y"}"><i>{w.lstrip("*")}</i></span>' for w in S["title"].split()) + '</div>'
JS.insert(0, 'tl.fromTo("#title .tw i", {y:"110%"}, {y:"0%", duration:0.7, ease:"expo.out", stagger:0.08}, 0.05);')
sfx(0.08, "whoosh", 1400, 0.4, dur=0.5, seed=777)
(proj / "data").mkdir(exist_ok=True)
(proj / "data/sfx.json").write_text(json.dumps(sorted(SFX, key=lambda s: s["t"]), indent=0))

CSS = '''
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; overflow:hidden; background:#000; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:#000; }
#card { position:absolute; left:0; top:330px; width:1080px; height:1280px; overflow:hidden; background:#000; }
#zoom { position:absolute; inset:0; transform-origin:50% 40%; }
#vid { position:absolute; left:0; top:0; width:1080px; height:1920px; }
#sweep { position:absolute; left:0; top:-100px; width:420px; height:1500px; transform:rotate(14deg); opacity:0; z-index:3;
  background:linear-gradient(90deg, rgba(190,120,255,0), rgba(200,150,255,0.5), rgba(190,120,255,0)); mix-blend-mode:screen; }
.title { position:absolute; left:0; width:1080px; top:226px; text-align:center; white-space:nowrap; z-index:9; font-weight:800; font-size:72px; letter-spacing:0.01em; }
.title .tw { display:inline-block; overflow:hidden; vertical-align:top; padding:0 0.12em; line-height:1.18; }
.title .tw i { display:inline-block; font-style:normal; }
.title .y { color:#ffe600; } .title .w { color:#fff; }
.grp { position:absolute; left:0; width:1080px; top:1235px; text-align:center; white-space:nowrap; z-index:8; }
.cw { display:inline-block; margin:0 0.14em; font-weight:800; font-size:1em; color:#fff; -webkit-text-stroke:0.14em #12062b; paint-order:stroke fill; text-shadow:0 6px 18px rgba(8,2,24,0.7); }
.zc { position:absolute; left:60px; width:960px; top:1368px; height:232px; z-index:7; }
.gl { background:linear-gradient(145deg, rgba(40,26,72,0.94), rgba(14,9,28,0.96)); border:2px solid rgba(200,150,255,0.6); border-radius:36px;
  box-shadow:0 0 40px rgba(150,70,255,0.5), inset 0 0 30px rgba(150,80,255,0.15); }
.lab { font-weight:700; font-size:30px; letter-spacing:0.1em; color:#bfa0f0; }
.big { font-weight:800; font-size:112px; line-height:1; color:#fff; letter-spacing:0.01em; font-variant-numeric:tabular-nums; }
.big.gold { color:#ffe600; text-shadow:0 0 28px rgba(255,214,0,0.45); } .big.sm { font-size:62px; }
.zc.gl.stat, #c0 { }
#c0 .ico { position:absolute; left:36px; top:50%; margin-top:-32px; } #c0 .lab { position:absolute; left:140px; top:30px; }
#c0 .big { position:absolute; left:140px; top:72px; } #c0 .bar { position:absolute; left:36px; right:36px; bottom:26px; height:8px; border-radius:4px; background:rgba(200,150,255,0.18); overflow:hidden; }
#c0 .bar i { display:block; height:100%; width:100%; transform-origin:0 50%; background:linear-gradient(90deg,#8b3cff,#ffe600); box-shadow:0 0 16px rgba(255,214,0,0.6); }
.duo { display:flex; gap:30px; } .half { flex:1; height:232px; display:flex; flex-direction:column; justify-content:center; align-items:center; gap:14px; }
.chipsz { display:flex; flex-direction:column; justify-content:center; gap:18px; } .crow { display:flex; justify-content:center; gap:18px; }
.chip2 { height:100px; padding:0 26px; display:flex; align-items:center; gap:14px; border-radius:50px; } .chip2 b { white-space:nowrap; font-weight:800; font-size:34px; color:#fff; letter-spacing:0.04em; }
.rng { display:flex; flex-direction:column; justify-content:center; align-items:center; gap:10px; } .rv { display:flex; align-items:center; gap:30px; } .sl { font-size:80px; font-weight:800; color:#bfa0f0; }
.pillz { display:flex; align-items:center; justify-content:center; }
.pill { display:inline-flex; align-items:center; gap:20px; padding:22px 48px; border-radius:70px; background:linear-gradient(145deg, rgba(40,26,72,0.94), rgba(14,9,28,0.96)); border:2px solid rgba(200,150,255,0.7); box-shadow:0 0 44px rgba(150,70,255,0.55); }
.pill b { font-weight:800; font-size:52px; color:#fff; letter-spacing:0.03em; white-space:nowrap; text-shadow:0 0 22px rgba(190,120,255,0.8); }
.vsz { display:flex; align-items:center; justify-content:center; gap:0; } .vcard { width:400px; height:200px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px; }
.vcard b { font-weight:800; font-size:62px; color:#fff; } .vcard small { font-weight:700; font-size:28px; letter-spacing:0.06em; color:#bfa0f0; } .vcard.hl { border-color:rgba(255,230,0,0.8); box-shadow:0 0 44px rgba(255,214,0,0.4); } .vcard.hl b { color:#ffe600; }
.vsb { width:96px; height:96px; margin:0 -24px; border-radius:48px; z-index:2; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:36px; color:#fff; background:radial-gradient(circle,#9b4dff,#5a1fd0); box-shadow:0 0 36px rgba(170,90,255,0.9); }
.devz { display:flex; justify-content:center; gap:30px; align-items:center; } .dev { width:420px; height:190px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:10px; } .dev b { font-weight:800; font-size:40px; color:#fff; letter-spacing:0.06em; }
.comz { display:flex; align-items:center; gap:24px; } .inp { flex:1; height:130px; padding:0 34px; display:flex; align-items:center; gap:22px; }
.typed { font-weight:800; font-size:70px; color:#fff; letter-spacing:0.05em; } .cur { display:inline-block; width:5px; height:64px; background:#d9a8ff; margin-left:-12px; }
.tag { height:130px; padding:0 30px; display:flex; align-items:center; gap:14px; border-color:rgba(255,230,0,0.7); } .tag b { font-weight:800; font-size:36px; color:#ffe600; letter-spacing:0.04em; white-space:nowrap; }
.flz { display:flex; align-items:center; justify-content:center; gap:6px; } .fl { height:150px; padding:0 26px; display:flex; align-items:center; } .fl b { font-weight:800; font-size:40px; color:#fff; letter-spacing:0.04em; white-space:nowrap; }
.fl.hl { border-color:rgba(255,230,0,0.8); } .fl.hl b { color:#ffe600; } .ar { display:flex; }
.clk { display:flex; align-items:center; gap:36px; padding:0 50px; } .ct { display:flex; flex-direction:column; gap:12px; }
.toast { display:flex; align-items:center; gap:30px; padding:0 50px; } .tdot { width:84px; height:84px; border-radius:42px; background:#7dffb0; display:flex; align-items:center; justify-content:center; box-shadow:0 0 30px rgba(125,255,176,0.6); }
.toast .big { white-space:nowrap; font-size:92px; }
.lab.r { margin-left:auto; text-align:right; font-size:28px; }
.endz { display:flex; flex-direction:column; align-items:center; gap:22px; }
.subb { position:absolute; top:0; left:200px; width:560px; height:110px; border-radius:55px; display:flex; align-items:center; justify-content:center; gap:18px; background:linear-gradient(145deg,#9b4dff,#5a1fd0); box-shadow:0 0 60px rgba(170,90,255,0.85); }
.subb b { font-weight:800; font-size:48px; color:#fff; letter-spacing:0.05em; } .subb.done { background:linear-gradient(145deg,#2c1b55,#150c2e); border:3px solid rgba(200,150,255,0.8); }
.echips { position:absolute; top:128px; left:0; width:960px; display:flex; justify-content:center; gap:20px; } .ech { width:290px; height:96px; border-radius:48px; display:flex; align-items:center; justify-content:center; gap:12px; } .ech b { font-weight:800; font-size:30px; color:#fff; letter-spacing:0.05em; }
'''
html = f'''<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
  <div id="card"><div id="zoom"><video id="vid" class="clip" src="{S["video"]}" data-start="0" data-duration="{D}" data-track-index="0" muted playsinline></video></div><div id="sweep"></div></div>
  {title_html}
  {"".join(html_cards)}
  {cap_html}
  <audio id="mix" class="clip" src="{S["audio"]}" data-start="0" data-duration="{D}" data-track-index="1" data-volume="1"></audio>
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
print("wrote", proj / "index.html", "caption groups", len(groups), "sfx", len(SFX))
