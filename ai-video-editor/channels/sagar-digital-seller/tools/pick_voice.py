"""Pick the best take per line (Whisper round trip), polish it, join all lines into voice.wav + timeline.json.
Usage (system python3, from channel dir): python3 tools/pick_voice.py projects/ad1-lines.json voices/ad1 [gap=0.16]
Score = text similarity to the script line (Whisper) + confidence - length sanity (babble / cut-off lines are rejected)."""
import difflib, json, os, subprocess, sys, tempfile, re
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
lines = json.load(open(sys.argv[1])); d = Path(sys.argv[2]); gap = float(sys.argv[3]) if len(sys.argv) > 3 else 0.16
def tr(path):
    with tempfile.NamedTemporaryFile(suffix=".json") as t:
        subprocess.run([sys.executable, str(ROOT / "scripts/transcribe.py"), str(path), t.name, "--language", "hi"], check=True, capture_output=True)
        return json.load(open(t.name))
def norm(s): return re.sub(r"[^\w]", "", s.replace("़", "")).lower()
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
POLISH = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.12,areverse,"
          "highpass=f=80,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=2.2,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=3,"
          "atempo=" + os.environ.get("ATEMPO", "1.06") + ",loudnorm=I=-16:TP=-1.5:LRA=7")
picks = json.load(open(d / "picks.json")) if (d / "picks.json").exists() else {}
spk = json.load(open(d / "raw" / "scores.json")) if (d / "raw" / "scores.json").exists() else {}
chosen, tl, t = [], [], 0.0
for L in lines:
    best = None
    for tk in sorted((d / "raw").glob(f"{L['id']}-s*.wav")):
        r = tr(tk); words = r["words"]; text = " ".join(w["text"] for w in words)
        sim = difflib.SequenceMatcher(None, norm(text), norm(L["hi"])).ratio()
        conf = float(np.mean([w["prob"] for w in words])) if words else 0
        dd = dur(tk); est = len(norm(L["hi"])) * 0.16  # about 0.16 s per char (letters+matras)
        pen = 0.0 if 0.6 * est <= dd <= 1.8 * est else 0.4
        sc = sim * 0.7 + conf * 0.3 - pen
        if tk.name in spk: sc += 0.6 * (spk[tk.name] - 0.85)  # closer to the reference voice is better
        print(f"{tk.name}: spk={spk.get(tk.name, 0):.2f} sim={sim:.2f} conf={conf:.2f} dur={dd:.1f}s (est {est:.1f}) score={sc:.2f}  '{text}'")
        if tk.name == picks.get(L["id"]): sc += 5  # manual pick (voice_dir/picks.json)
        if best is None or sc > best[0]: best = (sc, tk, sim, (words[0]["start"], words[-1]["end"]) if words else (0, dd))
    if best is None: sys.exit(f"no takes for {L['id']}")
    out = d / f"{L['id']}-final.wav"
    a0, a1 = max(0, best[3][0] - 0.12), best[3][1] + 0.28
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a0:.3f}", "-t", f"{a1 - a0:.3f}", "-i", str(best[1]), "-af", POLISH, "-ar", "48000", "-ac", "1", str(out)], check=True)
    r = tr(out); ws = r["words"]; ln = dur(out)
    tl.append({"id": L["id"], "file": out.name, "take": best[1].name, "score": round(best[0], 2), "sim": round(best[2], 2),
               "start": round(t, 3), "end": round(t + ln, 3), "speech_start": round(t + (ws[0]["start"] if ws else 0), 3),
               "speech_end": round(t + (ws[-1]["end"] if ws else ln), 3), "cap": L["cap"],
               "words": [{"t": w["text"], "s": round(t + w["start"], 3), "e": round(t + w["end"], 3)} for w in ws]})
    print(f"==> {L['id']}: chose {best[1].name} score {best[0]:.2f}, polished {ln:.2f}s")
    t += ln + gap
# join with gaps
inputs, flt = [], []
for i, e in enumerate(tl):
    inputs += ["-i", str(d / e["file"])]
filt = "".join(f"[{i}:a]apad=pad_dur={gap}[a{i}];" for i in range(len(tl))) + "".join(f"[a{i}]" for i in range(len(tl))) + f"concat=n={len(tl)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", filt, "-map", "[o]", "-ar", "48000", str(d / "voice.wav")], check=True)
json.dump({"total": round(dur(d / "voice.wav"), 3), "lines": tl}, open(d / "timeline.json", "w"), ensure_ascii=False, indent=1)
print("voice.wav", dur(d / "voice.wav"), "s")
