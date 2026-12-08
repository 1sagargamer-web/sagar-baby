"""Make the cut list (edl.json) for a THE REAL SAGAR reaction video from the 3-file recording.

Usage:
    python3 scripts/make_reaction_edl.py projects/<video>/edl-config.json

edl-config.json:
{ "face": "Raw/ep01/face.mkv", "memes": "Raw/ep01/memes.mkv", "reel_crop": [558, 992, 681, 40],
  "start": 51.3, "end": 1843.0,                    # body range in the recording (intro is made separately)
  "min_reel": 3.5,                                 # shorter "reel" runs are scrolling, not a reel
  "min_lone_talk": 1.2,                            # talk bits shorter than this, far from a reel, are dropped
  "out": "projects/ep01/edl.json", "body_out": "projects/ep01/work/body.mp4" }

Signals (made once, cached in projects/<video>/work/):
  memes_stats.npy  every 0.5 s: chat-list brightness (dimmed = a reel is open), reel-box contrast, frame change
  face_db.npy      Sagar's voice level every 20 ms
  face_track.npy   Sagar's face centre every 1 s (OpenCV Haar)
Rules (Reference/my-style.md): a playing reel is kept whole in the split layout; Sagar talking without a reel
is kept in the face layout with pauses over 0.35 s removed (script reading, looking away); silence on the chat
screen is cut. Face segments alternate zoom 1.0 / 1.15; a loud laugh gets a 1.22 punch-in with a shake.
"""
import json
import sys
from pathlib import Path

import numpy as np


def runs(mask, step):
    out, s = [], None
    for i, v in enumerate(mask):
        if v and s is None:
            s = i
        if not v and s is not None:
            out.append([s * step, i * step])
            s = None
    if s is not None:
        out.append([s * step, len(mask) * step])
    return out


def main() -> None:
    cfg_path = Path(sys.argv[1]).resolve()
    cfg = json.loads(cfg_path.read_text())
    work = cfg_path.parent / "work"
    st = np.load(work / "memes_stats.npy")  # 2 per second
    db = np.load(work / "face_db.npy")  # 50 per second
    track = np.load(work / "face_track.npy")  # 1 per second
    left, _, mot = st.T
    moving = np.convolve(mot > 0.5, np.ones(5), "same") > 0
    obs = np.abs(left - 38) < 3  # OBS window (dark UI) on the screen recording: never show it in the card
    play = (left < 100) & moving & ~np.convolve(obs, np.ones(3), "same").astype(bool)
    reels = [r for r in runs(play, 0.5) if r[1] - r[0] >= cfg.get("min_reel", 3.5)]
    # same reel played again: keep the first full play (fingerprints of the reel box, 1 per second)
    if cfg.get("dedupe_reels", True):
        import subprocess
        memes = cfg_path.parent.parent.parent / cfg["memes"]
        cw, ch, cx, cy = cfg["reel_crop"]
        def fp(a, b):
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(memes), "-vf",
                                  f"fps=1,crop={cw}:{ch}:{cx}:{cy},scale=16:28,format=gray", "-f", "rawvideo", "-"],
                                 capture_output=True).stdout
            m = np.frombuffer(raw, np.uint8).reshape(-1, 448).astype(float)
            m = m - m.mean(1, keepdims=True)
            return m / (np.linalg.norm(m, axis=1, keepdims=True) + 1e-6)
        fps_ = [fp(a, b) for a, b in reels]
        drop = set()
        for i in range(len(reels)):
            for j in range(i + 1, len(reels)):
                if i in drop or j in drop or len(fps_[i]) == 0 or len(fps_[j]) == 0:
                    continue
                if ((fps_[i] @ fps_[j].T) > 0.97).sum() >= 3:
                    li, lj = reels[i][1] - reels[i][0], reels[j][1] - reels[j][0]
                    loser = j if li >= 0.6 * lj else i
                    drop.add(loser)
                    print(f"replay: {reels[j if loser == j else i]} dropped (same reel as {reels[i if loser == j else j]})")
        reels = [r for k, r in enumerate(reels) if k not in drop]
        cfg["_dropped_reels"] = sorted(drop)
    # pad reels a little and keep only the body range
    a0, a1 = cfg["start"], cfg["end"]
    reels = [[max(a0, a - 0.2), min(a1, b + 0.3)] for a, b in reels if b > a0 and a < a1]

    thr = max(np.percentile(db, 60), -45)
    speech = runs(db > thr, 0.02)
    pre, post, bridge = cfg.get("pad_pre", 0.25), cfg.get("pad_post", 0.45), cfg.get("bridge", 0.6)
    speech = [[a - pre, b + post] for a, b in speech if b - a > 0.12]
    merged = []
    for a, b in speech:  # bridge pauses shorter than 0.35 s
        if merged and a - merged[-1][1] < bridge:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    talk = [[max(a0, a), min(a1, b)] for a, b in merged if b > a0 and a < a1]

    # timeline: reels win; talk outside reels becomes face segments
    segs = [{"in": a, "out": b, "layout": "split"} for a, b in reels]
    for a, b in talk:
        pieces = [[a, b]]
        for ra, rb in reels:
            nxt = []
            for pa, pb in pieces:
                if pb <= ra or pa >= rb:
                    nxt.append([pa, pb])
                else:
                    if pa < ra:
                        nxt.append([pa, ra])
                    if pb > rb:
                        nxt.append([rb, pb])
            pieces = nxt
        segs += [{"in": pa, "out": pb, "layout": "face"} for pa, pb in pieces if pb - pa >= 0.5]
    segs.sort(key=lambda s: s["in"])
    # merge touching segments of the same layout, drop overlaps
    clean = []
    for s in segs:
        if clean and s["in"] < clean[-1]["out"]:
            s["in"] = clean[-1]["out"]
        if s["out"] - s["in"] < 0.5:
            continue
        if clean and clean[-1]["layout"] == s["layout"] and s["in"] - clean[-1]["out"] < 0.05:
            clean[-1]["out"] = s["out"]
        else:
            clean.append(s)

    # drop talk before the first reel (setting up after the intro) and short lone bits far from any reel
    first = next((s["in"] for s in clean if s["layout"] == "split"), 0)
    min_lone = cfg.get("min_lone_talk", 1.2)
    def near_reel(s):
        return any(r["layout"] == "split" and (abs(s["in"] - r["out"]) < 3 or abs(r["in"] - s["out"]) < 3) for r in clean)
    clean = [s for s in clean if s["layout"] == "split" or
             (s["in"] >= first and (s["out"] - s["in"] >= min_lone or near_reel(s)))]

    med = np.nanmedian(track, axis=0)
    zoom_flip = False
    for s in clean:
        s["in"], s["out"] = round(s["in"], 2), round(s["out"], 2)
        t = track[int(s["in"]):int(s["out"]) + 1]
        ok = t[np.isfinite(t[:, 0])]
        fx, fy = (np.median(ok, axis=0) if len(ok) else med)
        s["face"] = [int(fx), int(fy)]
        if s["layout"] == "face":
            seg_db = db[int(s["in"] * 50):int(s["out"] * 50)]
            if len(seg_db) and np.percentile(seg_db, 98) > -10 and s["out"] - s["in"] < 6:
                s["zoom"], s["shake"] = 1.22, 12  # loud laugh / shout
            else:
                zoom_flip = not zoom_flip
                s["zoom"] = 1.15 if zoom_flip else 1.0
    total = sum(s["out"] - s["in"] for s in clean)
    edl = {k: cfg[k] for k in ("face", "memes", "reel_crop")}
    edl.update({"face_center": [int(med[0]), int(med[1])], "out": cfg["body_out"], "segments": clean})
    out = cfg_path.parent.parent.parent / cfg["out"]
    out.write_text(json.dumps(edl, indent=1))
    n_split = sum(1 for s in clean if s["layout"] == "split")
    print(f"{len(clean)} segments ({n_split} reels), body {total / 60:.1f} min -> {out}")


if __name__ == "__main__":
    main()
