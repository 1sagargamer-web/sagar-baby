"""v4: Confident English Kit ad, NO characters, uses Sagar's photos, 50-55 s, premium Sheru-style (HTML in tools/cek4_template.html).
Usage (from the channel dir):  python3 tools/build_cek4.py projects/cek3/ad.json
ad.json: {"name","voice":"voices/cek3/eleven.mp3","whisper":"voices/cek3/t.json","music","music_gain"}
Voice is used as Sagar sent it (only loudness normalised, nothing cut). Captions are mapped onto the Whisper word times.
"""
import json, random, re, shutil, subprocess, sys
from pathlib import Path

CH = Path(__file__).resolve().parents[1]
spec_path = Path(sys.argv[1]); S = json.load(open(spec_path)); proj = spec_path.parent
assets = proj / "assets"; (assets / "audio").mkdir(parents=True, exist_ok=True); (assets / "fonts").mkdir(exist_ok=True)
for f in ("tick", "click", "swoosh", "impact", "ting"):
    shutil.copy(CH / "assets" / "audio" / f"{f}.wav", assets / "audio" / f"{f}.wav")
(assets / "img").mkdir(exist_ok=True)
for f in ("interview.jpg", "mother.jpg", "kid.jpg"):
    shutil.copy(CH / "assets" / "img" / f, assets / "img" / f)
for f in ("Mukta-Bold.ttf", "Mukta-ExtraBold.ttf"):
    shutil.copy(CH / "assets" / "fonts" / f, assets / "fonts" / f)

# voice: loudness only (-16 LUFS), nothing cut
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CH / S["voice"]), "-af", "loudnorm=I=-16:TP=-1.5:LRA=7", "-ar", "48000", "-ac", "1", str(assets / "audio" / "voice.wav")], check=True)
def adur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout)
VOICE = adur(assets / "audio" / "voice.wav")
D = round(VOICE + 1.0, 2)

W = json.load(open(CH / S["whisper"]))["words"]
for w in W: w["t"] = w.get("word") or w.get("text"); w["s"] = w["start"]; w["e"] = w["end"]

# ---------------------------------------------------------------- captions: (start, end, roman text); mapped on whisper words in [start, end)
SENT = [
    (0.0, 2.3, "Interview se darr lagta hai? English nahi aati?"),
    (2.6, 7.9, "Rukiye! 399 rupaye wala Confident English Kit, abhi sirf 99 rupaye mein."),
    (7.95, 11.9, "Isme interview ke wo sawal hain jo HR sabse zyada poochhta hai."),
    (11.95, 14.4, "Tell Me About Yourself se lekar Salary tak."),
    (14.4, 19.15, "Har sawal ka jawab, Hindi mein matlab, aur bolne ka tareeka Hindi mein likha hua."),
    (19.2, 20.95, "Bas padho aur bolo."),
    (21.0, 23.9, "Aur suniye, saath mein do books bilkul FREE!"),
    (23.95, 28.9, "Ek bachchon ke liye, jo class mein bolne se ya ma'am se sawal poochhne se darte hain."),
    (28.9, 33.65, "Aur ek maa-baap ke liye, jinhe English nahi aati aur bachchon ka homework nahi karwa paate."),
    (33.7, 35.93, "Yaani teen books ek hi kit mein."),
    (35.93, 38.7, "399 ki jagah sirf 99 rupaye."),
    (38.7, 43.2, "Bachchon wali book chhote bhai-behen ko de do, aur maa-baap wali book bhaiya-bhabhi ko."),
    (43.2, 44.7, "Poora ghar seekhega."),
    (44.75, 47.1, "Ek click mein download, ekdam aasaan."),
    (47.15, 49.8, "Koi bhi problem ho, to 24 ghante support."),
    (49.8, 54.6, "To der mat kijiye. Neeche Download Now dabaiye, aur aaj hi shuru kijiye."),
]
KEY = re.compile(r"\d|free|download|confident|kit|99|399|support|click|rukiye|salary|HR|darr|interview", re.I)
cap_data = []
for a, b, txt in SENT:
    wd = [w for w in W if a - 0.05 <= w["s"] < b]
    words = txt.split(); M, N = len(words), len(wd)
    if N == 0: continue
    starts = [wd[min(N - 1, int(i * N / M))]["s"] for i in range(M)]
    for i in range(1, M): starts[i] = max(starts[i], starts[i - 1] + 0.05)
    ends = starts[1:] + [min(b, wd[-1]["e"] + 0.1)]
    for i, x in enumerate(words):
        cap_data.append({"t": x, "s": round(starts[i], 3), "e": round(max(ends[i], starts[i] + 0.14), 3), "k": "g" if KEY.search(x) else "", "u": a})
chunks, cur = [], []
for c in cap_data:
    if cur and (len(cur) >= 3 or cur[-1]["u"] != c["u"]): chunks.append(cur); cur = []
    cur.append(c)
if cur: chunks.append(cur)
cap_html = ""
for ci, ch in enumerate(chunks):
    est = sum(len(w["t"]) for w in ch) * 50 + 32 * len(ch); fs = int(min(84, 84 * 1000 / max(est, 1)))
    cap_html += f'<div class="cap" id="cap{ci}" style="font-size:{fs}px">' + "".join(f'<span class="w {w["k"]}" id="w{ci}_{wi}">{w["t"]}</span>' for wi, w in enumerate(ch)) + "</div>\n"
cap_js = json.dumps([[{"s": w["s"], "e": w["e"]} for w in ch] for ch in chunks])

def check_svg(c="#04210f", w=52):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------------------------------------------------------------- scene starts + key moments (seconds on the voice, measured with Whisper)
ST = [0.0, 2.64, 7.98, 14.42, 21.02, 28.92, 33.72, 38.74, 44.8, 49.84]
EN = ST[1:] + [D]
P = {"hrcards": [9.26, 10.5, 11.96, 13.66], "tap": 51.62, "btn": 50.3}

sfx = []
for t in ST[1:]: sfx.append(("swoosh", round(t - 0.05, 2), 0.45))
def pop(t, v=0.5): sfx.append(("click", round(t, 2), v))
def imp(t, v=0.5): sfx.append(("impact", round(t, 2), v))
def ting(t, v=0.7): sfx.append(("ting", round(t, 2), v))
imp(0.02, 0.5); pop(0.38); pop(0.8); pop(1.7); imp(1.28, 0.55)
imp(2.66, 0.7); pop(3.16); imp(6.84, 0.65); ting(6.84, 0.8); pop(4.76)
for t in P["hrcards"]: pop(t, 0.55)
pop(15.42); pop(16.42); pop(17.12); ting(20.52, 0.8)
imp(22.58, 0.55); ting(23.62, 0.7); pop(24.0); pop(25.56); pop(27.02)
pop(29.36); pop(30.76); pop(32.5)
pop(33.72); pop(34.68); pop(36.54); imp(37.96, 0.6); ting(37.96, 0.8)
pop(38.8); pop(40.9); imp(43.22, 0.55); ting(43.5, 0.6)
pop(45.24, 0.7); ting(45.24, 0.6); imp(48.66, 0.5)
imp(50.2, 0.45)
sfx.append(("swoosh", P["btn"], 0.6)); sfx.append(("click", P["tap"], 0.9)); ting(P["tap"] + 0.1, 0.6)

gain = S.get("music_gain", 0.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CH / "assets" / "audio" / S["music"]), "-i", str(assets / "audio" / "voice.wav"), "-filter_complex",
                f"[0:a]volume={gain},apad,atrim=0:{D}[m];[m][1:a]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=500[d];[d]afade=t=out:st={D - 2}:d=2[o]",
                "-map", "[o]", "-ar", "48000", str(assets / "audio" / "music.wav")], check=True)
audio_html = (f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{VOICE:.2f}" data-track-index="3" data-volume="1"></audio>\n'
              f'<audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="{min(D, adur(assets / "audio" / "music.wav")):.2f}" data-track-index="4" data-volume="1"></audio>\n')
for i, (f, t, v) in enumerate(sfx):
    audio_html += (f'<audio id="sfx{i}" class="clip" src="assets/audio/{f}.wav" data-start="{max(0, t):.2f}" data-duration="{adur(assets / "audio" / f"{f}.wav"):.2f}" '
                   f'data-track-index="{5 + i % 6}" data-volume="{v}"></audio>\n')

random.seed(11)
sparks = "".join(f'<div class="spark" style="left:{random.randint(40,1020)}px;top:{random.randint(300,1500)}px"></div>' for _ in range(14))
html = (CH / "tools" / "cek4_template.html").read_text()
rep = {"%%D%%": str(D), "%%AUDIO%%": audio_html, "%%CAPS%%": cap_html, "%%CAPJS%%": cap_js, "%%ST%%": json.dumps(ST), "%%EN%%": json.dumps([round(x, 3) for x in EN]),
       "%%P%%": json.dumps(P), "%%CK1%%": check_svg("#04210f", 90), "%%CK2%%": check_svg("#fff", 60), "%%SPARKS%%": sparks}
for k, v in rep.items(): html = html.replace(k, v)
assert "%%" not in html, re.findall(r"%%\w+%%", html)
(proj / "index.html").write_text(html)
print("built", proj / "index.html", "D", D, "voice", round(VOICE, 2), "caption chunks", len(chunks), "sfx", len(sfx))
