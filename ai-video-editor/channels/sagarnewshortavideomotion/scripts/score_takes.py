"""Score the candidate takes of every line and pick the best one (Sagarnewshortavideomotion).
Usage: python3 channels/sagarnewshortavideomotion/scripts/score_takes.py <islands.json> <face_video> <lines.json> <out.json>
lines.json = [{"id":"L1","hi":"expected text","captions":"...","takes":[1,3,4]}...]  (take ids = island ids)
Score (0-100): 35 Whisper confidence, 25 face visible to camera (OpenCV Haar, not looking down / hood), 20 fluency (no
long pauses inside the take), 10 completeness (all expected words present), 10 no clipping. Ties -> shorter take."""
import json, sys, re
import cv2, numpy as np
isl = {i["id"]: i for i in json.load(open(sys.argv[1]))}
lines = json.load(open(sys.argv[3]))
cap = cv2.VideoCapture(sys.argv[2])
fps = cap.get(cv2.CAP_PROP_FPS)
face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eyes = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")
def face_frac(a, b):
    ok = tot = 0
    t = a
    while t < b:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); r, f = cap.read(); t += 0.2
        if not r: continue
        g = cv2.cvtColor(cv2.resize(f, (640, 360)), cv2.COLOR_BGR2GRAY)
        fs = face.detectMultiScale(g, 1.1, 5, minSize=(70, 70)); tot += 1
        if len(fs):
            x, y, w, h = max(fs, key=lambda q: q[2] * q[3])
            e = eyes.detectMultiScale(g[y:y + h // 2, x:x + w], 1.1, 4, minSize=(14, 14))
            ok += 1 if len(e) >= 1 else 0.5
    return ok / max(tot, 1)
def norm(s): return re.sub(r"[^\w]", "", s.lower())
res = []
for L in lines:
    exp = [norm(w) for w in L["hi"].split()]
    rows = []
    for tid in L["takes"]:
        t = isl[tid]; w = t["words"]
        gaps = [w[k + 1]["start"] - w[k]["end"] for k in range(len(w) - 1)]
        mg = max(gaps) if gaps else 0
        flu = max(0, 1 - max(0, mg - 0.15) / 0.8)
        comp = min(1, len(w) / max(len(exp), 1))
        ff = face_frac(t["start"], t["end"])
        sc = 35 * t["mean_prob"] + 25 * ff + 20 * flu + 10 * comp + 10 * (1 if t["clip"] < 0.001 else 0)
        rows.append({"take": tid, "start": t["start"], "end": t["end"], "dur": round(t["end"] - t["start"], 2), "score": round(sc, 1),
                     "prob": t["mean_prob"], "face": round(ff, 2), "max_gap": round(mg, 2), "complete": round(comp, 2), "text": t["text"]})
    rows.sort(key=lambda r: (-r["score"], r["dur"]))
    res.append({"id": L["id"], "best": rows[0]["take"], "rows": rows})
    print(f"\n{L['id']}  {L['hi']}")
    for r in rows: print(f"  {'*' if r is rows[0] else ' '} take {r['take']:2d} {r['start']:6.1f}-{r['end']:6.1f} score {r['score']:5.1f} prob {r['prob']:.2f} face {r['face']:.2f} gap {r['max_gap']:.2f} comp {r['complete']:.2f}")
json.dump(res, open(sys.argv[4], "w"), ensure_ascii=False, indent=1)
