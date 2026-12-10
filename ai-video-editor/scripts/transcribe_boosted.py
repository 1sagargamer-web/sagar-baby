"""Quiet mic -> boosted -> Whisper (VAD) word timings, for recordings where the voice is very low (e.g. s11 horror game).

Usage: python3 scripts/transcribe_boosted.py <face.mkv> <out.json> [--gain 30] [--language en]
Writes [{"start","end","text","words":[{"w","s","e","p"}]}] with times in the original recording.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent.parent
src, out = sys.argv[1], sys.argv[2]
gain = float(sys.argv[sys.argv.index("--gain") + 1]) if "--gain" in sys.argv else 30
lang = sys.argv[sys.argv.index("--language") + 1] if "--language" in sys.argv else "en"
tmp = Path(out).with_suffix(".wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", "16000", "-af",
                f"highpass=f=80,volume={gain}dB,alimiter=limit=0.9", str(tmp)], check=True)
x, sr = sf.read(str(tmp), dtype="float32")
m = WhisperModel(str(HERE / "models/faster-whisper-large-v3"), device="cpu", compute_type="int8")
segs, _ = m.transcribe(x, language=lang, vad_filter=True, condition_on_previous_text=False, word_timestamps=True,
                       vad_parameters={"min_silence_duration_ms": 400})
res = []
for s in segs:
    res.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                "words": [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for w in s.words]})
    json.dump(res, open(out, "w"), ensure_ascii=False)
    print(res[-1]["start"], res[-1]["text"], flush=True)
print("DONE", flush=True)
