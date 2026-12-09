"""Reference-style motion graphics for a talking Short, WITHOUT cutting the recording (video + voice run all the time).
Face frame (black layout) + full-screen graphic scenes in the look of Sagar's reference videos: black, soft purple glow from the
bottom edge, dark-glass icon nodes with self-drawing arrows, numbered / icon list rows with typed text, chart cards with a line that
draws itself, glowing key text, lock, title card, follow end card. Premium motion: expo easing, blur-in, stagger, slow float.
No music, no sound effects.
Usage: python3 channels/sagarnewshortavideomotion/scripts/make_motion_scenes.py projects/<name>/talk.json"""
import json, re, sys
from pathlib import Path
spec_path = Path(sys.argv[1]); proj = spec_path.parent
S = json.loads(spec_path.read_text()); D = S["duration"]
W = json.loads((proj / "data/words.json").read_text())
FT, FH, VW, VH = 400, 1060, 1080, 952
VS = FH / VH; VWD = round(VW * VS); VLEFT = -round((VWD - 1080) / 2)

# ------------------------------------------------------------------ captions
words = []
for ph in S["captions"]:
    for tok in ph.split():
        t, ref = tok.rsplit("@", 1)
        if re.fullmatch(r"\d+(\.\d+)?-\d+(\.\d+)?", ref): s, e = map(float, ref.split("-"))
        else: w = W[int(ref)]; s, e = w[1], w[2]
        words.append({"t": t, "s": s, "e": max(e, s + 0.1)})
runs, cur = [], [words[0]]
for a, b in zip(words, words[1:]):
    if b["s"] - a["e"] > 0.6: runs.append(cur); cur = []
    cur.append(b)
runs.append(cur); groups = []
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

# ------------------------------------------------------------------ icons (stroke drawn)
ICONS = {
 "ban": '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "swap": '<path d="M4 8h14M14 4l4 4-4 4M20 16H6M10 12l-4 4 4 4"/>',
 "alert": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/>',
 "q": '<circle cx="12" cy="12" r="9"/><path d="M9.3 9.2a2.8 2.8 0 1 1 4.2 2.4c-.9.6-1.5 1.1-1.5 2.2M12 17.2v.3"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.4 8-8 9-4.6-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5L16 9.5"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3M12 15v2"/>',
 "bell": '<path d="M12 2a6 6 0 0 0-6 6v3.6c0 .8-.3 1.5-.8 2.1L4 15.2V17h16v-1.8l-1.2-1.5a3.3 3.3 0 0 1-.8-2.1V8a6 6 0 0 0-6-6zM9.5 20a2.6 2.6 0 0 0 5 0"/>',
 "check": '<path d="M4 12.5l5 5L20 6.5"/>',
 "heart": '<path d="M12 21s-7.5-4.7-9.6-9.3C.9 8.3 2.8 4.5 6.5 4.5c2 0 3.7 1.1 5.5 3.2 1.8-2.1 3.5-3.2 5.5-3.2 3.7 0 5.6 3.8 4.1 7.2C19.5 16.3 12 21 12 21z"/>',
 "chat": '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>',
 "plus": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v10M7 12h10"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
 "crown": '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/>',
 "up": '<path d="M12 20V5M6 11l6-6 6 6"/>', "down": '<path d="M12 4v15M6 13l6 6 6-6"/>',
 "wave": '<path d="M3 12c2-6 4-6 6 0s4 6 6 0 4-6 6 0"/>',
}
def svg(name, size, color="#d9a8ff", sw=1.7, cls="ic"):
    p = ICONS[name].replace("<path ", '<path pathLength="1" ').replace("<circle ", '<circle pathLength="1" ').replace("<rect ", '<rect pathLength="1" ')
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
def words_html(text, cls=""):
    out = []
    for w in text.split():
        if w == "|": out.append("<br>"); continue
        hl = w.startswith("*"); out.append(f'<span class="mw"><i class="{"hl" if hl else ""}">{w.lstrip("*")}</i></span>')
    return " ".join(out)

JS = []
def T(s): JS.append(s)
sc_html = ""
CX = 540
for n, sc in enumerate(S["scenes"]):
    a, b, t = sc["a"], sc["b"], sc["type"]; sid = f"s{n}"; inner = ""
    # background + rim glow (bottom edge, like the references)
    bg = f'<div class="sbg"></div><div class="rim" id="{sid}rim"></div>'
    def pop(sel, at, d=0.8, y=50, s=0.86, blur=14):
        T(f'tl.fromTo("{sel}", {{opacity:0, y:{y}, scale:{s}, filter:"blur({blur}px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:{d}, ease:"expo.out"}}, {at:.3f});')
    def draw(sel, at, d=0.9, ease="power2.inOut"):
        T(f'tl.fromTo("{sel}", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:{d}, ease:"{ease}"}}, {at:.3f});')
    def float_(sel, at, amp=7):
        T(f'tl.fromTo("{sel}", {{yPercent:0}}, {{yPercent:{-amp / 6}, duration:2.2, ease:"sine.inOut", yoyo:true, repeat:{max(1, int((b - at) / 2.2))}}}, {at:.3f});')
    def bigtext(idx, text, at, y, fs=76):
        global inner
        inner += f'<div class="gt" id="{sid}t{idx}" style="top:{y}px;font-size:{fs}px">{words_html(text)}</div><div class="gul" id="{sid}u{idx}" style="top:{y + fs * 1.18 * (text.count("|") + 1) + 8}px"></div>'
        T(f'tl.fromTo("#{sid}t{idx} .mw i", {{yPercent:115, opacity:0}}, {{yPercent:0, opacity:1, duration:0.8, ease:"expo.out", stagger:0.07}}, {at:.3f});')
        T(f'tl.fromTo("#{sid}u{idx}", {{scaleX:0}}, {{scaleX:1, duration:0.9, ease:"expo.out"}}, {at + 0.25:.3f});')
    def node(idx, x, y, icon, label, at, size=320):
        global inner
        inner += (f'<div class="node" id="{sid}n{idx}" style="left:{x - size // 2}px;top:{y - size // 2}px;width:{size}px;height:{size}px;opacity:0">'
                  f'<div class="nic">{svg(icon, 132, sw=1.5)}</div><div class="nlb">{label}</div><b class="shine" id="{sid}sh{idx}"></b></div>')
        T(f'tl.fromTo("#{sid}sh{idx}", {{xPercent:-160}}, {{xPercent:260, duration:1.1, ease:"power2.inOut"}}, {at + 0.7:.3f});')
        pop(f"#{sid}n{idx}", at, 0.9, 60, 0.8); T(f'tl.fromTo("#{sid}n{idx} path, #{sid}n{idx} circle, #{sid}n{idx} rect", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.9, ease:"power2.out", stagger:0.08}}, {at + 0.15:.3f});')
        float_(f"#{sid}n{idx}", at + 0.9)
    if t == "title":
        inner += (f'<div class="ttl" id="{sid}tt"><span class="tw y"><i>{sc["l1"]}</i></span> <span class="tw w"><i>{sc["l2"]}</i></span></div>'
                  f'<div class="gul big" id="{sid}ul" style="top:960px"></div>')
        T(f'tl.fromTo("#{sid}tt .tw i", {{yPercent:115, opacity:0}}, {{yPercent:0, opacity:1, duration:1.0, ease:"expo.out", stagger:0.12}}, {a + 0.1:.3f});')
        T(f'tl.fromTo("#{sid}ul", {{scaleX:0}}, {{scaleX:1, duration:1.0, ease:"expo.out"}}, {a + 0.3:.3f});')
        T(f'tl.fromTo("#{sid}tt", {{scale:0.92}}, {{scale:1.04, duration:{b - a:.2f}, ease:"none"}}, {a:.3f});')
    elif t == "flow":
        ns = sc["nodes"]; k = len(ns); xs = [540] if k == 1 else ([280, 800] if k == 2 else [190, 540, 890]); y = sc.get("y", 640)
        for i, nd in enumerate(ns): node(i, xs[i], y, nd["icon"], nd["label"], nd["at"])
        for j, ar in enumerate(sc.get("arrows", [])):
            x1, x2 = xs[ar["from"]] + 190, xs[ar["to"]] - 190
            inner += (f'<svg class="ar" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="{sid}a{j}" pathLength="1" d="M{x1} {y}H{x2 - 14}" stroke="#d9a8ff" stroke-width="5" fill="none" stroke-linecap="round"/>'
                      f'<path id="{sid}ah{j}" pathLength="1" d="M{x2 - 34} {y - 22}L{x2 - 8} {y}L{x2 - 34} {y + 22}" stroke="#d9a8ff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
            draw(f"#{sid}a{j}", ar["at"], 0.7, "power2.out"); draw(f"#{sid}ah{j}", ar["at"] + 0.55, 0.3, "power2.out")
            if "block" in ar:
                mx = (x1 + x2) // 2
                inner += (f'<svg class="ar" width="1080" height="1920" viewBox="0 0 1080 1920" id="{sid}x{j}" style="opacity:0"><circle cx="{mx}" cy="{y}" r="46" fill="rgba(40,8,24,0.92)" stroke="#ff4d6d" stroke-width="5"/>'
                          f'<path d="M{mx - 20} {y - 20}L{mx + 20} {y + 20}M{mx + 20} {y - 20}L{mx - 20} {y + 20}" stroke="#ff4d6d" stroke-width="7" stroke-linecap="round"/></svg>')
                T(f'tl.fromTo("#{sid}x{j}", {{opacity:0, scale:0.3, transformOrigin:"{mx}px {y}px"}}, {{opacity:1, scale:1, duration:0.6, ease:"back.out(2.2)"}}, {ar["block"]:.3f});')
        if sc.get("big"): bigtext(0, sc["big"][0], sc["big"][1], sc.get("by", 1000))
    elif t == "list":
        y0 = sc.get("y", 500); rh = 230
        for i, row in enumerate(sc["rows"]):
            tag, text, at = row[0], row[1], row[2]; yy = y0 + i * (rh + 40)
            box = f'<div class="rnum">{tag}</div>' if len(tag) <= 2 and not tag.isalpha() else f'<div class="rnum">{svg(tag, 84, sw=1.6)}</div>'
            inner += f'<div class="row" id="{sid}r{i}" style="top:{yy}px;opacity:0">{box}<div class="rtx" id="{sid}rt{i}"></div></div>'
            plain = text.replace("*", "")
            pop(f"#{sid}r{i}", at, 0.7, 40, 0.8)
            T(f'const ty{n}_{i}={{k:0}}; tl.to(ty{n}_{i}, {{k:{len(plain)}, duration:{min(1.2, 0.05 * len(plain)):.2f}, ease:"none", onUpdate:()=>{{document.getElementById("{sid}rt{i}").textContent={json.dumps(plain)}.slice(0, Math.round(ty{n}_{i}.k));}}}}, {at + 0.35:.3f});')
            float_(f"#{sid}r{i}", at + 0.8, 4)
        if sc.get("big"): bigtext(0, sc["big"][0], sc["big"][1], sc.get("by", 1100))
    elif t == "chart":
        up = sc["dir"] == "up"; col = "#7dffb0" if up else "#ff4d6d"; col2 = "#ffe600" if up else "#ff8a5c"
        pts = "M70 400C220 380 300 360 400 280S600 150 800 110" if up else "M70 110C220 130 330 150 430 250S620 380 800 410"
        ex, ey = (800, 110) if up else (800, 410)
        inner += (f'<div class="ccard" id="{sid}c" style="opacity:0"><div class="clab">{sc["title"]}</div><svg width="860" height="500" viewBox="0 0 860 500" fill="none">'
                  + "".join(f'<path d="M50 {90 + i * 80}H820" stroke="rgba(200,150,255,0.14)" stroke-width="1.5"/>' for i in range(5))
                  + f'<path id="{sid}ln" pathLength="1" d="{pts}" stroke="url(#g{sid})" stroke-width="9" stroke-linecap="round" style="filter:drop-shadow(0 0 14px {col})"/>'
                  f'<defs><linearGradient id="g{sid}" x1="0" x2="1"><stop offset="0" stop-color="{col2}"/><stop offset="1" stop-color="{col}"/></linearGradient></defs>'
                  f'<circle id="{sid}dot" cx="{ex}" cy="{ey}" r="14" fill="{col}" style="filter:drop-shadow(0 0 16px {col})" opacity="0"/></svg></div>')
        pop(f"#{sid}c", a + 0.15, 0.9, 60, 0.88); draw(f"#{sid}ln", a + 0.55, sc.get("dur", 1.5), "power2.inOut")
        T(f'tl.fromTo("#{sid}dot", {{opacity:0, scale:0}}, {{opacity:1, scale:1, transformOrigin:"{ex}px {ey}px", duration:0.4, ease:"back.out(3)"}}, {a + 0.55 + sc.get("dur", 1.5):.3f});')
        float_(f"#{sid}c", a + 1.1, 5)
        if sc.get("big"): bigtext(0, sc["big"][0], sc["big"][1], sc.get("by", 1020))
    elif t == "lock":
        node(0, 540, 600, "lock", "", a + 0.1, 360)
        bigtext(0, sc["big"][0], sc["big"][1], 900, 84)
    sc_html += f'<div class="scene" id="{sid}" style="opacity:0">{bg}{inner}</div>'
    # scene in / out: dissolve with a small push (blur on graphics only)
    (T(f'tl.set("#sweep", {{opacity:1, x:-700}}, {max(0, a - 0.15):.3f}); tl.to("#sweep", {{x:1700, duration:0.6, ease:"power2.inOut"}}, {max(0, a - 0.15):.3f}); tl.set("#sweep", {{opacity:0}}, {a + 0.5:.3f});') if sc.get("sweep", True) and a > 0.3 else None)
    T(f'tl.fromTo("#{sid}", {{opacity:0, scale:1.05}}, {{opacity:1, scale:1, duration:0.4, ease:"power2.out"}}, {a:.3f});')
    T(f'tl.fromTo("#{sid}rim", {{opacity:0.5, scaleY:0.92}}, {{opacity:1, scaleY:1.06, duration:{b - a:.2f}, ease:"sine.inOut"}}, {a:.3f});')
    T(f'tl.to("#{sid}", {{opacity:0, scale:0.98, duration:0.35, ease:"power2.in"}}, {b - 0.35:.3f}); tl.set("#{sid}", {{visibility:"hidden"}}, {b:.3f});')

# ------------------------------------------------------------------ lower-third key phrases on face + CTA
co_html = ""
for n, c in enumerate(S.get("callouts", [])):
    a, b = c["a"], c["b"]
    co_html += f'<div class="co" id="co{n}"><div class="cico">{svg(c["icon"], 76)}<u></u></div><div class="ctx">{words_html(c["text"])}</div><div class="ul" id="co{n}u"></div></div>'
    T(f'tl.set("#co{n}", {{opacity:1}}, {a:.3f});')
    T(f'tl.fromTo("#co{n} path, #co{n} circle", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.7, ease:"power2.out"}}, {a + 0.05:.3f});')
    T(f'tl.fromTo("#co{n} .cico", {{scale:0.4, opacity:0}}, {{scale:1, opacity:1, duration:0.6, ease:"expo.out"}}, {a:.3f});')
    T(f'tl.fromTo("#co{n} .mw i", {{yPercent:115, opacity:0}}, {{yPercent:0, opacity:1, duration:0.65, ease:"expo.out", stagger:0.06}}, {a + 0.08:.3f});')
    T(f'tl.fromTo("#co{n}u", {{scaleX:0}}, {{scaleX:1, duration:0.8, ease:"expo.out"}}, {a + 0.2:.3f});')
    T(f'tl.to("#co{n} .mw i", {{yPercent:-115, opacity:0, duration:0.4, ease:"power3.in", stagger:0.03}}, {b - 0.4:.3f});')
    T(f'tl.to("#co{n} .cico, #co{n}u", {{opacity:0, duration:0.3, ease:"power2.in"}}, {b - 0.35:.3f}); tl.set("#co{n}", {{opacity:0, visibility:"hidden"}}, {b:.3f});')

# ------------------------------------------------------------------ overlay chips (face windows + inside scenes)
ov_html = ""
for n, o in enumerate(S.get("overlays", [])):
    a, b = o["a"], o["b"]; col = o.get("color", "#d9a8ff"); rnd = not o.get("text")
    ov_html += (f'<div class="chip{" rnd" if rnd else ""}" id="ov{n}" style="left:{o["x"]}px;top:{o["y"]}px;opacity:0">'
                f'<div class="cbub" style="border-color:{col}">{svg(o["icon"], 44, col, 2)}</div>' + (f'<b>{o["text"]}</b>' if o.get("text") else "") + '<i class="shine"></i></div>')
    if o.get("ping"):
        for k in range(3):
            ov_html += f'<div class="ping" id="ov{n}p{k}" style="left:{o["x"] + (36 if rnd else 38)}px;top:{o["y"] + 16}px;border-color:{col};opacity:0"></div>'
            T(f'tl.set("#ov{n}p{k}", {{opacity:0.85, scale:0.5}}, {a + 0.3 + k * 0.38:.3f}); tl.to("#ov{n}p{k}", {{opacity:0, scale:2.4, duration:1.1, ease:"power2.out"}}, {a + 0.3 + k * 0.38:.3f});')
    T(f'tl.fromTo("#ov{n}", {{opacity:0, y:34, scale:0.8, filter:"blur(12px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:0.75, ease:"expo.out"}}, {a:.3f});')
    T(f'tl.fromTo("#ov{n} path, #ov{n} circle", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.7, ease:"power2.out"}}, {a + 0.1:.3f});')
    T(f'tl.fromTo("#ov{n} .shine", {{xPercent:-160}}, {{xPercent:260, duration:1.0, ease:"power2.inOut"}}, {a + 0.5:.3f});')
    T(f'tl.fromTo("#ov{n}", {{yPercent:0}}, {{yPercent:-4, duration:1.6, ease:"sine.inOut", yoyo:true, repeat:{max(1, int((b - a) / 1.6))}}}, {a + 0.8:.3f});') if False else None
    T(f'tl.to("#ov{n}", {{opacity:0, y:-24, scale:0.94, filter:"blur(8px)", duration:0.4, ease:"power3.in"}}, {b - 0.4:.3f}); tl.set("#ov{n}", {{visibility:"hidden"}}, {b:.3f});')
ca = S["cta"]["a"]
cta_html = (f'<div class="cta" id="cta"><div class="sbtn" id="cta1" style="opacity:0">{svg("bell", 44, "#fff", 2.2)}<b>SUBSCRIBE</b></div>'
            f'<div class="sbtn done" id="cta2" style="opacity:0">{svg("check", 44, "#fff", 2.6)}<b>SUBSCRIBED</b></div>'
            f'<div class="crow" id="ctac" style="opacity:0"><span>{svg("heart", 34, "#ff7ad9", 2)}<b>LIKE</b></span><span>{svg("chat", 34, "#9fd4ff", 2)}<b>COMMENT</b></span><span>{svg("plus", 34, "#d9a8ff", 2)}<b>FOLLOW</b></span></div></div>')
T(f'tl.fromTo("#cta1", {{opacity:0, y:36, scale:0.85, filter:"blur(10px)"}}, {{opacity:1, y:0, scale:1, filter:"blur(0px)", duration:0.7, ease:"expo.out"}}, {ca:.3f});')
T(f'tl.to("#cta1", {{scale:0.93, duration:0.12, ease:"power2.in"}}, {ca + 1.15:.3f}); tl.to("#cta1", {{opacity:0, scale:1, duration:0.15}}, {ca + 1.27:.3f});')
T(f'tl.fromTo("#cta2", {{opacity:0, scale:0.92}}, {{opacity:1, scale:1, duration:0.4, ease:"back.out(2)"}}, {ca + 1.27:.3f});')
T(f'tl.fromTo("#cta2 path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:0.45, ease:"power2.out"}}, {ca + 1.35:.3f});')
T(f'tl.set("#ctac", {{opacity:1}}, {ca + 1.5:.3f}); tl.fromTo("#ctac span", {{opacity:0, y:24}}, {{opacity:1, y:0, duration:0.6, ease:"expo.out", stagger:0.12}}, {ca + 1.55:.3f});')

# ------------------------------------------------------------------ camera, frame, title, captions
T('tl.fromTo(".br path", {strokeDashoffset:1}, {strokeDashoffset:0, duration:0.9, ease:"power3.out", stagger:0.08}, 0.1);')
T('tl.fromTo("#card", {scale:1.045}, {scale:1, duration:0.9, ease:"expo.out"}, 0.0);')
T(f'tl.fromTo("#prog", {{scaleX:0}}, {{scaleX:1, duration:{D}, ease:"none"}}, 0);')
T(f'tl.fromTo("#title .tw i", {{yPercent:115}}, {{yPercent:0, duration:0.9, ease:"expo.out", stagger:0.1}}, {S.get("title_at", 1.2)});')
T(f'tl.fromTo("#tline", {{scaleX:0}}, {{scaleX:1, duration:1.1, ease:"expo.out"}}, {S.get("title_at", 1.2) + 0.2});')
prev = 1.0
for (t0, sc_, du) in S["zooms"]:
    T(f'tl.fromTo("#zoom", {{scale:{prev}}}, {{scale:{sc_}, duration:{du}, ease:"power2.inOut"}}, {t0:.3f});'); prev = sc_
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

#sweep {{ position:absolute; left:0; top:-120px; width:380px; height:2200px; transform:rotate(14deg); opacity:0; z-index:6; pointer-events:none; mix-blend-mode:screen;
  background:linear-gradient(90deg, rgba(190,120,255,0), rgba(205,160,255,0.42), rgba(190,120,255,0)); }}
.shine {{ position:absolute; top:0; bottom:0; left:0; width:55%; background:linear-gradient(100deg, rgba(255,255,255,0), rgba(255,255,255,0.16), rgba(255,255,255,0)); border-radius:inherit; pointer-events:none; }}
.node {{ overflow:hidden; }} .chip {{ overflow:hidden; }}
.chip {{ position:absolute; z-index:7; height:104px; padding:0 40px 0 20px; border-radius:52px; display:flex; align-items:center; gap:16px;
  background:linear-gradient(150deg, rgba(44,28,82,0.94), rgba(12,8,28,0.96)); border:2px solid rgba(200,150,255,0.7); box-shadow:0 0 44px rgba(140,70,255,0.55); }}
.chip.rnd {{ width:104px; padding:0; justify-content:center; }}
.chip b {{ font-weight:800; font-size:38px; color:#fff; letter-spacing:0.06em; white-space:nowrap; text-shadow:0 0 20px rgba(190,120,255,0.6); }}
.cbub {{ width:64px; height:64px; border-radius:50%; border:2px solid #d9a8ff; display:flex; align-items:center; justify-content:center; background:radial-gradient(circle, rgba(139,60,255,0.3), rgba(139,60,255,0)); }}
.chip.rnd .cbub {{ width:78px; height:78px; }}
.ping {{ position:absolute; z-index:7; width:72px; height:72px; border-radius:50%; border:3px solid #d9a8ff; pointer-events:none; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Montserrat", sans-serif; background:#000; }}
#card {{ position:absolute; left:0; top:{FT}px; width:1080px; height:{FH}px; overflow:hidden; background:#000; }}
#zoom {{ position:absolute; inset:0; transform-origin:50% 38%; }}
#vid {{ position:absolute; left:{VLEFT}px; top:0; width:{VWD}px; height:{FH}px; }}
#shade {{ position:absolute; left:0; top:{FT + FH - 300}px; width:1080px; height:300px; z-index:2; background:linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,0.5)); }}
.br {{ position:absolute; z-index:3; filter:drop-shadow(0 0 8px rgba(170,100,255,0.9)); }} .br path {{ stroke-dasharray:1; }}
.br.tl {{ left:14px; top:{FT - 14}px; }} .br.tr {{ right:14px; top:{FT - 14}px; transform:scaleX(-1); }}
.br.bl {{ left:14px; top:{FT + FH - 56}px; transform:scaleY(-1); }} .br.br {{ right:14px; top:{FT + FH - 56}px; transform:scale(-1,-1); }}
#progt {{ position:absolute; left:90px; width:900px; top:{FT + FH + 18}px; height:4px; border-radius:2px; background:rgba(200,150,255,0.18); z-index:3; }}
#prog {{ position:absolute; left:90px; width:900px; top:{FT + FH + 18}px; height:4px; border-radius:2px; transform-origin:0 50%; z-index:3; background:linear-gradient(90deg,#8b3cff,#d9a8ff,#ffe600); box-shadow:0 0 14px rgba(190,120,255,0.9); }}
.title {{ position:absolute; left:0; width:1080px; top:206px; text-align:center; white-space:nowrap; z-index:3; font-weight:800; font-size:104px; line-height:1.15; }}
.title .tw {{ display:inline-block; overflow:hidden; vertical-align:top; padding:0 0.1em 0.06em; }} .title .tw i {{ display:inline-block; font-style:normal; }}
.title .y {{ color:#ffe600; text-shadow:0 0 36px rgba(255,214,0,0.35); }} .title .w {{ color:#fff; }}
.tline {{ position:absolute; left:290px; width:500px; top:{FT - 26}px; height:3px; z-index:3; background:linear-gradient(90deg, rgba(217,168,255,0), #d9a8ff, rgba(217,168,255,0)); box-shadow:0 0 18px rgba(190,120,255,0.9); }}
.scene {{ position:absolute; inset:0; z-index:5; overflow:hidden; }}
.sbg {{ position:absolute; inset:0; background:#020106; }}
.rim {{ position:absolute; left:-15%; right:-15%; bottom:-8%; height:62%; transform-origin:50% 100%; background:radial-gradient(ellipse 62% 78% at 50% 100%, rgba(150,70,255,0.85) 0%, rgba(110,40,230,0.55) 35%, rgba(60,20,150,0.25) 62%, rgba(0,0,0,0) 80%); }}
.gt {{ position:absolute; left:40px; width:1000px; text-align:center; font-weight:800; line-height:1.12; color:#e6c4ff; letter-spacing:0.01em; text-shadow:0 0 34px rgba(190,120,255,0.7), 0 0 70px rgba(150,70,255,0.45); }}
.gul {{ position:absolute; left:240px; width:600px; height:3px; background:linear-gradient(90deg, rgba(217,168,255,0), #d9a8ff 30%, #ffe600 70%, rgba(255,230,0,0)); box-shadow:0 0 16px rgba(190,120,255,0.8); }}
.gul.big {{ left:190px; width:700px; }}
.mw {{ display:inline-block; overflow:hidden; vertical-align:top; padding:0 0.06em 0.1em; }} .mw i {{ display:inline-block; font-style:normal; }}
.mw i.hl {{ background:linear-gradient(180deg,#fff7a8,#ffe600 55%,#ffb800); -webkit-background-clip:text; background-clip:text; color:transparent; filter:drop-shadow(0 0 18px rgba(255,214,0,0.5)); }}
.ttl {{ position:absolute; left:0; width:1080px; top:640px; text-align:center; font-weight:800; font-size:200px; line-height:1.1; white-space:nowrap; }}
.ttl .tw {{ display:inline-block; overflow:hidden; vertical-align:top; padding:0 0.08em 0.1em; }} .ttl .tw i {{ display:inline-block; font-style:normal; }}
.ttl .y {{ color:#ffe600; text-shadow:0 0 50px rgba(255,214,0,0.45); }} .ttl .w {{ color:#fff; text-shadow:0 0 50px rgba(190,120,255,0.55); }}
.node {{ position:absolute; border-radius:40px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px;
  background:linear-gradient(150deg, rgba(44,28,82,0.92), rgba(12,8,28,0.96)); border:2px solid rgba(200,150,255,0.7); box-shadow:0 0 50px rgba(140,70,255,0.55), inset 0 0 36px rgba(150,80,255,0.16); }}
.nic {{ display:flex; }} .ic, .ic path, .ic circle, .ic rect {{ stroke-dasharray:1; }}
.nlb {{ font-weight:800; font-size:38px; letter-spacing:0.06em; color:#fff; text-align:center; line-height:1.1; padding:0 12px; }}
.ar {{ position:absolute; left:0; top:0; filter:drop-shadow(0 0 12px rgba(190,120,255,0.9)); }} .ar path {{ stroke-dasharray:1; }}
.row {{ position:absolute; left:60px; width:960px; height:230px; border-radius:48px; display:flex; align-items:center; gap:34px; padding:0 36px;
  background:linear-gradient(150deg, rgba(44,28,82,0.92), rgba(12,8,28,0.96)); border:2px solid rgba(200,150,255,0.7); box-shadow:0 0 50px rgba(140,70,255,0.5), inset 0 0 34px rgba(150,80,255,0.15); }}
.rnum {{ flex:none; width:140px; height:140px; border-radius:30px; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:76px; color:#fff;
  background:linear-gradient(145deg, rgba(110,50,230,0.55), rgba(40,20,90,0.7)); border:2px solid rgba(217,168,255,0.9); box-shadow:0 0 30px rgba(150,80,255,0.7); }}
.rtx {{ font-weight:800; font-size:44px; color:#fff; letter-spacing:0.01em; line-height:1.1; text-shadow:0 0 24px rgba(190,120,255,0.55); }}
.ccard {{ position:absolute; left:110px; top:470px; width:860px; height:540px; border-radius:44px; padding:30px 0 0;
  background:linear-gradient(150deg, rgba(36,22,70,0.93), rgba(10,6,24,0.97)); border:2px solid rgba(200,150,255,0.65); box-shadow:0 0 60px rgba(140,70,255,0.5), inset 0 0 40px rgba(150,80,255,0.14); }}
.clab {{ padding:0 44px; font-weight:700; font-size:34px; letter-spacing:0.12em; color:#bfa0f0; }}
.co {{ position:absolute; left:50px; width:980px; top:{FT + FH + 52}px; height:122px; display:flex; align-items:center; justify-content:center; gap:26px; opacity:0; z-index:7; }}
.cico {{ position:relative; width:92px; height:92px; flex:none; display:flex; align-items:center; justify-content:center; }}
.cico u {{ position:absolute; inset:0; border-radius:50%; border:2px solid rgba(217,168,255,0.7); background:radial-gradient(circle, rgba(139,60,255,0.28), rgba(139,60,255,0)); box-shadow:0 0 28px rgba(150,80,255,0.55); text-decoration:none; }}
.ctx {{ max-width:860px; text-align:left; line-height:1.06; font-weight:800; font-size:56px; color:#fff; text-shadow:0 0 30px rgba(190,120,255,0.45); }}
.ul {{ position:absolute; left:140px; right:140px; bottom:-2px; height:3px; background:linear-gradient(90deg, rgba(217,168,255,0), #d9a8ff 30%, #ffe600 70%, rgba(255,230,0,0)); box-shadow:0 0 14px rgba(190,120,255,0.8); }}
.grp {{ position:absolute; left:0; width:1080px; top:{FT + FH - 150}px; text-align:center; white-space:nowrap; z-index:8; }}
.cw {{ display:inline-block; margin:0 0.14em; font-weight:800; font-size:1em; color:#fff; -webkit-text-stroke:0.14em #0b0418; paint-order:stroke fill; text-shadow:0 6px 18px rgba(8,2,24,0.7); }}
.cta {{ position:absolute; left:0; width:1080px; top:{FT + FH + 40}px; height:170px; z-index:7; }}
.sbtn {{ position:absolute; left:250px; top:6px; width:580px; height:88px; border-radius:44px; display:flex; align-items:center; justify-content:center; gap:16px; background:linear-gradient(135deg,#a45cff,#5a2bff); box-shadow:0 0 40px rgba(130,70,255,0.7); }}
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
  {sc_html}
  <div id="sweep"></div>
  {co_html}
  {ov_html}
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
print("wrote", proj / "index.html", "caption groups", len(groups), "scenes", len(S["scenes"]))
