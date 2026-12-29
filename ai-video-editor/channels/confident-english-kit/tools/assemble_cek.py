"""Cut Sagar's one long ElevenLabs mp3 into units (nothing dropped), snap every cut to a quiet spot, tighten long pauses,
put exact silent gaps where the viewer should speak (demo), write voice.wav + timeline.json.
Run with ../../.venv-tts/bin/python (needs numpy):
  python tools/assemble_cek.py voices/cek1/eleven.mp3 voices/cek1/words.json projects/cek1-plan.json voices/cek1
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
mp3, W, plan, out = sys.argv[1], json.load(open(sys.argv[2])), json.load(open(sys.argv[3])), Path(sys.argv[4])
T, gmax, gblock, U = plan["tempo"], plan["gap_default_max"], plan["gap_block"], plan["units"]
(out / "seg").mkdir(exist_ok=True)
SR = 16000
X = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, dtype=np.float32)
HOP = SR // 200
RMS = np.sqrt(np.convolve(X ** 2, np.ones(HOP) / HOP, mode="same"))
def quiet(lo, hi):
    lo, hi = max(0.0, lo), max(lo + 0.01, hi); i0, i1 = int(lo * SR), min(len(RMS), int(hi * SR))
    return (i0 + int(np.argmin(RMS[i0:i1]))) / SR
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
# refine each unit's speech window with the real word times
for u in U:
    ws = [w for w in W if w["start"] >= u["a"] - 0.15 and w["end"] <= u["b"] + 0.15]
    u["words"] = ws; u["sa"], u["sb"] = ws[0]["start"], ws[-1]["end"]
t, tl, pieces = 0.0, [], []
for i, u in enumerate(U):
    prev_end = U[i - 1]["sb"] if i else 0.0
    nxt = U[i + 1]["sa"] if i + 1 < len(U) else u["sb"] + 0.6
    ca = quiet(max(prev_end, u["sa"] - 0.25), u["sa"] - 0.02) if i else 0.0
    cb = quiet(u["sb"] + 0.03, min(nxt - 0.01, u["sb"] + 0.4)) if i + 1 < len(U) else u["sb"] + 0.25
    if cb <= u["sb"] + 0.03: cb = u["sb"] + 0.1
    f = out / "seg" / f"{u['id']}.wav"
    d_in = (cb - ca) / T
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ca:.3f}", "-t", f"{cb - ca:.3f}", "-i", mp3, "-af",
                    f"highpass=f=70,atempo={T},afade=t=in:d=0.006,afade=t=out:st={max(0, d_in - 0.02):.3f}:d=0.02", "-ar", "48000", "-ac", "1", str(f)], check=True)
    d = dur(f)
    if "gap" in u: g = u["gap"]
    elif u.get("block_end"): g = gblock
    else: g = min(max((nxt - u["sb"]) / T, 0.08), gmax)
    pieces.append((f, g))
    words = [{"t": w["text"], "s": round(t + (w["start"] - ca) / T, 3), "e": round(t + (w["end"] - ca) / T, 3)} for w in u["words"]]
    tl.append({"id": u["id"], "start": round(t, 3), "end": round(t + d, 3), "speech_start": round(t + (u["sa"] - ca) / T, 3),
               "speech_end": round(t + (u["sb"] - ca) / T, 3), "gap_after": round(g, 3), "cap": u["cap"], "words": words})
    t += d + g
ins, flt = [], ""
for n, (f, g) in enumerate(pieces):
    ins += ["-i", str(f)]; flt += f"[{n}:a]apad=pad_dur={g:.3f}[a{n}];"
flt += "".join(f"[a{n}]" for n in range(len(pieces))) + f"concat=n={len(pieces)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", flt, "-map", "[o]", "-ar", "48000", str(out / "voice.wav")], check=True)
total = dur(out / "voice.wav")
json.dump({"total": round(total, 3), "units": tl}, open(out / "timeline.json", "w"), ensure_ascii=False, indent=1)
print("voice.wav", round(total, 1), "s,", len(tl), "units")
