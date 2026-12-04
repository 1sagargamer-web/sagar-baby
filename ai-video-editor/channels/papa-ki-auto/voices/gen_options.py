"""Make voice option samples for Papa Ki Auto (Chatterbox Multilingual, built-in voice, different seeds/settings).
Run: .venv-tts/bin/python channels/papa-ki-auto/voices/gen_options.py <out_dir> seed:exag:cfg ...
"""
import sys, random, numpy as np, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
TEXT = "दोस्तों, कभी मेरे पापा के पास अपना ऑटो था, लेकिन आज नहीं है। मैं सौ दिन में उन्हें नया ऑटो दिलाना चाहता हूँ।"
out = sys.argv[1]
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for spec in sys.argv[2:]:
    seed, ex, cfg = spec.split(":")
    random.seed(int(seed)); np.random.seed(int(seed)); torch.manual_seed(int(seed))
    wav = m.generate(TEXT, language_id="hi", exaggeration=float(ex), cfg_weight=float(cfg), temperature=float(__import__("os").environ.get("TEMP","0.8")))
    ta.save(f"{out}/opt-s{seed}-e{ex}-c{cfg}.wav", wav, m.sr); print("saved", seed, flush=True)
