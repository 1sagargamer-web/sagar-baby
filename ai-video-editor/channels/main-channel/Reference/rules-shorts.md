# THE REAL SAGAR: SHORTS / REELS rules (YouTube Shorts + Instagram Reels, 1080x1920)

Approved: **Short A** (`Export/short-A-padha-likha-*.mp4`) and **Short B** (`Export/short-B-cycle-*.mp4`), Sagar:
"dono hi bahut badiya". Built with `scripts/make_short2.py projects/<ep>/shorts/<name>/short.json`.
Long-video rules are in `rules-long-video.md`; never mix them.

## Two styles (from Sagar's two reference Shorts), use both
- **stack:** blue/teal gradient background; top = reel card (white border, reel centred with its blurred copy at
  the sides); bottom = Sagar's face card, big, yellow border, rounded. His talk after the reel = tall face card.
- **pop:** colourful tile background; white caption bar on top (e.g. "Jab dost cycle sikhaye 😂😭"); big reel card;
  Sagar's face card overlapping bottom right. His talk = big face card with a slow push.

## Sagar LIKES (keep doing)
- His face always BIG and clear.
- Captions: Poppins Black, white, the word being said turns yellow, thick black stroke, 2-3 words at a time.
- "WAIT FOR END 😂" tag, 🤣😂 emoji bursts on his laughs, whoosh on layout change, soft sounds under his voice.
- One reel + his reaction + his talk after it, 45-58 s.
- **ONE video per Short for both YouTube and Instagram (Sagar: no separate versions).** Ending (3.2 s):
  FULL VIDEO 👇 / YOUTUBE PE DEKHO / THE REAL SAGAR / photo / 🔔 SUBSCRIBE → ✅ SUBSCRIBED, then ❤️ LIKE ·
  💬 COMMENT · ➕ FOLLOW below it. (Short A and B were made in two versions before this rule.)

## Sagar DISLIKES (never do again)
- Face squeezed / cut at the bottom (short 1).
- The old font / weak captions (short 1).
- **The big hook title over the reel at the start (e.g. "PADHA LIKHA KAUN HAI?! 🤣" on top of the reel): do not use
  it in new Shorts.** (Noted on Short A; Short A itself stays as it is.) Use the white caption bar ("pop") or no
  title; the reel's own text already says it.
- The reel player bar (▶ ❚❚) showing: crop the reel (reel_crop height 850).
- Any card or bar showing behind the end card.

## Upload caption template
"<funny line> 😂 Full video channel pe 👉 THE REAL SAGAR #memes #reaction #funny #shorts"


## STYLE 3 "tight stack + neon caption" (Sagar's NEW favourite: use this MOST from now on)
References studied (Dec 2026): "Free Fire or BGMI song" (1080x1920, 48 s, reaction to a music video) and
"₹40 = 1000 SUPERCHAT scammer" (CarryMinati short, 13 s). Only the editing is copied, never their music/logos/words.
Sagar wants more Shorts in this style, with the **premium 3D text of the long video** for key words.

**Layout (9:16, 1080x1920)**
- Face cam on TOP, **tight and big** (face fills the panel, head near the top edge, shoulders cut). Panel height
  about 36-44% of the frame. Reel/clip on the BOTTOM, full width, about 56-64%. Hard straight seam, no border,
  no rounded card, no empty bars, no hook title.
- Face stays on screen the whole time; only the reel half changes (new clip / new angle every 2-6 s, hard cuts).
- Face half punches in a little (zoom 1.0 -> 1.15, quick, on a reaction / laugh / shout), then eases back.

**Captions (not word-by-word karaoke)**
- 2-3 words per phrase, ALL CAPS, heavy condensed bold font, pops in on the spoken phrase and is gone with it.
- Placed at the SEAM, just below the face panel (top edge of the reel), centred, one line.
- Colour: neon yellow (#FFE600) with a soft yellow-green glow + dark drop shadow. Emphasis words white, sometimes
  cyan / purple. Small black outline. Our version: Lilita One / Poppins Black, key words as 3D (long-video look).
- Hinglish in Latin letters, spelled the way he says it.

**Explainer overlays on the reel (the joke made clear)**
- Chat / superchat / comment cards shown as a pill at the top of the reel (yellow or cyan, name + amount + text).
- Red hand-drawn ARROW pointing to the funny detail (the amount, the word), green highlight box on it.
- A pause icon / cursor appears when the clip is paused (screen-recording feel).
- Never invent real viewer comments (rule stays); cards only from the real clip.

**Cuts / rhythm (measured)**
- Reel half: cut every 2-6 s (about 27 cuts in 48 s). Face half: almost no cuts (6 in 48 s), it only zooms.
- Hook in the first 2 s: face reacts to the first clip immediately, no intro.

**Sound (measured only, NOT heard: reference audio is voice + clip mixed)**
- Loud moments land exactly on cuts and laughs (spikes of 8-10 dB within 0.1 s), roughly one every 1-3 s.
- Sagar's voice always on top; clip audio ducked under him; SFX (pop / whoosh / thud from `sfx-library/r-*.wav`)
  only on cuts, caption pops and the arrow, quiet (0.4x), never the same sound twice in a row.
- Loudness of the reference could not be measured cleanly; keep our standard -14 LUFS.

**Build plan (when Sagar gives the reference clip + his recording)**
1. Whisper (`--language en`) for Hinglish word timings -> 2-3 word phrases.
2. Cut the reel into 2-6 s pieces at the funny moments, face cam stays continuous; punch-in on reactions.
3. Caption overlay with HyperFrames (transparent webm, like `make_short2.py` pop style), 3D for 1-2 key words.
4. One file for YouTube + Instagram + Facebook; end card as in Styles 1/2 (SUBSCRIBE + LIKE / COMMENT / FOLLOW).

### Style 3 update (Sagar's feedback on s11a v1, Dec 2026)
- **Much LESS text**: only 5-6 short phrases in a 48 s Short (punchlines only, 1-3 words). v1 had 12 captions = too many.
- **No neon-yellow Anton / no 3D words** for Style 3. Use the CarryMinati-short look: small, bold (Poppins Black ~62 px),
  mixed case as spoken, thick black outline, colour per phrase (white / yellow / cyan / purple), placed exactly on the
  seam under the face panel. `make_short3.py` default `"cap_style": "carry"`; caps = [a, b, text, colour].
- **Ending text when the full video is NOT uploaded** (Shorts only): "AUR VIDEOS 👇 / CHANNEL PE JAKE DEKHO" (not
  "FULL VIDEO YOUTUBE PE DEKHO"). Set `"end_l1"`, `"end_l2"` in short.json. Same for the Facebook/Instagram captions:
  write "channel pe jake dekho", never a full-video link, unless Sagar says the long video is out.
- No "WAIT FOR END" tag and no hook title in Style 3.

### Style 3: hook + speed (Sagar, Dec 2026)
- Every Style 3 Short starts with a **hook text** (first ~2.5 s, big yellow Poppins Black with emoji, over the seam) that
  makes people stop: a question tied to something really said/shown in the clip (never a false promise). `"hook"` in short.json.
  (This replaces the old "no hook title" dislike for Style 3; Short A stays as is.) No caption may start before 2.8 s.
- If Sagar talks a lot, speed the Short up a little: `"speed": 1.1` (atempo keeps the pitch). Output stays 40-55 s.
- Picking "viral" parts: no tool can promise virality; rank by measured signals (voice/laugh peaks, jump-scare sound
  spikes, a clear joke line) and say so. `projects/s11/shorts/gen.py` + `run_all.sh` build a batch from a transcript
  (`scripts/transcribe_boosted.py` for very quiet mics).
- Final loudness is levelled to -14 LUFS with peak below -1 dB (`level_to` in make_short3.py).

### ALWAYS 50-60 fps, full quality (Sagar, Dec 2026)
- Every Short, reel, clip or any video: export at **60 fps** (HyperFrames `--fps 60`, `"fps":60`), full quality (crf ~15). Never 30 fps.
- Style 3 final: face panel 700 px (crop 1458x945), reel fills the bottom panel (no blur bars), light bg music (under), laugh clip then subscribe card, 50-55 s.
