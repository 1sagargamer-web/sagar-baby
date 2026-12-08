"""Vertical Shorts / Reels (1080x1920) for THE REAL SAGAR in two reference styles, with a YouTube and an
Instagram ending. Sagar's face is always big and clear (lesson from short 1, where it was squeezed at the bottom).

Usage:
    python3 scripts/make_short2.py projects/<ep>/shorts/<name>/short.json

short.json (paths relative to the channel folder):
{ "style": "stack" | "pop",
  "face": "Raw/ep01/face.mkv", "memes": "Raw/ep01/memes.mkv", "reel_crop": [558, 900, 681, 40],
  "words": "projects/ep01/work/hinglish.jsonl", "face_db": "projects/ep01/work/face_db.npy",
  "segments": [{"in": 330.2, "out": 364.3, "layout": "reel", "face": [376, 461]},
               {"in": 364.3, "out": 368.6, "layout": "talk", "face": [392, 457]}],
  "hook": "PADHA LIKHA KAUN HAI?! 🤣",          # big title for the first 2.6 s
  "bar": "JAB DOST CYCLE SIKHAYE 😂😭",          # style "pop": white caption bar above the reel
  "channel": "THE REAL SAGAR", "name": "short2-..." }

style "stack" (reference short 1): own teal/blue gradient; top card = the reel (with its blurred copy filling the
  card sides), bottom card = Sagar's face cam, 1000x850, yellow border, rounded. Talk: face card grows to 1000x1500.
style "pop" (reference short 2): own colourful tile pattern; white caption bar + big reel card left, Sagar's face
  card 600x600 overlapping bottom right. Talk: Sagar full card 1000x1450 with a zoom.
Overlay (HyperFrames, transparent): word-by-word captions (Poppins Black, white, the word being said in yellow,
thick black stroke), hook title, 3D emoji bursts on Sagar's laughs, sound effects (soft, under the voice), and the
end card: YouTube "FULL VIDEO YOUTUBE PE 👉 THE REAL SAGAR + SUBSCRIBE", Instagram "... + LIKE / COMMENT / FOLLOW".
Writes ONE Export/<name>.mp4 for both YouTube Shorts and Instagram Reels (ending: SUBSCRIBE + LIKE/COMMENT/FOLLOW).
"platforms": ["youtube", "instagram"] in short.json makes the old separate versions instead.
"""
import json
import os
import subprocess
import sys
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent.parent
CH = HERE / "channels" / "main-channel"
W, H = 1080, 1920
END = 3.2
HFCLI = ["node", str(HERE / ".agents/skills/hyperframes/scripts/plugin-cli.mjs")]
LOOK = "eq=gamma=1.06:contrast=1.04:saturation=1.08"


def card_png(path, w, h, radius, border, color):
    """RGBA: rounded border frame (transparent inside) + a matching gray mask for the content."""
    fr = Image.new("RGBA", (w + 2 * border, h + 2 * border), (0, 0, 0, 0))
    d = ImageDraw.Draw(fr)
    d.rounded_rectangle([0, 0, fr.width - 1, fr.height - 1], radius + border, fill=color)
    d.rounded_rectangle([border, border, border + w - 1, border + h - 1], radius, fill=(0, 0, 0, 0))
    fr.save(path.with_suffix(".frame.png"))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=255)
    m.save(path.with_suffix(".mask.png"))


def backgrounds(folder):
    # stack: radial teal -> deep blue
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * 0.45) / H) ** 2)
    t = np.clip(r / 0.75, 0, 1)[..., None]
    a = np.array([40, 230, 220]) * (1 - t) + np.array([8, 40, 90]) * t
    Image.fromarray(a.astype(np.uint8)).save(folder / "bg-stack.png")
    # pop: bright yellow/orange tiles with soft shading
    img = Image.new("RGB", (W, H), (255, 190, 40))
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(3)
    s = 90
    for yy in range(0, H, s):
        for xx in range(0, W, s):
            c = [(255, 205, 60), (255, 176, 30), (255, 150, 40), (255, 222, 90)][rng.integers(4)]
            d.rectangle([xx, yy, xx + s - 4, yy + s - 4], fill=c)
            d.rectangle([xx, yy + s - 10, xx + s - 4, yy + s - 4], fill=(230, 120, 20))
    img.save(folder / "bg-pop.png")


def face_crop(fx, fy, aspect, zoom=1.0):
    """crop w,h,x,y on the 1920x1080 face cam for a card of the given aspect (w/h), face at 42 % height."""
    ch = min(1080, 1080 / zoom)
    cw = ch * aspect
    if cw > 1920:
        cw, ch = 1920, 1920 / aspect
    cw, ch = int(cw) // 2 * 2, int(ch) // 2 * 2
    x = int(min(max(fx - cw / 2, 0), 1920 - cw))
    y = int(min(max(fy - ch * 0.42, 0), 1080 - ch))
    return cw, ch, x, y


def video_graph(style, seg, crop, folder, dur):
    cw, chh, cx, cy = crop
    fx, fy = seg.get("face", [480, 450])
    reel = (f"[1:v]trim=start=0.25,setpts=PTS-STARTPTS,tpad=start_duration=0.25:start_mode=clone:stop_mode=clone:"
            f"stop_duration=0.6,crop={cw}:{chh}:{cx}:{cy}")
    inputs = []

    def card(label_src, w, h, name, x, y, base):
        """content [label_src] w x h -> rounded + framed at x,y on [base]; returns graph and new base label."""
        n = len(inputs) + 2
        inputs.extend([folder / f"{name}.mask.png", folder / f"{name}.frame.png"])
        bw = (Image.open(folder / f"{name}.frame.png").width - w) // 2
        return (f"[{n}:v]format=gray[{name}m];[{label_src}]format=rgba[{name}c];[{name}c][{name}m]alphamerge[{name}a];"
                f"[{base}][{n + 1}:v]overlay={x - bw}:{y - bw}[{name}b1];[{name}b1][{name}a]overlay={x}:{y}[{name}o];",
                f"{name}o")

    bg_n = None
    if style == "stack":
        inputs.append(folder / "bg-stack.png")
        bg_n = 2
        g = f"[2:v]scale={W}:{H},setsar=1[bg];"
        if seg["layout"] == "reel":
            # reel card 1000x780 (reel centred, its blurred copy fills the sides), face card 1000x900 below
            rw = int(780 * cw / chh) // 2 * 2
            g += (f"{reel},split[ra][rb];[ra]scale=1000:780:force_original_aspect_ratio=increase,crop=1000:780,"
                  f"boxblur=25:3,eq=brightness=-0.15[rbg];[rb]scale={rw}:780[rfg];[rbg][rfg]overlay={(1000 - rw) // 2}:0[reelc];")
            fcw, fch, fxx, fyy = face_crop(fx, fy, 1000 / 900, 1.15)
            g += f"[0:v]{LOOK},crop={fcw}:{fch}:{fxx}:{fyy},scale=1000:900:flags=lanczos,unsharp=5:5:0.5[facec];"
            a, base = card("reelc", 1000, 780, "cardR", 40, 90, "bg")
            b, base = card("facec", 1000, 900, "cardF", 40, 930, base)
            return g + a + b + f"[{base}]format=yuv420p[v]", inputs
        zoom = seg.get("zoom", 1.0)
        fcw, fch, fxx, fyy = face_crop(fx, fy, 1000 / 1600, zoom)
        g += f"[0:v]{LOOK},crop={fcw}:{fch}:{fxx}:{fyy},scale=1000:1600:flags=lanczos,unsharp=5:5:0.5[facec];"
        a, base = card("facec", 1000, 1600, "cardT", 40, 160, "bg")
        return g + a + f"[{base}]format=yuv420p[v]", inputs
    # pop
    inputs.append(folder / "bg-pop.png")
    g = f"[2:v]scale={W}:{H},setsar=1[bg];"
    if seg["layout"] == "reel":
        rh = 1240
        rw = int(rh * cw / chh) // 2 * 2
        g += f"{reel},scale={rw}:{rh}[reelc];"
        fcw, fch, fxx, fyy = face_crop(fx, fy, 1.0, 1.35)
        g += f"[0:v]{LOOK},crop={fcw}:{fch}:{fxx}:{fyy},scale=560:560:flags=lanczos,unsharp=5:5:0.5[facec];"
        a, base = card("reelc", rw, rh, "cardP", 50, 300, "bg")
        b, base = card("facec", 560, 560, "cardS", W - 560 - 40, 1270, base)
        return g + a + b + f"[{base}]format=yuv420p[v]", inputs
    zoom = seg.get("zoom", 1.05)
    fcw, fch, fxx, fyy = face_crop(fx, fy, 1000 / 1450, zoom)
    # slow push-in while Sagar talks
    g += (f"[0:v]{LOOK},crop={fcw}:{fch}:{fxx}:{fyy},scale=1000:1450:flags=lanczos,unsharp=5:5:0.5,"
          f"zoompan=z='min(1+0.0012*on\\,1.08)':x='iw/2-(iw/zoom/2)':y='ih*0.4-(ih/zoom*0.4)':d=1:s=1000x1450:fps=30[facec];")
    a, base = card("facec", 1000, 1450, "cardB", 40, 240, "bg")
    return g + a + f"[{base}]format=yuv420p[v]", inputs


def audio_graph(dur):
    fade = f"afade=t=in:d=0.012,afade=t=out:st={max(0, dur - 0.012):.3f}:d=0.012"
    return ("[0:a]aresample=48000,pan=mono|c0=0.5*c0+0.5*c1,highpass=f=80,"
            "acompressor=threshold=-24dB:ratio=3:attack=5:release=120:makeup=1,volume=6dB,asplit=2[vo][vsc];"
            "[1:a]aresample=48000,volume=-5dB,aformat=channel_layouts=stereo[m];"
            "[m][vsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400:makeup=1[md];"
            f"[vo]aformat=channel_layouts=stereo[vs];[vs][md]amix=inputs=2:normalize=0,{fade}[a]")


def words_in(path, a, b):
    seen, out = set(), []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        for w in json.loads(line)["words"]:
            k = round(w["start"], 1)
            if a <= w["start"] < b and k not in seen:
                seen.add(k)
                out.append(w)
    return sorted(out, key=lambda w: w["start"])


def main() -> None:
    spec_path = Path(sys.argv[1]).resolve()
    folder = spec_path.parent
    S = json.loads(spec_path.read_text())
    style = S["style"]
    backgrounds(folder)
    card_png(folder / "cardR", 1000, 780, 34, 10, (255, 255, 255, 255))
    card_png(folder / "cardF", 1000, 900, 34, 12, (255, 222, 30, 255))
    card_png(folder / "cardT", 1000, 1600, 40, 12, (255, 222, 30, 255))
    cw, chh = S["reel_crop"][:2]
    rw = int(1240 * cw / chh) // 2 * 2
    card_png(folder / "cardP", rw, 1240, 26, 12, (255, 255, 255, 255))
    card_png(folder / "cardS", 560, 560, 30, 12, (255, 255, 255, 255))
    card_png(folder / "cardB", 1000, 1450, 36, 12, (255, 255, 255, 255))

    parts, timeline, t = [], [], 0.0
    for k, seg in enumerate(S["segments"]):
        a, b = seg["in"], seg["out"]
        dur = round(b - a, 3)
        vg, extra = video_graph(style, seg, S["reel_crop"], folder, dur)
        part = folder / f"part{k:02d}.mkv"
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{dur}", "-i", str(CH / S["face"]),
               "-ss", f"{a}", "-t", f"{dur}", "-i", str(CH / S["memes"])]
        for e in extra:
            cmd += ["-loop", "1", "-t", f"{dur}", "-i", str(e)]
        cmd += ["-filter_complex", vg + ";" + audio_graph(dur), "-map", "[v]", "-map", "[a]", "-r", "30",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "pcm_s16le", "-ar", "48000",
                "-t", f"{dur}", str(part)]
        subprocess.run(cmd, check=True)
        parts.append(part)
        timeline.append((a, b, t, seg["layout"]))
        t += dur
    (folder / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(folder / "list.txt"),
                    "-vf", f"tpad=stop_mode=clone:stop_duration={END}", "-af", f"apad=pad_dur={END}",
                    "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-c:a", "pcm_s16le",
                    str(folder / "base.mkv")], check=True)
    total = round(t + END, 3)

    # captions: groups of up to 3 words; every word lights up yellow while it is said
    groups = []
    for a, b, off, lay in timeline:
        ws = words_in(CH / S["words"], a, b)
        cur = []
        for w in ws:
            cur.append(w)
            if len(cur) == 3 or w["text"].endswith((",", ".", "?", "!")):
                groups.append((cur, a, b, off, lay))
                cur = []
        if cur:
            groups.append((cur, a, b, off, lay))
    caps = []
    for ws, a, b, off, lay in groups:
        words = [[x["text"].strip(",.?!").upper(), round(x["start"] - a + off, 3)] for x in ws]
        start = words[0][1]
        end = round(min(ws[-1]["end"], b) - a + off + 0.2, 3)
        caps.append({"w": words, "a": start, "b": end, "lay": lay})
    for i in range(len(caps) - 1):
        caps[i]["b"] = min(caps[i]["b"], caps[i + 1]["a"])

    # emoji bursts on Sagar's loudest laughs (voice level), at most one per 6 s, max 4
    db = np.load(CH / S["face_db"])
    sm = np.convolve(db, np.ones(25) / 25, "same")
    bursts = []
    for a, b, off, lay in timeline:
        seg = sm[int(a * 50):int(b * 50)]
        for i in np.argsort(-seg):
            tt = round(i / 50 + off, 2)
            if seg[i] < -16 or len(bursts) >= 4:
                break
            if all(abs(tt - x) > 6 for x in bursts):
                bursts.append(tt)
    bursts.sort()
    # sound events: a whoosh on every layout change, pop on hook, boom + sparkle on bursts, riser + click at the end
    sfx = [["r-pop-big", 0.12, 0.3]]
    for a, b, off, lay in timeline[1:]:
        sfx.append(["r-whoosh", round(off - 0.1, 2), 0.25])
    for tt in bursts:
        sfx += [["r-boom", tt, 0.22], ["r-sparkle", tt + 0.05, 0.18]]
    sfx += [["r-riser", round(total - END - 0.9, 2), 0.2], ["r-pop-big", round(total - END + 0.1, 2), 0.3]]

    ov_root = folder / "ov"
    # one video for YouTube Shorts AND Instagram Reels (Sagar): the ending shows SUBSCRIBE + LIKE / COMMENT / FOLLOW
    for platform in S.get("platforms", ["both"]):
        ov = ov_root / platform
        (ov / "assets").mkdir(parents=True, exist_ok=True)
        for f in ["poppins-black.woff2", "anton.woff2"]:
            (ov / "assets" / f).write_bytes((CH / "projects/ep01/assets/fonts" / f).read_bytes())
        for f in {s[0] for s in sfx} | {"r-sub", "r-pop"}:
            (ov / "assets" / f"{f}.wav").write_bytes((CH / "projects/ep01/assets/sfx" / f"{f}.wav").read_bytes())
        for e in ["1f602", "1f923", "1f62d", "1f525", "1f44d", "2764-fe0f"]:
            src = CH / "projects/ep01/assets/emoji" / f"{e}.webp"
            if src.exists():
                (ov / "assets" / f"{e}.webp").write_bytes(src.read_bytes())
        (ov / "assets" / "profile.png").write_bytes((CH / "projects/ep01/assets/profile-photo.png").read_bytes())
        (ov / "hyperframes.json").write_text((CH / "projects/ep01/intro/hyperframes.json").read_text())
        (ov / "package.json").write_text('{"name":"short-ov","private":true,"type":"module"}\n')
        end_sfx = [["r-sub", round(total - END + 1.3, 2), 0.35]] if platform != "instagram" else []
        if platform != "youtube":
            end_sfx += [["r-pop", round(total - END + 1.75 + 0.22 * i, 2), 0.25] for i in range(3)]
        audio = "\n".join(
            f'<audio id="s{i}" class="clip" src="assets/{n}.wav" data-start="{max(0, at)}" data-duration="1.2" '
            f'data-track-index="{5 + i % 6}" data-volume="{v}"></audio>' for i, (n, at, v) in enumerate(sfx + end_sfx))
        cap_html = "\n".join(
            f'<div id="c{i}" class="cap {c["lay"]}">' + " ".join(
                f'<span id="c{i}w{j}" class="wd">{escape(w)}</span>' for j, (w, _) in enumerate(c["w"])) + "</div>"
            for i, c in enumerate(caps))
        data = {"T": total, "E": END, "caps": caps, "bursts": bursts, "style": style, "platform": platform,
                "talk": [[off, off + (b - a)] for a, b, off, lay in timeline if lay == "talk"]}
        html = TEMPLATE.replace("{{T}}", str(total)).replace("{{CAPS}}", cap_html).replace("{{AUDIO}}", audio) \
            .replace("{{DATA}}", json.dumps(data)).replace("{{HOOK}}", escape(S.get("hook", ""))) \
            .replace("{{BAR}}", escape(S.get("bar", ""))).replace("{{CH}}", escape(S.get("channel", "THE REAL SAGAR"))) \
            .replace("{{STYLE}}", style).replace("{{PLATFORM}}", platform)
        (ov / "index.html").write_text(html)
        env = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1"}
        subprocess.run(HFCLI + ["render", "--format", "webm", "--fps", "30", "-o", f"../{platform}.webm"], cwd=ov,
                       check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        out = CH / "Export" / (f"{S['name']}.mp4" if platform == "both" else f"{S['name']}-{platform}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(folder / "base.mkv"), "-c:v", "libvpx-vp9",
                        "-i", str(ov_root / f"{platform}.webm"), "-filter_complex",
                        "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
                        "[1:a]aresample=48000,aformat=channel_layouts=stereo[oa];"
                        "[0:a][oa]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=9[a]",
                        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)],
                       check=True)
        print("saved", out, total, "s", flush=True)


TEMPLATE = r"""<!doctype html>
<html><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face { font-family: "PB"; src: url("assets/poppins-black.woff2") format("woff2"); font-weight: 900; }
@font-face { font-family: "Anton"; src: url("assets/anton.woff2") format("woff2"); }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
#root { position: relative; width: 1080px; height: 1920px; font-family: "PB", sans-serif; }
.cap { position: absolute; left: 50px; width: 980px; text-align: center; opacity: 0; font-size: 78px; line-height: 1.1;
  font-weight: 900; letter-spacing: -0.01em; }
.stack .cap.reel { top: 830px; } .stack .cap.talk { top: 1530px; }
.pop .cap.reel { top: 1600px; left: 30px; width: 470px; font-size: 64px; } .pop .cap.talk { top: 1520px; }
.wd { display: inline-block; color: #fff; -webkit-text-stroke: 12px #000; paint-order: stroke fill;
  text-shadow: 0 7px 0 #000, 0 12px 22px rgba(0,0,0,.6); margin: 0 6px; }
.wd.on { color: #ffe11a; }
#hook { position: absolute; left: 40px; width: 1000px; text-align: center; opacity: 0; font-family: "Anton", sans-serif;
  font-size: 112px; line-height: 1; color: #ffe11a; -webkit-text-stroke: 12px #000; paint-order: stroke fill;
  text-shadow: 0 10px 0 #000, 0 18px 30px rgba(0,0,0,.6); }
.stack #hook { top: 330px; } .pop #hook { top: 640px; }
#bar { position: absolute; opacity: 0; left: 50px; top: 160px; width: 980px; padding: 18px 26px; background: #fff;
  border-radius: 18px; color: #111; font-size: 58px; line-height: 1.15; box-shadow: 0 8px 20px rgba(0,0,0,.35); }
#tag { position: absolute; right: 36px; top: 40px; padding: 10px 22px; border-radius: 30px; background: #ff0033;
  color: #fff; font-size: 34px; opacity: 0; box-shadow: 0 6px 16px rgba(0,0,0,.4); }
.emo { position: absolute; width: 210px; height: 210px; opacity: 0; filter: drop-shadow(0 10px 16px rgba(0,0,0,.4)); }
#endc { position: absolute; inset: 0; opacity: 0; background: radial-gradient(circle at 50% 45%, rgba(20,20,40,.75), rgba(0,0,0,.92)); }
#endc .l1 { position: absolute; top: 330px; width: 1080px; text-align: center; color: #fff; font-size: 96px;
  -webkit-text-stroke: 10px #000; paint-order: stroke fill; }
#endc .l2 { position: absolute; top: 450px; width: 1080px; text-align: center; color: #ffe11a; font-size: 84px;
  -webkit-text-stroke: 10px #000; paint-order: stroke fill; }
#endc .yt { position: absolute; left: 140px; top: 600px; width: 800px; height: 150px; border-radius: 30px;
  background: #ff0033; color: #fff; font-family: "Anton", sans-serif; font-size: 96px; line-height: 150px; text-align: center;
  box-shadow: 0 10px 30px rgba(255,0,51,.5); }
#endc .pp { position: absolute; left: 400px; top: 820px; width: 280px; height: 280px; border-radius: 50%;
  border: 10px solid #fff; object-fit: cover; }
#endc .btn { position: absolute; left: 190px; top: 1160px; width: 700px; height: 140px; border-radius: 70px;
  background: #ff0033; color: #fff; font-size: 70px; line-height: 140px; text-align: center; white-space: nowrap; }
#endc .ig { position: absolute; top: 1340px; width: 1080px; display: flex; justify-content: center; gap: 40px; }
#endc .ig div { width: 290px; padding: 24px 0; border-radius: 28px; background: #fff; color: #111; font-size: 46px;
  text-align: center; box-shadow: 0 8px 20px rgba(0,0,0,.4); opacity: 0; }
#endc .ig b { display: block; font-size: 84px; line-height: 1.1; }
</style></head>
<body>
<div id="root" class="{{STYLE}}" data-composition-id="main" data-start="0" data-duration="{{T}}" data-width="1080" data-height="1920">
 <div id="layer" class="clip" data-start="0" data-duration="{{T}}" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="bar">{{BAR}}</div>
  <div id="tag">WAIT FOR END 😂</div>
  <div id="hook">{{HOOK}}</div>
  {{CAPS}}
  <img id="e0" class="emo" src="assets/1f923.webp" alt=""><img id="e1" class="emo" src="assets/1f602.webp" alt="">
  <img id="e2" class="emo" src="assets/1f62d.webp" alt=""><img id="e3" class="emo" src="assets/1f923.webp" alt="">
  <div id="endc">
   <div class="l1">FULL VIDEO 👇</div>
   <div class="l2">YOUTUBE PE DEKHO</div>
   <div class="yt">{{CH}}</div>
   <img class="pp" src="assets/profile.png" alt="">
   <div class="btn" id="ytb">🔔 SUBSCRIBE</div><div class="btn" id="ytd" style="background:#555;opacity:0">✅ SUBSCRIBED</div>
   <div class="ig" id="igb"><div><b>❤️</b>LIKE</div><div><b>💬</b>COMMENT</div><div><b>➕</b>FOLLOW</div></div>
  </div>
 </div>
 {{AUDIO}}
</div>
<script>
const D = {{DATA}};
const tl = gsap.timeline({ paused: true });
const IR = { immediateRender: false };
const E0 = D.T - D.E;
if (D.style !== "pop") tl.set("#bar", { opacity: 0 }, 0);
else {
  tl.fromTo("#bar", { y: -200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.3, ease: "back.out(1.8)", ...IR }, 0.05);
  // the caption bar belongs to the reel layout only
  for (const [a, b] of D.talk) { tl.to("#bar", { opacity: 0, duration: 0.1 }, a); tl.to("#bar", { opacity: 1, duration: 0.1 }, b); }
}
tl.fromTo("#tag", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)", ...IR }, 2.8);
tl.to("#tag", { opacity: 0, duration: 0.2 }, Math.min(E0 - 0.3, 9));
if (document.querySelector("#hook").textContent.trim()) {
  tl.fromTo("#hook", { opacity: 0, scale: 0.3, rotation: -8 }, { opacity: 1, scale: 1, rotation: -3, duration: 0.28, ease: "back.out(2.2)", ...IR }, 0.12);
  tl.to("#hook", { opacity: 0, scale: 1.25, filter: "blur(14px)", duration: 0.2 }, 2.6);
}
D.caps.forEach((c, i) => {
  const el = "#c" + i;
  tl.fromTo(el, { opacity: 0, scale: 0.7, y: 24 }, { opacity: 1, scale: 1, y: 0, duration: 0.09, ease: "back.out(3)", ...IR }, c.a);
  c.w.forEach(([w, t], j) => {
    tl.set(`#c${i}w${j}`, { color: "#ffe11a" }, t);
    tl.fromTo(`#c${i}w${j}`, { scale: 1.18 }, { scale: 1, duration: 0.12, ...IR }, t);
    const next = j + 1 < c.w.length ? c.w[j + 1][1] : c.b;
    tl.set(`#c${i}w${j}`, { color: "#ffffff" }, Math.max(t + 0.08, next - 0.01));
  });
  tl.to(el, { opacity: 0, duration: 0.05 }, Math.max(c.a + 0.15, c.b - 0.05));
});
const spots = [[180, 300], [880, 260], [160, 1320], [880, 1150]];
D.bursts.forEach((t, i) => {
  const [x, y] = spots[i % 4];
  tl.fromTo("#e" + i, { opacity: 0, x, y, scale: 0.2, rotation: -30 },
    { opacity: 1, scale: 1, rotation: 8, duration: 0.25, ease: "back.out(2.6)", ...IR }, t);
  tl.to("#e" + i, { y: y - 120, opacity: 0, duration: 0.5, ease: "power1.in" }, t + 1.1);
});
tl.to("#bar", { opacity: 0, duration: 0.15 }, E0);
tl.fromTo("#endc", { opacity: 0 }, { opacity: 1, duration: 0.25, ...IR }, E0);
tl.fromTo(["#endc .l1", "#endc .l2"], { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, stagger: 0.1, ease: "back.out(2)", ...IR }, E0 + 0.05);
tl.fromTo("#endc .yt", { scale: 0.3 }, { scale: 1, duration: 0.3, ease: "back.out(2.2)", ...IR }, E0 + 0.25);
tl.fromTo("#endc .pp", { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(2.2)", ...IR }, E0 + 0.45);
if (D.platform !== "instagram") {
  if (D.platform === "youtube") tl.set("#igb", { opacity: 0 }, 0);
  tl.fromTo("#ytb", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)", ...IR }, E0 + 0.8);
  tl.to("#ytb", { scale: 0.9, duration: 0.07 }, E0 + 1.25);
  tl.set("#ytb", { opacity: 0 }, E0 + 1.32);
  tl.fromTo("#ytd", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.12, ...IR }, E0 + 1.32);
}
if (D.platform !== "youtube") {
  if (D.platform === "instagram") tl.set(["#ytb", "#ytd"], { opacity: 0 }, 0);
  const t0 = D.platform === "instagram" ? E0 + 0.8 : E0 + 1.75;
  document.querySelectorAll("#igb div").forEach((el, i) =>
    tl.fromTo(el, { opacity: 0, scale: 0.3, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.25, ease: "back.out(2.5)", ...IR }, t0 + i * 0.22));
}
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
"""

if __name__ == "__main__":
    main()
