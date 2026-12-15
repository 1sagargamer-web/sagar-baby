"""Cut a long ElevenLabs read into kept segments, tighten pauses, speed up a little, join into voice.wav + timeline.json
(compatible with build_ad2.py). Usage: python3 tools/assemble_voice.py voices/ad4/eleven.mp3 voices/ad4/t.json projects/ad4-plan.json voices/ad4
plan: {"tempo":1.15,"gap_in":0.1,"gap_between":0.2,"lines":[{"id":"l1","cap":"...","segs":[0,1,2]}, ...]}"""
import json, subprocess, sys
import numpy as np
from pathlib import Path
mp3, tj, planp, out = sys.argv[1], json.load(open(sys.argv[2])), json.load(open(sys.argv[3])), Path(sys.argv[4])
T, gin, gbt = planp["tempo"], planp["gap_in"], planp["gap_between"]
segs, words = tj["segments"], tj["words"]
def seg_words(i):
    s = segs[i]; return [w for w in words if w["start"] >= s["start"] - 0.08 and w["end"] <= s["end"] + 0.12]
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
(out / "seg").mkdir(exist_ok=True)
SR = 16000
_raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
X = np.frombuffer(_raw, dtype=np.float32); HOP = SR // 200
RMS = np.sqrt(np.convolve(X ** 2, np.ones(HOP) / HOP, mode="same"))
def quiet(lo, hi):
    # quietest point (centre of the lowest-energy 10 ms) between lo and hi seconds
    lo, hi = max(0.0, lo), max(lo + 0.01, hi)
    i0, i1 = int(lo * SR), min(len(RMS), int(hi * SR))
    return (i0 + int(np.argmin(RMS[i0:i1]))) / SR
pieces, tl, t = [], [], 0.0
for L in planp["lines"]:
    line_start, lw, sp_start, sp_end = t, [], None, None
    for k, i in enumerate(L["segs"]):
        ws = seg_words(i); a, b = ws[0]["start"], ws[-1]["end"]
        prev_end = seg_words(i - 1)[-1]["end"] if i > 0 and seg_words(i - 1) else 0
        next_start = seg_words(i + 1)[0]["start"] if i + 1 < len(segs) and seg_words(i + 1) else b + 1
        ca = quiet(max(prev_end, a - 0.25), a - 0.02) if i > 0 else max(0.0, a - 0.06)
        cb = quiet(b + 0.03, min(next_start - 0.01, b + 0.45))
        if cb <= b + 0.03: cb = b + 0.12
        f = out / "seg" / f"s{i:02d}.wav"
        d_in = (cb - ca) / T
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ca:.3f}", "-t", f"{cb - ca:.3f}", "-i", mp3, "-af",
                        f"highpass=f=70,atempo={T},afade=t=in:d=0.006,afade=t=out:st={max(0, d_in - 0.02):.3f}:d=0.02",
                        "-ar", "48000", "-ac", "1", str(f)], check=True)
        d = dur(f); pieces.append((f, gin if k < len(L["segs"]) - 1 else gbt))
        for w in ws:
            lw.append({"t": w["text"], "s": round(t + (w["start"] - ca) / T, 3), "e": round(t + (w["end"] - ca) / T, 3)})
        if sp_start is None: sp_start = t + (a - ca) / T
        sp_end = t + (b - ca) / T
        t += d + (gin if k < len(L["segs"]) - 1 else gbt)
    tl.append({"id": L["id"], "start": round(line_start, 3), "end": round(t - gbt, 3), "speech_start": round(sp_start, 3),
               "speech_end": round(sp_end, 3), "cap": L["cap"], "words": lw})
ins = []; flt = ""
for n, (f, g) in enumerate(pieces):
    ins += ["-i", str(f)]; flt += f"[{n}:a]apad=pad_dur={g}[a{n}];"
flt += "".join(f"[a{n}]" for n in range(len(pieces))) + f"concat=n={len(pieces)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", flt, "-map", "[o]", "-ar", "48000", str(out / "voice.wav")], check=True)
total = dur(out / "voice.wav")
json.dump({"total": round(total - gbt, 3), "lines": tl}, open(out / "timeline.json", "w"), ensure_ascii=False, indent=1)
print("voice.wav", round(total, 2), "s; lines:", [(e["id"], e["start"], e["end"]) for e in tl])
