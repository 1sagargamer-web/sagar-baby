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
  "out": "projects/ep01/work/body.mp4",
  "segments": [
    {"in": 96.0, "out": 118.0, "layout": "split"},            # reel card left, Sagar right
    {"in": 118.0, "out": 124.5, "layout": "face", "zoom": 1.15, "shake": 0.0}   # Sagar full screen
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
            f"[1:v]crop={cw}:{ch}:{cx}:{cy},scale={card_w}:{card_h},format=rgba[c0];"
            f"[2:v]scale={card_w}:{card_h},format=gray[mk];"
            f"[c0][mk]alphamerge[card];"
            f"[3:v]scale={card_w + 12}:{card_h + 12}[bd];"
            f"[base][bd]overlay=34:31[b2];"
            f"[b2][card]overlay=40:37:format=auto,format=yuv420p[v]",
            [str(mask), str(border)],
        )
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
    return f"[0:v]{crop},scale={W}:{H}:flags=lanczos,format=yuv420p[v]", []


def main() -> None:
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text())
    base = spec_path.parent.parent.parent  # channel folder
    face, memes = base / spec["face"], base / spec["memes"]
    out = base / spec["out"]
    parts = Path(str(out) + ".parts")
    parts.mkdir(parents=True, exist_ok=True)
    cw, ch = spec["reel_crop"][:2]
    mask, border = card_assets(parts, round(cw * 1006 / ch / 2) * 2, 1006)
    look = spec.get("look", "eq=gamma=1.06:contrast=1.03:saturation=1.03")
    names = []
    for k, seg in enumerate(spec["segments"]):
        a, b = seg["in"], seg["out"]
        dur = round(b - a, 3)
        part = parts / f"p{k:04d}.mp4"
        names.append(part)
        meta = part.with_suffix(".json")
        key = json.dumps({k: seg.get(k) for k in ("in", "out", "layout", "zoom", "shake", "face")}, sort_keys=True)
        if part.exists() and meta.exists() and meta.read_text() == key:
            continue  # this piece is already made with the same settings
        vg, extra = video_graph(seg, spec, mask, border)
        vg = vg.replace("[0:v]", f"[0:v]{look},", 1)
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{dur}", "-i", str(face),
               "-ss", f"{a}", "-t", f"{dur}", "-i", str(memes)]
        for e in extra:
            cmd += ["-loop", "1", "-t", f"{dur}", "-i", e]
        cmd += ["-filter_complex", vg + ";" + audio_graph(dur, spec), "-map", "[v]", "-map", "[a]",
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
