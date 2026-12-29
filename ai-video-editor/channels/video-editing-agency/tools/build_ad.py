"""Generic builder for the video-editing-agency ads (adapted from the CEK reel builder) (HyperFrames, 1080x1920).
Usage (channel dir):  python3 tools/build_reel.py projects/<reel>/ad.json
ad.json: name, voice (mp3), whisper (t.json), template (tools/<x>.html), images [names in assets/img], ST [scene starts],
         sentences [[start,end,"roman caption"],...], sfx [["click",t,vol],...], music, music_gain, tail (s, default 1.0)
Voice is used as sent (loudness only). Captions map onto the Whisper word times. Photos/voices are private (gitignored).
"""
import json, random, re, shutil, subprocess, sys
from pathlib import Path
CH = Path(__file__).resolve().parents[1]
spec_path = Path(sys.argv[1]); S = json.load(open(spec_path)); proj = spec_path.parent
assets = proj / "assets"; (assets / "audio").mkdir(parents=True, exist_ok=True); (assets / "fonts").mkdir(exist_ok=True); (assets / "img").mkdir(exist_ok=True)
for f in ("tick", "click", "swoosh", "impact", "ting", "cash"): shutil.copy(CH / "assets" / "audio" / f"{f}.wav", assets / "audio" / f"{f}.wav")
for f in ("Mukta-Bold.ttf", "Mukta-ExtraBold.ttf"): shutil.copy(CH / "assets" / "fonts" / f, assets / "fonts" / f)
for f in S.get("images", []): shutil.copy(CH / "assets" / "img" / f, assets / "img" / f)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CH / S["voice"]), "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", "-ar", "48000", "-ac", "1", str(assets / "audio" / "voice.wav")], check=True)
def adur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
VOICE = adur(assets / "audio" / "voice.wav"); D = round(VOICE + S.get("tail", 1.0), 2)
W = json.load(open(CH / S["whisper"]))["words"]
for w in W: w["t"] = w.get("word") or w.get("text"); w["s"] = w["start"]; w["e"] = w["end"]
KEY = re.compile(S.get("key", r"\d|rupaye|whatsapp|click|free"), re.I)
cap = []
for a, b, txt in S["sentences"]:
    wd = [w for w in W if a - 0.05 <= w["s"] < b]; words = txt.split(); M, N = len(words), len(wd)
    if N == 0: continue
    st = [wd[min(N - 1, int(i * N / M))]["s"] for i in range(M)]
    for i in range(1, M): st[i] = max(st[i], st[i - 1] + 0.05)
    en = st[1:] + [min(b, wd[-1]["e"] + 0.1)]
    for i, x in enumerate(words): cap.append({"t": x, "s": round(st[i], 3), "e": round(max(en[i], st[i] + 0.14), 3), "k": "g" if KEY.search(x) else "", "u": a})
chunks, cur = [], []
for c in cap:
    if cur and (len(cur) >= 3 or cur[-1]["u"] != c["u"]): chunks.append(cur); cur = []
    cur.append(c)
if cur: chunks.append(cur)
cap_html = ""
for ci, ch in enumerate(chunks):
    est = sum(len(w["t"]) for w in ch) * 50 + 32 * len(ch); fs = int(min(84, 84 * 880 / max(est, 1)))
    cap_html += f'<div class="cap" id="cap{ci}" style="font-size:{fs}px">' + "".join(f'<span class="w {w["k"]}" id="w{ci}_{wi}">{w["t"]}</span>' for wi, w in enumerate(ch)) + "</div>\n"
cap_js = json.dumps([[{"s": w["s"], "e": w["e"]} for w in ch] for ch in chunks])
def check_svg(c="#04210f", w=52): return f'<svg width="{w}" height="{w}" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ST = S["ST"]; EN = ST[1:] + [D]
sfx = [("swoosh", round(t - 0.05, 2), 0.45) for t in ST[1:]] + [tuple(x) for x in S["sfx"]]
gain = S.get("music_gain", 0.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CH / "assets" / "audio" / S["music"]), "-i", str(assets / "audio" / "voice.wav"), "-filter_complex",
                f"[0:a]volume={gain},apad,atrim=0:{D}[m];[m][1:a]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=500[d];[d]afade=t=out:st={D - 2}:d=2[o]", "-map", "[o]", "-ar", "48000", str(assets / "audio" / "music.wav")], check=True)
audio_html = (f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{VOICE:.2f}" data-track-index="3" data-volume="1"></audio>\n'
              f'<audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="{min(D, adur(assets / "audio" / "music.wav")):.2f}" data-track-index="4" data-volume="1"></audio>\n')
for i, (f, t, v) in enumerate(sfx):
    audio_html += (f'<audio id="sfx{i}" class="clip" src="assets/audio/{f}.wav" data-start="{max(0, t):.2f}" data-duration="{adur(assets / "audio" / f"{f}.wav"):.2f}" data-track-index="{5 + i % 6}" data-volume="{v}"></audio>\n')
random.seed(11)
sparks = "".join(f'<div class="spark" style="left:{random.randint(40,1020)}px;top:{random.randint(300,1500)}px"></div>' for _ in range(14))
html = (CH / S["template"]).read_text()
rep = {"%%D%%": str(D), "%%AUDIO%%": audio_html, "%%CAPS%%": cap_html, "%%CAPJS%%": cap_js, "%%ST%%": json.dumps(ST), "%%EN%%": json.dumps([round(x, 3) for x in EN]),
       "%%CK1%%": check_svg("#04210f", 90), "%%CK2%%": check_svg("#fff", 60), "%%SPARKS%%": sparks}
for k, v in rep.items(): html = html.replace(k, v)
assert "%%" not in html, re.findall(r"%%\w+%%", html)
(proj / "index.html").write_text(html)
print("built", proj / "index.html", "D", D, "voice", round(VOICE, 2), "chunks", len(chunks), "sfx", len(sfx))
