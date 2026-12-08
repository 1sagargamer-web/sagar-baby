"""Split a recording into spoken islands (pauses >= GAP s separate takes) and transcribe each one (Hindi, word times).
Usage: python3 channels/sagarnewshortavideomotion/scripts/takes_islands.py <voice16k.wav> <out.json> [--gap 0.5]
Each island = one take of a line (Sagar repeats lines). Output: [{start,end,text,words,mean_prob,peak_db,clip}]."""
import json, os, sys
from pathlib import Path
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
ROOT = Path(__file__).resolve().parents[3]
gap = float(sys.argv[sys.argv.index("--gap") + 1]) if "--gap" in sys.argv else 0.5
x, sr = sf.read(sys.argv[1], dtype="float32")
hop = sr // 50
rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop])
db = 20 * np.log10(rms + 1e-9)
thr = max(np.percentile(db, 20) + 9, -45)
act = db > thr
isl, i, n = [], 0, len(act)
while i < n:
    if act[i]:
        j = i
        while j < n and (act[j] or (j + int(gap * 50) < n and act[j:j + int(gap * 50)].any())):
            j += 1
        isl.append([i / 50, j / 50]); i = j
    else:
        i += 1
isl = [s for s in isl if s[1] - s[0] >= 0.7]
print(f"{len(isl)} islands, thr {thr:.1f} dB", flush=True)
m = WhisperModel(str(ROOT / "models/faster-whisper-large-v3"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
out = []
for k, (a, b) in enumerate(isl):
    a0, b0 = max(0, a - 0.15), min(len(x) / sr, b + 0.15)
    seg = x[int(a0 * sr):int(b0 * sr)]
    res, _ = m.transcribe(seg, language="hi", word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=False)
    words = [{"text": w.word.strip(), "start": round(a0 + w.start, 3), "end": round(a0 + w.end, 3), "prob": round(w.probability, 3)} for r in res for w in (r.words or [])]
    text = " ".join(w["text"] for w in words)
    pk = float(20 * np.log10(np.abs(seg).max() + 1e-9))
    clip = float((np.abs(seg) > 0.98).mean())
    out.append({"id": k, "start": round(a, 3), "end": round(b, 3), "text": text, "words": words,
                "mean_prob": round(float(np.mean([w["prob"] for w in words])), 3) if words else 0, "peak_db": round(pk, 1), "clip": clip})
    print(f"{k:3d} {a:6.1f}-{b:6.1f} {text}", flush=True)
    Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False))
print("DONE", flush=True)
