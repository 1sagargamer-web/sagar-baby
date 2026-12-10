"""Generate short.json for the s11 reels (Style 3). Run: python3 gen.py  (then run_all.sh renders them)."""
import json
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
x, sr = sf.read(str(HERE.parent / "work/face16k.wav")); h = sr // 2; n = len(x) // h
face = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-6)

def peaks(t0, t1, skip=3.5, gap=2.5, k=6):
    ev = sorted([(face[i], i / 2) for i in range(int(t0 * 2), int(t1 * 2)) if face[i] > -45 and i / 2 > t0 + skip], reverse=True)
    out = []
    for _, t in ev:
        if all(abs(t - u) >= gap for u in out): out.append(t)
        if len(out) == k: break
    return sorted(out)

BASE = {"face": "Raw/s11/facecam-2026-12-10 19-58-31.mkv", "game": "Raw/s11/display2026-12-10 19-58-31.mkv",
        "face_crop": [0, 0, 1458, 1080], "face_h": 800, "game_crop": [478, 30, 964, 1000],
        "game_eq": "gamma=1.7:contrast=1.1", "voice_gain_db": 28, "game_db": -9, "cap_style": "carry",
        "end_l1": "AUR VIDEOS 👇", "end_l2": "CHANNEL PE JAKE DEKHO", "channel": "THE REAL SAGAR"}
Y, W, C, P = "yellow", "white", "cyan", "purple"
R = {
 "top02-bhoot-kisne-dekha": dict(t0=82.0, dur=48.0, speed=1.12, hook="KISNE DEKHA BHOOT?! 😱",
    bursts=[[86.0, "1f602"], [119.8, "1f631"]],
    caps=[[83.1, 84.2, "You're not scared?", W], [89.9, 91.9, "Then who was it?", Y], [92.4, 94.2, "It was a ghost..", P],
          [101.9, 102.9, "Are you scared?", C], [103.5, 104.3, "No..", W]]),
 "top04-kya-kha-raha-hai": dict(t0=538.0, dur=48.0, speed=1.1, hook="BHAI TU KYA KHA RAHA HAI?! 😳",
    bursts=[[552.8, "1f633"]],
    caps=[[552.6, 553.9, "What are you eating?", Y], [554.6, 556.1, "What have you done?", W], [559.8, 562.5, "We have to get out", C],
          [577.8, 578.9, "Let's go up", P]]),
 "top05-room-nahi-khulta": dict(t0=304.0, dur=48.0, speed=1.1, hook="ROOM KHULTA HI NAHI 😭",
    bursts=[],
    caps=[[307.4, 308.9, "Room's not opening", W], [324.4, 326.5, "It's broken..", Y], [331.9, 333.4, "What is happening?", C],
          [348.9, 350.3, "Nothing is happening!", P]]),
 "top06-itni-shanti-kyun": dict(t0=208.0, dur=48.0, speed=1.1, hook="ITNI SHAANTI KYUN HAI? 😨",
    bursts=[[249.2, "1f631"]],
    caps=[[209.1, 210.2, "Can I open the gate?", W], [225.8, 228.2, "What do you want?", Y], [241.7, 243.0, "That's why it's so peaceful", C]]),
 "top07-chaabi-kahan-mili": dict(t0=36.0, dur=48.0, speed=1.1, hook="CHAABI KAHAN MILI?! 🔑😱",
    bursts=[],
    caps=[[38.9, 39.8, "Where is the key?", Y], [42.5, 43.5, "Who is it?", W], [60.8, 62.5, "In the closet..", C],
          [65.8, 67.0, "Are you tired?", P], [72.8, 75.0, "I can't go further", W]]),
 "top08-kahan-chhupna": dict(t0=352.0, dur=48.0, speed=1.1, hook="KAHAN CHHUPNA HAI? 😰",
    bursts=[],
    caps=[[364.2, 365.6, "Where is the key?", W], [384.0, 385.4, "Can you hide?", Y], [385.8, 387.5, "Yes, anywhere!", C],
          [387.0, 389.5, "I can't hide inside", P]]),
 "top09-chaabi-kisne-uthayi": dict(t0=256.0, dur=48.0, speed=1.1, hook="CHAABI KISNE UTHAYI?! 😡🔑",
    bursts=[],
    caps=[[275.9, 277.6, "You also saw it", Y], [283.0, 285.0, "You didn't pick it?", W], [286.9, 288.5, "I didn't pick it!", C],
          [289.5, 290.8, "When will I go out?", P]]),
 "top10-nikalne-ka-rasta": dict(t0=400.0, dur=48.0, speed=1.1, hook="NIKALNE KA RASTA KAHAN HAI? 😨",
    bursts=[],
    caps=[[409.8, 411.0, "There is a gate lock", W], [424.9, 427.2, "Get the keys, get out", Y], [440.7, 442.2, "There is no ghost", C],
          [442.8, 444.3, "Where do we go?", P]]),
 "top01-kamla-ka-naak": dict(t0=636.0, dur=44.0, speed=1.05, hook="BHOOT KA NAAM KAMLA?! 😂",
    bursts=[[662.0, "1f923"]],
    caps=[[649.3, 650.8, "Who is that?", W], [658.4, 659.6, "That is Kamla..", Y], [661.2, 663.3, "Kamla has such a big nose?", C],
          [664.2, 665.3, "That is Kamla!", P]]),
}
for name, d in R.items():
    t0, dur = d["t0"], d["dur"]
    pk = peaks(t0, t0 + dur - 4.5) + [c[0] for c in d["caps"]] + [b[0] for b in d.get("bursts", [])]
    pk = sorted(pk); keep = []
    for t in pk:
        if all(abs(t - u) >= 2.2 for u in keep) and t0 + 3.2 < t < t0 + dur - 4.0: keep.append(t)
    pk = keep
    s = {**BASE, "name": f"s11-{name}-v1", **d, "punch": [round(p, 1) for p in pk]}
    f = HERE / name / "short.json"; f.parent.mkdir(exist_ok=True)
    f.write_text(json.dumps(s, ensure_ascii=False, indent=1))
    print(name, "out", round(dur / d["speed"], 1), "s, punches", s["punch"])
