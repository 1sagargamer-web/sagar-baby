"""Hindi narration for the faceless Shorts with Chatterbox (run with .venv-tts/bin/python).
Usage: .venv-tts/bin/python scripts/short_tts.py projects/<n>/video.json
Voice = one of our own SYNTHETIC reference voices voices/bhagwan-options/<voice>.wav (never a real person). Cached by text hash."""
import sys, json, time, random, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import tts_shim  # noqa
import torch, numpy as np, soundfile as sf
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

p = Path(sys.argv[1]); cfg = json.loads(p.read_text()); A = p.parent / "assets/audio"; A.mkdir(parents=True, exist_ok=True)
ref = Path(__file__).resolve().parents[1] / "voices" / "bhagwan-options" / (cfg.get("voice", "2-yuva-krishna") + ".wav")
exag = cfg.get("exaggeration", 0.55)
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for i, sc in enumerate(cfg["scenes"]):
    if not sc.get("say"): continue
    out = A / ("raw_" + hashlib.md5((cfg.get("voice", "") + "|" + sc["say"]).encode()).hexdigest()[:10] + ".wav")
    if out.exists(): continue
    random.seed(7); np.random.seed(7); torch.manual_seed(7); t0 = time.time()
    w = m.generate(sc["say"], language_id="hi", audio_prompt_path=str(ref), exaggeration=exag, cfg_weight=0.4, temperature=0.8)
    sf.write(str(out), w.squeeze().numpy(), m.sr)
    print(i, round(time.time() - t0, 1), "s", flush=True)
