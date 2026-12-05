"""Word-level transcript of a video or audio file with faster-whisper (large-v3).

Usage:
    python3 scripts/transcribe.py Raw/my-reel.mp4 [out.json] [--language hi|en] [--prompt "Haan bhai, dekho..."]

Writes JSON: {"language": ..., "words": [{"text", "start", "end", "prob"}], "segments": [...]}
Leave out --language to let Whisper detect it (Hinglish usually works best detected or as "hi").
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent.parent
MODEL_DIR = HERE / "models" / "faster-whisper-large-v3"


def main() -> None:
    args = [a for a in sys.argv[1:]]
    language = None
    if "--language" in args:
        i = args.index("--language")
        language = args[i + 1]
        del args[i : i + 2]
    # --prompt "<text>": a sample of the wanted writing (e.g. Roman Hinglish) so Whisper writes in that style
    prompt = None
    if "--prompt" in args:
        i = args.index("--prompt")
        prompt = args[i + 1]
        del args[i : i + 2]
    # --vad-silence MS: shortest pause (ms) the voice detector keeps apart; Whisper's default 2000 joins short pauses
    vad_ms = None
    if "--vad-silence" in args:
        i = args.index("--vad-silence")
        vad_ms = int(args[i + 1])
        del args[i : i + 2]
    # --beam N, --no-condition, --progress FILE: optional (defaults unchanged). --no-condition stops Whisper from
    # looping on game sound; --progress prints each finished segment so a long run can be watched.
    beam = 5
    if "--beam" in args:
        i = args.index("--beam")
        beam = int(args[i + 1])
        del args[i : i + 2]
    model_dir = None  # --model DIR: another faster-whisper model folder (e.g. models/faster-whisper-large-v3-turbo)
    if "--model" in args:
        i = args.index("--model")
        model_dir = args[i + 1]
        del args[i : i + 2]
    no_condition = "--no-condition" in args
    if no_condition:
        args.remove("--no-condition")
    progress = None
    if "--progress" in args:
        i = args.index("--progress")
        progress = args[i + 1]
        del args[i : i + 2]
    if not args:
        sys.exit(__doc__)
    src = Path(args[0])
    out = Path(args[1]) if len(args) > 1 else src.with_suffix(".transcript.json")

    model = WhisperModel(
        model_dir or (str(MODEL_DIR) if MODEL_DIR.exists() else "large-v3"),
        device="cpu",
        compute_type="int8",
        cpu_threads=os.cpu_count() or 4,
    )
    # Decode with FFmpeg (16 kHz mono float) so any phone video format works.
    pcm = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        check=True,
        capture_output=True,
    ).stdout
    audio = np.frombuffer(pcm, dtype=np.float32)
    segments, info = model.transcribe(
        audio,
        language=language,
        word_timestamps=True,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": vad_ms} if vad_ms else None,
        beam_size=beam,
        initial_prompt=prompt,
        condition_on_previous_text=not no_condition,
    )
    words, segs = [], []
    for seg in segments:
        segs.append({"start": round(seg.start, 3), "end": round(seg.end, 3), "text": seg.text.strip()})
        if progress:
            with open(progress, "a") as pf:
                pf.write(f"{seg.end:.1f}/{len(audio) / 16000:.0f}s {seg.text.strip()[:60]}\n")
        for w in seg.words or []:
            words.append(
                {"text": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "prob": round(w.probability, 3)}
            )
    out.write_text(json.dumps({"language": info.language, "words": words, "segments": segs}, ensure_ascii=False, indent=1))
    print(f"language={info.language} words={len(words)} -> {out}")


if __name__ == "__main__":
    main()
