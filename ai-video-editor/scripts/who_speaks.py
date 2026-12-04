"""Who speaks when: male / female voice per time window (wav2vec2 gender classifier, models/gender, weights only).
Usage: .venv-tts/bin/python scripts/who_speaks.py audio.wav [out.json]
Prints a timeline: start-end  male|female  confidence. Windows of 1.0 s every 0.25 s, silence skipped."""
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from transformers import AutoFeatureExtractor, Wav2Vec2ForSequenceClassification

HERE = Path(__file__).resolve().parent.parent
m = Wav2Vec2ForSequenceClassification.from_pretrained(str(HERE / "models" / "gender")).eval()
fe = AutoFeatureExtractor.from_pretrained(str(HERE / "models" / "gender"))
id2 = {int(k): v.lower() for k, v in m.config.id2label.items()}
y, sr = sf.read(sys.argv[1])
if y.ndim > 1:
    y = y.mean(axis=1)
if sr != 16000:
    import torchaudio
    y = torchaudio.functional.resample(torch.tensor(y, dtype=torch.float32), sr, 16000).numpy()
    sr = 16000
y = y.astype(np.float32)
WIN = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
win, hop = int(sr * WIN), sr // 8
ref = np.percentile(np.abs(y), 95) + 1e-9
out = []
for a in range(0, max(1, len(y) - win + 1), hop):
    seg = y[a:a + win]
    if np.sqrt((seg ** 2).mean()) < 0.12 * ref:
        continue
    x = fe(seg, sampling_rate=sr, return_tensors="pt")
    with torch.no_grad():
        p = m(**x).logits.softmax(-1)[0].numpy()
    k = int(p.argmax())
    out.append({"t0": round(a / sr, 2), "t1": round(a / sr + WIN, 2), "who": id2[k], "conf": round(float(p[k]), 2)})
for o in out:
    print(f'{o["t0"]:5.2f}-{o["t1"]:5.2f} {o["who"]:7s} {o["conf"]}')
if len(sys.argv) > 2:
    json.dump(out, open(sys.argv[2], "w"))
