"""Turn a cut list into the final plan for a THE REAL SAGAR video: drop set-up talk, split talk into zoom steps,
choose 3D words + emoji for every talk segment, add transition sounds, pick the cold-open teaser.

Usage:
    python3 scripts/make_reaction_plan.py projects/<ep>/plan-config.json

plan-config.json:
{ "edl": "projects/ep01/edl-v2.json", "words": "projects/ep01/work/hinglish.jsonl", "end": 1805.0,
  "drop_phrases": ["ek second", "record ho", ...],      # talk with these (and little else) is set-up talk: cut
  "out": "projects/ep01/edl-v3.json", "overlays": "projects/ep01/ov" }

Writes the new edl (body tool input) and one overlay spec per talk segment: <overlays>/<name>/intro.json
(transparent; build with make_reaction_intro.py, render --format webm to <overlays>/<name>.webm).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

STOP = set("""hai hain ho hota hoti hote tha thi the ka ki ke ko se me mein mai main hum tum aap ye yeh wo woh vo
is us iss uss ek do na nahi nhi to toh tho bhi aur ya par pe kya kyu kyun kaise jo jab tab ab bas hi
kar karo karna karta karte kari raha rahi rahe rha rhi gaya gayi gaye liye lie wala wali wale sab kuch yaar
the a an is it of and to in on so oh ah hmm haan ha ok okay sahi baat log bhai reel next think kahi chalega
second first dekho dekhte dekh chalo matlab mat abhi phir fir aise waise isko usko inko unko mujhe tumhe
bina thoda meri mera mere sakta sakte lekin jaye jaata tumhara tumhari tumhare aata pehle bolna bolu chala karunga kisi
leta deta denge raha rahe rahi hoga hogi wahi wala yahi koi kuch bahut bohot bohut uske unke iske hamare apne apna
video reaction khatam nikal answer jitna kaise kahan diya liya karke dikhaunga tino ispe mure repte bozenge know this
alag pata kitna karwa banaata karega pade word saal guys itna ladka batao bolunga dikhta kaun normal save thing""".split())
HYPE = set("""literally mood pagal paagal legend op mast bandar katha dil impress taana mammi school
reel sach scene bawal kamaal gazab dhamaal kasam emotional pyaar crush shaadi papa mummy""".split())
PALETTE = ["gold", "pink", "cyan", "lime", "red", "purple", "neon"]
LAUGH = ["1f602", "1f923", "1f606", "1f61d"]
WOW = ["1f631", "1f633", "1f92f"]
FIRE = ["1f525", "1f4af"]
# big 3D stickers for special moments: (words that trigger it, emoji file, sound)
STICKERS = [
    (("saadi", "shaadi", "shadi", "waif", "wife", "sohag", "suhag"), ["1f470", "1f48d"], "r-ooh"),
    (("ladki", "ladkiya", "londiya", "girlfriend", "crush", "lavandiya"), ["1f483", "1f60d"], "r-ooh"),
    (("breakup", "break"), ["1f494"], "r-sad"),
    (("chhi", "cringe", "chootiya"), ["1f62c", "1f926"], "r-pop"),
    (("bandar",), ["1f412"], "r-pop"),
    (("school", "fail", "paper", "padhi", "anpad"), ["1f3eb"], "r-pop"),
    (("mammi", "mummy", "mami", "papa"), ["1f469", "1f468"], "r-pop"),
    (("phone",), ["1f4f1"], "r-pop"),
    (("legend",), ["1f60e"], "r-pop"),
    (("dukh", "depression", "aasu", "aaso", "rona"), ["1f62d", "1f622"], "r-sad"),
]
SAD = ("dukh", "depression", "aaso", "aasu", "breakup", "break up", "rona aa")


_FONT = None


def text_em(txt):
    """Width of txt in em of Lilita One (fontTools), fallback 0.62 em per letter."""
    global _FONT
    try:
        if _FONT is None:
            from fontTools.ttLib import TTFont
            f = TTFont(str(Path(__file__).resolve().parent.parent / "channels/main-channel/projects/ep01/assets/fonts/lilita-one.woff2"))
            _FONT = (f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
        cmap, hm, upm = _FONT
        return sum(hm[cmap[ord(c)]][0] if ord(c) in cmap else upm * 0.6 for c in txt) / upm
    except Exception:
        return len(txt) * 0.62


def clean(t):
    return re.sub(r"[^A-Za-z0-9' ]", "", t).strip()


def score(w, counts):
    t = clean(w["text"]).lower()
    if len(t) < 4 or t in STOP or w.get("prob", 1) < 0.8:
        return -1
    s = min(len(t), 9) / 9 + (1.2 if t in HYPE else 0) + 0.4 * (counts.get(t, 1) - 1) + 0.5 * w.get("prob", 0.5)
    return s


def main() -> None:
    cfg_path = Path(sys.argv[1]).resolve()
    base = cfg_path.parent.parent.parent
    cfg = json.loads(cfg_path.read_text())
    edl = json.loads((base / cfg["edl"]).read_text())
    words = []
    for line in (base / cfg["words"]).read_text().splitlines():
        if line.strip():
            words += json.loads(line)["words"]
    words.sort(key=lambda w: w["start"])
    dedup = []
    for w in words:  # the same speech may be transcribed twice (overlapping segments)
        if dedup and abs(w["start"] - dedup[-1]["start"]) < 0.05:
            continue
        dedup.append(w)
    words = dedup
    end = cfg.get("end", 1e9)
    drop = [p.lower() for p in cfg.get("drop_phrases", [])]
    drop_ranges = cfg.get("drop_ranges", [])  # [[from, to], ...] non-reaction talk chosen by hand
    vol = cfg.get("sfx_volume", 0.4)  # all text sounds scaled down, clearly under the voice
    ovdir = base / cfg["overlays"]
    ovdir.mkdir(parents=True, exist_ok=True)
    for old in ovdir.glob("o[0-9]*/intro.json"):
        old.unlink()  # specs are rewritten every run

    out_segs, dropped, n_ov = [], [], 0
    prev_layout = None
    pal = 0
    for s in edl["segments"]:
        if s["in"] >= end:
            continue
        s = dict(s, out=min(s["out"], end))
        if s["layout"] == "split":
            s["sfx"] = [["projects/ep01/assets/sfx/r-whoosh.wav", 0.0, round(0.5 * vol, 3)]]  # card slides in
            out_segs.append(s)
            prev_layout = "split"
            continue
        ws = [w for w in words if s["in"] - 0.05 <= w["start"] < s["out"]]
        text = " ".join(clean(w["text"]).lower() for w in ws)
        mid = (s["in"] + s["out"]) / 2
        if (any(p in text for p in drop) and len(ws) <= 12) or any(a <= mid <= b for a, b in drop_ranges):
            dropped.append((s["in"], s["out"], text))
            continue
        # zoom steps: cut the talk at word gaps every 2-3.5 s
        cuts = [s["in"]]
        for w in ws:
            if w["start"] - cuts[-1] >= 2.2 and w["start"] < s["out"] - 1.0:
                cuts.append(round(w["start"] - 0.04, 3))
        cuts.append(s["out"])
        # key words: about one every 2.5 s of talk, best scored, not too close together
        counts = {}
        for w in ws:
            t = clean(w["text"]).lower()
            counts[t] = counts.get(t, 0) + 1
        n_keys = max(1 if ws else 0, int((s["out"] - s["in"]) / 3.5))
        cand = sorted([w for w in ws if score(w, counts) > 0], key=lambda w: -score(w, counts))
        keys = []
        for w in cand:
            if len(keys) >= n_keys:
                break
            if all(abs(w["start"] - k["start"]) > 1.4 for k in keys) and clean(w["text"]).lower() not in \
                    [clean(k["text"]).lower() for k in keys]:
                keys.append(w)
        keys.sort(key=lambda w: w["start"])
        sad = any(k in text for k in SAD)
        stick = []
        for trig, ems, snd in STICKERS:
            hit = next((w for w in ws if any(clean(w["text"]).lower().startswith(t) for t in trig)), None)
            if hit and all(abs(hit["start"] - x[0]["start"]) > 1.0 for x in stick):
                stick.append((hit, ems, snd))
        stick = stick[:2]
        # overlay spec for this talk segment
        ov = None
        if keys or stick:
            times = [k["start"] for k in keys] + [x[0]["start"] for x in stick]
            t0 = min(times) - 0.25
            t1 = min(s["out"], max(times) + 1.6)
            name = f"o{int(round(s['in'] * 10)):05d}"  # stable name: the talk segment's start time
            n_ov += 1
            spec = {"duration": round(t1 - t0, 3), "letter_blips": False, "words": [], "emoji_pops": [], "sfx": []}
            for i, k in enumerate(keys):
                txt = clean(k["text"]).upper()
                # join with the next word if it is also a content word right after (e.g. LAVANDIYA BHAJI)
                nxt = next((w for w in ws if w["start"] > k["start"]), None)
                if (nxt and nxt["start"] - k["end"] < 0.25 and score(nxt, counts) > 1.3 and len(txt) < 9
                        and nxt["start"] > k["start"] and clean(nxt["text"]).lower() not in ("next",)):
                    txt += " " + clean(nxt["text"]).upper()
                if not txt.endswith("!") and len(txt) <= 6:
                    txt += "!"
                a = round(k["start"] - t0, 3)
                b = round(min(a + 1.25, t1 - t0 - 0.02), 3)
                style = PALETTE[pal % len(PALETTE)]
                pal += 1
                top = i % 2 == 0
                size = 250 if len(txt) <= 6 else 210 if len(txt) <= 9 else 170
                tw = text_em(txt)  # real Lilita One advance widths
                width = tw * size * 1.12  # + slow push (1.05), letter spacing, rim
                if width > 1000:
                    size = int(1000 / (tw * 1.12))
                    width = tw * size * 1.12
                x = 1500 if top else 960
                x = int(max(60 + width / 2, min(x, 1860 - width / 2)))  # keep the whole word on screen
                spec["words"].append({
                    "id": f"w{i}", "text": txt, "style": style, "layer": "front",
                    "x": x, "y": 300 if top else 900, "size": size, "in": a, "out": b,
                    "enter": ("fly-right" if i % 4 == 0 else "zoom") if top else "letters",
                    "exit": "right" if top else "sink", "rot": 3 if top else -2})
                # one soft sound per word, alternating (never the same sound every time)
                snd = [["r-pop", a, 0.5], ["r-swish", round(a - 0.26, 3), 0.35], ["r-drop", a, 0.45]][i % 3]
                spec["sfx"].append([snd[0], snd[1], round(snd[2] * vol, 3)])
                low = txt.lower()
                if any(x in low for x in ("haha", "kasam", "bandar", "pagal", "paagal")):
                    em = LAUGH
                elif any(x in low for x in ("kya", "dil", "sach")):
                    em = WOW
                else:
                    em = FIRE if i % 3 == 2 else None
                if em:
                    spec["emoji_pops"].append({"t": a + 0.05, "out": b - 0.1,
                                               "items": [[em[i % len(em)], 1720, 640, 230]]})
                    spec["sfx"].append(["r-sparkle", a + 0.05, round(0.25 * vol, 3)])
            for j, (w, ems, snd) in enumerate(stick):  # big 3D sticker with a bounce, bottom left
                a = round(w["start"] - t0, 3)
                spec["emoji_pops"].append({"t": a, "out": round(min(a + 1.6, t1 - t0 - 0.05), 3),
                                           "items": [[ems[0], 1560, 760, 340]] + ([[ems[1], 1790, 860, 210]] if len(ems) > 1 else [])})
                spec["sfx"].append([snd, a, round((0.7 if snd != "r-pop" else 0.45) * vol, 3)])
            spec["sfx"] = [x for x in spec["sfx"] if x[1] >= 0]
            d = ovdir / name
            d.mkdir(exist_ok=True)
            (d / "intro.json").write_text(json.dumps(spec, indent=1))
            ov = {"src": f"{cfg['overlays']}/{name}.webm", "start": t0}
        zooms = [1.12, 1.24, 1.34, 1.24]  # always a little zoomed so Sagar is closer to the centre
        for i in range(len(cuts) - 1):
            a, b = cuts[i], cuts[i + 1]
            if b - a < 0.3:
                continue
            seg = {"in": round(a, 3), "out": round(b, 3), "layout": "face", "face": s["face"],
                   "zoom": zooms[(i + len(out_segs)) % len(zooms)]}
            if any(a <= k["start"] < b for k in keys) and i > 0 and not sad:
                seg["zoom"] = round(seg["zoom"] + 0.1, 2)
                seg["shake"] = 9
            if sad:
                seg["sad"] = True  # dark black & white look
                if i == 0:
                    seg.setdefault("sfx", []).append(["projects/ep01/assets/sfx/r-sad.wav", 0.15, round(0.6 * vol, 3)])
            if i == 0 and prev_layout == "split":
                seg["sfx"] = [["projects/ep01/assets/sfx/r-flyby.wav", 0.0, round(0.35 * vol, 3)]]
            if ov:
                seg["overlay"] = {"src": ov["src"], "t0": round(a - ov["start"], 3)}
            out_segs.append(seg)
        prev_layout = "face"

    new = {k: v for k, v in edl.items() if k != "segments"}
    new["segments"] = out_segs
    new["center_face"] = False  # no edge fill (looked like a blur); zoom crops only
    new["feather"] = "projects/ep01/work/feather.png"
    new["out"] = cfg.get("body_out", edl["out"])
    if cfg.get("parts"):
        new["parts"] = cfg["parts"]
    (base / cfg["out"]).write_text(json.dumps(new, indent=1))
    body = sum(s["out"] - s["in"] for s in out_segs)
    print(f"{len(out_segs)} segments, {n_ov} overlays, body {body / 60:.1f} min")
    for a, b, t in dropped:
        print(f"  dropped set-up talk {a:.1f}-{b:.1f}: {t}")


if __name__ == "__main__":
    main()
