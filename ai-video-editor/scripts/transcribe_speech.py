"""Transcribe only the spoken parts of a long recording, saving after every chunk (safe to stop and resume).

Usage:
    python3 scripts/transcribe_speech.py <audio.wav> <out.jsonl> [--language hi]

Finds speech islands (voice above the noise floor), groups them into chunks of up to ~40 s, and transcribes each
chunk with faster-whisper large-v3 (word timestamps, times mapped back to the original recording). Each finished
chunk is appended to <out.jsonl> as {"chunk": k, "start", "end", "words": [...]}; a rerun skips finished chunks.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent.parent
MODEL_DIR = HERE / "models" / "faster-whisper-large-v3"


def islands(x, sr):
    hop = sr // 50
    e = np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]
    db = 20 * np.log10(np.sqrt(e) + 1e-9)
    on = db > max(np.percentile(db, 60), -45)
    segs, s, gap = [], None, 0
    for i, v in enumerate(on):
        if v:
            s = i if s is None else s
            gap = 0
        elif s is not None:
            gap += 1
            if gap > 25:
                segs.append([s / 50, (i - gap) / 50])
                s, gap = None, 0
    if s is not None:
        segs.append([s / 50, len(on) / 50])
    segs = [[max(0, a - 0.3), b + 0.4] for a, b in segs if b - a > 0.15]
    chunks, cur = [], None
    for a, b in segs:
        if cur and a - cur[1] < 1.5 and b - cur[0] < 40:
            cur[1] = b
        else:
            if cur:
                chunks.append(cur)
            cur = [a, b]
    if cur:
        chunks.append(cur)
    return chunks


def main() -> None:
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    lang = sys.argv[sys.argv.index("--language") + 1] if "--language" in sys.argv else None
    x, sr = sf.read(str(src), dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    chunks = islands(x, sr)
    done = set()
    if out.exists():
        done = {json.loads(l)["chunk"] for l in out.read_text().splitlines() if l.strip()}
    print(f"{len(chunks)} chunks, {sum(b - a for a, b in chunks) / 60:.1f} min of speech, {len(done)} done", flush=True)
    model = WhisperModel(str(MODEL_DIR) if MODEL_DIR.exists() else "large-v3", device="cpu", compute_type="int8",
                         cpu_threads=os.cpu_count() or 4)
    for k, (a, b) in enumerate(chunks):
        if k in done:
            continue
        seg = x[int(a * sr):int(b * sr)]
        res, _ = model.transcribe(seg, language=lang, word_timestamps=True, beam_size=5, vad_filter=False,
                                  condition_on_previous_text=False)
        words = [{"text": w.word.strip(), "start": round(a + w.start, 3), "end": round(a + w.end, 3),
                  "prob": round(w.probability, 3)} for s in res for w in (s.words or [])]
        with out.open("a") as f:
            f.write(json.dumps({"chunk": k, "start": round(a, 3), "end": round(b, 3), "words": words},
                               ensure_ascii=False) + "\n")
        print(f"chunk {k + 1}/{len(chunks)} {a:.1f}-{b:.1f}s: {len(words)} words", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
