"""Long-video audio: per-line TTS (Kokoro, own made voices, NO clone), timing, music + sfx mix.
Usage: python3 scripts/long_audio.py projects/<name>/story.json   -> writes assets/audio/{vo.wav,mix.wav}, timing.json"""
import hashlib, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent.parent
VOICES = {  # fixed voices: never change between videos
    "n": dict(voice="hm_omega", speed=0.9, pitch=0.97),
    "krishna": dict(voice="hm_psi", speed=0.95, pitch=1.18),
    "radha": dict(voice="hf_beta", speed=0.95, pitch=1.1),
    "bandar": dict(voice="hm_psi", speed=1.0, pitch=1.4),
    "gaay": dict(voice="hf_alpha", speed=0.88, pitch=0.93),
}
GAP, LEAD = 0.7, 0.8
SR = 48000


def main(p: Path):
    spec = json.loads(p.read_text()); adir = p.parent / "assets" / "audio"; adir.mkdir(parents=True, exist_ok=True)
    k = Kokoro(str(HERE / "models/kokoro/kokoro-v1.0.onnx"), str(HERE / "models/kokoro/voices-v1.0.bin"))
    t = LEAD; clips = []
    for i, ln in enumerate(spec["lines"]):
        if not ln.get("text"):  # music-only dance/action interlude
            ln["t0"], ln["t1"] = round(t, 2), round(t + ln["dur"], 2); t += ln["dur"] + GAP; continue
        v = VOICES[ln["who"]]
        out = adir / f"line{i}.wav"
        raw = adir / ("raw_" + hashlib.md5((ln["who"] + "|" + ln["text"]).encode()).hexdigest()[:10] + ".wav")
        if not raw.exists(): raw = adir / f"line{i}_raw.wav"
        if raw.exists():  # natural Chatterbox voice (scripts/cb_lines.py)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-1.5", "-ac", "1", "-ar", str(SR), str(out)], check=True)
        else:
            smp, rate = k.create(ln["text"], voice=v["voice"], speed=v["speed"], lang="hi")
            with tempfile.NamedTemporaryFile(suffix=".wav") as tmp:
                sf.write(tmp.name, smp, rate)
                pit = v["pitch"]
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp.name, "-af", f"asetrate={rate}*{pit},aresample={SR},atempo={1/pit:.4f},loudnorm=I=-16:TP=-1.5", "-ac", "1", "-ar", str(SR), str(out)], check=True)
        d, _ = sf.read(str(out)); dur = len(d) / SR
        ln["t0"], ln["t1"] = round(t, 2), round(t + dur, 2)
        clips.append((t, d)); t += dur + GAP
    total = round(t + 1.2, 2)
    vo = np.zeros(int(total * SR) + SR)
    for s, d in clips: vo[int(s * SR):int(s * SR) + len(d)] += d
    sf.write(str(adir / "vo.wav"), vo[:int(total * SR)], SR)
    # music + sfx
    subprocess.run([sys.executable, str(HERE / "scripts/make_music.py"), str(adir / "music.wav"), "--seconds", str(int(total) + 1), "--seed", "7", "--bpm", "92"], check=True)
    sfx = adir / "sfx"; sfx.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(HERE / "scripts/make_sfx.py"), str(sfx)], check=True)
    mus, mr = sf.read(str(adir / "music.wav"))
    if mus.ndim > 1: mus = mus.mean(axis=1)
    if mr != SR:
        import librosa; mus = librosa.resample(mus, orig_sr=mr, target_sr=SR)
    mus = np.pad(mus, (0, max(0, len(vo) - len(mus))))[:len(vo)] * 0.22
    mix = vo + mus
    for ln in spec["lines"]:
        if ln.get("sfx"):
            sd, sr_ = sf.read(str(sfx / f"{ln['sfx']}.wav"))
            if sd.ndim > 1: sd = sd.mean(axis=1)
            a = int((ln["t0"] + 0.1) * SR); mix[a:a + len(sd)] += sd[:max(0, len(mix) - a)] * 0.5
    mix = mix[:int(total * SR)]; mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(str(adir / "mix.wav"), mix, SR)
    spec["total"] = total
    (p.parent / "timing.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
    print("total", total, [(l["t0"], l["t1"]) for l in spec["lines"]])


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
