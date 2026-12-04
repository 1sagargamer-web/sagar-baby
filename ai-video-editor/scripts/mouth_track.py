"""Face + mouth-motion tracker (OpenCV Haar, real-people reels). Usage: .venv-tts/bin/python scripts/mouth_track.py video out.json
Per 0.1 s: faces found (x-sorted) with mouth-region motion energy. Used with who_speaks.py to confirm who talks."""
import sys, json, cv2, numpy as np
v, out = sys.argv[1], sys.argv[2]
casc = [cv2.CascadeClassifier(cv2.data.haarcascades + n) for n in ("haarcascade_frontalface_default.xml", "haarcascade_profileface.xml")]
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS); step = int(round(fps / 10))
res = []; prev = {}; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % step == 0:
        g = cv2.cvtColor(cv2.resize(f, (540, 960)), cv2.COLOR_BGR2GRAY)
        fs = []
        for c in casc:
            fs += [tuple(map(int, r)) for r in c.detectMultiScale(g, 1.1, 5, minSize=(50, 50))]
        # dedupe
        keep = []
        for r in sorted(fs, key=lambda r: -r[2]):
            if all(abs(r[0] - k[0]) > r[2] * .5 or abs(r[1] - k[1]) > r[2] * .5 for k in keep): keep.append(r)
        faces = []
        for (x, y, w, h) in sorted(keep):
            m = g[y + int(h * .62):y + int(h * .95), x + int(w * .2):x + int(w * .8)]
            m = cv2.resize(m, (48, 24)).astype(np.float32)
            key = round(x / 80)
            e = float(np.abs(m - prev[key]).mean()) if key in prev else 0.0
            prev[key] = m
            faces.append({"x": x + w // 2, "y": y + h // 2, "w": w, "motion": e})
        res.append({"t": round(i / fps, 2), "faces": faces})
    i += 1
json.dump(res, open(out, "w"))
print(len(res), "samples; with faces:", sum(1 for r in res if r["faces"]))
