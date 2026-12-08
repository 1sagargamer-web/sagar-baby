"""Hinglish (Roman letters) word timings + segment confidence for a whole recording (Sagarnewshortavideomotion).
Usage: python3 channels/sagarnewshortavideomotion/scripts/transcribe_full.py <audio.wav> <out.json>
Whisper large-v3, language "en" + Hinglish prompt writes Hindi speech in Latin letters. VAD off so repeated takes are kept."""
import json, os, sys
import soundfile as sf
from pathlib import Path
from faster_whisper import WhisperModel
ROOT = Path(__file__).resolve().parents[3]
PROMPT = "Hinglish video: YouTube tips, motivation. bhai, dekho, aaj ki video mein, channel, subscribe, views, mehnat, kamyabi, sapne"
m = WhisperModel(str(ROOT / "models/faster-whisper-large-v3"), device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
segs, info = m.transcribe(sf.read(sys.argv[1], dtype='float32')[0], language="en", word_timestamps=True, beam_size=5, initial_prompt=PROMPT,
                          condition_on_previous_text=False, vad_filter=False)
out = []
for s in segs:
    out.append({"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(), "avg_logprob": round(s.avg_logprob, 3),
                "no_speech": round(s.no_speech_prob, 3),
                "words": [{"text": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "prob": round(w.probability, 3)} for w in (s.words or [])]})
    print(f"{s.start:7.1f}-{s.end:7.1f} {s.text.strip()}", flush=True)
    Path(sys.argv[2]).write_text(json.dumps({"duration": info.duration, "segments": out}, ensure_ascii=False))
print("DONE", flush=True)
