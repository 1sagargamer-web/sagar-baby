"""Join the chosen takes into one clip: snapped cuts, original colour (colour fix only with --color-fix), voice clean-up + level (Sagarnewshortavideomotion).
Usage: python3 channels/sagarnewshortavideomotion/scripts/cut_takes.py <spec.json> <raw_video> <out_dir> [--lufs -14] [--color-fix]
spec.json = {"segments": [{"id": "L1", "a": 15.95, "b": 19.29}, ...]}   (raw times)
Writes <out_dir>/face.mp4 (1080p30, colour fix, all-intra-ish for HyperFrames), voice.wav (-14 LUFS, peak < -1.5 dB),
segments.json (edited start/end of every segment + face centre in the raw frame). No music, no effects."""
import json, subprocess, sys
from pathlib import Path
import cv2, numpy as np, soundfile as sf
spec = json.load(open(sys.argv[1])); raw = sys.argv[2]; out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
target = float(sys.argv[sys.argv.index("--lufs") + 1]) if "--lufs" in sys.argv else -14.0
COLOR = ("colorbalance=rs=0.10:gs=0.02:bs=-0.30:rm=0.10:gm=0.01:bm=-0.30:rh=0.05:bh=-0.18,"
         "eq=brightness=0.07:contrast=1.08:saturation=0.85:gamma=1.22")
sh = lambda c: subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
sh(f'ffmpeg -y -v error -i "{raw}" -ac 1 -ar 16000 {out}/raw16k.wav')
x, sr = sf.read(f"{out}/raw16k.wav", dtype="float32")
hop = sr // 100
rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop])
def snap(t, lo, hi):
    i0, i1 = int((t + lo) * 100), int((t + hi) * 100)
    return (i0 + int(np.argmin(rms[i0:i1]))) / 100
segs = []
for s in spec["segments"]:
    a = snap(s["a"], -0.12, 0.06); b = snap(s["b"], -0.06, 0.12)
    b = a + round((b - a) * 30) / 30          # whole frames, so captions never drift
    segs.append({"id": s["id"], "a": a, "b": b})
face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(raw)
t0 = 0.0
for s in segs:
    d = s["b"] - s["a"]; s["start"] = round(t0, 3); s["end"] = round(t0 + d, 3); t0 += d
    pts = []; t = s["a"]
    while t < s["b"]:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); r, f = cap.read(); t += 0.25
        if not r: continue
        g = cv2.cvtColor(cv2.resize(f, (640, 360)), cv2.COLOR_BGR2GRAY)
        fs = face.detectMultiScale(g, 1.1, 5, minSize=(70, 70))
        if len(fs):
            X, Y, W, H = max(fs, key=lambda q: q[2] * q[3]); pts.append(((X + W / 2) * 3, (Y + H / 2) * 3))
    s["face_cx"], s["face_cy"] = (round(float(np.median([p[0] for p in pts])), 1), round(float(np.median([p[1] for p in pts])), 1)) if pts else (960.0, 400.0)
    s["a"], s["b"] = round(s["a"], 3), round(s["b"], 3)
# one small ffmpeg per segment (low memory), then join with the concat demuxer
tmp = out / "seg"; tmp.mkdir(exist_ok=True)
vcolor = ("," + COLOR) if "--color-fix" in sys.argv else ""   # default: ORIGINAL colour (Sagar)
lst = []
for i, sg in enumerate(segs):
    d = sg["b"] - sg["a"]
    sh(f'ffmpeg -y -v error -ss {sg["a"]:.4f} -t {d:.4f} -i "{raw}" -vf "fps=30{vcolor},format=yuv420p" '
       f'-af "afade=t=in:d=0.012,afade=t=out:st={d-0.025:.3f}:d=0.025" -c:v libx264 -crf 14 -preset fast -g 15 -c:a pcm_s16le {tmp}/s{i}.mkv')
    lst.append(f"file 's{i}.mkv'")
(tmp / "list.txt").write_text("\n".join(lst))
sh(f'ffmpeg -y -v error -f concat -safe 0 -i {tmp}/list.txt -c copy {out}/_cat.mkv')
sh(f'ffmpeg -y -v error -i {out}/_cat.mkv -c:v copy -af "highpass=f=80,acompressor=threshold=-21dB:ratio=3:attack=5:release=90:makeup=3,aformat=channel_layouts=mono" -c:a pcm_s16le {out}/_pre.mkv')
m = subprocess.run(f'ffmpeg -nostats -i {out}/_pre.mkv -af "pan=stereo|c0=c0|c1=c0,ebur128=peak=true" -f null -', shell=True, capture_output=True, text=True).stderr
lufs = float([l for l in m.splitlines() if " I:" in l][-1].split()[-2])
gain = target - lufs
sh(f'ffmpeg -y -v error -i {out}/_pre.mkv -af "pan=stereo|c0=c0|c1=c0,volume={gain:.2f}dB,alimiter=limit=0.84:level=disabled" -ar 48000 {out}/voice.wav')
sh(f'ffmpeg -y -v error -i {out}/_pre.mkv -an -c:v copy {out}/face.mp4')
m2 = subprocess.run(f'ffmpeg -nostats -i {out}/voice.wav -af ebur128=peak=true -f null -', shell=True, capture_output=True, text=True).stderr
res = [l.strip() for l in m2.splitlines() if (" I:" in l or "Peak:" in l)][-2:]
print("loudness before", lufs, "gain", round(gain, 2), "| after:", res)
json.dump(segs, open(f"{out}/segments.json", "w"), indent=1)
for s in segs: print(s)
