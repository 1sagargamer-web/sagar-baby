"""s13 (reaction to two long viral vlogs): one 50-55 s Short per chosen window -> shorts/sNN/short.json"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, "..", "work")
words = json.load(open(f"{W}/words.json"))
COL = ["white", "yellow", "cyan", "purple"]
STOP = {"a", "the", "in", "to", "and", "then", "who", "he", "of", "is", "are", "so", "that", "his", "because", "going", "i", "we"}
# id, slug, start, length, hook
SHORTS = [(1, "dada-ji-ne-kya-bol-diya", 88.4, 52.0, "DADA JI NE YE KYA BOL DIYA?! 😱"),
          (2, "saurabh-bhai-ki-shaadi", 144.4, 52.0, "SHAADI KE BAAD KYA HOGA? 😂"),
          (3, "youtuber-banna-padega", 243.0, 52.0, "YOUTUBER BANNA PADEGA? 😳"),
          (4, "flower-wala-scene", 344.0, 52.0, "ISNE FLOWER KYUN MANGA? 🌸😂"),
          (5, "saurabh-ki-mummy", 405.0, 52.0, "SAURABH KI MUMMY KAUN? 🤯"),
          (6, "innocent-family", 469.0, 52.0, "KITNI INNOCENT FAMILY HAI 😭"),
          (7, "dada-ji-expectation", 34.0, 52.0, "DADA JI KI EXPECTATION 😱")]


def build(sid, slug, t0, dur, hook):
    end = t0 + dur
    caps, last = [], -9
    for s in words:
        ws = [w for w in s["words"] if t0 + 2.8 <= w["s"] and w["e"] <= end - 4.0]
        pieces, cur = [], []
        for w in ws:
            cur.append(w)
            if w["w"][-1:] in ".?!," or len(cur) >= 5:
                pieces.append(cur); cur = []
        if cur: pieces.append(cur)
        for ch in pieces:
            if len(ch) < 2 or np.mean([w["p"] for w in ch]) < 0.5: continue
            st = ch[0]["s"]
            if st - last < 3.0 or len(caps) >= 9: continue
            tw = [w["w"] for w in ch]
            while len(tw) > 2 and tw[-1].strip(" .,?!").lower() in STOP: tw.pop()
            txt = " ".join(tw).strip(" .,")
            if caps and caps[-1][2].lower() == txt.lower(): continue
            caps.append([round(st, 2), round(min(ch[-1]["e"] + 0.4, st + 2.2), 2), " ".join(tw).strip(" .,"), COL[len(caps) % 4]])
            last = st
    d = {"name": f"s13-s{sid:02d}-{slug}-v1", "fps": 60,
         "face": "Raw/s13/facecam-2026-12-13 00-51-20.mkv", "game": "Raw/s13/display2026-12-13 00-51-20.mkv",
         "t0": t0, "dur": dur, "face_crop": [0, 0, 1458, 945], "face_h": 700,
         "game_crop": [755, 308, 409, 462], "game_eq": "",  # reel fills the whole bottom panel (no blur bars)
         "voice_gain_db": 8, "voice_eq": "clear", "game_db": 1, "duck_ratio": 2, "punch": [], "bursts": [], "cap_style": "carry",
         "caps": caps, "hook": hook, "end_l1": "AUR REELS 👇", "end_l2": "CHANNEL PE JAKE DEKHO", "channel": "THE REAL SAGAR", "speed": 1.0,
         "music": "projects/s12/funny-music.wav", "music_mode": "under", "music_db": -22,
         "laugh": "projects/s12/laugh-end.mp4", "laugh_band": [1080, 1046, 0, 258]}
    os.makedirs(f"{HERE}/s{sid:02d}", exist_ok=True)
    json.dump(d, open(f"{HERE}/s{sid:02d}/short.json", "w"), indent=1, ensure_ascii=False)
    print(sid, slug, t0, dur, [c[2] for c in caps])


for r in SHORTS: build(*r)
