"""Kokoro Hindi female voices (Apache-2.0). Run with .venv-parler. Usage: gen_kokoro.py <out_dir> <voice>[:speed] ..."""
import sys, types, importlib.machinery
m = types.ModuleType('spacy'); m.__spec__ = importlib.machinery.ModuleSpec('spacy', None); sys.modules['spacy'] = m  # not needed for Hindi
import espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library(espeakng_loader.get_library_path()); EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
import numpy as np, soundfile as sf
from kokoro import KPipeline
TEXT = "दोस्तों, कभी मेरे पापा के पास अपना ऑटो था, लेकिन आज नहीं है। मैं सौ दिन में उन्हें नया ऑटो दिलाना चाहता हूँ।"
p = KPipeline(lang_code='h')
for spec in sys.argv[2:]:
    v, _, sp = spec.partition(":"); sp = float(sp or 0.9)
    wav = np.concatenate([np.asarray(x) for _, _, x in p(TEXT, voice=v, speed=sp)])
    sf.write(f"{sys.argv[1]}/kokoro-{v}-{sp}.wav", wav, 24000); print(v, sp, len(wav)/24000, flush=True)
