"""Duo reel from REAL footage of the Radha-Krishna animation (Nishita's Animation; Sagar has their permission).

Sagar's rule (5 Dec 2026): use the original characters, expressions and old forest/palace backgrounds from that
animation, and put the new reel's ORIGINAL audio (voice + song) on top. Boy speaks -> Krishna ji shot, girl speaks
-> Radha ji shot, both -> a shot with both. Never a modern/house background, even if the reel is in a house or car.

Source footage (private repo, not in git): /home/user/sagar-private/duo_lib/radha-krishna-source.mp4 (671 s, 854x480)
Shot list: scripts/duo_shots.json = [[start, end], ...] (85 shots, index = id). Tags are in duo_shots_tags.md.

Usage: python3 scripts/make_duo_clips.py projects/<name>/duo2.json
duo2.json:
{
  "title": "...", "source": "<reel with the audio>", "start": 0, "end": 30,
  "top_caption": "...", "bottom_caption": "...", "watermark": "Made By Sagar Mishra",
  "segments": [
    {"start": 0, "who": "none|radha|krishna|both", "caption": "Hinglish", "clips": [{"shot": 47, "off": 2.0}]}
  ]      # each segment lasts until the next one starts (the last one until `end`)
}
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
LIB = Path("/home/user/sagar-private/duo_lib/radha-krishna-source.mp4")
FPS = 30


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True, timeout=600)


def build(spec_path: Path) -> None:
    proj = spec_path.parent
    spec = json.loads(spec_path.read_text())
    shots = json.loads((HERE / "scripts" / "duo_shots.json").read_text())
    adir = proj / "assets" / "audio"
    vdir = proj / "assets" / "video"
    adir.mkdir(parents=True, exist_ok=True)
    vdir.mkdir(parents=True, exist_ok=True)
    start, end = float(spec.get("start", 0)), float(spec["end"])
    total = round(end - start, 2)
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(total), "-i", spec["source"], "-vn",
         "-af", "loudnorm=I=-14:TP=-1.5", "-ac", "2", "-ar", "48000", str(adir / "clip.wav")])

    segs = spec["segments"]
    for i, s in enumerate(segs):
        s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else total
    parts = []
    k = 0
    for s in segs:
        dur = s["end"] - s["start"]
        clips = s["clips"]
        each = dur / len(clips)
        for c in clips:
            a, b = shots[c["shot"]]
            off = c.get("off", 0.3)
            avail = max(0.3, (b - a) - 0.35 - off)
            stretch = max(1.0, each / avail)  # slow down a little if the shot is shorter than needed
            stretch = min(stretch, 2.5)
            src_len = each / stretch
            out = vdir / f"p{k:02d}.mp4"
            vf = (f"setpts=PTS*{stretch:.4f},fps={FPS},split[a][b];"
                  "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:4,eq=brightness=-0.12[bg];"
                  "[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p")
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a + off:.3f}", "-t", f"{src_len:.3f}", "-i", str(LIB), "-an",
                 "-vf", vf, "-t", f"{each:.3f}", "-c:v", "libx264", "-crf", "17", "-preset", "fast", str(out)])
            parts.append(out)
            k += 1
    lst = vdir / "list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vdir / "base.mp4")])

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
    html = TEMPLATE.format(total=total, watermark=spec.get("watermark", "Made By Sagar Mishra"),
                           captions="\n".join(caps), extra=extra)
    (proj / "index.html").write_text(html)
    print(f"built {proj / 'index.html'} duration={total}s segments={len(segs)} clips={len(parts)}")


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
      #base {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .cap {{ position: absolute; left: 0; top: 1380px; width: 1080px; padding: 0 90px; text-align: center; z-index: 30; }}
      .cap span {{ display: inline-block; background: #ffffff; color: #141414; font-weight: 700; font-size: 52px;
        line-height: 1.25; padding: 18px 32px; border-radius: 26px; border: 5px solid #141414; box-shadow: 0 8px 0 rgba(0,0,0,0.18); }}
      .cap-krishna span {{ background: #dbe9ff; border-color: #2a4a8c; }}
      .cap-radha span {{ background: #ffe3ef; border-color: #a02f5c; }}
      .cap-none span, .cap-both span {{ background: #fff6c8; border-color: #8a6a1a; }}
      #topcap {{ position: absolute; left: 0; top: 330px; width: 1080px; padding: 0 70px; text-align: center; z-index: 30; }}
      #topcap span {{ display: inline-block; font-weight: 800; font-size: 46px; line-height: 1.25; color: #ffffff;
        background: rgba(15, 15, 25, 0.66); padding: 10px 28px; border-radius: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
      #botcap {{ position: absolute; left: 0; top: 1290px; width: 1080px; text-align: center; z-index: 29; }}
      #botcap span {{ display: inline-block; font-weight: 800; font-size: 44px; color: #ffffff; background: rgba(15,15,25,0.66);
        padding: 6px 26px; border-radius: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5); }}
      #watermark {{ position: absolute; left: 0; top: 196px; width: 1080px; text-align: center; z-index: 60; }}
      #watermark span {{ display: inline-block; font-weight: 700; font-size: 32px; letter-spacing: 0.04em; color: #ffffff;
        background: rgba(20, 20, 30, 0.38); padding: 8px 24px; border-radius: 40px; text-shadow: 0 2px 4px rgba(0,0,0,0.45); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <video id="base" class="clip" src="assets/video/base.mp4" data-start="0" data-duration="{total}" data-track-index="0" muted playsinline></video>
      <audio id="vo" class="clip" src="assets/audio/clip.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="1"></audio>
{captions}
      <div id="watermark" class="clip" data-start="0" data-duration="{total}" data-track-index="8"><span>{watermark}</span></div>
{extra}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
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
