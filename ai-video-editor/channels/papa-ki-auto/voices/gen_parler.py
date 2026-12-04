"""Girl voice with AI4Bharat Indic Parler-TTS (Hindi, real female speakers, controlled by a text description).
Run: .venv-parler/bin/python channels/papa-ki-auto/voices/parler_tts.py <out_dir> <name>=<description> ...
"""
import sys, torch, soundfile as sf
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
TEXT = "दोस्तों, कभी मेरे पापा के पास अपना ऑटो था, लेकिन आज नहीं है। मैं सौ दिन में उन्हें नया ऑटो दिलाना चाहता हूँ।"
out = sys.argv[1]
m = ParlerTTSForConditionalGeneration.from_pretrained("ai4bharat/indic-parler-tts").to("cpu")
tok = AutoTokenizer.from_pretrained("ai4bharat/indic-parler-tts")
dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
for spec in sys.argv[2:]:
    name, desc = spec.split("=", 1)
    d = dtok(desc, return_tensors="pt"); p = tok(TEXT, return_tensors="pt")
    torch.manual_seed(7)
    g = m.generate(input_ids=d.input_ids, attention_mask=d.attention_mask, prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
    sf.write(f"{out}/{name}.wav", g.cpu().numpy().squeeze(), m.config.sampling_rate); print("saved", name, flush=True)
