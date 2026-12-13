"""Style 3 Shorts for THE REAL SAGAR: "tight stack + neon caption" (see Reference/rules-shorts.md, STYLE 3).

Face cam on top (tight, punch-in zoom on reactions), game / reel below, 2-3 word neon-yellow CAPS captions at the seam,
key words in 3D (Lilita One, extruded), emoji bursts, soft SFX, and the same end card as make_short2.py
(FULL VIDEO + SUBSCRIBE + LIKE / COMMENT / FOLLOW). One file for YouTube + Instagram + Facebook.

Usage:  python3 scripts/make_short3.py projects/<ep>/shorts/<name>/short.json

short.json (paths relative to channels/main-channel):
{ "name": "s11-horror-hospital", "face": "Raw/s11/facecam-....mkv", "game": "Raw/s11/display....mkv",
  "t0": 160.0, "dur": 48.0,
  "face_crop": [0, 0, 1458, 1080], "face_h": 800,           # region of the face file shown in the top panel
  "game_crop": [478, 30, 964, 1000],                         # region of the game / reel file shown at the bottom
  "game_eq": "gamma=1.7:contrast=1.1",                       # brighten dark game footage ("" = untouched)
  "voice_gain_db": 28, "game_db": -9,
  "punch": [161.5, 168.0],                                   # absolute times of reactions -> face zoom 1.0 -> 1.16
  "bursts": [[168.0, "1f602"], [187.5, "1f631"]],            # emoji pops (absolute time, emoji file)
  "caps": [[164.7, 166.7, "LET ME SEE THE *KEYS*"]],         # absolute a, b, text; *word* = 3D key word
  "tag": "WAIT FOR END 😱", "channel": "THE REAL SAGAR" }
"""
import json
import os
import re
import subprocess
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CH = HERE / "channels" / "main-channel"
HFCLI = ["node", str(HERE / ".agents/skills/hyperframes/scripts/plugin-cli.mjs")]
W, H = 1080, 1920
END = 3.2
FPS = 60  # output frame rate (Sagar: 50-60 fps for quality); overridable per short with "fps"


def run(cmd):
    subprocess.run(cmd, check=True)


def level_to(path, target=-14.0):
    """loudnorm single pass often ends 1-3 LU too quiet: measure, then add the missing gain (+ limiter), video copied."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lines = [l for l in r.splitlines() if l.strip().startswith("I:")]
    if not lines:
        return
    cur = float(lines[-1].split()[1])
    gain = target - cur
    if abs(gain) < 0.5:
        return
    tmp = Path(str(path) + ".lvl.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-c:v", "copy", "-af", f"volume={gain:.2f}dB,alimiter=limit=0.8:level=disabled",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(tmp)])
    tmp.replace(path)
    print(f"levelled {cur:.1f} -> ~{target} LUFS", flush=True)


def zoom_expr(punches, t0):
    """zoompan zoom: quick punch-in at each reaction, eased back over 0.9 s (time = on/FPS)."""
    terms = []
    for p in punches:
        a = round(p - t0, 2)
        terms.append(f"0.16*between(on/{FPS},{a},{a + 0.9})*(1-(on/{FPS}-{a})/0.9)")
    return "1+" + "+".join(terms) if terms else "1"


def build_base(S, folder):
    t0, dur = S["t0"], S["dur"]
    speed = S.get("speed", 1.0)
    out_dur = dur / speed
    fx, fy, fw, fh = S["face_crop"]
    gx, gy, gw, gh = S["game_crop"]
    FH = S.get("face_h", 800)
    GH = H - FH
    z = zoom_expr(S.get("punch", []), t0)
    eq = S.get("game_eq", "")
    gfilter = f"crop={gw}:{gh}:{gx}:{gy},scale={W}:{GH}:flags=lanczos" + (f",eq={eq}" if eq else "")
    re_rel = S.get("reel_end")
    under = S.get("music") and S.get("music_mode") == "under"  # absolute time the reel stops playing: bottom panel freezes on its last frame afterwards
    freeze = (f",trim=duration={round(re_rel - t0, 2)},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={round(dur - (re_rel - t0) + 1, 2)}" if re_rel else "")
    if S.get("game_fit") == "blur":  # whole reel visible, blurred copy fills the sides (reaction-to-reels videos)
        gpart = (f"[1:v]crop={gw}:{gh}:{gx}:{gy},fps={FPS},setsar=1{freeze},split=2[g1][g2];"
                 f"[g1]scale={W}:{GH}:force_original_aspect_ratio=increase,crop={W}:{GH},boxblur=28:4,eq=brightness=-0.25[gb];"
                 f"[g2]scale={W}:{GH}:force_original_aspect_ratio=decrease:flags=lanczos" + (f",eq={eq}" if eq else "") + "[gf];"
                 "[gb][gf]overlay=(W-w)/2:(H-h)/2,setsar=1[g];")
    else:
        gpart = f"[1:v]{gfilter},fps={FPS},setsar=1[g];"
    if S.get("face_cut"):  # blurred background behind the person: face.mp4 (already cropped to WxFH) + face-cut.webm (alpha)
        fi = 3 if (S.get("music") and (re_rel or S.get("music_mode") == "under")) else 2
        fsrc = (f"[{fi}:v]fps={FPS},gblur=sigma={S.get('bg_blur', 7)},eq=brightness=-0.04[fbg];"
                f"[fbg][{fi + 1}:v]overlay=0:0:format=auto[fcomp];[fcomp]scale={W * 2}:{FH * 2}:flags=bicubic,")
    else:
        fsrc = f"[0:v]crop={fw}:{fh}:{fx}:{fy},scale={fw * 2}:{fh * 2}:flags=bicubic,"
    fc = (
        fsrc +
        f"fps={FPS},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{FH}:fps={FPS},setsar=1[f];"
        + gpart +
        f"[f][g]vstack=inputs=2:shortest=1,setpts=PTS/{speed},fps={FPS},format=yuv420p[v];"
        + (f"[0:a]highpass=f=80,equalizer=f=300:t=q:w=1:g=-3,equalizer=f=3200:t=q:w=0.9:g=5,equalizer=f=7500:t=h:w=0.7:g=4,"
         f"volume={S.get('voice_gain_db', 8)}dB,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=200,alimiter=limit=0.9,aresample=48000,asplit=3[vo][vo2][vo3];"
         if S.get("voice_eq") == "clear" else
         f"[0:a]highpass=f=90,afftdn=nf=-28,volume={S.get('voice_gain_db', 28)}dB,"
         f"acompressor=threshold=-20dB:ratio=3:attack=5:release=150,alimiter=limit=0.9,aresample=48000,asplit=3[vo][vo2][vo3];") +
        f"[1:a]volume={S.get('game_db', -9)}dB,aresample=48000[gm];"
        f"[gm][vo2]sidechaincompress=threshold=0.02:ratio={S.get('duck_ratio', 6)}:attack=10:release=250[gd];"
        + (f"[2:a]atrim=0:{round(out_dur, 2)},asetpts=PTS-STARTPTS,volume={S.get('music_db', -20)}dB,"
           f"afade=t=in:d=0.8,afade=t=out:st={round(out_dur - 0.8, 2)}:d=0.8,aresample=48000,aformat=channel_layouts=stereo[mu0];"
           f"[gd]asplit=2[gd1][gk];[vo3][gk]amix=inputs=2:normalize=0[key];"
           f"[mu0][key]sidechaincompress=threshold=0.02:ratio=4:attack=10:release=300[mu];"
           f"[vo][gd1][mu]amix=inputs=3:normalize=0,atempo={speed},afade=t=out:st={out_dur - 0.3}:d=0.3[a]"
           if S.get("music") and S.get("music_mode") == "under" else
           f"[2:a]atrim=0:{round(out_dur - (re_rel - t0), 2)},asetpts=PTS-STARTPTS,volume={S.get('music_db', -17)}dB,"
           f"afade=t=in:d=0.5,afade=t=out:st={round(out_dur - (re_rel - t0) - 0.5, 2)}:d=0.5,"
           f"adelay={int((re_rel - t0) * 1000)}|{int((re_rel - t0) * 1000)},aresample=48000,aformat=channel_layouts=stereo[mu0];"
           f"[mu0][vo3]sidechaincompress=threshold=0.02:ratio=3:attack=10:release=300[mu];"
           f"[vo][gd][mu]amix=inputs=3:normalize=0,atempo={speed},afade=t=out:st={out_dur - 0.3}:d=0.3[a]"
           if S.get("music") and re_rel else
           f"[vo3]anullsink;[vo][gd]amix=inputs=2:normalize=0,atempo={speed},afade=t=out:st={out_dur - 0.3}:d=0.3[a]")
    )
    out = folder / "base.mkv"
    face_in = (["-i", str(folder / "face.mp4"), "-c:v", "libvpx-vp9", "-i", str(folder / "face-cut.webm")] if S.get("face_cut") else [])
    under = S.get("music") and S.get("music_mode") == "under"
    music_in = ["-stream_loop", "-1", "-i", str(CH / S["music"])] if S.get("music") and (re_rel or under) else []
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(dur), "-i", str(CH / S["face"]),
         "-ss", str(t0), "-t", str(dur), "-i", str(CH / S["game"]), *music_in, *face_in, "-filter_complex", fc,
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", str(out)])
    return out


def append_laugh(S, base, folder):
    """content -> laugh clip (blurred fill behind the letterboxed clip) -> END s hold for the subscribe end card."""
    lg = CH / S["laugh"]
    band = S.get("laugh_band", [1080, 1046, 0, 258])
    out = folder / "base_ext.mkv"
    fc = (f"[1:v]fps={FPS},setsar=1,format=yuv420p,split=2[a][b];"
          f"[a]crop={band[0]}:{band[1]}:{band[2]}:{band[3]},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=40:6,eq=brightness=-0.3[bg];"
          f"[b]crop={band[0]}:{band[1]}:{band[2]}:{band[3]}[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,tpad=stop_mode=clone:stop_duration={END}[lv];"
          f"[1:a]loudnorm=I=-17:TP=-3,aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur={END}[la];"
          f"[0:v][0:a][lv][la]concat=n=2:v=1:a=1[v][a]")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-i", str(lg), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", str(out)])
    return out


def caption_html(caps, t0, speed=1.0):
    items, data = [], []
    for i, c in enumerate(caps):
        a, b, text = c[0], c[1], c[2]
        color = c[3] if len(c) > 3 else "white"
        parts = re.split(r"(\*[^*]+\*)", text)
        html = ""
        for p in parts:
            if p.startswith("*"):
                html += f'<span class="k3d">{escape(p.strip("*"))}</span>'
            elif p.strip():
                html += escape(p)
            else:
                html += p
        items.append(f'<div id="c{i}" class="cap {color}">{html}</div>')
        data.append([round((a - t0) / speed, 2), round((b - t0) / speed, 2)])
    return "\n".join(items), data


def main():
    spec = Path(sys.argv[1]).resolve()
    global FPS
    S = json.loads(spec.read_text())
    FPS = int(S.get("fps", FPS))
    folder = spec.parent
    folder.mkdir(parents=True, exist_ok=True)
    t0 = S["t0"]
    speed = S.get("speed", 1.0)
    dur = round(S["dur"] / speed, 2)  # output length
    base = (folder / "base.mkv") if S.get("base_ready") else build_base(S, folder)  # base_ready: built by make_short4.py
    if S.get("laugh"):
        base = append_laugh(S, base, folder)
        lp = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(CH / S["laugh"])],
                            capture_output=True, text=True).stdout.strip()
        dur = round(dur + float(lp) + END, 2)  # overlay (and end card at the very end) now covers content + laugh + hold
        S["_content"] = round(S["dur"] / speed, 2)

    caps_html, caps = caption_html(S["caps"], t0, speed)
    bursts = [[round((t - t0) / speed, 2), e] for t, e in S.get("bursts", [])]
    hook = S.get("hook", "")
    sfx = [["r-pop-big", 0.1, 0.3], ["r-whoosh", 0.05, 0.2]] if hook else []
    for i, (a, b) in enumerate(caps):
        if S.get("cap_style", "carry") == "carry" and i % 2:
            continue
        sfx.append(["r-pop" if i % 2 else "r-pop-big", round(a, 2), 0.16])
    for t, e in bursts:
        sfx += [["r-boom", t, 0.2], ["r-sparkle", round(t + 0.05, 2), 0.16]]
    sfx += [["r-whoosh", round((t - t0) / speed, 2), 0.14] for t in S.get("sfx_at", [])]  # soft whoosh on hard-cut zooms (Style 4)
    sfx += [["r-riser", round(dur - END - 0.9, 2), 0.2], ["r-pop-big", round(dur - END + 0.1, 2), 0.3],
            ["r-sub", round(dur - END + 1.3, 2), 0.35]] + \
        [["r-pop", round(dur - END + 1.75 + 0.22 * k, 2), 0.25] for k in range(3)]

    ov = folder / "ov"
    (ov / "assets").mkdir(parents=True, exist_ok=True)
    src = CH / "projects/ep01/assets"
    for f in ["anton.woff2", "lilita-one.woff2", "poppins-black.woff2"]:
        (ov / "assets" / f).write_bytes((src / "fonts" / f).read_bytes())
    for n in {s[0] for s in sfx}:
        (ov / "assets" / f"{n}.wav").write_bytes((src / "sfx" / f"{n}.wav").read_bytes())
    emo = sorted({e for _, e in bursts})
    for e in emo:
        (ov / "assets" / f"{e}.webp").write_bytes((src / "emoji" / f"{e}.webp").read_bytes())
    (ov / "assets" / "profile.png").write_bytes((src / "profile-photo.png").read_bytes())
    (ov / "hyperframes.json").write_text((CH / "projects/ep01/intro/hyperframes.json").read_text())
    (ov / "package.json").write_text('{"name":"short3-ov","private":true,"type":"module"}\n')
    audio = "\n".join(f'<audio id="s{i}" class="clip" src="assets/{n}.wav" data-start="{max(0, at)}" data-duration="1.2" '
                      f'data-track-index="{5 + i % 6}" data-volume="{v}"></audio>' for i, (n, at, v) in enumerate(sfx))
    emo_html = "".join(f'<img id="e{i}" class="emo" src="assets/{e}.webp" alt="">' for i, (_, e) in enumerate(bursts))
    data = {"T": dur, "E": END, "caps": caps, "bursts": [t for t, _ in bursts], "seam": S.get("face_h", 800)}
    html = (TEMPLATE.replace("{{T}}", str(dur)).replace("{{CAPS}}", caps_html).replace("{{AUDIO}}", audio)
            .replace("{{EMO}}", emo_html).replace("{{DATA}}", json.dumps(data)).replace("{{TAG}}", escape(S.get("tag", ""))).replace("{{TAGDISPLAY}}", "block" if S.get("tag") else "none")
            .replace("{{CH}}", escape(S.get("channel", "THE REAL SAGAR")))
            .replace("{{TITLE}}", escape(S.get("title", ""))).replace("{{TITLEY}}", str(S.get("title_y", 380))).replace("{{TITLESIZE}}", str(S.get("title_size", 84))).replace("{{TITLEDISPLAY}}", "block" if S.get("title") else "none")
            .replace("{{CAPSTYLE}}", S.get("cap_style", "carry")).replace("{{HOOK}}", escape(hook))
            .replace("{{END1}}", escape(S.get("end_l1", "FULL VIDEO 👇"))).replace("{{END2}}", escape(S.get("end_l2", "YOUTUBE PE DEKHO"))).replace("{{SEAM}}", str(S.get("face_h", 800))))
    (ov / "index.html").write_text(html)
    env = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1"}
    if os.environ.get("S3_CHECK_ONLY"):
        subprocess.run(HFCLI + ["check"], cwd=ov, env=env)
        return
    run_env = dict(env)
    subprocess.run(HFCLI + ["render", "--format", "webm", "--fps", str(FPS), "-o", "../overlay.webm"], cwd=ov, check=True,
                   env=run_env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = CH / "Export" / f"{S['name']}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(base), "-c:v", "libvpx-vp9", "-i", str(folder / "overlay.webm"),
         "-filter_complex",
         "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
         "[1:a]aresample=48000,aformat=channel_layouts=stereo[oa];[0:a]aformat=channel_layouts=stereo[ba];"
         "[ba][oa]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-2:LRA=9[a]",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)])
    level_to(out)
    print("saved", out, dur, "s", flush=True)


TEMPLATE = r"""<!doctype html>
<html><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face { font-family: "Anton"; src: url("assets/anton.woff2") format("woff2"); }
@font-face { font-family: "Lili"; src: url("assets/lilita-one.woff2") format("woff2"); }
@font-face { font-family: "PB"; src: url("assets/poppins-black.woff2") format("woff2"); font-weight: 900; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
#root { position: relative; width: 1080px; height: 1920px; font-family: "PB", sans-serif; }
.neon .cap, .cap { position: absolute; left: 30px; width: 1020px; top: calc({{SEAM}}px + 26px); text-align: center; opacity: 0;
  font-family: "Anton", sans-serif; font-size: 104px; line-height: 1.05; letter-spacing: .01em; color: #ffe600;
  -webkit-text-stroke: 9px #000; paint-order: stroke fill;
  text-shadow: 0 6px 0 #000, 0 0 30px rgba(230,255,0,.55), 0 12px 26px rgba(0,0,0,.65); }
.k3d { display: inline-block; font-family: "Lili", sans-serif; font-size: 1.14em; color: #fff; margin: 0 6px;
  -webkit-text-stroke: 10px #3a1500; paint-order: stroke fill;
  text-shadow: 0 2px 0 #c76a00, 0 4px 0 #c76a00, 0 6px 0 #b45a00, 0 8px 0 #b45a00, 0 10px 0 #8a4200, 0 12px 0 #8a4200,
    0 14px 0 #5a2a00, 0 26px 30px rgba(0,0,0,.7), 0 0 36px rgba(255,200,0,.6); }
.carry .cap { top: calc({{SEAM}}px - 44px); font-family: "PB", sans-serif; font-weight: 900; font-size: 62px; line-height: 1.05;
  letter-spacing: 0; -webkit-text-stroke: 11px #000; text-shadow: 0 5px 0 #000, 0 8px 14px rgba(0,0,0,.55); color: #fff; }
.carry .cap.white { color: #fff; } .carry .cap.yellow { color: #ffe600; } .carry .cap.cyan { color: #19e6ff; }
.carry .cap.purple { color: #b84dff; }
#hook { position: absolute; left: 40px; width: 1000px; top: calc({{SEAM}}px - 150px); text-align: center; opacity: 0;
  font-family: "PB", sans-serif; font-weight: 900; font-size: 92px; line-height: 1.08; color: #ffe600;
  -webkit-text-stroke: 16px #000; paint-order: stroke fill; text-shadow: 0 9px 0 #000, 0 14px 30px rgba(0,0,0,.7); }
#title { position: absolute; left: 40px; width: 1000px; top: {{TITLEY}}px; text-align: center; color: #fff;
  font-family: "PB", sans-serif; font-weight: 900; font-size: {{TITLESIZE}}px; line-height: 1.1; letter-spacing: 0; display: {{TITLEDISPLAY}}; }
#tag { position: absolute; right: 30px; top: 30px; padding: 10px 22px; border-radius: 30px; background: #ff0033;
  color: #fff; font-size: 32px; opacity: 0; box-shadow: 0 6px 16px rgba(0,0,0,.4); }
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
<div id="root" class="{{CAPSTYLE}}" data-composition-id="main" data-start="0" data-duration="{{T}}" data-width="1080" data-height="1920">
 <div id="layer" class="clip" data-start="0" data-duration="{{T}}" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="tag" style="display:{{TAGDISPLAY}}">{{TAG}}</div>
  <div id="title">{{TITLE}}</div>
  <div id="hook">{{HOOK}}</div>
  {{CAPS}}
  {{EMO}}
  <div id="endc">
   <div class="l1">{{END1}}</div>
   <div class="l2">{{END2}}</div>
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
tl.fromTo("#tag", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)", ...IR }, 2.4);
tl.to("#tag", { opacity: 0, duration: 0.2 }, 8);
D.caps.forEach(([a, b], i) => {
  const el = "#c" + i;
  tl.fromTo(el, { opacity: 0, scale: 0.6, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.1, ease: "back.out(3)", ...IR }, a);
  tl.to(el, { opacity: 0, duration: 0.06 }, Math.max(a + 0.2, Math.min(b, E0) - 0.04));
});
if (document.querySelector("#hook").textContent.trim()) {
  tl.fromTo("#hook", { opacity: 0, scale: 0.3, rotation: -6 }, { opacity: 1, scale: 1, rotation: -2, duration: 0.3, ease: "back.out(2.4)", ...IR }, 0.1);
  tl.to("#hook", { scale: 1.06, duration: 0.5, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0.5);
  tl.to("#hook", { opacity: 0, scale: 1.2, filter: "blur(10px)", duration: 0.2 }, 2.55);
}
const spots = [[150, 120], [820, 140], [140, 1300], [830, 1250]];
D.bursts.forEach((t, i) => {
  const [x, y] = spots[i % 4];
  tl.fromTo("#e" + i, { opacity: 0, x, y, scale: 0.2, rotation: -30 },
    { opacity: 1, scale: 1, rotation: 8, duration: 0.25, ease: "back.out(2.6)", ...IR }, t);
  tl.to("#e" + i, { y: y - 120, opacity: 0, duration: 0.5, ease: "power1.in" }, t + 1.1);
});
tl.fromTo("#endc", { opacity: 0 }, { opacity: 1, duration: 0.25, ...IR }, E0);
tl.fromTo(["#endc .l1", "#endc .l2"], { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.25, stagger: 0.1, ease: "back.out(2)", ...IR }, E0 + 0.05);
tl.fromTo("#endc .yt", { scale: 0.3 }, { scale: 1, duration: 0.3, ease: "back.out(2.2)", ...IR }, E0 + 0.25);
tl.fromTo("#endc .pp", { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(2.2)", ...IR }, E0 + 0.45);
tl.fromTo("#ytb", { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)", ...IR }, E0 + 0.8);
tl.to("#ytb", { scale: 0.9, duration: 0.07 }, E0 + 1.25);
tl.set("#ytb", { opacity: 0 }, E0 + 1.32);
tl.fromTo("#ytd", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.12, ...IR }, E0 + 1.32);
document.querySelectorAll("#igb div").forEach((el, i) =>
  tl.fromTo(el, { opacity: 0, scale: 0.3, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.25, ease: "back.out(2.5)", ...IR }, E0 + 1.75 + i * 0.22));
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
"""

if __name__ == "__main__":
    main()
