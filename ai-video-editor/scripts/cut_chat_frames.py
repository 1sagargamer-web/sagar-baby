"""Remove chat-app frames from reel segments of an edl (THE REAL SAGAR channel).

Usage:
    python3 scripts/cut_chat_frames.py projects/<ep>/edl-v3.json

While recording, Sagar sometimes leaves the reel for the chat screen and comes back. Inside the reel box that
looks like a flat light-green/grey screen. Every split segment is scanned at 10 fps (reel box only); chat frames
(plus 0.1 s margin) are cut out, splitting the segment. The edl is rewritten in place (a .bak copy is kept).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np


def chat_mask(memes, a, b, crop):
    cw, ch, cx, cy = crop
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a}", "-t", f"{b - a}", "-i", str(memes), "-vf",
                          f"fps=10,crop={cw}:{ch}:{cx}:{cy},scale=28:50", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 50, 28, 3).astype(float)
    r, g, bl = f[..., 0].mean((1, 2)), f[..., 1].mean((1, 2)), f[..., 2].mean((1, 2))
    sd = f.std((1, 2, 3))
    return (g > r + 4) & (g > 140) & (sd < 45) & (g > bl - 10)


def main() -> None:
    path = Path(sys.argv[1]).resolve()
    base = path.parent.parent.parent
    e = json.loads(path.read_text())
    shutil.copyfile(path, str(path) + ".bak")
    memes = base / e["memes"]
    out, cut_total = [], 0.0
    for s in e["segments"]:
        if s["layout"] != "split":
            out.append(s)
            continue
        m = chat_mask(memes, s["in"], s["out"], e["reel_crop"])
        bad = np.convolve(m, np.ones(3), "same") > 0  # 0.1 s margin each side
        pieces, start = [], None
        for i, v in enumerate(list(~bad) + [False]):
            t = s["in"] + i / 10
            if v and start is None:
                start = t
            if not v and start is not None:
                pieces.append([round(start, 2), round(min(t, s["out"]), 2)])
                start = None
        pieces = [p for p in pieces if p[1] - p[0] >= 0.5]
        cut_total += (s["out"] - s["in"]) - sum(p[1] - p[0] for p in pieces)
        for k, (a, b) in enumerate(pieces):
            n = dict(s, **{"in": a, "out": b})
            if k > 0:
                n.pop("sfx", None)  # whoosh only when the card first slides in
            out.append(n)
        if len(pieces) != 1 or (pieces and (pieces[0][0] != s["in"] or pieces[0][1] != s["out"])):
            print(f"reel {s['in']}-{s['out']}: kept {pieces}")
    e["segments"] = out
    path.write_text(json.dumps(e, indent=1))
    print(f"cut {cut_total:.1f} s of chat screen")


if __name__ == "__main__":
    main()
