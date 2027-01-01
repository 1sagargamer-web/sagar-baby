"""Build a faceless vertical Short (1080x1920) from projects/<name>/video.json: audio mix + HyperFrames index.html.
Run:  .venv-tts/bin/python scripts/short_tts.py projects/<n>/video.json   (voices, slow, cached)
      python3 scripts/make_short.py projects/<n>/video.json               (timing, music, sfx, mix, index.html)
Then in the project folder: HyperFrames check / snapshot / render --quality looks --fps 30 -o ../../Export/<n>-v1.mp4

video.json: {"title", "kind": "science"|"psych", "voice": "2-yuva-krishna", "music": {"mode": "fun"|"dark", "bpm": 118, "seed": 1},
 "scenes": [{"num": "प्रयोग 1", "head": "...", "say": "Hindi narration", "art": "volcano", "sfx": ["whoosh-short"]}]}
Art comes from scripts/short_art.py. Captions: 3 words at a time, kept above the bottom 15% of the frame."""
import hashlib, json, re, subprocess, sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))
from short_art import ART

SR = 44100
ROOT = Path(__file__).resolve().parents[1]
THEMES = {
    "science": dict(bg="linear-gradient(160deg,#1b0a5c 0%,#5b1fa6 55%,#ff5f6d 130%)", ink="#ffffff", accent="#ffe14d", tag="#ff3b5c", cap="#ffffff", capbg="rgba(10,0,40,.55)"),
    "psych": dict(bg="radial-gradient(circle at 50% 30%,#2a0a0a 0%,#0a0a0a 70%)", ink="#ffffff", accent="#ff3b3b", tag="#ff3b3b", cap="#ffffff", capbg="rgba(0,0,0,.55)"),
}


def load_wav(path):
    x, sr = sf.read(str(path), always_2d=True)
    x = x.mean(axis=1)
    if sr != SR:
        from scipy.signal import resample_poly
        from math import gcd
        g = gcd(SR, sr); x = resample_poly(x, SR // g, sr // g)
    return x.astype(np.float32)


def trim(x, thr=0.01):
    idx = np.where(np.abs(x) > thr)[0]
    return x[max(idx[0] - int(.03 * SR), 0): idx[-1] + int(.08 * SR)] if len(idx) else x


def squeeze_pauses(x, max_gap=0.14, min_gap=0.2, thr=0.012):
    """Cut dead air inside a narration line: every silence longer than min_gap is shortened to max_gap (Sagar: no pauses)."""
    w = int(.01 * SR); n = len(x) // w
    quiet = np.array([np.abs(x[i * w:(i + 1) * w]).max() < thr for i in range(n)])
    out, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            keep = (j - i) if (j - i) * .01 <= min_gap else int(max_gap / .01)
            out.append(x[i * w:(i + keep) * w]); i = j
        else:
            out.append(x[i * w:(i + 1) * w]); i += 1
    out.append(x[n * w:]); return np.concatenate(out)


def speed(x, f):
    tmp = ROOT / "tmp_speed"; tmp.mkdir(exist_ok=True)
    a, b = tmp / "a.wav", tmp / "b.wav"
    sf.write(str(a), x, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(a), "-af", f"atempo={f}", str(b)], check=True)
    y = load_wav(b); a.unlink(); b.unlink(); return y


def music(total, mode, bpm, seed):
    rng = np.random.default_rng(seed); n = int(total * SR); t = np.arange(n) / SR
    beat = 60 / bpm; out = np.zeros(n, np.float32)
    root = 55.0 if mode == "dark" else 110.0
    prog = [0, -2, -4, -2] if mode == "dark" else [0, 5, 7, 5]
    for bar in range(int(total / (beat * 4)) + 1):
        s0 = int(bar * beat * 4 * SR); f = root * 2 ** (prog[bar % 4] / 12)
        seg = np.arange(min(int(beat * 4 * SR), n - s0)) / SR
        if len(seg) == 0: break
        pad = (np.sin(2 * np.pi * f * seg) + .5 * np.sin(2 * np.pi * f * 2 * seg) + (.3 * np.sin(2 * np.pi * f * 1.5 * seg) if mode == "fun" else .3 * np.sin(2 * np.pi * f * 1.19 * seg)))
        out[s0:s0 + len(seg)] += (pad * .22 * np.minimum(1, np.minimum(seg / .2, (seg[-1] - seg) / .2 + 0))).astype(np.float32)
    for k in range(int(total / beat)):  # kick
        s0 = int(k * beat * SR); L = int(.22 * SR)
        if s0 + L > n: break
        tt = np.arange(L) / SR; out[s0:s0 + L] += (np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 28)) * tt) * np.exp(-tt * 16) * .55).astype(np.float32)
    for k in range(int(total / (beat / 2))):  # hat
        s0 = int((k + .5) * beat / 2 * SR); L = int(.05 * SR)
        if s0 + L > n: break
        out[s0:s0 + L] += (rng.standard_normal(L) * np.exp(-np.arange(L) / SR * 90) * .07).astype(np.float32)
    if mode == "fun":  # plucks
        for k in range(int(total / (beat / 2))):
            s0 = int(k * beat / 2 * SR); L = int(.3 * SR)
            if s0 + L > n: break
            f = root * 4 * 2 ** (rng.choice([0, 2, 4, 7, 9, 12]) / 12); tt = np.arange(L) / SR
            out[s0:s0 + L] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * .09).astype(np.float32)
    return out / max(np.abs(out).max(), 1e-6)


def main(vp):
    cfg = json.loads(vp.read_text()); P = vp.parent; A = P / "assets/audio"; A.mkdir(parents=True, exist_ok=True)
    th = THEMES[cfg["kind"]]; sc = cfg["scenes"]
    LEAD, GAP, TAIL = .10, .05, .12
    t = 0.0; voice_parts = []
    for i, s in enumerate(sc):
        raw = A / ("raw_" + hashlib.md5((cfg.get("voice", "") + "|" + s["say"]).encode()).hexdigest()[:10] + ".wav")
        if not raw.exists(): raise SystemExit(f"missing voice for scene {i}: run short_tts.py first")
        w = speed(squeeze_pauses(trim(load_wav(raw))), cfg.get("speed", 1.12))
        s["t0"] = round(t, 2); s["vo0"] = round(t + LEAD, 2); s["vo"] = round(len(w) / SR, 2); s["dur"] = round(LEAD + s["vo"] + TAIL, 2)
        voice_parts.append((s["vo0"], w)); t += s["dur"] + (GAP if i < len(sc) - 1 else 0.2)
    total = round(t, 2); n = int((total + .5) * SR); mix = np.zeros(n, np.float32)
    for st, w in voice_parts:
        a = int(st * SR); mix[a:a + len(w)] += w * 0.95 / max(np.abs(w).max(), 1e-6)
    m = cfg.get("music", {"mode": "fun" if cfg["kind"] == "science" else "dark", "bpm": 118, "seed": 1})
    mix += music(total + .5, m["mode"], m["bpm"], m.get("seed", 1)) * m.get("volume", .14)
    for s in sc:
        for k, name in enumerate(s.get("sfx", ["whoosh-short"])):
            f = ROOT / "sfx" / (name + ".wav")
            if f.exists():
                x = load_wav(f) * .5; a = int((s["t0"] + .02 + k * .5) * SR); mix[a:a + len(x)] += x[: n - a]
    sf.write(str(A / "mix_raw.wav"), np.clip(mix, -1, 1), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(A / "mix_raw.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "44100", str(A / "mix.wav")], check=True)

    # ---------------- HTML
    scenes_html, js = [], []
    for i, s in enumerate(sc):
        svg, art_js = ART[s["art"]]
        words = s["say"].split(); groups = [words[j:j + 3] for j in range(0, len(words), 3)]
        wts = [sum(len(w) + 2 for w in g) for g in groups]; tot = sum(wts); cur = s["vo0"] - s["t0"]
        caps = []
        for gi, g in enumerate(groups):
            d = s["vo"] * wts[gi] / tot
            caps.append(f'<span class="cg" data-a="{cur:.2f}" data-b="{cur + d:.2f}">{" ".join(g)}</span>'); cur += d
        scenes_html.append(
            f'<div id="s{i}" class="clip scene" data-start="{s["t0"]}" data-duration="{s["dur"] + .25:.2f}" data-track-index="{i % 2}">'
            f'<div class="num">{s.get("num", "")}</div><div class="head">{s["head"]}</div>'
            f'<svg class="art" viewBox="0 0 700 700" width="860" height="860">{svg}</svg><div class="caps">{"".join(caps)}</div></div>')
        js.append(f'(()=>{{const T={s["t0"]},D={s["dur"]};const q=x=>document.querySelector("#s{i} "+x),qa=x=>document.querySelectorAll("#s{i} "+x);'
                  f'tl.fromTo("#s{i} .head",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(2)"}},T+.05);'
                  f'tl.fromTo("#s{i} .num",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(3)"}},T);'
                  f'tl.fromTo("#s{i} .art",{{scale:.85,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"power2.out"}},T+.1);'
                  f'qa(".cg").forEach(e=>{{const a=T+ +e.dataset.a,b=T+ +e.dataset.b;tl.fromTo(e,{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.12,ease:"back.out(3)"}},a);tl.to(e,{{opacity:0,duration:.08}},b-.02);}});'
                  f'{art_js}}})();')
    html = f"""<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;background:{th['bg']};font-family:'FreeSans','Noto Color Emoji',sans-serif;color:{th['ink']};overflow:hidden}}
.scene{{position:absolute;inset:0}}.num{{position:absolute;top:150px;left:0;width:100%;text-align:center;font-size:58px;font-weight:800;color:#fff}}
.num:not(:empty){{display:block}}.head{{position:absolute;top:235px;left:60px;width:960px;text-align:center;font-size:92px;line-height:1.12;font-weight:800;color:{th['accent']};text-shadow:0 6px 0 rgba(0,0,0,.35)}}
.art{{position:absolute;left:110px;top:520px}}.caps{{position:absolute;left:40px;width:1000px;top:1400px;height:200px;text-align:center}}
.cg{{position:absolute;left:0;width:100%;top:0;font-size:92px;font-weight:800;line-height:1.15;color:{th['cap']};background:{th['capbg']};padding:14px 30px;border-radius:30px;display:inline-block;opacity:0;text-shadow:0 4px 0 #000;-webkit-text-stroke:2px #000;paint-order:stroke fill}}
.art text{{font-family:'FreeSans',sans-serif}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{''.join(scenes_html)}
<audio id="vo" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="1"></audio></div>
<script>let sd=12345;const rng=()=>{{sd=(sd*1664525+1013904223)%4294967296;return sd/4294967296}};
const tl=gsap.timeline({{paused:true}});{''.join(js)}
window.__timelines={{main:tl}};</script></body></html>"""
    import shutil
    (P / "assets/fonts").mkdir(parents=True, exist_ok=True)
    for src, dst in (("/usr/share/fonts/truetype/freefont/FreeSansBold.ttf", "FreeSansBold.ttf"), ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "NotoColorEmoji.ttf")):
        if not (P / "assets/fonts" / dst).exists(): shutil.copy(src, P / "assets/fonts" / dst)
    html = html.replace("<style>", "<style>@font-face{font-family:'FreeSans';src:url('assets/fonts/FreeSansBold.ttf');font-weight:800}@font-face{font-family:'Noto Color Emoji';src:url('assets/fonts/NotoColorEmoji.ttf')}", 1)
    (P / "index.html").write_text(html)
    for f in ("hyperframes.json", "package.json"):
        src = ROOT / "projects" / "test-title" / f
        if not (P / f).exists(): (P / f).write_text(src.read_text())
    (P / "timing.json").write_text(json.dumps(dict(total=total, scenes=[{k: s[k] for k in ("t0", "dur", "vo0", "vo", "head")} for s in sc]), ensure_ascii=False, indent=1))
    print("total", total, "s,", len(sc), "scenes")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
