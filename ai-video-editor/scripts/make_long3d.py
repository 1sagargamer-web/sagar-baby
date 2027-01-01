"""3D (three.js) landscape long video builder: Krishna ji + Radha ji + animal friend as 3D toy-style characters.
Input projects/<n>/timing.json (from scripts/long_audio.py). Usage: python3 scripts/make_long3d.py projects/<n>/timing.json
Everything is a procedural function of time t (deterministic, seek-safe)."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent.parent
FPS = 30


def build(tp: Path):
    spec = json.loads(tp.read_text()); L = spec["lines"]; total = spec["total"]; proj = tp.parent
    hop = 48000 // FPS
    n = int(total * FPS) + 2
    lv = {w: np.zeros(n) for w in ("krishna", "radha", "bandar", "n", "gaay")}
    for i, ln in enumerate(L):
        if not ln.get("text"): continue
        d, sr = sf.read(str(proj / f"assets/audio/line{i}.wav")); hop = sr // FPS
        f0 = int(ln["t0"] * FPS)
        r = np.array([np.sqrt(np.mean(d[k * hop:(k + 1) * hop] ** 2)) if (k + 1) * hop <= len(d) else 0 for k in range(int(len(d) / hop) + 1)])
        ref = np.percentile(r[r > 0], 90) if (r > 0).any() else 1
        for k, v in enumerate(np.clip(r / ref, 0, 1.3)):
            if f0 + k < n: lv[ln["who"]][f0 + k] = v
    for i, ln in enumerate(L):
        ln["start"] = ln["t0"] - 0.35 if i else 0
        ln["end"] = L[i + 1]["t0"] - 0.35 if i + 1 < len(L) else total
    caps = "\n".join(f'<div id="cap-{i}" class="clip cap cap-{ln["who"]}" data-start="{round(max(0.05, ln["t0"] - .05), 2)}" data-duration="{round(ln["t1"] - ln["t0"] + .35, 2)}" data-track-index="5"><span>{ln["cap"]}</span></div>' for i, ln in enumerate(L))
    lines = [{k: ln.get(k) for k in ("who", "scene", "mood", "arms", "monkey", "ladoo", "cam", "start", "end", "t0", "t1", "dance", "water", "cow")} for ln in L]
    data = dict(total=total, lines=lines, fps=FPS, lv={k: [round(float(x), 2) for x in v] for k, v in lv.items()})
    html = TEMPLATE
    for k, v in {"__TOTAL__": str(total), "__WM__": spec.get("watermark", "Made By Sagar Mishra"), "__TITLE__": spec["title"], "__CAPS__": caps, "__DATA__": json.dumps(data)}.items():
        html = html.replace(k, v)
    (proj / "index.html").write_text(html)
    import shutil; shutil.copy(HERE / "projects/test3d/three.min.js", proj / "three.min.js")
    print("built", proj / "index.html", total)


TEMPLATE = open(HERE / "scripts" / "long3d_template.html").read() if (HERE / "scripts" / "long3d_template.html").exists() else ""

if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
