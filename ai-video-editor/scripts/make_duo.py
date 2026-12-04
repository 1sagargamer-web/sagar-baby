"""Build a Krishna ji + Radha ji full-body cartoon Short (HyperFrames project) from a reel's own audio.

New style (Sagar, 5 Dec 2026): the reel he sends has a boy and a girl. We redo it with Krishna ji (boy) and Radha ji
(girl), FULL body, FULL background, and the reel's ORIGINAL audio (voice + song, unchanged). When the girl speaks the
camera goes to Radha ji's face, when the boy speaks to Krishna ji's face, when both speak it shows both.

Usage:
    python3 scripts/make_duo.py projects/<name>/duo.json

duo.json:
{
  "title": "radha-krishna-test",
  "source": "/path/to/reel.mp4",       # audio is taken from here (any video/audio file)
  "start": 0, "end": 40,                # window of the source in seconds (<= 59 for a Short)
  "scene": "vrindavan",                 # scenes.THEMES name
  "top_caption": "Optional line on top",
  "watermark": "Made By Sagar Mishra",
  "segments": [                         # times in seconds from the START OF THE WINDOW
    {"start": 0.0, "end": 3.2, "who": "radha", "caption": "Kanha, kahan the tum?", "shot": "wide|mid|close"},
    {"start": 3.4, "end": 6.0, "who": "krishna", "caption": "Yahin hu Radhe!"},
    {"start": 6.2, "end": 8.0, "who": "both", "caption": "Haha!"},
    {"start": 8.0, "end": 12.0, "who": "none", "caption": "..."}     # narrator / song: nobody's mouth moves
  ]
}
Draft segments (speech boundaries, guessed boy/girl by voice pitch, Devanagari text) come from
`python3 scripts/duo_analyze.py <source> <out.json> --start S --end E`; then fix `who` and write Roman Hinglish captions.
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

# character placement (world pixels, 1080x1920 canvas). SVG viewBox 400x760 drawn at 500x950.
CH_TOP, CH_W, CH_H = 740, 500, 950
POS = {"radha": 40, "krishna": 540}  # left edge
SC = CH_W / 400


def head_xy(who: str) -> tuple[float, float]:
    return POS[who] + 200 * SC, CH_TOP + 275 * SC


def body_xy(who: str) -> tuple[float, float]:
    return POS[who] + 200 * SC, CH_TOP + 520 * SC


def mouth_env(wav: Path, total: float) -> list[int]:
    """1 where the audio is loud enough to move a mouth, per frame."""
    data, rate = sf.read(str(wav))
    if data.ndim > 1:
        data = data.mean(axis=1)
    hop = rate // FPS
    n = int(total * FPS) + 2
    rms = np.array([np.sqrt(np.mean(data[i * hop:(i + 1) * hop] ** 2)) if (i + 1) * hop <= len(data) else 0.0
                    for i in range(n)])
    ref = np.percentile(rms[rms > 0], 85) if (rms > 0).any() else 1.0
    on = (rms > 0.30 * ref).astype(int)
    # a mouth flap needs to close between syllables: force a close after 4 open frames in a row
    run = 0
    for i in range(n):
        run = run + 1 if on[i] else 0
        if run > 4:
            on[i] = 0
            run = 0
    return on.tolist()


def build(spec_path: Path) -> None:
    proj = spec_path.parent
    spec = json.loads(spec_path.read_text())
    audio_dir = proj / "assets" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    if spec.get("left") == "krishna":  # the boy is on the left in the source reel
        POS["krishna"], POS["radha"] = 40, 540
    start, end = float(spec.get("start", 0)), float(spec["end"])
    clip = audio_dir / "clip.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(end - start), "-i", spec["source"],
                    "-vn", "-af", "loudnorm=I=-14:TP=-1.5", "-ac", "2", "-ar", "48000", str(clip)], check=True, timeout=300)
    total = round(end - start, 2)
    segs = spec["segments"]
    env = mouth_env(clip, total)
    nframes = int(total * FPS) + 1

    # ---- face keyframes per character ------------------------------------------------------
    keys = {"radha": [], "krishna": []}
    for who in keys:
        last = None
        off, period = (1.3, 3.4) if who == "radha" else (2.4, 3.9)
        for f in range(nframes):
            ft = f / FPS
            seg = next((s for s in segs if s["start"] <= ft < s["end"]), None)
            talking = bool(seg and seg["who"] in (who, "both") and f < len(env) and env[f])
            eyes = "open"
            if seg and seg.get("mood", {}).get(who) == "half":
                eyes = "half"
            if eyes == "open" and ft > off and ((ft - off) % period) < 0.13:
                eyes = "closed"
            st = (eyes, "open" if talking else "closed")
            if st != last:
                keys[who].append([round(ft, 3), *st])
                last = st

    # ---- camera shots ----------------------------------------------------------------------
    cycle = ["wide", "close", "mid", "close", "wide", "mid"]
    shots, n = [], 0
    for s in segs:
        who = s["who"]
        kind = s.get("shot")
        if not kind:
            kind = "wide" if who in ("both", "none") else cycle[n % len(cycle)]
            n += 1 if who in ("radha", "krishna") else 0
        if who in ("both", "none"):
            kind = "wide"
        who_t = who if who in ("radha", "krishna") else "radha"
        hx, hy = head_xy(who_t)
        bx, by = body_xy(who_t)
        def clamp(sc, ox, oy, cx, cy, fx, fy):
            # keep the scene edges off-screen: translation limits for scale sc about (ox, oy)
            tx = min(max(fx - cx, -(1080 - ox) * (sc - 1)), ox * (sc - 1))
            ty = min(max(fy - cy, -(1920 - oy) * (sc - 1)), oy * (sc - 1))
            return {"s": sc, "ox": ox, "oy": oy, "x": tx, "y": ty}
        if kind == "close":
            tgt = clamp(2.0, hx, hy, hx, hy, 540, 1030)
        elif kind == "mid":
            tgt = clamp(1.55, bx, by - 100, bx, by - 100, 540, 1100)
        else:
            tgt = {"s": 1.0, "ox": 540, "oy": 1200, "x": 0, "y": 0}
        shots.append({"t": round(max(0.0, s["start"] - 0.05), 3), **tgt})

    nods = [[s["start"], round(s["end"] - s["start"], 3), s["who"]] for s in segs if s["who"] != "none"]

    caps = []
    for i, s in enumerate(segs):
        if not s.get("caption"):
            continue
        cs = max(0.05, round(s["start"] - 0.05, 3))
        ce = round(min(total, s["end"] + 0.25), 3)
        caps.append(f'        <div id="cap-{i + 1}" class="clip cap cap-{s["who"]}" data-start="{cs}" data-duration="{round(ce - cs, 3)}" '
                    f'data-track-index="5"><span>{s["caption"]}</span></div>')
    topcap = spec.get("top_caption")
    topcap_block = ""
    if topcap:
        topcap_block = (f'      <div id="topcap" class="clip" data-start="0" data-duration="{total}" data-track-index="9">'
                        f'<span>{topcap}</span></div>')

    bottom = spec.get("bottom_caption")
    if bottom:
        topcap_block += (f'\n      <div id="botcap" class="clip" data-start="0" data-duration="{total}" data-track-index="10">'
                         f'<span>{bottom}</span></div>')
    import scenes
    theme = scenes.THEMES[scenes.pick(spec.get("scene"), spec.get("title", proj.name))]
    krishna = (HERE / "characters" / "krishna_full.svg").read_text()
    radha = (HERE / "characters" / "radha_full.svg").read_text()
    data = {"total": total, "keys": keys, "shots": shots, "nods": nods}
    html = TEMPLATE.format(
        sky_css=theme["sky"], scene_back=theme["back"], scene_mid=theme["mid"], scene_front=theme["front"],
        total=total, watermark=spec.get("watermark", "Made By Sagar Mishra"),
        scene_over=theme.get("over", ""), cap_top=440 if topcap else 330, shade=theme.get("shade", 0),
        krishna=krishna, radha=radha, captions="\n".join(caps), extra_blocks=topcap_block,
        audio=f'      <audio id="vo" class="clip" src="assets/audio/clip.wav" data-start="0" data-duration="{total}" '
              f'data-track-index="3" data-volume="1"></audio>',
        data=json.dumps(data), top=CH_TOP, w=CH_W, h=CH_H, lx=POS["radha"], rx=POS["krishna"],
    )
    (proj / "index.html").write_text(html)
    print(f"built {proj / 'index.html'}  duration={total}s  segments={len(segs)}")


TEMPLATE = """<!doctype html>
<html lang="hi" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #8fd6ff; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Poppins", sans-serif; }}
      #world {{ position: absolute; inset: 0; transform-origin: 540px 1200px; }}
      #sky {{ position: absolute; inset: 0; background: {sky_css}; }}
      .bg-svg {{ position: absolute; left: 0; width: 1080px; }}
      #char-radha, #char-krishna {{ position: absolute; top: {top}px; width: {w}px; height: {h}px; }}
      #char-radha {{ left: {lx}px; }} #char-krishna {{ left: {rx}px; }}
      #char-radha svg, #char-krishna svg {{ width: 100%; height: 100%; overflow: visible; }}
      .cap {{ position: absolute; left: 0; top: {cap_top}px; width: 1080px; padding: 0 100px; text-align: center; z-index: 30; }}
      .cap span {{
        display: inline-block; background: #ffffff; color: #141414; font-weight: 700; font-size: 54px;
        line-height: 1.25; padding: 22px 34px; border-radius: 26px; border: 5px solid #141414;
        box-shadow: 0 8px 0 rgba(0,0,0,0.18);
      }}
      .cap-krishna span {{ background: #dbe9ff; border-color: #2a4a8c; }}
      .cap-radha span {{ background: #ffe3ef; border-color: #a02f5c; }}
      .cap-none span, .cap-both span {{ background: #fff6c8; border-color: #8a6a1a; }}
      #topcap {{ position: absolute; left: 0; top: 252px; width: 1080px; text-align: center; z-index: 30; }}
      #topcap span {{ display: inline-block; font-weight: 800; font-size: 40px; color: #ffffff; background: rgba(15, 15, 25, 0.62);
        padding: 8px 26px; border-radius: 16px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
      #botcap {{ position: absolute; left: 0; top: 1590px; width: 1080px; text-align: center; z-index: 30; }}
      #botcap span {{ display: inline-block; font-weight: 800; font-size: 46px; color: #ffffff; background: rgba(15,15,25,0.62);
        padding: 8px 28px; border-radius: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
      #shade {{ position: absolute; inset: -400px; background: rgba(8,10,40,{shade}); pointer-events: none; }}
      #watermark {{ position: absolute; left: 0; top: 196px; width: 1080px; text-align: center; z-index: 60; }}
      #watermark span {{
        display: inline-block; font-weight: 700; font-size: 32px; letter-spacing: 0.04em; color: #ffffff;
        background: rgba(20, 20, 30, 0.38); padding: 8px 24px; border-radius: 40px;
        text-shadow: 0 2px 4px rgba(0,0,0,0.45);
      }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="scene" class="clip" data-start="0" data-duration="{total}" data-track-index="0" data-layout-allow-overlap>
        <div id="world">
          <div id="sky"></div>
          {scene_back}
          {scene_mid}
          {scene_front}
          <div id="char-radha">{radha}</div>
          <div id="char-krishna">{krishna}</div>
          {scene_over}
          <div id="shade"></div>
        </div>
      </div>
      <div id="captions" class="clip" data-start="0" data-duration="{total}" data-track-index="2" data-layout-allow-overlap>
{captions}
      </div>
      <div id="watermark" class="clip" data-start="0" data-duration="{total}" data-track-index="8"><span>{watermark}</span></div>
{extra_blocks}
{audio}
    </div>
    <script>
      const D = {data};
      const tl = gsap.timeline({{ paused: true }});
      const P = {{ radha: "rf", krishna: "kf" }};
      for (const who of ["radha", "krishna"]) {{
        const p = P[who];
        for (const [t, eyes, mouth] of D.keys[who]) {{
          for (const e of ["open", "closed", "half"]) tl.set(`#${{p}}-eyes-${{e}}`, {{ opacity: e === eyes ? 1 : 0 }}, t);
          for (const m of ["closed", "open"]) tl.set(`#${{p}}-mouth-${{m}}`, {{ opacity: m === mouth ? 1 : 0 }}, t);
        }}
      }}
      // idle breathing
      const breath = (sel, amt, per, delay) => {{
        const n = Math.max(1, Math.floor((D.total - delay) / per));
        tl.fromTo(sel, {{ scaleY: 1 }}, {{ scaleY: amt, duration: per / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1,
          transformOrigin: "50% 100%" }}, delay);
      }};
      breath("#rf-body", 1.012, 2.6, 0); breath("#kf-body", 1.01, 3.1, 0.4);
      // head nods / sways while a character speaks
      for (const [s, d, who] of D.nods) {{
        const whos = who === "both" ? ["radha", "krishna"] : [who];
        for (const w of whos) {{
          const head = `#${{P[w]}}-head`;
          let t = s, dir = w === "radha" ? 1 : -1, i = 0;
          while (t + 0.36 < s + d) {{
            tl.to(head, {{ rotation: dir * (i % 2 ? 1.6 : 3.4), y: i % 2 ? 0 : -5, duration: 0.36, ease: "sine.inOut",
              svgOrigin: "200 380" }}, t);
            t += 0.36; dir *= -1; i++;
          }}
          tl.to(head, {{ rotation: 0, y: 0, duration: 0.25, ease: "sine.out", svgOrigin: "200 380" }}, s + d);
        }}
      }}
      // clouds drift
      tl.fromTo("#clouds", {{ x: 0 }}, {{ x: 60, duration: D.total, ease: "none" }}, 0);
      // camera shots
      D.shots.forEach((c, i) => {{
        const vars = {{ scale: c.s, x: c.x, y: c.y, transformOrigin: `${{c.ox}}px ${{c.oy}}px`, duration: i === 0 ? 0.01 : 0.45,
          ease: "power2.inOut" }};
        tl.to("#world", vars, c.t);
      }});
      // captions pop in
      document.querySelectorAll(".cap").forEach((el) => {{
        const s = parseFloat(el.dataset.start);
        tl.fromTo(el.querySelector("span"), {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22,
          ease: "back.out(2.2)" }}, s);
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
