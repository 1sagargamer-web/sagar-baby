"""Natural Hindi voices with Chatterbox (run with .venv-tts/bin/python). Makes assets/audio/line{i}_raw.wav for each story line.
Refs are our own synthetic Kokoro voices (assets/audio/ref_<who>.wav), never a real person.
Usage: .venv-tts/bin/python scripts/cb_lines.py projects/<n>/story.json"""
import sys, json, time, random, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import tts_shim  # noqa
import torch, numpy as np, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

p = Path(sys.argv[1]); A = p.parent / "assets/audio"
L = json.loads(p.read_text())["lines"]
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
EXAG = {"n": 0.5, "krishna": 0.65, "radha": 0.65, "bandar": 0.75, "gaay": 0.55}
for i, ln in enumerate(L):
    if not ln.get("text"): continue
    out = A / ("raw_" + hashlib.md5((ln["who"] + "|" + ln["text"]).encode()).hexdigest()[:10] + ".wav")
    if out.exists(): continue
    random.seed(7); np.random.seed(7); torch.manual_seed(7); t0 = time.time()
    w = m.generate(ln["text"], language_id="hi", audio_prompt_path=str(A / f"ref_{ln['who']}.wav"), exaggeration=EXAG[ln["who"]], cfg_weight=0.4, temperature=0.8)
    sf.write(str(out), w.squeeze().numpy(), m.sr)
    print(i, ln["who"], round(time.time() - t0, 1), "s", flush=True)
