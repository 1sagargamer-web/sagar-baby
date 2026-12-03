# THE REAL SAGAR: LONG VIDEO rules (YouTube, 1920x1080)

Approved: **ep01 v7** (`Export/ep01-v7.mp4`, Sagar: "perfect, koi problem nahi") and the intro of **demo-intro v7**.
Every long video copies these. Only Sagar changes a rule. Shorts and thumbnails have their own files
(`rules-shorts.md`, `rules-thumbnail.md`); never mix them.

## Sagar LIKES (keep doing)
- Intro like demo v7: big glossy 3D words (Lilita One, glossy top, deep 3D straight down, strong colour glow) on his
  key words, fast entry with directional motion blur, then almost still; smoke burst + punch-in zoom on big
  moments; channel card with Subscribe click; 3D emoji field; white flash into the video.
- Cold open teaser before the intro: 2 funniest moments + "WAIT FOR IT...".
- Reels as a rounded white-border card on the left that slides in (whoosh), his face on the right.
- 3D words all through the video on his funny key words (only funny/strong words, all fully on screen).
- Zoom changes every 2-3 s on his talk, punch-in + small shake on big words.
- Sad talk (dukh, depression, breakup) = dark black & white + sad sound.
- Big 3D stickers on topics: girl/girlfriend 💃😍, shaadi/wife 👰💍, breakup 💔, bandar 🐒, school 🏫,
  mummy/papa 👩👨, phone 📱, legend 😎, cringe 😬 (bottom right, never on his face).
- Ending: "LIKE KAR DENA" with 👍 tap and 👍❤️ bubbles, COMMENT, PART 2, 1000 LIKES / 100 COMMENTS, LOVE YOU with
  hearts, then black & white shrink → BONUS → his best laugh clip.

## Sagar DISLIKES (never do again)
- A replaced / fake room background (looked AI). Keep his ORIGINAL room, only a light brightness fix.
- Face glow / face light (made a white halo and haze).
- Edge fill / blur at the side to centre him (looked like a blur when a hand moved). Only zoom crops.
- Wide Poppins Black 3D text, wobbling / 3D spinning words, words cut off at the frame edge.
- Synthesised sound effects, per-letter blips, the same sound again and again, sound effects louder than his voice.
  Sounds: real CC0 recordings (`sfx-library/`), one soft sound per text, alternating pop / swish / bass, about
  40 % volume, big sounds only on 2-3 big moments; always clearly under his voice.
- Cut-out edges with a dark ring, chopped or blinking hair in front of bright smoke.
- The OBS window or the chat app (green screen) ever showing in the reel card.
- The same reel played twice, the same line said twice.
- Non-reaction talk ("record ho raha hai", "ek second", "next reel", "script padh leta hu", setup).
- Cutting him mid-word or mid-reaction.
- Fake viewer comments (ask him for real comment screenshots instead).

## Recording he sends (3 files, recorded together)
full.mp4 (face + reels), screen recording with the reels + their sound, face cam + his voice. Upload: his private
Hugging Face dataset `sagar5582/main-channel-raw`. The finished full-quality video goes back there into `final/`
(write token saved in the environment) because chat uploads are limited to 400 MB.

## Sound
- His voice clear and louder than the reels: voice +6 dB compressed, reel sound ducked under his voice.
- Final mix about -14 LUFS, peak under -1 dB. Light upbeat music only in intro/ending.
- Say clearly that sounds were measured, not heard.

## Build steps (tools in `ai-video-editor/scripts/`)
1. Signals: reel open/moving (memes_stats), voice level (face_db), face track (OpenCV), transcript
   (`transcribe_speech.py`, Hinglish words `transcribe_hinglish.py`; long Whisper runs detached with `setsid nohup`).
2. Intro: best take of 2-3 (Whisper scores, tell Sagar), cut-out + `clean_matte.py`, `make_reaction_intro.py`.
3. Cut list: `make_reaction_edl.py` (replays + OBS removed, padding 0.25 / 0.45 s), `cut_chat_frames.py`,
   `make_reaction_plan.py` (drops, zoom steps, 3D words, stickers, sad look), `render_overlays.sh`,
   `make_reaction_body.py`.
4. Endings A + B, level every piece to -14 LUFS, join, check EVERY 10 s frame + chat-screen scan + loudness before
   sending; send a < 400 MB review copy, full quality via Hugging Face.
