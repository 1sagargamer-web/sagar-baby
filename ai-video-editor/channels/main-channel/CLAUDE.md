# THE REAL SAGAR (main channel): video editor rules

Sagar's main YouTube channel **THE REAL SAGAR** (about 2 lakh subscribers). Claude edits Sagar's own recordings.
Talk to Sagar in simple Hinglish. The first channel (Bhagwan + Sagar cartoon reels, `ai-video-editor/CLAUDE.md`)
is separate: never change its files or style from here.

**Before every edit read the rule file for the job:** long video `Reference/rules-long-video.md`, Shorts `Reference/rules-shorts.md`, thumbnail `Reference/rules-thumbnail.md` (index: `Reference/my-style.md`). Copy the references' *editing*, never their
logos, channel cards, music, sound files, fonts, exact text or graphics.

## What the videos are
- **Meme / short-clip reaction videos**: Sagar's face cam reacting to memes and short clips.
- YouTube long, landscape **1920x1080**, **10-12 min** (depends on the raw recording).
- **No watermark.**
- The intro channel card shows "THE REAL SAGAR" (our own card design, Sagar's own profile photo).

## Folders (inside this channel folder)
| Folder | What goes in it |
|---|---|
| `Raw/` | Sagar's raw recordings (never modified or deleted; not in git). |
| `Reference/` | `my-style.md` (style guide) and `refs-list.txt`. Video copies in `Reference/refs/` stay out of git. |
| `projects/<video>/` | One HyperFrames project per video (working files). |
| `Export/` | Finished videos: `<video>-v1.mp4`, `-v2`, ... never overwrite an old version. |
| `characters/` | Channel graphics (channel card, icons) made by us. |

## Getting files
- Reference videos: Sagar's private Hugging Face dataset `sagar5582/main-channel-refs`.
- Raw videos: Sagar's private Hugging Face dataset `sagar5582/main-channel-raw` (the session's Hugging Face
  access is read-only and already connected). Download into `Raw/`, never re-upload anywhere.

## Shared tools (in `ai-video-editor/`, reuse them; change scripts only by adding new options)
- Whisper: `python3 scripts/transcribe.py <file> [out.json] --language hi` (word timings for the intro words,
  captions and silence cuts).
- HyperFrames: skills in `.agents/skills/`; always `check` + `snapshot` and look at frames before `render`.
- Music: `scripts/make_music_hype.py`. SFX: CC0 library in `sfx-library/` (see Reference/my-style.md, Sound).

## Footage + cut-out (every video)
1. `npx hyperframes remove-background <footage> -o assets/sagar-cutout.webm --quality best` (first time on a new
   container: `npm install onnxruntime-node@1.21.1 --onnxruntime-node-install-cuda=skip --prefix
   ~/.cache/hyperframes/optional/onnxruntime-node@1.21.1`). About 0.7 s per 1080p frame on CPU.
2. `python3 scripts/clean_matte.py --footage assets/sagar.mp4 --matte assets/sagar-cutout.webm --out assets/sagar-clean.webm`
3. Intro: write `intro.json` (plate = `assets/sagar.mp4`, person = `assets/sagar-clean.webm`), then
   `python3 scripts/make_reaction_intro.py projects/<video>/intro.json` (needs `assets/sfx/*.wav` +
   `assets/sfx/durations.json`, fonts in `assets/fonts/`, emoji in `assets/emoji/`).
   Layers: plate → words/emoji behind → clean cut-out → words/cards/emoji in front.
- Not used any more (Sagar rejected): `scripts/room_composite.py` (new room), `scripts/person_glow.py` (face glow).

## Full video workflow (ep01 onwards)
1. Download Sagar's 3 files from `sagar5582/main-channel-raw` into `Raw/<ep>/` (full.mp4, memes.mkv = screen with
   reels, face.mkv = face cam + voice). They are recorded together (same timeline).
2. Signals into `projects/<ep>/work/`: `memes_stats.npy` (reel open / moving, every 0.5 s), `face_db.npy` (voice
   level), `face_track.npy` (OpenCV Haar face centre each second; needs `pip install opencv-python-headless==4.10.0.84`).
3. Intro: find the takes at the start, score them with Whisper (confidence + completeness), pick the best (tell
   Sagar the scores), cut-out + `clean_matte.py`, word timings with Whisper (`--language en` gives Hinglish in Latin
   letters), then `make_reaction_intro.py`.
4. Body: `scripts/make_reaction_edl.py projects/<ep>/edl-config.json` → `edl.json`, then
   `scripts/make_reaction_body.py projects/<ep>/edl.json` (split layout for reels, face layout for talk, meme sound
   ducked under the voice). Pieces are cached; changed segments re-render only.
5. Ending: outro footage with like-bubbles / PART 2 / LOVE YOU words (builder without cut-out), then black & white
   shrink + BONUS + the best laugh clip.
6. Level every piece to -14 LUFS, join, fade out, export `Export/<ep>-vN.mp4`.
- Full-length Whisper on CPU is slow; run it detached (`setsid nohup`) with `scripts/transcribe_speech.py`
  (only speech, resumable). Background shell tasks are killed after their time limit.

## Every video
1. Download the raw video, transcribe it, and show Sagar the plan (intro words, cuts, clip layout, effects,
   ending) with timestamps. Wait for his OK.
2. Build, check, snapshot, look at the frames, fix, then render.
3. After the render: check duration and loudness (around -14 LUFS, music never covers the voice).
4. Send the video, commit + push the project (never raw videos or recordings).
5. Say clearly what was measured but not heard/seen (e.g. music quality).
