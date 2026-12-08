"""Cut and lay out the main part of a THE REAL SAGAR reaction video with FFmpeg (fast, no browser).

Usage:
    python3 scripts/make_reaction_body.py projects/<video>/edl.json

edl.json:
{
  "face": "Raw/ep01/face.mkv",            # Sagar's face cam with his voice (paths relative to the channel folder)
  "memes": "Raw/ep01/memes.mkv",          # screen recording with the reels and their sound
  "reel_crop": [558, 992, 681, 40],       # w, h, x, y of the vertical reel on the screen recording
  "face_center": [490, 446],              # default face position; a segment may set "face": [x, y]
  "voice_gain_db": 6, "meme_gain_db": -5, # base levels before ducking
  "center_face": true, "feather": "projects/ep01/work/feather.png",   # face layout: Sagar centred
  "out": "projects/ep01/work/body.mp4",
  "segments": [
    {"in": 96.0, "out": 118.0, "layout": "split"},            # reel card left, Sagar right
    {"in": 118.0, "out": 124.5, "layout": "face", "zoom": 1.15, "shake": 0.0,   # Sagar full screen
     "overlay": {"src": "projects/ep01/ov/f12.webm", "delay": 0.4}}            # optional 3D words + sounds on top
  ]
}
Every segment is cut from both files at the same source time (the files were recorded together). The meme sound
is ducked under Sagar's voice (sidechain). Each segment gets 12 ms audio fades so cuts do not click.
Pieces are written to <out>.parts/ and joined; the final audio is levelled to about -14 LUFS.
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent.parent
W, H = 1920, 1080


def card_assets(folder: Path, w: int, h: int, radius: int = 34, border: int = 6):
    folder.mkdir(parents=True, exist_ok=True)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius, fill=255)
    mask.save(folder / "card-mask.png")
    bw, bh = w + 2 * border, h + 2 * border
    frame = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius + border, fill=(255, 255, 255, 255))
    d.rounded_rectangle([border, border, bw - 1 - border, bh - 1 - border], radius, fill=(0, 0, 0, 0))
    frame.save(folder / "card-border.png")
    return folder / "card-mask.png", folder / "card-border.png"


def audio_graph(seg_dur, spec):
    vg, mg = spec.get("voice_gain_db", 6), spec.get("meme_gain_db", -5)
    fade = f"afade=t=in:d=0.012,afade=t=out:st={max(0, seg_dur - 0.012):.3f}:d=0.012"
    return (
        f"[0:a]aresample=48000,pan=mono|c0=0.5*c0+0.5*c1,highpass=f=80,"
        f"acompressor=threshold=-24dB:ratio=3:attack=5:release=120:makeup=1,volume={vg}dB,asplit=2[vo][vsc];"
        f"[1:a]aresample=48000,volume={mg}dB,aformat=channel_layouts=stereo[m];"
        f"[m][vsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400:makeup=1[md];"
        f"[vo]aformat=channel_layouts=stereo[vs];"
        f"[vs][md]amix=inputs=2:normalize=0,{fade}[a]"
    )


def video_graph(seg, spec, mask, border):
    cw, ch, cx, cy = spec["reel_crop"]
    fx, fy = seg.get("face", spec["face_center"])  # per-segment face position (from face tracking)
    zoom = seg.get("zoom", 1.0)
    if seg["layout"] == "split":
        # card: reel scaled to 1006 px high, rounded, white border, left side
        card_h = 1006
        card_w = round(cw * card_h / ch / 2) * 2
        s = spec.get("split_scale", 1.05)  # face moved right so it sits at x ~ 1290
        sw, sh = round(W * s / 2) * 2, round(H * s / 2) * 2
        ox, oy = round(1290 - fx * s), round(540 - fy * s)
        ox, oy = min(ox, 0) if ox < 0 else ox, max(min(oy, 0), H - sh)
        return (
            f"[0:v]split=2[f1][f2];"
            f"[f1]scale=480:270,boxblur=12:2,scale={W}:{H},eq=brightness=-0.12:saturation=0.8[bg];"
            f"[f2]scale={sw}:{sh}[fs];"
            f"[bg][fs]overlay={ox}:{oy}[base];"
            # hold the first/last real reel frame: just before the reel opens and after it closes the screen shows
            # the chat app (green), which must never appear in the card
            f"[1:v]trim=start=0.25:end={max(0.5, seg['out'] - seg['in'] - 0.5):.3f},setpts=PTS-STARTPTS,"
            f"tpad=start_duration=0.25:start_mode=clone:stop_duration=0.6:stop_mode=clone,"
            f"crop={cw}:{ch}:{cx}:{cy},scale={card_w}:{card_h},format=rgba[c0];"
            f"[2:v]scale={card_w}:{card_h},format=gray[mk];"
            f"[c0][mk]alphamerge[card];"
            f"[3:v]scale={card_w + 12}:{card_h + 12}[bd];"
            f"[base][bd]overlay=x='34-660*pow(max(0\\,1-t/0.28)\\,3)':y=31:eval=frame[b2];"
            f"[b2][card]overlay=x='40-660*pow(max(0\\,1-t/0.28)\\,3)':y=37:format=auto:eval=frame,format=yuv420p[v]",
            [str(mask), str(border)],
        )
    if spec.get("center_face"):
        # Sagar centred: frame scaled by the base zoom and shifted so the face sits at x ~ 870; a gap on the left
        # is filled with the smeared, blurred left edge (wall), joined with an 80 px feather. Extra zoom on top.
        bz = spec.get("center_base_zoom", 1.22)
        sw, sh = round(W * bz / 2) * 2, round(H * bz / 2) * 2
        shift = 870 - fx * bz
        ox, cx0 = (int(shift), 0) if shift > 0 else (0, int(min(-shift, sw - W)))
        oy = int(max(H - sh, min(0, 560 - fy * bz)))
        fw = ox + 120
        cwz, chz = round(W / zoom / 2) * 2, round(H / zoom / 2) * 2
        x0, y0 = (W - cwz) // 2 + int((870 - W / 2) * (1 - 1 / zoom)), int((H - chz) * 0.42)
        x0 = min(max(x0, 0), W - cwz)
        shake = seg.get("shake", 0)
        xs = f"{x0}+if(lt(t\\,0.3)\\,{shake}*sin(t*90)\\,0)" if shake else str(x0)
        ys = f"{y0}+if(lt(t\\,0.3)\\,{shake}*cos(t*70)\\,0)" if shake else str(y0)
        g = (f"[0:v]scale={sw}:{sh}:flags=lanczos,crop={W}:{H}:{cx0}:{-oy},split[fa][fb];"
             f"[fa]crop=40:{H}:0:0,scale={max(fw, 2)}:{H},boxblur=20:3,eq=brightness=-0.03,pad={W}:{H}:0:0[fbg];"
             f"[fb]crop={W - ox}:{H}:0:0,format=rgba[fm0];[4:v]scale={W - ox}:{H},format=gray[fmk];"
             f"[fm0][fmk]alphamerge[fmv];[fbg][fmv]overlay={ox}:0[cen];"
             f"[cen]crop={cwz}:{chz}:'max(0\\,min({W - cwz}\\,{xs}))':'max(0\\,min({H - chz}\\,{ys}))',"
             f"scale={W}:{H}:flags=lanczos,format=yuv420p[v]")
        return g, ["__mask__", "__border__", spec["feather"]]
    # face full screen, optional zoom (crop around the face) and a short shake at the start
    cwz, chz = round(W / zoom / 2) * 2, round(H / zoom / 2) * 2
    x0 = min(max(fx - cwz // 2, 0), W - cwz)
    y0 = min(max(fy - chz // 2, 0), H - chz)
    shake = seg.get("shake", 0)
    if shake:
        xs = f"{x0}+if(lt(t\\,0.3)\\,{shake}*sin(t*90)\\,0)"
        ys = f"{y0}+if(lt(t\\,0.3)\\,{shake}*cos(t*70)\\,0)"
        crop = f"crop={cwz}:{chz}:'max(0\\,min({W - cwz}\\,{xs}))':'max(0\\,min({H - chz}\\,{ys}))'"
    else:
        crop = f"crop={cwz}:{chz}:{x0}:{y0}"
    sad = ",hue=s=0,eq=brightness=-0.09:contrast=1.15,vignette=angle=0.7" if seg.get("sad") else ""
    return f"[0:v]{crop},scale={W}:{H}:flags=lanczos{sad},format=yuv420p[v]", []


def main() -> None:
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    base = spec_path.parent.parent.parent  # channel folder
    face, memes = base / spec["face"], base / spec["memes"]
    out = base / spec["out"]
    parts = base / spec["parts"] if spec.get("parts") else Path(str(out) + ".parts")  # shared piece cache
    parts.mkdir(parents=True, exist_ok=True)
    cw, ch = spec["reel_crop"][:2]
    mask, border = card_assets(parts, round(cw * 1006 / ch / 2) * 2, 1006)
    look = spec.get("look", "eq=gamma=1.06:contrast=1.03:saturation=1.03")
    names = []
    for k, seg in enumerate(spec["segments"]):
        a, b = seg["in"], seg["out"]
        dur = round(b - a, 3)
        part = parts / (f"s{seg['in']:.2f}-{seg['out']:.2f}-{seg['layout'][0]}.mp4" if spec.get("parts") else f"p{k:04d}.mp4")
        names.append(part)
        meta = part.with_suffix(".json")
        key = json.dumps({k: seg.get(k) for k in ("in", "out", "layout", "zoom", "shake", "face", "overlay", "sfx", "sad")}
                         | {"center": spec.get("center_face", False), "v": 2,
                            "card": 2 if seg["layout"] == "split" else 0}, sort_keys=True)
        if part.exists() and meta.exists() and meta.read_text() == key:
            continue  # this piece is already made with the same settings
        vg, extra = video_graph(seg, spec, mask, border)
        vg = vg.replace("[0:v]", f"[0:v]{look},", 1)
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{dur}", "-i", str(face),
               "-ss", f"{a}", "-t", f"{dur}", "-i", str(memes)]
        for e in extra:
            e = {"__mask__": str(mask), "__border__": str(border)}.get(e, e)
            cmd += ["-loop", "1", "-t", f"{dur}", "-i", e]
        ov = seg.get("overlay")  # transparent 3D words / emoji for this segment (WebM with alpha)
        if ov:
            n_in = 2 + len(extra)
            # t0 = position in the overlay at the start of this segment (negative: overlay starts later)
            t0 = ov.get("t0", -ov.get("delay", 0))
            delay = max(0.0, -t0)
            if t0 > 0:
                cmd += ["-ss", f"{t0}"]
            cmd += ["-itsoffset", f"{delay}", "-c:v", "libvpx-vp9", "-i", str(base / ov["src"])]
            vg = vg.replace("format=yuv420p[v]", "format=yuv420p[vb]", 1) + \
                f";[vb][{n_in}:v]overlay=0:0:eof_action=pass:format=auto,format=yuv420p[v]"
            ov_audio = n_in
        ag = audio_graph(dur, spec)
        if ov:  # the overlay's own sound effects, mixed on top
            d_ms = int(max(0.0, -ov.get("t0", -ov.get("delay", 0))) * 1000)
            ag = ag.replace("[a]", "[a0]") + (f";[{ov_audio}:a]aresample=48000,aformat=channel_layouts=stereo,"
                                              f"adelay={d_ms}|{d_ms},apad[ova];[a0][ova]amix=inputs=2:normalize=0:duration=first[a]")
        sfx = seg.get("sfx", [])
        if sfx:
            first = len([c for c in cmd if c == "-i"])
            chains, labels = [], []
            for i, (wav, at, vol) in enumerate(sfx):
                cmd += ["-i", str(base / wav)]
                ms = int(max(0, at) * 1000)
                chains.append(f"[{first + i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},"
                              f"adelay={ms}|{ms}[sx{i}]")
                labels.append(f"[sx{i}]")
            assert ag.endswith("[a]")
            ag = (ag[:-3] + "[a1];" + ";".join(chains) +
                  f";[a1]{''.join(labels)}amix=inputs={len(labels) + 1}:normalize=0:duration=first[a]")
        cmd += ["-filter_complex", vg + ";" + ag, "-map", "[v]", "-map", "[a]",
                "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-g", "30",
                "-c:a", "pcm_s16le", "-ar", "48000", "-t", f"{dur}", str(part)]
        subprocess.run(cmd, check=True)
        meta.write_text(key)
        print(f"part {k + 1}/{len(spec['segments'])} {seg['layout']} {a:.2f}-{b:.2f}", flush=True)
    lst = parts / "list.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in names))
    joined = parts / "joined.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    str(joined)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(joined), "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    str(out)], check=True)
    print("saved", out)


if __name__ == "__main__":
    main()
