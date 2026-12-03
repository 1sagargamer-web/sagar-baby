"""Vertical Short / Reel (1080x1920) from a THE REAL SAGAR reaction recording.

Usage:
    python3 scripts/make_short.py projects/<ep>/shorts/<name>/short.json

short.json (paths relative to the channel folder):
{ "face": "Raw/ep01/face.mkv", "memes": "Raw/ep01/memes.mkv", "reel_crop": [558, 992, 681, 40],
  "words": "projects/ep01/work/hinglish.jsonl",
  "segments": [ {"in": 330.2, "out": 364.3, "layout": "split", "face": [380, 460]},
                {"in": 364.3, "out": 368.6, "layout": "face", "face": [400, 460]} ],
  "hook": "PADHA LIKHA KAUN HAI?! 😂",              # big title for the first 3 s
  "channel": "THE REAL SAGAR", "end_card": 2.5 }

Layout: "split" = blurred reel background, top banner, reel card (1000 px high) in the middle-top, Sagar's face
cam cropped around his face in the bottom 690 px; "face" = Sagar full screen (9:16 crop around his face).
Sound = Sagar's voice (+6 dB, compressed) with the reel sound ducked under it, like the long video.
On top: a transparent HyperFrames overlay (banner "FULL VIDEO ON CHANNEL", hook title, word captions, end card).
Writes <folder>/base.mp4, <folder>/overlay/ (HyperFrames project), and Export/<name>.mp4.
"""
import json
import subprocess
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
W, H = 1080, 1920
HF = ["node", str(HERE / ".agents/skills/hyperframes/scripts/plugin-cli.mjs")]


def audio_graph(dur):
    fade = f"afade=t=in:d=0.012,afade=t=out:st={max(0, dur - 0.012):.3f}:d=0.012"
    return ("[0:a]aresample=48000,pan=mono|c0=0.5*c0+0.5*c1,highpass=f=80,"
            "acompressor=threshold=-24dB:ratio=3:attack=5:release=120:makeup=1,volume=6dB,asplit=2[vo][vsc];"
            "[1:a]aresample=48000,volume=-5dB,aformat=channel_layouts=stereo[m];"
            "[m][vsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400:makeup=1[md];"
            f"[vo]aformat=channel_layouts=stereo[vs];[vs][md]amix=inputs=2:normalize=0,{fade}[a]")


def video_graph(seg, crop):
    cw, ch, cx, cy = crop
    fx, fy = seg.get("face", [480, 450])
    look = "eq=gamma=1.06:contrast=1.03:saturation=1.03"
    if seg["layout"] == "split":
        card_h = 1000
        card_w = round(cw * card_h / ch / 2) * 2
        # face area 1080x690 cut from the face cam scaled by 1.35, centred on the face
        s = 1.35
        sw, sh = round(1920 * s / 2) * 2, round(1080 * s / 2) * 2
        x0 = int(min(max(fx * s - W / 2, 0), sw - W))
        y0 = int(min(max(fy * s - 690 * 0.45, 0), sh - 690))
        return (f"[1:v]trim=start=0.25,setpts=PTS-STARTPTS,tpad=start_duration=0.25:start_mode=clone:stop_mode=clone:"
                f"stop_duration=0.6,crop={cw}:{ch}:{cx}:{cy},split[r1][r2];"
                f"[r1]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.18[bg];"
                f"[r2]scale={card_w}:{card_h},pad={card_w + 16}:{card_h + 16}:8:8:white[card];"
                f"[0:v]{look},scale={sw}:{sh},crop={W}:690:{x0}:{y0}[face];"
                f"[bg][card]overlay={(W - card_w - 16) // 2}:150[b1];[b1][face]overlay=0:{H - 690},format=yuv420p[v]")
    # face full screen: 9:16 crop around the face from the 1920x1080 camera (608x1080), scaled up
    x0 = int(min(max(fx - 304, 0), 1920 - 608))
    return f"[0:v]{look},crop=608:1080:{x0}:0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,format=yuv420p[v]"


def words_in(path, a, b):
    seen, out = set(), []
    for line in path.read_text().splitlines():
        for w in json.loads(line)["words"] if line.strip() else []:
            if a <= w["start"] < b and round(w["start"], 2) not in seen:
                seen.add(round(w["start"], 2))
                out.append(w)
    return sorted(out, key=lambda w: w["start"])


def main() -> None:
    spec_path = Path(sys.argv[1]).resolve()
    folder = spec_path.parent
    base = HERE / "channels" / "main-channel"
    S = json.loads(spec_path.read_text())
    parts, timeline, t = [], [], 0.0
    for k, seg in enumerate(S["segments"]):
        a, b = seg["in"], seg["out"]
        dur = round(b - a, 3)
        part = folder / f"part{k:02d}.mp4"
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{dur}", "-i", str(base / S["face"]),
               "-ss", f"{a}", "-t", f"{dur}", "-i", str(base / S["memes"]),
               "-filter_complex", video_graph(seg, S["reel_crop"]) + ";" + audio_graph(dur),
               "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
               "-c:a", "pcm_s16le", "-ar", "48000", "-t", f"{dur}", str(part)]
        subprocess.run(cmd, check=True)
        parts.append(part)
        timeline.append((a, b, t, seg["layout"]))
        t += dur
    end = S.get("end_card", 2.5)
    # end card plate: last frame held
    (folder / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(folder / "list.txt"),
                    "-vf", f"tpad=stop_mode=clone:stop_duration={end}", "-af", f"apad=pad_dur={end}",
                    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "pcm_s16le",
                    str(folder / "base.mkv")], check=True)
    total = round(t + end, 3)

    # captions: 2-3 words per group, timed on the edited timeline
    caps = []
    for a, b, off, layout in timeline:
        ws = words_in(base / S["words"], a, b)
        group = []
        for w in ws:
            group.append(w)
            if len(group) == 3 or w["text"].endswith((",", ".", "?", "!")):
                caps.append((round(group[0]["start"] - a + off, 3), round(min(w["end"], b) - a + off + 0.15, 3),
                             " ".join(x["text"].strip(",.") for x in group).upper(), layout))
                group = []
        if group:
            caps.append((round(group[0]["start"] - a + off, 3), round(min(group[-1]["end"], b) - a + off + 0.15, 3),
                         " ".join(x["text"].strip(",.") for x in group).upper(), layout))
    for i in range(len(caps) - 1):  # never overlap
        if caps[i][1] > caps[i + 1][0]:
            caps[i] = (caps[i][0], caps[i + 1][0], caps[i][2], caps[i][3])

    ov = folder / "overlay"
    ov.mkdir(exist_ok=True)
    (ov / "assets").mkdir(exist_ok=True)
    for f in ["lilita-one.woff2", "anton.woff2"]:
        src = base / "projects/ep01/assets/fonts" / f
        (ov / "assets" / f).write_bytes(src.read_bytes())
    sfx = base / "projects/ep01/assets/sfx"
    for f in ["r-pop.wav", "r-drop.wav", "r-sub.wav", "r-swish.wav"]:
        (ov / "assets" / f).write_bytes((sfx / f).read_bytes())
    (ov / "assets" / "profile.png").write_bytes((base / "projects/ep01/assets/profile-photo.png").read_bytes())
    (ov / "hyperframes.json").write_text((base / "projects/ep01/intro/hyperframes.json").read_text())
    (ov / "package.json").write_text('{"name":"short-overlay","private":true,"type":"module"}\n')

    cap_html = "\n".join(
        f'<div id="c{i}" class="cap {"capf" if lay == "face" else ""}"><span>{escape(txt)}</span></div>'
        for i, (a, b, txt, lay) in enumerate(caps))
    data = {"caps": [[a, b] for a, b, _, _ in caps], "T": total, "end": end, "hook": S.get("hook", "")}
    sfx_tags = [f'<audio id="s-hook" class="clip" src="assets/r-drop.wav" data-start="0.15" data-duration="0.75" data-track-index="5" data-volume="0.25"></audio>',
                f'<audio id="s-end" class="clip" src="assets/r-swish.wav" data-start="{total - end:.3f}" data-duration="0.5" data-track-index="6" data-volume="0.25"></audio>',
                f'<audio id="s-sub" class="clip" src="assets/r-sub.wav" data-start="{total - end + 1.0:.3f}" data-duration="0.7" data-track-index="7" data-volume="0.3"></audio>']
    html = TEMPLATE.replace("{{T}}", str(total)).replace("{{CAPS}}", cap_html).replace("{{DATA}}", json.dumps(data)) \
        .replace("{{HOOK}}", escape(S.get("hook", ""))).replace("{{CHANNEL}}", escape(S.get("channel", "THE REAL SAGAR"))) \
        .replace("{{SFX}}", "\n".join(sfx_tags))
    (ov / "index.html").write_text(html)
    env = {"HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1"}
    import os
    subprocess.run(HF + ["render", "--format", "webm", "--fps", "30", "-o", "../overlay.webm"], cwd=ov, check=True,
                   env={**os.environ, **env}, stdout=subprocess.DEVNULL)
    out = base / "Export" / f"{folder.name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(folder / "base.mkv"), "-c:v", "libvpx-vp9",
                    "-i", str(folder / "overlay.webm"), "-filter_complex",
                    "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
                    "[1:a]aresample=48000,aformat=channel_layouts=stereo[oa];"
                    "[0:a][oa]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=9[a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)],
                   check=True)
    print("saved", out, total, "s")


TEMPLATE = r"""<!doctype html>
<html><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face { font-family: "Lilita One"; src: url("assets/lilita-one.woff2") format("woff2"); }
@font-face { font-family: "Anton"; src: url("assets/anton.woff2") format("woff2"); }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
#root { position: relative; width: 1080px; height: 1920px; font-family: "Lilita One", sans-serif; }
#banner { position: absolute; left: 0; top: 40px; width: 1080px; text-align: center; }
#banner span { display: inline-block; padding: 10px 28px; border-radius: 40px; background: #ff0033; color: #fff;
  font-size: 46px; letter-spacing: .02em; box-shadow: 0 6px 18px rgba(0,0,0,.45); }
#banner b { color: #ffe11a; font-weight: normal; }
#hook { position: absolute; left: 40px; top: 560px; width: 1000px; text-align: center; opacity: 0;
  font-family: "Anton", sans-serif; font-size: 118px; line-height: 1; color: #ffe11a;
  -webkit-text-stroke: 12px #000; paint-order: stroke fill; text-shadow: 0 10px 0 #000, 0 18px 30px rgba(0,0,0,.6); }
.cap { position: absolute; left: 40px; top: 1135px; width: 1000px; text-align: center; opacity: 0; }
.cap.capf { top: 1380px; }
.cap span { display: inline-block; font-size: 84px; line-height: 1.05; color: #fff; -webkit-text-stroke: 11px #000;
  paint-order: stroke fill; text-shadow: 0 8px 0 #000, 0 14px 24px rgba(0,0,0,.6); }
#endc { position: absolute; inset: 0; opacity: 0; background: rgba(10,10,20,.72); }
#endc .t1 { position: absolute; top: 560px; width: 1080px; text-align: center; color: #fff; font-size: 92px;
  -webkit-text-stroke: 10px #000; paint-order: stroke fill; }
#endc .t2 { position: absolute; top: 690px; width: 1080px; text-align: center; color: #ffe11a; font-size: 128px;
  font-family: "Anton", sans-serif; -webkit-text-stroke: 12px #000; paint-order: stroke fill; }
#endc .pp { position: absolute; left: 415px; top: 900px; width: 250px; height: 250px; border-radius: 50%;
  border: 10px solid #ff0033; object-fit: cover; }
#endc .sub { position: absolute; left: 260px; top: 1200px; width: 560px; white-space: nowrap; height: 110px; border-radius: 55px;
  background: #ff0033; color: #fff; font-size: 64px; text-align: center; line-height: 110px; }
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{{T}}" data-width="1080" data-height="1920">
  <div id="layer" class="clip" data-start="0" data-duration="{{T}}" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
    <div id="banner"><span>FULL VIDEO ON CHANNEL 👉 <b>{{CHANNEL}}</b></span></div>
    <div id="hook">{{HOOK}}</div>
    {{CAPS}}
    <div id="endc"><div class="t1">POORI VIDEO DEKHO 👇</div><div class="t2">{{CHANNEL}}</div>
      <img class="pp" src="assets/profile.png" alt="" /><div class="sub" id="subb">SUBSCRIBE</div></div>
  </div>
  {{SFX}}
</div>
<script>
const D = {{DATA}};
const tl = gsap.timeline({ paused: true });
const IR = { immediateRender: false };
tl.fromTo("#banner span", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)", ...IR }, 0.05);
if (D.hook) {
  tl.fromTo("#hook", { opacity: 0, scale: 0.4, rotation: -6 }, { opacity: 1, scale: 1, rotation: -3, duration: 0.25, ease: "back.out(2.2)", ...IR }, 0.15);
  tl.to("#hook", { opacity: 0, scale: 1.2, filter: "blur(12px)", duration: 0.2 }, 2.8);
}
D.caps.forEach(([a, b], i) => {
  const el = "#c" + i;
  tl.fromTo(el, { opacity: 0, scale: 0.6, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.1, ease: "back.out(3)", ...IR }, a);
  tl.to(el, { opacity: 0, duration: 0.05 }, Math.max(a + 0.15, b - 0.05));
});
const e0 = D.T - D.end;
tl.fromTo("#endc", { opacity: 0 }, { opacity: 1, duration: 0.25, ...IR }, e0);
tl.fromTo("#endc .t2", { scale: 0.3 }, { scale: 1, duration: 0.3, ease: "back.out(2)", ...IR }, e0 + 0.1);
tl.fromTo("#subb", { scale: 0.5 }, { scale: 1, duration: 0.25, ease: "back.out(3)", ...IR }, e0 + 0.5);
tl.to("#subb", { scale: 0.9, duration: 0.06 }, e0 + 1.0);
tl.set("#subb", { backgroundColor: "#666", innerText: "SUBSCRIBED ✓" }, e0 + 1.05);
tl.to("#subb", { scale: 1, duration: 0.1 }, e0 + 1.06);
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
"""

if __name__ == "__main__":
    main()
