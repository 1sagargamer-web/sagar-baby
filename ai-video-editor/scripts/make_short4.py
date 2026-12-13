"""Style 4 Shorts for THE REAL SAGAR ("clip + cut-out reactor", reference: maze_irl Short, see Reference/style4-maze-notes.md).

Black 1080x1920 canvas, the reel/clip in a window across the middle, Sagar (face cam, background removed) sits INSIDE the clip at the
bottom-right, ONE static caption above the clip, hard-cut zoom (no animation) between wide shot and a tight shot on Sagar, 60 fps.
Then the same ending as Style 3 (laugh clip + subscribe card) through make_short3.py (base_ready).

Usage: python3 scripts/make_short4.py <short.json> [--prep-only]
short.json = Style 3 keys (name, face, game, t0, dur, game_crop, music, laugh, ...) plus:
  "title": "dada ji ne kya bol diya 😱", "title_y": 400,
  "win_y": 560, "cut_w": 720, "cut_x": 360 (left of the cut-out inside the window), "zoom": 1.75,
  "tight": [[a, b], ...]  (abs times of tight shots; default: auto from Sagar's voice),
  "face_cut": "face4-cut.webm" (made by --prep-only: face crop 1458x945 -> 720 wide -> hyperframes remove-background)
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent.parent
CH = HERE / "channels" / "main-channel"
HFCLI = ["node", str(HERE / ".agents/skills/hyperframes/scripts/plugin-cli.mjs")]
W, H, FPS = 1080, 1920, 60


def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def prep(S, folder):
    face4 = folder / "face4.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(S["t0"]), "-t", str(S["dur"]), "-i", str(CH / S["face"]), "-an", "-vf",
         "crop=1458:945:0:0,scale=720:-2,fps=30", "-c:v", "libx264", "-crf", "10", str(face4)])
    run(HFCLI + ["remove-background", str(face4), "-o", str(folder / "face4-cut.webm"), "--quality", "best"],
        env={**__import__("os").environ, "HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1"})


def auto_tight(S, folder):
    """tight shots where Sagar talks/laughs (like the reference: tight 1.6-6 s, wide 1.6-3.4 s)."""
    wav = folder / "voice.wav"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(S["t0"]), "-t", str(S["dur"]), "-i", str(CH / S["face"]), "-vn", "-ac", "1", "-ar", "16000", str(wav)])
    x, sr = sf.read(str(wav), dtype="float32")
    n = len(x) // (sr // 2)
    db = 20 * np.log10(np.sqrt((x[:n * (sr // 2)].reshape(n, -1) ** 2).mean(1)) + 1e-9)
    thr = np.percentile(db, 60)
    on = db > thr
    segs, st = [], None
    for i, v in enumerate(list(on) + [False]):
        if v and st is None:
            st = i
        if not v and st is not None:
            segs.append([st * 0.5, i * 0.5]); st = None
    mg = []
    for a, b in segs:  # join close ones, keep >= 1.6 s, wide start of 3 s
        if mg and a - mg[-1][1] < 1.6:
            mg[-1][1] = b
        else:
            mg.append([a, b])
    out = [[S["t0"] + a, S["t0"] + min(b, a + 6.0)] for a, b in mg if b - a >= 1.5 and a >= 3.0]
    return out


def build_base(S, folder):
    t0, dur = S["t0"], S["dur"]
    gx, gy, gw, gh = S["game_crop"]
    wh = int(round(W * gh / gw / 2) * 2)          # window height (clip scaled to full width)
    cw = S.get("cut_w", 720); cx = S.get("cut_x", W - cw)
    zoom = S.get("zoom", 1.75)
    tight = S.get("tight") or auto_tight(S, folder)
    S["tight"] = tight
    tz = "+".join(f"between(on/{FPS},{round(a - t0, 2)},{round(b - t0, 2)})" for a, b in tight) or "0"
    fx, fy = S.get("zoom_focus", [cx + cw * 0.55, wh * 0.62])  # centre of the tight shot (Sagar's face) in window pixels
    z = f"1+{zoom - 1}*min(1,{tz})"
    fc = (
        f"[1:v]crop={gw}:{gh}:{gx}:{gy},scale={W}:{wh}:flags=lanczos,fps={FPS},setsar=1[reel];"
        f"[2:v]fps={FPS},scale={cw}:-2:flags=lanczos,format=yuva420p[cut];"
        f"[reel][cut]overlay={cx}:{wh}-h:format=auto,format=yuv420p,scale={W * 2}:{wh * 2}:flags=bicubic,"
        f"zoompan=z='{z}':x='min(max({fx * 2}-iw/zoom/2,0),iw-iw/zoom)':y='min(max({fy * 2}-ih/zoom/2,0),ih-ih/zoom)':d=1:s={W}x{wh}:fps={FPS},"
        f"pad={W}:{H}:0:{S.get('win_y', 560)}:black,setsar=1,format=yuv420p[v];"
        f"[0:a]highpass=f=80,equalizer=f=300:t=q:w=1:g=-3,equalizer=f=3200:t=q:w=0.9:g=5,equalizer=f=7500:t=h:w=0.7:g=4,"
        f"volume={S.get('voice_gain_db', 8)}dB,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=200,alimiter=limit=0.9,"
        f"aresample=48000,asplit=3[vo][vo2][vo3];"
        f"[1:a]volume={S.get('game_db', 1)}dB,aresample=48000[gm];"
        f"[gm][vo2]sidechaincompress=threshold=0.02:ratio={S.get('duck_ratio', 2)}:attack=10:release=250[gd];"
        f"[3:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume={S.get('music_db', -22)}dB,afade=t=in:d=0.8,afade=t=out:st={dur - 0.8}:d=0.8,"
        f"aresample=48000,aformat=channel_layouts=stereo[mu0];"
        f"[gd]asplit=2[gd1][gk];[vo3][gk]amix=inputs=2:normalize=0[key];"
        f"[mu0][key]sidechaincompress=threshold=0.02:ratio=4:attack=10:release=300[mu];"
        f"[vo][gd1][mu]amix=inputs=3:normalize=0,afade=t=out:st={dur - 0.3}:d=0.3[a]"
    )
    out = folder / "base.mkv"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(dur), "-i", str(CH / S["face"]),
         "-ss", str(t0), "-t", str(dur), "-i", str(CH / S["game"]),
         "-c:v", "libvpx-vp9", "-i", str(folder / "face4-cut.webm"),
         "-stream_loop", "-1", "-i", str(CH / S["music"]),
         "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(dur),
         "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-c:a", "pcm_s16le", str(out)])
    return out


def main():
    spec = Path(sys.argv[1]).resolve()
    S = json.loads(spec.read_text())
    folder = spec.parent
    if "--prep-only" in sys.argv:
        prep(S, folder); return
    build_base(S, folder)
    S["sfx_at"] = [a for a, _ in S["tight"]]
    S["base_ready"] = True; S["fps"] = FPS; S["face_h"] = S.get("title_y", 380)
    S.setdefault("caps", []); S.setdefault("punch", []); S.setdefault("bursts", [])
    tmp = folder / "short.resolved.json"
    tmp.write_text(json.dumps(S, ensure_ascii=False, indent=1))
    run([sys.executable, str(HERE / "scripts/make_short3.py"), str(tmp)])


if __name__ == "__main__":
    main()
