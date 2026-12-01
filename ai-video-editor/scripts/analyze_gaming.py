"""Analyse Sagar's finished video (gameplay + his voiceover in one file) before editing it (edit mode).

Usage:
    python3 scripts/analyze_gaming.py <video> <out_dir> [--start S] [--end E] [--gap 0.6] [--flag word ...]
                                      [--overrides overrides.json]

Writes into <out_dir>:
    analysis.json   words (Hindi + Roman, time, confidence), speech segments, gaps with an action score and a
                    cut/keep suggestion, per-second activity, flagged words, low-confidence words
    analysis.md     the same for humans: Roman transcript by segment, the cut plan, flagged and doubtful words
    blur-list.txt   timestamps (mm:ss) of spoken panel names / links / prices etc. for Sagar to blur or beep himself
    sheets/*.jpg    contact sheets, 1 frame every 4 s (what is on screen when)

How gaps are judged (Sagar's voice and the game sound are in ONE audio track, so loudness cannot tell them apart;
Whisper's word times can): a gap is a stretch of at least --gap seconds with no spoken word.
    action gap  = the picture moves a lot or the game is loud (fight, running, shots): KEEP it, fill it with
                  motion graphics instead of cutting
    dead gap    = little movement and quiet (menu, loading, standing still): CUT it, keep 0.2 s
Times are source-video seconds (absolute, also when --start is used).
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "scripts"))
from hinglish import UNKNOWN, to_roman  # noqa: E402

# words that point at where a panel is sold/promoted: for Sagar's own blur / beep list (Claude never blurs)
DEFAULT_FLAGS = ["telegram", "टेलीग्राम", "discord", "डिस्कॉर्ड", "link", "लिंक", "description", "डिस्क्रिप्शन", "price",
                 "प्राइस", "rupees", "rupaye", "रुपये", "रुपए", "rs", "₹", "paise", "पैसे", "buy", "seller", "channel",
                 "चैनल", "website", "वेबसाइट", "download", "डाउनलोड", "login", "लॉगिन", "password", "पासवर्ड", "owner", "ओनर", "group", "ग्रुप", "whatsapp", "व्हाट्सएप", "insta", "instagram", "इंस्टाग्राम"]
WEAK_FLAGS = {"rs", "group", "ग्रुप", "channel", "चैनल", "login", "लॉगिन", "download", "डाउनलोड"}  # noisy


def mmss(t):
    t = max(0, t)
    return f"{int(t // 60):02d}:{int(t % 60):02d}"


def run(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def probe(video):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration",
             "-of", "json", video])
    j = json.loads(r.stdout)
    st = j["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    return {"width": st["width"], "height": st["height"], "fps": float(num) / float(den), "duration": float(j["format"]["duration"])}


def activity(video, start, end):
    """Per-second picture movement (mean frame difference at 4 fps, 160x90) and game loudness (RMS dB)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(end - start), "-i", str(video), "-an", "-vf",
                          "fps=4,scale=160:90,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 90, 160).astype(np.float32)
    diff = np.abs(np.diff(frames, axis=0)).mean(axis=(1, 2)) if len(frames) > 1 else np.zeros(1)
    diff = np.concatenate([[diff[0]], diff])
    sec = int(np.ceil(len(diff) / 4))
    motion = np.array([diff[i * 4:(i + 1) * 4].mean() for i in range(sec)])
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(end - start), "-i", str(video), "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, dtype=np.float32)
    loud = np.array([20 * np.log10(np.sqrt(np.mean(a[i * 16000:(i + 1) * 16000] ** 2)) + 1e-9) for i in range(len(a) // 16000 + 1)
                     if len(a[i * 16000:(i + 1) * 16000])])
    n = min(len(motion), len(loud))
    return motion[:n], loud[:n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float)
    ap.add_argument("--gap", type=float, default=0.6)
    ap.add_argument("--flag", nargs="*", default=[])
    ap.add_argument("--overrides")
    ap.add_argument("--fresh", action="store_true", help="run Whisper again even if transcript-raw.json exists")
    a = ap.parse_args()
    out = Path(a.out)
    (out / "sheets").mkdir(parents=True, exist_ok=True)
    info = probe(a.video)
    end = min(a.end or info["duration"], info["duration"])
    overrides = json.load(open(a.overrides)) if a.overrides else None

    # 1) words (Whisper large-v3, Hindi) on the span; times shifted back to source seconds
    raw_tr = out / "transcript-raw.json"  # cached: Whisper large-v3 on this CPU takes about 1-3x the video length
    if raw_tr.exists() and not a.fresh:
        tr = json.load(open(raw_tr))
    else:
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "span.wav"
            run(["ffmpeg", "-v", "error", "-y", "-ss", a.start, "-t", end - a.start, "-i", a.video, "-vn", "-ac", "1", "-ar", "16000", wav])
            r = subprocess.run([sys.executable, HERE / "scripts" / "transcribe.py", str(wav), str(raw_tr), "--language", "hi",
                                "--vad-silence", "350"], capture_output=True, text=True)
            if r.returncode:
                sys.exit(r.stderr[-800:])
        tr = json.load(open(raw_tr))
    tr["words"] = [w for w in tr["words"] if "\ufffd" not in w["text"] and w["text"].strip()]  # drop Whisper junk glyphs
    words = [{"i": i, "hi": w["text"], "roman": to_roman(w["text"], overrides), "start": round(w["start"] + a.start, 3),
              "end": round(w["end"] + a.start, 3), "prob": w["prob"]} for i, w in enumerate(tr["words"])]

    # 2) speech segments and gaps
    speech, gaps = [], []
    cur = None
    for w in words:
        if cur and w["start"] - cur["end"] < a.gap:
            cur["end"] = w["end"]; cur["w1"] = w["i"]
        else:
            if cur:
                speech.append(cur)
            cur = {"start": w["start"], "end": w["end"], "w0": w["i"], "w1": w["i"]}
    if cur:
        speech.append(cur)
    prev_end = a.start
    for sg in speech + [{"start": end, "end": end}]:
        if sg["start"] - prev_end >= a.gap:
            gaps.append({"start": round(prev_end, 3), "end": round(sg["start"], 3)})
        prev_end = max(prev_end, sg["end"])

    # 3) activity per second, then judge every gap
    motion, loud = activity(a.video, a.start, end)
    m_hi, l_hi = np.percentile(motion, 55), np.percentile(loud, 55)
    for g in gaps:
        s, e = int(g["start"] - a.start), int(np.ceil(g["end"] - a.start))
        mm, ll = motion[s:e], loud[s:e]
        g["motion"] = round(float(mm.mean()), 2) if len(mm) else 0.0
        g["loud_db"] = round(float(ll.mean()), 1) if len(ll) else -90.0
        g["kind"] = "action" if (g["motion"] >= m_hi or g["loud_db"] >= l_hi + 4) else "dead"
    cuts = []
    for g in gaps:
        d = g["end"] - g["start"]
        if g["kind"] == "dead" and d > 0.9:
            cuts.append({"from": round(g["start"] + 0.45, 3), "to": round(g["end"] - 0.35, 3), "why": f"dead gap {d:.1f}s"})
    saved = sum(c["to"] - c["from"] for c in cuts)

    # 4) flagged and doubtful words
    flags = set(a.flag) | set(DEFAULT_FLAGS)
    flagged = []
    for w in words:
        core = re.sub(r"[^\wऀ-ॿ₹]", "", w["hi"]).lower()
        hit = core in flags or w["roman"].lower().strip(".,?!") in flags
        if hit:
            flagged.append({"t": w["start"], "word": w["roman"], "hi": w["hi"], "weak": core in WEAK_FLAGS})
    doubtful = [{"t": w["start"], "word": w["roman"], "hi": w["hi"], "prob": w["prob"]} for w in words if w["prob"] < 0.55]

    # 5) contact sheets, 1 frame / 4 s, 30 per sheet
    per = 30 * 4
    t0 = a.start
    k = 0
    while t0 < end:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(min(per, end - t0)), "-i", a.video, "-vf",
                        "fps=1/4,scale=384:-2,tile=6x5:padding=4", "-frames:v", "1", str(out / "sheets" / f"sheet-{k:02d}.jpg")],
                       capture_output=True)
        t0 += per
        k += 1

    unknown = sorted(([k, v[0], v[1]] for k, v in UNKNOWN.items()), key=lambda x: -x[2])
    data = {"video": str(a.video), "unknown_words": unknown, **info, "start": a.start, "end": end, "gap": a.gap, "words": words, "speech": speech,
            "gaps": gaps, "cuts": cuts, "flagged": flagged, "doubtful": doubtful,
            "activity": {"motion": [round(float(x), 2) for x in motion], "loud_db": [round(float(x), 1) for x in loud]}}
    (out / "analysis.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))

    # human summary
    spoken = sum(s["end"] - s["start"] for s in speech)
    L = [f"# Analysis: {Path(a.video).name}", "",
         f"- Size {info['width']}x{info['height']} @ {info['fps']:.0f} fps, analysed {mmss(a.start)}-{mmss(end)} "
         f"({end - a.start:.0f} s). Words {len(words)}, speaking {spoken:.0f} s ({100 * spoken / max(1, end - a.start):.0f} %).",
         f"- Gaps of {a.gap}+ s with no speech: {len(gaps)} ({sum(g['kind'] == 'action' for g in gaps)} action = keep + graphics, "
         f"{sum(g['kind'] == 'dead' for g in gaps)} dead = cut). Suggested cuts save about {saved:.0f} s.",
         f"- Flagged words for Sagar's blur/beep list: {len(flagged)}. Doubtful words (confidence < 0.55): {len(doubtful)}.", "",
         "## Roman transcript by speech segment (check spelling)"]
    for s in speech:
        L.append(f"- [{mmss(s['start'])}] " + " ".join(words[i]["roman"] for i in range(s["w0"], s["w1"] + 1)))
    L += ["", "## Gaps"] + [f"- {mmss(g['start'])}-{mmss(g['end'])} ({g['end'] - g['start']:.1f}s) {g['kind']}  motion {g['motion']}  "
                            f"game {g['loud_db']} dB" for g in gaps]
    L += ["", "## Words made by rules, not from the dictionary (fix wrong ones in overrides.json: {\"देवनागरी\": \"roman\"})"]
    L += [f"- {k} -> {r}  (x{c})" for k, r, c in unknown]
    L += ["", "## Doubtful words"] + [f"- [{mmss(d['t'])}] {d['word']}  ({d['hi']}, {d['prob']})" for d in doubtful]
    (out / "analysis.md").write_text("\n".join(L) + "\n")

    bl = ["Timestamps (mm:ss) where Sagar's own voice says something that may need a blur or beep, from the transcript.",
          "Claude does NOT blur or beep. Also check the screen for names / logos / links / prices at these moments.", ""]
    bl += [f"{mmss(f['t'])}  \"{f['word']}\"{'  (weak match)' if f['weak'] else ''}" for f in flagged] or ["(none found)"]
    (out / "blur-list.txt").write_text("\n".join(bl) + "\n")
    print(f"words={len(words)} speech={len(speech)} gaps={len(gaps)} cuts={len(cuts)} (saves {saved:.0f}s) flagged={len(flagged)} "
          f"doubtful={len(doubtful)} -> {out}")


if __name__ == "__main__":
    main()
