"""Hinglish (Latin letters) word timings for the talk inside an edl.json, for 3D words on screen.

Usage:
    python3 scripts/transcribe_hinglish.py projects/<ep>/edl.json projects/<ep>/work/face16k.wav projects/<ep>/work/hinglish.jsonl

Whisper with language "en" and a Hinglish prompt writes Hindi speech in Latin letters ("aaj ki video dekh ke...").
Only the speech inside each segment is transcribed (voice level from the wav). One line per segment, appended as it
finishes, so it can be stopped and resumed.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

MODEL_DIR = Path(__file__).resolve().parent.parent / "models" / "faster-whisper-large-v3"
PROMPT = "Hinglish reaction video: bhai, kya scene hai, haha, dekho, yaar, ye reel, matlab, sach mein"


def main() -> None:
    edl, wav, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    segs = json.loads(edl.read_text())["segments"]
    x, sr = sf.read(str(wav), dtype="float32")
    done = set()
    if out.exists():
        done = {json.loads(l)["key"] for l in out.read_text().splitlines() if l.strip()}
    model = WhisperModel(str(MODEL_DIR), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    for k, s in enumerate(segs):
        key = f"{s['in']}-{s['out']}"
        if key in done or (os.environ.get("SKIP_SPLIT") and s["layout"] == "split"):
            continue
        seg = x[int(s["in"] * sr):int(s["out"] * sr)]
        hop = sr // 50
        db = 20 * np.log10(np.sqrt(np.convolve(seg ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
        words = []
        if (db > -40).mean() > 0.08:
            res, _ = model.transcribe(seg, language="en", word_timestamps=True, beam_size=3, initial_prompt=PROMPT,
                                      condition_on_previous_text=False, vad_filter=True)
            words = [{"text": w.word.strip(), "start": round(s["in"] + w.start, 3), "end": round(s["in"] + w.end, 3),
                      "prob": round(w.probability, 3)} for r in res for w in (r.words or [])]
        with out.open("a") as f:
            f.write(json.dumps({"key": key, "layout": s["layout"], "words": words}, ensure_ascii=False) + "\n")
        print(f"{k + 1}/{len(segs)} {s['layout']} {key}: {len(words)} words", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
