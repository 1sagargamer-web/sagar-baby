"""Voice 'ladki-1' improved: use the chosen clip as the new reference (locks the female timbre), make several takes
with different seeds, split into 3 short phrases (natural pauses), and keep per-phrase takes for scoring."""
import sys, random, numpy as np, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
REF = sys.argv[1]; OUT = sys.argv[2]
PHR = ["दोस्तों, कभी मेरे पापा के पास अपना ऑटो था,", "लेकिन आज नहीं है।", "मैं सौ दिन में उन्हें नया ऑटो दिलाना चाहता हूँ।"]
m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for seed in (3, 8, 15, 21):
    for i, t in enumerate(PHR):
        random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
        w = m.generate(t, language_id="hi", audio_prompt_path=REF, exaggeration=0.42, cfg_weight=0.3, temperature=0.7)
        ta.save(f"{OUT}/s{seed}-p{i}.wav", w, m.sr); print("saved", seed, i, flush=True)
