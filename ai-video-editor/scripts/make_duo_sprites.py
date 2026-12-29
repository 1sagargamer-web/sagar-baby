"""Duo reel built from the CHARACTER SHEET (cut-outs of Nishita's Radha ji + Krishna ji, with her permission) and
her old forest/meadow/sky backgrounds, animated by us, with the reel's ORIGINAL audio (voice + song).

Assets (private repo, not in git): /home/user/sagar-private/duo_lib/chars/*.png  and  .../bg/*.jpg
(made by scripts/matte.py + scripts/unmark.py from duo_lib/radha-krishna-source.mp4; see duo_shots_tags.md)

Usage: python3 scripts/make_duo_sprites.py projects/<name>/duo3.json
duo3.json:
{ "title": "...", "source": "<reel with the audio>", "start": 0, "end": 30,
  "top_caption": "...", "bottom_caption": "...", "watermark": "Made By Sagar Mishra",
  "segments": [ {"start": 0.0, "who": "none|radha|krishna|both", "pose": "R_close", "bg": "meadow", "caption": "Hinglish"} ] }
Each segment lasts until the next one starts. Poses: K_close K_mid K_full K_smug R_close R_sad R_mid B (both).
Backgrounds: meadow path sky pond.   Rules: boy speaks -> a K_ pose, girl speaks -> an R_ pose, both -> B.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent.parent
LIB = Path("/home/user/sagar-private/duo_lib")
FPS = 30

POSES = {
    "K_close": {"neutral": "K_close_neutral", "blink": "K_close_blink", "talk": ["K_close_talk", "K_close_talk2", "K_close_smile"], "w": 1000},
    "K_mid": {"neutral": "K_mid_neutral", "blink": "K_mid_blink", "talk": ["K_mid_talk", "K_mid_o", "K_mid_talk2"], "h": 900},
    "K_full": {"neutral": "K_full_neutral", "blink": None, "talk": ["K_full_talk", "K_full_talk2", "K_full_smile"], "h": 900},
    "K_smug": {"neutral": "K_smug_smile", "blink": None, "talk": ["K_smug_half", "K_smug_smile"], "h": 900},
    "R_close": {"neutral": "R_close_neutral", "blink": None, "talk": ["R_close_talk", "R_close_talk2", "R_close_smile"], "w": 1000},
    "R_sad": {"neutral": "R_sad_a", "blink": None, "talk": ["R_sad_talk", "R_sad_talk2", "R_sad_a"], "w": 900},
    "R_mid": {"neutral": "R_mid_neutral", "blink": "R_mid_blink", "talk": ["R_mid_talk", "R_mid_talk2", "R_mid_smile"], "h": 900},
    "B": {"neutral": "B_walk_a", "blink": "B_walk_b", "talk": ["B_walk_c", "B_walk_a"], "w": 1000},
}
BOTTOM = 1480  # sprite bottoms sit here


def env_frames(wav: Path, total: float) -> list[int]:
    data, rate = sf.read(str(wav))
    if data.ndim > 1:
        data = data.mean(axis=1)
    hop = rate // FPS
    n = int(total * FPS) + 2
    rms = np.array([np.sqrt(np.mean(data[i * hop:(i + 1) * hop] ** 2)) if (i + 1) * hop <= len(data) else 0.0 for i in range(n)])
    ref = np.percentile(rms[rms > 0], 85) if (rms > 0).any() else 1.0
    on = (rms > 0.30 * ref).astype(int)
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
    adir, sdir = proj / "assets" / "audio", proj / "assets" / "sprites"
    for d in (adir, sdir):
        d.mkdir(parents=True, exist_ok=True)
    start, end = float(spec.get("start", 0)), float(spec["end"])
    total = round(end - start, 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(total), "-i", spec["source"], "-vn",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-ac", "2", "-ar", "48000", str(adir / "clip.wav")], check=True, timeout=300)
    env = env_frames(adir / "clip.wav", total)
    segs = spec["segments"]
    for i, s in enumerate(segs):
        s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else total

    from PIL import Image
    blocks, data_segs, caps, bgs = [], [], [], []
    used = set()
    for i, s in enumerate(segs):
        pose = POSES[s["pose"]]
        names = [pose["neutral"], *( [pose["blink"]] if pose.get("blink") else []), *pose["talk"]]
        imgs = {}
        for n in dict.fromkeys(names):
            src = LIB / "chars" / f"{n}.png"
            shutil.copyfile(src, sdir / f"{n}.png")
            imgs[n] = Image.open(src).size
        # one size for the whole pose, from the neutral sprite
        nw, nh = imgs[pose["neutral"]]
        sc = pose["w"] / nw if "w" in pose else pose["h"] / nh
        W, H = round(nw * sc), round(nh * sc)
        left = round(540 - W / 2)
        top = BOTTOM - H
        tags = "".join(
            f'<img id="sp{i}-{n}" src="assets/sprites/{n}.png" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;opacity:{1 if n == pose["neutral"] else 0}">'
            for n in imgs)
        dur = round(s["end"] - s["start"], 3)
        blocks.append(f'      <div id="seg{i}" class="clip spr" data-start="{s["start"]}" data-duration="{dur}" data-track-index="2" data-layout-allow-overlap '
                      f'style="left:{left}px;top:{top}px;width:{W}px;height:{H}px">{tags}</div>')
        # states per frame
        talk_names = pose["talk"]
        keys, last, tcount, tflip = [], None, 0, 0
        for f in range(int(s["start"] * FPS), int(s["end"] * FPS)):
            ft = f / FPS
            talking = s["who"] != "none" and f < len(env) and env[f]
            if talking:
                if last is None or last[1] == "idle":
                    tflip += 1
                cur = talk_names[tflip % len(talk_names)]
                state = ("talk", cur)
            else:
                blink = pose.get("blink") and ((ft - 1.0 - 0.7 * i) % 3.4) < 0.13 and ft > 1.0
                state = ("idle", pose["blink"] if blink else pose["neutral"])
            if state != last:
                keys.append([round(ft, 3), state[1]])
                last = state
        data_segs.append({"i": i, "start": s["start"], "dur": dur, "who": s["who"], "keys": keys, "names": list(imgs)})
        bg = s.get("bg", "meadow")
        shutil.copyfile(LIB / "bg" / f"{bg}.jpg", sdir / f"bg-{bg}.jpg")
        bgs.append(f'      <div id="bg{i}" class="clip bgp" data-start="{s["start"]}" data-duration="{dur}" data-track-index="0" data-layout-allow-overlap>'
                   f'<img src="assets/sprites/bg-{bg}.jpg"></div>')
        if s.get("caption"):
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
    html = TEMPLATE.format(total=total, watermark=spec.get("watermark", "Made By Sagar Mishra"), bgs="\n".join(bgs),
                           sprites="\n".join(blocks), captions="\n".join(caps), extra=extra,
                           data=json.dumps({"total": total, "segs": data_segs}))
    (proj / "index.html").write_text(html)
    print(f"built {proj / 'index.html'} duration={total}s segments={len(segs)}")


TEMPLATE = """<!doctype html>
<html lang="hi" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: "Poppins", sans-serif; }}
      .bgp {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }}
      .bgp img {{ width: 1080px; height: 1920px; display: block; transform-origin: 50% 70%; }}
      .spr {{ position: absolute; filter: drop-shadow(0 16px 16px rgba(0,0,0,0.35)); transform-origin: 50% 100%; }}
      .cap {{ position: absolute; left: 0; top: 1500px; width: 1080px; padding: 0 90px; text-align: center; z-index: 30; }}
      .cap span {{ display: inline-block; background: #ffffff; color: #141414; font-weight: 700; font-size: 52px;
        line-height: 1.25; padding: 16px 32px; border-radius: 26px; border: 5px solid #141414; box-shadow: 0 8px 0 rgba(0,0,0,0.18); }}
      .cap-krishna span {{ background: #dbe9ff; border-color: #2a4a8c; }}
      .cap-radha span {{ background: #ffe3ef; border-color: #a02f5c; }}
      .cap-none span, .cap-both span {{ background: #fff6c8; border-color: #8a6a1a; }}
      #topcap {{ position: absolute; left: 0; top: 250px; width: 1080px; padding: 0 70px; text-align: center; z-index: 30; }}
      #topcap span {{ display: inline-block; font-weight: 800; font-size: 46px; line-height: 1.25; color: #ffffff;
        background: rgba(15, 15, 25, 0.66); padding: 10px 28px; border-radius: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
      #botcap {{ position: absolute; left: 0; top: 1420px; width: 1080px; text-align: center; z-index: 29; }}
      #botcap span {{ display: inline-block; font-weight: 800; font-size: 44px; color: #ffffff; background: rgba(15,15,25,0.66);
        padding: 6px 26px; border-radius: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
      #watermark {{ position: absolute; left: 0; top: 196px; width: 1080px; text-align: center; z-index: 60; }}
      #watermark span {{ display: inline-block; font-weight: 700; font-size: 32px; letter-spacing: 0.04em; color: #ffffff;
        background: rgba(20, 20, 30, 0.38); padding: 8px 24px; border-radius: 40px; text-shadow: 0 2px 4px rgba(0,0,0,0.45); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{bgs}
{sprites}
{captions}
      <div id="watermark" class="clip" data-start="0" data-duration="{total}" data-track-index="8"><span>{watermark}</span></div>
{extra}
      <audio id="vo" class="clip" src="assets/audio/clip.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      const D = {data};
      const tl = gsap.timeline({{ paused: true }});
      for (const s of D.segs) {{
        // expression swaps (mouth, blink)
        for (const [t, name] of s.keys) for (const n of s.names) tl.set(`#sp${{s.i}}-${{n}}`, {{ opacity: n === name ? 1 : 0 }}, t);
        // pop in, breathing, sway while speaking
        tl.fromTo(`#seg${{s.i}}`, {{ scale: 0.86, y: 40, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.3, ease: "back.out(1.7)" }}, s.start);
        if (s.who !== "none") {{
          let t = s.start + 0.35, i = 0;
          while (t + 0.4 < s.start + s.dur) {{
            tl.to(`#seg${{s.i}}`, {{ rotation: i % 2 ? -1.6 : 1.6, y: i % 2 ? 0 : -10, duration: 0.4, ease: "sine.inOut" }}, t);
            t += 0.4; i++;
          }}
        }} else {{
          tl.to(`#seg${{s.i}}`, {{ y: -8, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(s.dur / 1.1)) }}, s.start + 0.4);
        }}
        // slow push-in on the background
        tl.fromTo(`#bg${{s.i}} img`, {{ scale: 1.0 }}, {{ scale: 1.1, duration: s.dur, ease: "none" }}, s.start);
      }}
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
