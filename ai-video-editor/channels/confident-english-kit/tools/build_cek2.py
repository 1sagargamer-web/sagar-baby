"""v2 (premium Sheru-style). Builds the Confident English Kit interview ad (HyperFrames project, 1080x1920) from voices/<x>/timeline.json.
Usage (from the channel dir):  python3 tools/build_cek2.py projects/cek2/ad.json
ad.json: {"name", "voice_dir", "music", "music_gain"}
All art is original (CSS/SVG). Text on cards is exactly the text of Sagar's brief (section 4).
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

CH = Path(__file__).resolve().parents[1]
spec_path = Path(sys.argv[1]); S = json.load(open(spec_path)); proj = spec_path.parent
assets = proj / "assets"; (assets / "audio").mkdir(parents=True, exist_ok=True); (assets / "fonts").mkdir(exist_ok=True)
TL = json.load(open(CH / S["voice_dir"] / "timeline.json"))
UN = {u["id"]: u for u in TL["units"]}
D = round(TL["total"] + 1.8, 2)
for f in ("tick", "click", "swoosh", "impact", "ting"):
    shutil.copy(CH / "assets" / "audio" / f"{f}.wav", assets / "audio" / f"{f}.wav")
for f in ("Mukta-Bold.ttf", "Mukta-ExtraBold.ttf"):
    shutil.copy(CH / "assets" / "fonts" / f, assets / "fonts" / f)
shutil.copy(CH / S["voice_dir"] / "voice.wav", assets / "audio" / "voice.wav")

def T(i): return UN[i]["speech_start"]
def E(i): return UN[i]["speech_end"]
def ST(i): return UN[i]["start"]
def wt(i, sub, default=None):
    for w in UN[i]["words"]:
        if sub.lower() in w["t"].lower(): return w["s"]
    return default if default is not None else T(i)
# scene starts: hook, pain, promise, demo, more, warning, offer, cta
st = [0.0, ST("u3"), ST("u7"), ST("u10"), ST("u16"), ST("u27"), ST("u31"), ST("u34")]
en = st[1:] + [D]

# ---------------------------------------------------------------- captions (word by word, up to 3 words)
KEY = re.compile(r"\d|free|fee|deposit|confident|kit|download|ruk|blank|fresher|salary|naukri|99", re.I)
cap_data = []
for u in TL["units"]:
    words = u["cap"].split(); Wd = u["words"]; M, N = len(words), len(Wd)
    starts = [Wd[min(N - 1, int(i * N / M))]["s"] for i in range(M)]
    for i in range(1, M): starts[i] = max(starts[i], starts[i - 1] + 0.05)
    ends = starts[1:] + [u["speech_end"]]
    for i, x in enumerate(words):
        cap_data.append({"t": x, "s": round(starts[i], 3), "e": round(max(ends[i], starts[i] + 0.14), 3), "k": "g" if KEY.search(x) else "", "u": u["id"]})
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

# ---------------------------------------------------------------- characters
def person(p, who):
    if who == "hr":
        skin, hair, suit, shirt, tie = "#d9a066", "#2b2b33", "#36445f", "#f3f3f3", "#c0392b"
    else:
        skin, hair, suit, shirt, tie = "#e8b27a", "#15121a", "#2f7bd6", "#ffffff", ""
    extra = ""; face = ""
    if who == "hr":
        face = ('<g fill="none" stroke="#1b1b22" stroke-width="7"><circle cx="158" cy="236" r="31" fill="rgba(255,255,255,.22)"/><circle cx="242" cy="236" r="31" fill="rgba(255,255,255,.22)"/><path d="M189 236H211"/></g>'
                 '<path d="M146 282 C170 262 230 262 254 282 C238 300 162 300 146 282Z" fill="#2b2b33"/>')
        extra = f'<path d="M200 380 L214 392 L222 480 L200 500 L178 480 L186 392Z" fill="{tie}"/>'
        brows = '<path d="M130 196 L186 208" stroke="#2b2b33" stroke-width="9" stroke-linecap="round"/><path d="M270 196 L214 208" stroke="#2b2b33" stroke-width="9" stroke-linecap="round"/>'
        mouths = '<g class="{p}m-n"><path d="M176 308 Q200 318 224 308" stroke="#7a3b2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    else:
        extra = ('<path d="M150 372 L200 430 L250 372" fill="#e9edf5"/><rect x="186" y="395" width="28" height="70" rx="6" fill="#ffd23d"/>')
        brows = ('<path class="{p}brow" d="M132 190 Q158 176 186 192" stroke="#15121a" stroke-width="9" fill="none" stroke-linecap="round"/>'
                 '<path class="{p}brow" d="M268 190 Q242 176 214 192" stroke="#15121a" stroke-width="9" fill="none" stroke-linecap="round"/>')
        mouths = ('<g class="{p}m-n"><path d="M176 296 Q200 312 224 296" stroke="#8a3a2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
                  '<g class="{p}m-w" opacity="0"><path d="M174 304 Q187 292 200 304 Q213 316 226 304" stroke="#8a3a2a" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
                  '<g class="{p}m-o" opacity="0"><ellipse cx="200" cy="304" rx="20" ry="15" fill="#5a1f18"/><ellipse cx="200" cy="311" rx="11" ry="6" fill="#d35a5a"/></g>')
    mouths = mouths.replace("{p}", p); brows = brows.replace("{p}", p)
    hairp = (f'<path d="M108 226 C98 112 158 98 200 98 S302 112 292 226 C284 158 252 140 200 140 S116 158 108 226Z" fill="{hair}"/>' if who == "hr" else
             f'<path d="M106 222 C96 100 160 84 204 86 S306 104 294 224 C290 150 262 126 204 130 S112 150 106 222Z" fill="{hair}"/><path d="M118 150 C150 122 210 120 282 150 C250 110 150 108 118 150Z" fill="{hair}"/>')
    return (f'<svg viewBox="0 0 400 520" class="ppl">'
            f'<path d="M14 520 C14 410 84 366 200 366 S386 410 386 520Z" fill="{suit}"/>'
            f'<path d="M150 366 L200 440 L250 366Z" fill="{shirt}"/>{extra}'
            f'<rect x="168" y="304" width="64" height="76" rx="14" fill="{skin}"/>'
            f'<ellipse cx="108" cy="240" rx="14" ry="26" fill="{skin}"/><ellipse cx="292" cy="240" rx="14" ry="26" fill="{skin}"/>'
            f'<ellipse cx="200" cy="232" rx="90" ry="102" fill="{skin}"/>{hairp}'
            f'<g id="{p}eyes"><ellipse cx="160" cy="236" rx="17" ry="20" fill="#fff"/><ellipse cx="240" cy="236" rx="17" ry="20" fill="#fff"/>'
            f'<circle id="{p}pl" cx="160" cy="240" r="9" fill="#1b1b22"/><circle id="{p}pr" cx="240" cy="240" r="9" fill="#1b1b22"/></g>'
            f'{brows}{mouths}{face}'
            f'<g id="{p}sweat" opacity="0"><path d="M300 168 C290 188 290 204 300 208 C310 204 310 188 300 168Z" fill="#7fd4ff"/><path d="M104 182 C97 198 97 210 104 214 C111 210 111 198 104 182Z" fill="#7fd4ff"/></g>'
            f'</svg>')

def check_svg(c="#04210f", w=52):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 52 52"><path d="M10 27L22 39L43 14" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def x_svg(w=64):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 64 64"><path d="M12 12L52 52M52 12L12 52" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg>'

# ---------------------------------------------------------------- sfx
sfx = []
t_ = 0.3
while t_ < E("u1") + 0.2:
    sfx.append(("tick", round(t_, 2), 0.4)); t_ += 0.55
for t in st[1:]: sfx.append(("swoosh", round(t - 0.05, 2), 0.45))
POPS = []
def pop(t, v=0.5): POPS.append(round(t, 2)); sfx.append(("click", round(t, 2), v))

R3 = [T("u8"), wt("u8", "सालरी", T("u8") + (E("u8") - T("u8")) * 0.55), T("u9")]
for t in R3: pop(t)
pop(T("u1"), 0.5); pop(T("u2"), 0.5)
pop(T("u11a")); pop(T("u11b")); pop(T("u12")); pop(T("u13"))
GAPS = [(E("u11a"), UN["u11a"]["gap_after"]), (E("u11b"), UN["u11b"]["gap_after"]), (E("u14"), UN["u14"]["gap_after"])]
sfx.append(("ting", round(T("u15"), 2), 0.8))
pop(T("u17")); pop(T("u18")); pop(T("u20")); pop(T("u21")); pop(T("u22")); pop(T("u23")); pop(T("u24")); pop(T("u26"))
sfx.append(("impact", round(st[5] + 0.05, 2), 0.5))
REG = [wt("u28", "registration", T("u28") + 1.9), wt("u28", "security", T("u28") + 3.2), wt("u28", "training", T("u28") + 4.6)]
for t in REG: pop(t, 0.6)
pop(T("u30"))
STOPT = wt("u28", "रुक", T("u28") + 0.6)
sfx.append(("impact", round(STOPT, 2), 0.7)); sfx.append(("impact", 0.02, 0.5)); sfx.append(("impact", round(T("u2"), 2), 0.5))
sfx.append(("impact", round(T("u6"), 2), 0.4))
pop(T("u31")); pop(T("u32")); sfx.append(("ting", round(T("u33"), 2), 0.7)); sfx.append(("impact", round(T("u33"), 2), 0.35))
BTN = T("u35") - 0.1
TAP = wt("u35", "डाउनलोड", None) or wt("u35", "download", T("u35") + 1.0)
sfx.append(("click", round(TAP, 2), 0.9))
sfx.append(("swoosh", round(BTN, 2), 0.6)); sfx.append(("ting", round(BTN + 0.3, 2), 0.5))

def adur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(assets / "audio" / f"{f}.wav")], capture_output=True, text=True).stdout)

# music: soft beat, ducked under the voice (sidechain), a bit lower in the demo
demo_a, demo_b = ST("u10"), ST("u16")
gain = S.get("music_gain", 0.5)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CH / "assets" / "audio" / S["music"]), "-i", str(CH / S["voice_dir"] / "voice.wav"), "-filter_complex",
                f"[0:a]volume={gain},volume=enable='between(t,{demo_a},{demo_b})':volume=0.6,apad,atrim=0:{D}[m];"
                f"[m][1:a]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=500[d];[d]afade=t=out:st={D - 2}:d=2[o]", "-map", "[o]", "-ar", "48000", str(assets / "audio" / "music.wav")], check=True)
audio_html = (f'<audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{TL["total"]:.2f}" data-track-index="3" data-volume="1"></audio>\n'
              f'<audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="{min(D, adur("music")):.2f}" data-track-index="4" data-volume="1"></audio>\n')
for i, (f, t, v) in enumerate(sfx):
    audio_html += (f'<audio id="sfx{i}" class="clip" src="assets/audio/{f}.wav" data-start="{max(0, t):.2f}" data-duration="{adur(f):.2f}" '
                   f'data-track-index="{5 + i % 4}" data-volume="{v}"></audio>\n')

import random
random.seed(5)
sparks = "".join(f'<div class="spark" style="left:{random.randint(40,1020)}px;top:{random.randint(300,1500)}px"></div>' for _ in range(14))
html = (CH / "tools" / "cek2_template.html").read_text()
Pj = {k: round(T(k), 3) for k in ("u2", "u3", "u4", "u5", "u6", "u11a", "u11b", "u12", "u13", "u15", "u17", "u18", "u19", "u20", "u21", "u22", "u23", "u24", "u25", "u26", "u30", "u31", "u32", "u33", "u35")}
Pj["stop"] = round(STOPT, 3); Pj["tap"] = round(TAP, 3); Pj["u3e"] = round(E("u3"), 3); Pj["reg"] = [round(x, 3) for x in REG]; Pj["btn"] = round(BTN, 3); Pj["R3"] = [round(x, 3) for x in R3]; Pj["gaps"] = [[round(a, 3), round(g, 3)] for a, g in GAPS]
rep = {"%%D%%": str(D), "%%AUDIO%%": audio_html, "%%CAPS%%": cap_html, "%%CAPJS%%": cap_js, "%%ST%%": json.dumps([round(x, 3) for x in st]),
       "%%EN%%": json.dumps([round(x, 3) for x in en]), "%%P%%": json.dumps(Pj), "%%HR1%%": person("hr1", "hr"), "%%RO1%%": person("ro1", "ro"),
       "%%RO2%%": person("ro2", "ro"), "%%CK1%%": check_svg("#04210f", 90), "%%CK2%%": check_svg("#04210f", 56), "%%X%%": x_svg(44), "%%SPARKS%%": sparks}
for k, v in rep.items(): html = html.replace(k, v)
assert "%%" not in html, re.findall(r"%%\w+%%", html)
(proj / "index.html").write_text(html)
print("built", proj / "index.html", "D", D, "scenes", [round(x, 1) for x in st])
