"""Krishna ji + Radha ji Short from a reel's ORIGINAL audio (voice + song), with our own drawn characters
(`characters/krishna_full.svg`, `radha_full.svg`, made by scripts/gen_chars.py) on our own painterly Vrindavan scenes.

Rules (Sagar, 5 Dec 2026): boy speaks -> Krishna ji speaks (lip-sync), girl speaks -> Radha ji speaks. Happy moment -> they
look happy, etc. No fussy zoom: a shot is either BOTH characters together, or ONLY Radha ji, or ONLY Krishna ji.

Usage: python3 scripts/make_duo.py projects/<name>/duo.json
duo.json:
{
  "title": "...", "source": "<reel with the audio>", "start": 0, "end": 30,
  "scene": "meadow|forest|pond",          # default scene; a segment can override with "scene"
  "top_caption": "...", "bottom_caption": "...", "watermark": "Made By Sagar Mishra", "left": "krishna",
  "segments": [                           # each lasts until the next starts
    {"start": 0.0, "who": "none|radha|krishna|both", "caption": "Hinglish",
     "shot": "both|radha|krishna",        # default: speaker alone if the line is >= 2 s, else both
     "mood": {"radha": "happy", "krishna": "sad"},   # neutral happy sad shock angry smug
     "arms": {"radha": "wave"}}           # down pray wave (optional)
  ]
}
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "scripts"))
FPS = 30

# canvas placement. SVG viewBox 400x760.
W_BOTH, W_SOLO = 480, 540  # drawn widths
BOTTOM = 1540  # feet line


def geom(width: int) -> tuple[int, int]:
    return width, round(width * 760 / 400)


MOODS = {  # eyes, brows, idle mouth, talking mouth style
    "neutral": ("open", "neutral", "smile", "plain"),
    "happy": ("happy", "up", "smile", "grin"),
    "sad": ("sad", "sad", "frown", "plain"),
    "shock": ("wide", "up", "o", "plain"),
    "angry": ("half", "angry", "flat", "plain"),
    "smug": ("half", "neutral", "smile", "plain"),
    "sleep": ("closed", "neutral", "flat", "plain"),
}


def env_levels(wav: Path, total: float) -> np.ndarray:
    """per-frame loudness 0..1 (relative to the loud parts), lightly smoothed"""
    data, rate = sf.read(str(wav))
    if data.ndim > 1:
        data = data.mean(axis=1)
    hop = rate // FPS
    n = int(total * FPS) + 2
    rms = np.array([np.sqrt(np.mean(data[i * hop:(i + 1) * hop] ** 2)) if (i + 1) * hop <= len(data) else 0.0 for i in range(n)])
    ref = np.percentile(rms[rms > 0], 90) if (rms > 0).any() else 1.0
    return np.clip(rms / ref, 0, 1.5)


def build(spec_path: Path) -> None:
    proj = spec_path.parent
    spec = json.loads(spec_path.read_text())
    adir = proj / "assets" / "audio"
    adir.mkdir(parents=True, exist_ok=True)
    start, end = float(spec.get("start", 0)), float(spec["end"])
    total = round(end - start, 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(total), "-i", spec["source"], "-vn",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-ac", "2", "-ar", "48000", str(adir / "clip.wav")], check=True, timeout=300)
    lv = env_levels(adir / "clip.wav", total)
    segs = spec["segments"]
    for i, s in enumerate(segs):
        s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else total
    left = spec.get("left", "krishna")
    right = "radha" if left == "krishna" else "krishna"

    # ---- shots + positions -----------------------------------------------------------------
    shots = []
    for s in segs:
        dur = s["end"] - s["start"]
        who = s["who"]
        shot = s.get("shot") or ("both" if who in ("none", "both") or dur < 2.0 else who)
        shots.append(shot)

    def pos(shot: str, who: str, left: str = left) -> dict:
        if shot == "both":
            w, h = geom(W_BOTH)
            cx = 290 if who == left else 790
        else:
            w, h = geom(W_SOLO)
            cx = 540
        return {"left": round(cx - w / 2), "top": BOTTOM - h, "w": w, "h": h, "show": shot in ("both", who)}

    # ---- per-character face keyframes --------------------------------------------------------
    keys = {"radha": [], "krishna": []}
    placed = {"radha": [], "krishna": []}  # [t, left, top, w, h, show]
    for who in keys:
        P = "rf" if who == "radha" else "kf"
        last, last_pos = None, None
        flip = 0
        for f in range(int(total * FPS)):
            ft = f / FPS
            si = next((i for i, s in enumerate(segs) if s["start"] <= ft < s["end"]), len(segs) - 1)
            s = segs[si]
            pz = pos(shots[si], who, s.get("left", left))
            pkey = (pz["left"], pz["top"], pz["w"], pz["show"])
            if pkey != last_pos:
                placed[who].append([round(ft, 3), pz["left"], pz["top"], pz["w"], pz["h"], pz["show"]])
                last_pos = pkey
            mood = (s.get("mood") or {}).get(who, "neutral")
            eyes, brows, idle_mouth, talk_style = MOODS[mood]
            talking_seg = s["who"] in (who, "both")
            level = float(lv[f]) if f < len(lv) else 0.0
            mouth = idle_mouth
            if talking_seg and level > 0.28:
                if talk_style == "grin" and level > 0.6:
                    mouth = "grin"
                elif level > 0.75:
                    mouth = "aa"
                else:
                    mouth = "o" if (f // 2) % 3 == 0 else "aa"
                    if level < 0.45:
                        mouth = "o"
            elif mood == "happy" and talking_seg:
                mouth = "smile"
            # blink (never on the happy ^^ eyes)
            if eyes == "open" and ((ft - (1.3 if who == "radha" else 2.4)) % (3.4 if who == "radha" else 3.9)) < 0.13 and ft > 1.0:
                eyes = "closed"
            arms = (s.get("arms") or {}).get(who) or ("wave" if (mood == "happy" and talking_seg and False) else "down")
            tears = (s.get("tears") or {}).get(who, False)
            prop = (s.get("prop") or {}).get(who, "")
            st = (eyes, brows, mouth, arms, bool(tears), prop)
            if st != last:
                keys[who].append([round(ft, 3), *st])
                last = st

    nods = [[s["start"], round(s["end"] - s["start"], 3), s["who"]] for s in segs if s["who"] != "none"]

    caps = []
    for i, s in enumerate(segs):
        if not s.get("caption"):
            continue
        cs = max(0.05, round(s["start"] - 0.03, 3))
        ce = round(min(total, s["end"] + 0.15), 3)
        caps.append(f'      <div id="cap-{i + 1}" class="clip cap cap-{s["who"]}" data-start="{cs}" data-duration="{round(ce - cs, 3)}" '
                    f'data-track-index="5"><span>{s["caption"]}</span></div>')
    extra = ""
    if spec.get("top_caption"):
        extra += (f'      <div id="topcap" class="clip" data-start="0" data-duration="{total}" data-track-index="9">'
                  f'<span>{spec["top_caption"]}</span></div>\n')
    if spec.get("bottom_caption"):
        extra += (f'      <div id="botcap" class="clip" data-start="0" data-duration="{total}" data-track-index="10">'
                  f'<span>{spec["bottom_caption"]}</span></div>\n')

    import scenes
    base_scene = spec.get("scene", "meadow")
    scene_names = list(dict.fromkeys([s.get("scene", base_scene) for s in segs]))
    scene_html, scene_clips = [], []
    for sn in scene_names:
        th = scenes.THEMES[sn]
        scene_html.append(f'<div id="sc-{sn}" class="scene" style="background:{th["sky"]}">{th["back"]}{th["mid"]}</div>')
        scene_html.append(f'<div id="scf-{sn}" class="scenef">{th["front"]}</div>')
    seg_scenes = [{"start": s["start"], "scene": s.get("scene", base_scene)} for s in segs]

    def props(p: str) -> str:
        return (f'<g id="{p}-prop-phone" opacity="0"><rect x="152" y="452" width="96" height="46" rx="12" fill="#1c1c24" stroke="#555" stroke-width="3"/>'
                f'<rect x="162" y="460" width="76" height="30" rx="6" fill="#3fa9ff"/><circle cx="164" cy="475" r="5" fill="#ff5a5a"/><circle cx="238" cy="470" r="4" fill="#ffd94d"/>'
                f'<circle cx="238" cy="482" r="4" fill="#6fe07a"/></g>'
                f'<g id="{p}-prop-money" opacity="0"><rect x="160" y="430" width="80" height="40" rx="5" fill="#5fbf6a" stroke="#2d7a38" stroke-width="3" transform="rotate(-8 200 450)"/>'
                f'<circle cx="200" cy="450" r="11" fill="#c8f0c8" transform="rotate(-8 200 450)"/></g>'
                f'<g id="{p}-prop-bag" opacity="0"><path d="M150 470 L250 470 L240 560 L160 560 Z" fill="#e0b070" stroke="#a87830" stroke-width="3"/>'
                f'<circle cx="180" cy="458" r="14" fill="#4aa84a"/><circle cx="212" cy="452" r="14" fill="#e8582a"/><circle cx="236" cy="462" r="12" fill="#6fcf6f"/></g>')
    krishna = (HERE / "characters" / "krishna_full.svg").read_text().replace("</svg>", props("kf") + "</svg>")
    radha = (HERE / "characters" / "radha_full.svg").read_text().replace("</svg>", props("rf") + "</svg>")
    moves = spec.get("moves", [])
    data = {"fx": spec.get("fx", []), "moves": moves, "total": total, "keys": keys, "placed": placed, "nods": nods, "scenes": seg_scenes, "snames": scene_names,
            "shots": shots, "segs": [[s["start"], s["end"], s["who"]] for s in segs]}
    html = TEMPLATE.format(total=total, watermark=spec.get("watermark", "Made By Sagar Mishra"), burst_text=spec.get("burst_text", "THAAP!"),
                           scenes="\n".join(h for h in scene_html if 'class="scene"' in h),
                           fronts="\n".join(h for h in scene_html if 'class="scenef"' in h),
                           krishna=krishna, radha=radha, captions="\n".join(caps), extra=extra,
                           data=json.dumps(data))
    (proj / "index.html").write_text(html)
    print(f"built {proj / 'index.html'} duration={total}s segments={len(segs)} shots={shots}")


TEMPLATE = """<!doctype html>
<html lang="hi" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #8fd6ff; }}
      #burst {{ position: absolute; width: 300px; height: 300px; margin: -150px 0 0 -150px; opacity: 0; z-index: 30; pointer-events: none; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Poppins", sans-serif; }}
      #world {{ position: absolute; inset: 0; }}
      .scene, .scenef {{ position: absolute; inset: 0; opacity: 0; }}
      .scenef {{ z-index: 5; pointer-events: none; }}
      .bg-svg {{ position: absolute; left: 0; width: 1080px; }}
      #char-radha, #char-krishna {{ position: absolute; z-index: 3; filter: drop-shadow(0 14px 14px rgba(0,0,0,0.30)); }}
      #char-radha svg, #char-krishna svg {{ width: 100%; height: 100%; overflow: visible; display: block; }}
      .cap {{ position: absolute; left: 0; top: 1585px; width: 1080px; padding: 0 90px; text-align: center; z-index: 30; }}
      .cap span {{ display: inline-block; background: #ffffff; color: #141414; font-weight: 700; font-size: 52px;
        line-height: 1.25; padding: 16px 32px; border-radius: 26px; border: 5px solid #141414; box-shadow: 0 8px 0 rgba(0,0,0,0.18); }}
      .cap-krishna span {{ background: #dbe9ff; border-color: #2a4a8c; }}
      .cap-radha span {{ background: #ffe3ef; border-color: #a02f5c; }}
      .cap-none span, .cap-both span {{ background: #fff6c8; border-color: #8a6a1a; }}
      #topcap {{ position: absolute; left: 0; top: 262px; width: 1080px; padding: 0 56px; text-align: center; z-index: 30; }}
      #topcap span {{ display: inline-block; font-weight: 800; font-size: 56px; line-height: 1.22; letter-spacing: 0.01em; color: #ffffff;
        padding: 22px 38px 24px; border-radius: 34px;
        background: linear-gradient(135deg, rgba(20,16,40,0.82), rgba(60,24,70,0.78));
        border: 3px solid rgba(255, 214, 102, 0.9); box-shadow: 0 10px 30px rgba(0,0,0,0.35), inset 0 0 0 2px rgba(255,255,255,0.08);
        text-shadow: 0 3px 8px rgba(0,0,0,0.55); }}
      #topcap b {{ color: #ffd666; font-weight: 800; }}
      #watermark {{ position: absolute; left: 34px; top: 176px; z-index: 60; }}
      #watermark span {{ display: inline-block; font-weight: 700; font-size: 27px; letter-spacing: 0.06em; color: #ffffff;
        background: linear-gradient(135deg, rgba(20,16,40,0.55), rgba(60,24,70,0.5)); border: 2px solid rgba(255,214,102,0.7);
        padding: 7px 20px; border-radius: 40px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="scene" class="clip" data-start="0" data-duration="{total}" data-track-index="0" data-layout-allow-overlap>
        <div id="world">
{scenes}
          <div id="char-radha">{radha}</div>
          <div id="char-krishna">{krishna}</div>
{fronts}
        </div>
      </div>
      <div id="captions" class="clip" data-start="0" data-duration="{total}" data-track-index="2" data-layout-allow-overlap>
{captions}
      </div>
      <svg id="burst" viewBox="-150 -150 300 300"><polygon fill="#ffd93d" stroke="#ff7a1a" stroke-width="9" points="0,-140 30,-80 90,-105 70,-45 135,-30 80,10 120,70 55,55 40,125 0,75 -40,125 -55,55 -120,70 -80,10 -135,-30 -70,-45 -90,-105 -30,-80"/><text x="0" y="14" text-anchor="middle" font-size="64" font-weight="900" fill="#d11a1a" stroke="#fff" stroke-width="3" font-family="Poppins,sans-serif">{burst_text}</text></svg>
      <div id="watermark" class="clip" data-start="0" data-duration="{total}" data-track-index="8"><span>{watermark}</span></div>
{extra}
      <audio id="vo" class="clip" src="assets/audio/clip.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      const D = {data};
      const tl = gsap.timeline({{ paused: true }});
      const P = {{ radha: "rf", krishna: "kf" }};
      const SEL = {{ radha: "#char-radha", krishna: "#char-krishna" }};
      const EYES = ["open", "closed", "happy", "half", "sad", "wide"], BROWS = ["neutral", "up", "sad", "angry"],
        MOUTH = ["smile", "flat", "aa", "o", "grin", "frown"], ARMS = ["down", "pray", "wave"];
      for (const who of ["radha", "krishna"]) {{
        const p = P[who];
        for (const [t, eyes, brows, mouth, arms, tears, prop] of D.keys[who]) {{
          for (const e of EYES) tl.set(`#${{p}}-eyes-${{e}}`, {{ opacity: e === eyes ? 1 : 0 }}, t);
          for (const b of BROWS) if (b !== "neutral") tl.set(`#${{p}}-brows-${{b}}`, {{ opacity: b === brows ? 1 : 0 }}, t);
          for (const m of MOUTH) tl.set(`#${{p}}-mouth-${{m}}`, {{ opacity: m === mouth ? 1 : 0 }}, t);
          for (const a of ARMS) tl.set(`#${{p}}-arms-${{a}}`, {{ opacity: a === arms ? 1 : 0 }}, t);
          tl.set(`#${{p}}-tears`, {{ opacity: tears ? 1 : 0 }}, t);
          for (const pr of ["phone", "money", "bag"]) tl.set(`#${{p}}-prop-${{pr}}`, {{ opacity: pr === prop ? 1 : 0 }}, t);
        }}
        // placement: cut between shots (no camera zoom), small pop when a character appears
        let wasShown = false;
        for (const [t, l, tp, w, h, show] of D.placed[who]) {{
          tl.set(SEL[who], {{ left: l, top: tp, width: w, height: h, opacity: show ? 1 : 0 }}, t);
          if (show) tl.fromTo(SEL[who], {{ scale: 0.93, transformOrigin: "50% 100%" }}, {{ scale: 1, duration: 0.22, ease: "back.out(2)" }}, t);
          wasShown = show;
        }}
        // idle breathing
        const per = who === "radha" ? 2.6 : 3.1;
        tl.fromTo(`#${{p}}-body`, {{ scaleY: 1 }}, {{ scaleY: 1.012, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: Math.floor(D.total / per) * 2, transformOrigin: "50% 100%" }}, 0);
      }}
      // head nods / small sway while a character speaks
      for (const [s, d, who] of D.nods) {{
        for (const w of who === "both" ? ["radha", "krishna"] : [who]) {{
          const head = `#${{P[w]}}-head`;
          let t = s, dir = w === "radha" ? 1 : -1, i = 0;
          while (t + 0.36 < s + d) {{
            tl.to(head, {{ rotation: dir * (i % 2 ? 1.6 : 3.2), y: i % 2 ? 0 : -5, duration: 0.36, ease: "sine.inOut", svgOrigin: "200 380" }}, t);
            t += 0.36; dir *= -1; i++;
          }}
          tl.to(head, {{ rotation: 0, y: 0, duration: 0.25, ease: "sine.out", svgOrigin: "200 380" }}, s + d);
        }}
      }}
      // walk-outs: slide out of frame with a little walking bob
      for (const m of D.moves) {{
        tl.to(SEL[m.who], {{ x: m.dx, duration: m.dur, ease: "power1.in" }}, m.at);
        tl.to(SEL[m.who], {{ y: -18, duration: 0.22, ease: "sine.inOut", yoyo: true, repeat: Math.floor(m.dur / 0.22) - 1 }}, m.at);
        if (!m.hold) tl.set(SEL[m.who], {{ x: 0, y: 0 }}, m.at + m.dur + 0.01);
        if (m.hold) {{ tl.set(SEL[m.who], {{ y: 0 }}, m.at + m.dur + 0.01); if (m.back) tl.to(SEL[m.who], {{ x: 0, duration: 0.4, ease: "power2.out" }}, m.back); }}
      }}
      // action fx (Sagar 8 Dec): lunge/recoil/shake/jump/spin + impact burst
      for (const f of D.fx) {{
        const el = f.who ? SEL[f.who] : null, d = f.dur || 0.4, dx = f.dx || 0;
        if (f.type === "lunge") {{
          tl.to(el, {{ x: dx, rotation: dx > 0 ? 7 : -7, duration: d * 0.45, ease: "power3.in", transformOrigin: "50% 100%" }}, f.at);
          tl.to(el, {{ x: 0, rotation: 0, duration: d * 0.55, ease: "power2.out" }}, f.at + d * 0.45);
        }} else if (f.type === "recoil") {{
          tl.to(el, {{ x: dx, rotation: dx > 0 ? 12 : -12, duration: 0.14, ease: "power4.out", transformOrigin: "50% 100%" }}, f.at);
          tl.to(el, {{ x: 0, rotation: 0, duration: d, ease: "elastic.out(1,0.5)" }}, f.at + 0.14);
        }} else if (f.type === "shake") {{
          tl.to(el, {{ x: 14, duration: 0.05, yoyo: true, repeat: Math.floor(d / 0.05), ease: "none" }}, f.at);
          tl.set(el, {{ x: 0 }}, f.at + d + 0.06);
        }} else if (f.type === "jump") {{
          tl.to(el, {{ y: -70, duration: d / 2, ease: "power2.out", yoyo: true, repeat: 1 }}, f.at);
        }} else if (f.type === "burst") {{
          const b = document.getElementById("burst");
          tl.set(b, {{ left: f.x, top: f.y, opacity: 1, scale: 0.3, rotation: -8 }}, f.at);
          tl.to(b, {{ scale: 1.15, rotation: 6, duration: 0.18, ease: "back.out(3)" }}, f.at);
          tl.to(b, {{ opacity: 0, duration: 0.2 }}, f.at + d);
        }}
      }}
      // waving arm
      for (const who of ["radha", "krishna"]) {{
        const p = P[who];
        tl.to(`#${{p}}-wavearm`, {{ rotation: 14, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: Math.floor(D.total / 0.3), svgOrigin: who === "radha" ? "260 450" : "268 440" }}, 0);
      }}
      // scenes (cut with the shot, slow drift)
      D.scenes.forEach((s, i) => {{
        const end = i + 1 < D.scenes.length ? D.scenes[i + 1].start : D.total;
        for (const n of D.snames) {{
          tl.set(`#sc-${{n}}`, {{ opacity: n === s.scene ? 1 : 0 }}, s.start);
          tl.set(`#scf-${{n}}`, {{ opacity: n === s.scene ? 1 : 0 }}, s.start);
        }}
        tl.fromTo(`#sc-${{s.scene}}`, {{ scale: 1.0, transformOrigin: "50% 60%" }}, {{ scale: 1.05, duration: end - s.start, ease: "none" }}, s.start);
      }});
      tl.fromTo("#clouds", {{ x: 0 }}, {{ x: 50, duration: D.total, ease: "none" }}, 0);
      document.querySelectorAll(".cap").forEach((el) => {{
        const s = parseFloat(el.dataset.start);
        tl.fromTo(el.querySelector("span"), {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2.2)" }}, s);
      }});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]).resolve())
