"""Girl voice lines for a Papa Ki Auto day (locked voice: voices/girl-ref.wav, Chatterbox, exaggeration 0.42, cfg 0.3).
Step 1  gen:    make_lines.py gen  projects/dayNN   (run with .venv-tts) -> assets/audio/cand/line-NN-sSEED.wav
Step 2  pick:   make_lines.py pick projects/dayNN   (run with python3)    -> assets/audio/line-NN.wav + picks.json
"""
import json, re, sys, difflib, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "voices" / "girl-ref.wav"
SEEDS = (21, 5, 33)
FX = ("highpass=f=80,equalizer=f=200:t=h:w=200:g=1.5,highshelf=f=7500:g=-2,acompressor=threshold=-20dB:ratio=2:attack=15:release=160,"
      "alimiter=limit=0.9")


def gen(proj):
    import random, numpy as np, torch, torchaudio as ta
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    d = json.load(open(proj / "data.json")); m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    for seed in SEEDS:
        for ln in d["lines"]:
            out = proj / "assets/audio/cand" / f"line-{ln['id']:02d}-s{seed}.wav"
            if out.exists(): continue
            random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
            w = m.generate(ln["hi"], language_id="hi", audio_prompt_path=str(REF), exaggeration=0.42, cfg_weight=0.3, temperature=0.8)
            ta.save(str(out), w, m.sr); print("saved", out.name, flush=True)


def load16(f):
    import numpy as np
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, dtype=np.float32)


def pick(proj):
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel(str(ROOT.parents[1] / "models/faster-whisper-large-v3"), device="cpu", compute_type="int8")
    d = json.load(open(proj / "data.json")); picks = {}
    norm = lambda t: re.sub(r"[^\w\s]", "", t).replace("ऑटो", "आटो").replace("100", "सौ").replace("ओटो", "आटो").split()
    for ln in d["lines"]:
        rows = []
        for seed in SEEDS:
            f = proj / "assets/audio/cand" / f"line-{ln['id']:02d}-s{seed}.wav"
            if not f.exists(): continue
            x = load16(f); segs, _ = m.transcribe(x, language="hi", word_timestamps=True); ws = [w for s in segs for w in s.words]
            txt = " ".join(w.word.strip() for w in ws); sim = difflib.SequenceMatcher(None, norm(txt), norm(ln["hi"])).ratio()
            conf = float(np.mean([w.probability for w in ws])) if ws else 0.0
            rows.append(dict(seed=seed, match=round(sim, 2), conf=round(conf, 2), dur=round(len(x) / 16000, 2), peak=round(float(np.abs(x).max()), 2), heard=txt))
        med = float(np.median([r["dur"] for r in rows]))
        for r in rows:
            r["score"] = round(0.6 * r["match"] + 0.4 * r["conf"] - (0.3 if r["peak"] >= 0.99 else 0) - (0.4 if r["dur"] > 1.5 * med else 0), 3)
        rows.sort(key=lambda r: -r["score"]); best = rows[0]; picks[ln["id"]] = rows
        src = proj / "assets/audio/cand" / f"line-{ln['id']:02d}-s{best['seed']}.wav"
        trim = "silenceremove=start_periods=1:start_threshold=-45dB:start_duration=0.02,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_duration=0.02,areverse"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", f"{trim},{FX},loudnorm=I=-16:TP=-1.5", "-ar", "24000", str(proj / f"assets/audio/line-{ln['id']:02d}.wav")], check=True)
        print(f"line {ln['id']}: best seed {best['seed']} score {best['score']} match {best['match']} conf {best['conf']} dur {best['dur']}s | heard: {best['heard']}")
    json.dump(picks, open(proj / "assets/audio/picks.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    {"gen": gen, "pick": pick}[sys.argv[1]](Path(sys.argv[2]).resolve())
