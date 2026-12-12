"""Generates shorts/rNN/short.json for every reel of the s12 recording (reaction to Telegram reels).
Reel windows come from work/segs.json (viewer open = reel playing); words from work/words.json (Whisper, guesses)."""
import json
import os
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(HERE, "..", "work")
segs = json.load(open(f"{W}/segs.json"))
words = json.load(open(f"{W}/words.json"))
d4 = np.load(f"{W}/diff.npy")  # reel-region frame difference, 4 per second
face, sr = sf.read(f"{W}/face16k.wav", dtype="float32")
EMO = ["1f602", "1f631", "1f923"]
COL = ["white", "yellow", "cyan", "purple"]
SEG = {i + 1: s for i, s in enumerate(segs)}


def split_point(a, b):
    m = (a + b) / 2
    lo, hi = int((m - 12) * 4), int((m + 12) * 4)
    return (lo + int(np.argmax(d4[lo:hi]))) / 4 + 0.25


# id, slug, reel segment, hook, (optional) part window
S7, S10 = split_point(*SEG[7]), split_point(*SEG[10])
REELS = [
    (1, "lo-ban-gayi-girlfriend", 1, "LO BAN GAYI GIRLFRIEND 😂", dict(start=3.0)),
    (2, "flirting-kar-raha-tha", 2, "FLIRTING KAR RHA THA 😂", {}),
    (3, "aura-minus-999", 3, "AURA -999?! ☠️", {}),
    (4, "whats-your-poison", 4, "WHATS YOUR POISON? 😱", {}),
    (5, "laakho-me-ek", 5, "LAAKHO ME EK! 😎", {}),
    (6, "kunali-day-by-day", 6, "KUNALI DAY BY DAY 😂", {}),
    (7, "pakistan-tour-part1", 7, "YE KYA HO RAHA HAI?! 😳 (PART 1)", dict(end=S7, cont=True)),
    (8, "pakistan-tour-part2", 7, "ISKE BAAD KYA HUA?! 😱 (PART 2)", dict(start=S7)),
    (9, "gaadi-wali-reel", 8, "GAADI ME YE KYA?! 😂", {}),
    (10, "usne-uncomfortable-kiya", 9, "USNE UNCOMFORTABLE KAR DIYA 😳", {}),
    (11, "reels-ka-dhamaka-part1", 10, "ITNI REELS EK SAATH?! 😂 (PART 1)", dict(end=S10, cont=True)),
    (12, "reels-ka-dhamaka-part2", 10, "AB AAGE DEKHO! 😱 (PART 2)", dict(start=S10)),
    (13, "hasti-hui-ladki", 11, "HASI NAHI ROK PAYA 😂", {}),
]


def build(rid, slug, si, hook, o):
    a, b = SEG[si]
    nxt = SEG.get(si + 1, (b + 8, 0))[0]
    t0 = o.get("start", a + 0.2)
    reel_end = o.get("end", b - 0.25)
    cont = o.get("cont", False)  # part 1: reel continues in part 2 -> cut, no tail / music
    tail_end = reel_end
    if not cont:
        ws = [w["e"] for s in words for w in s["words"] if reel_end - 0.3 < w["s"] < nxt]
        tail_end = min(max(reel_end + 2.2, (max(ws) + 0.9) if ws else 0), reel_end + 9, nxt - 0.2)
    dur = round(tail_end - t0, 2)
    # captions: chunks (<=4 words) of Whisper words, confident ones only, never before the hook has gone (2.8 s)
    caps, last = [], -9
    for s in words:
        ws = [w for w in s["words"] if t0 + 2.8 <= w["s"] and w["e"] <= t0 + dur - 3.5 and w["s"] < reel_end + 6]
        pieces, cur = [], []
        for w in ws:  # split a segment at punctuation, or after 5 words
            cur.append(w)
            if w["w"][-1:] in ".?!," or len(cur) >= 5:
                pieces.append(cur); cur = []
        if cur:
            pieces.append(cur)
        for ch in pieces:
            if len(ch) < 2 or np.mean([w["p"] for w in ch]) < 0.55:
                continue
            st = ch[0]["s"]
            if st - last < 3.5 or len(caps) >= 7:
                continue
            tw = [w["w"] for w in ch]
            while len(tw) > 2 and tw[-1].strip(" .,?!").lower() in {"a", "the", "in", "to", "and", "then", "who", "he", "of", "is", "are", "so", "that", "his", "and", "because", "going"}:
                tw.pop()
            txt = " ".join(tw).strip(" .,")
            caps.append([round(st, 2), round(min(ch[-1]["e"] + 0.4, st + 2.2), 2), txt, COL[len(caps) % 4]])
            last = st
    # punch-ins: caption starts + loudest voice moments
    win = face[int(t0 * sr):int((t0 + dur) * sr)]
    n = len(win) // 8000
    rms = np.sqrt((win[:n * 8000].reshape(n, 8000) ** 2).mean(1)) if n else np.array([])
    punch = [c[0] for c in caps]
    for i in np.argsort(rms)[::-1][:8]:
        t = t0 + i * 0.5
        if t > t0 + 1.5 and all(abs(t - p) > 3.5 for p in punch) and len(punch) < 9:
            punch.append(round(t, 2))
    bursts = []
    for k, i in enumerate(np.argsort(rms)[::-1][:6]):
        t = round(t0 + i * 0.5, 2)
        if t > t0 + 3 and all(abs(t - x[0]) > 6 for x in bursts) and len(bursts) < 2:
            bursts.append([t, EMO[k % 3]])
    d = {"name": f"s12-r{rid:02d}-{slug}-v{3 if rid == 2 else 1}", "face": "Raw/s12/facecam-2026-12-13 00-32-53.mkv",
         "game": "Raw/s12/display2026-12-13 00-32-53.mkv", "t0": round(t0, 2), "dur": dur,
         "face_crop": [0, 0, 1458, 945], "face_h": 700, "game_crop": [681, 40, 558, 860], "game_fit": "blur", "game_eq": "",
         "voice_gain_db": 8, "voice_eq": "clear", "game_db": 1, "duck_ratio": 2, "punch": [], "bursts": bursts, "cap_style": "carry",
         "caps": caps, "hook": hook, "end_l1": "AUR REELS 👇", "end_l2": "CHANNEL PE JAKE DEKHO", "channel": "THE REAL SAGAR",
         "speed": 1.0, "laugh": "projects/s12/laugh-end.mp4", "laugh_band": [1080, 1046, 0, 258]}
    if not cont:
        d.update({"reel_end": round(reel_end, 2), "music": "projects/s12/funny-music.wav", "music_db": -17})
    if rid == 1:  # reel 1 is approved (v3), keep its spec
        return
    os.makedirs(f"{HERE}/r{rid:02d}", exist_ok=True)
    json.dump(d, open(f"{HERE}/r{rid:02d}/short.json", "w"), indent=1, ensure_ascii=False)
    print(rid, slug, f"t0={t0:.1f} reel_end={reel_end:.1f} tail_end={tail_end:.1f} dur={dur}", len(caps), "caps", [c[2] for c in caps])


for r in REELS:
    build(*r)
