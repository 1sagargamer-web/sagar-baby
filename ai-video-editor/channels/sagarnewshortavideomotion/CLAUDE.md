# Sagarnewshortavideomotion: video editor rules

Sagar Mishra's third channel: **Shorts only** (YouTube Shorts + Instagram Reels + Facebook Reels, one file for all),
**talking head (Sagar's webcam) + motion graphics**, topics **YouTube tips, motivation** and similar.
Talk to Sagar in simple Hinglish. The other two channels (`ai-video-editor/CLAUDE.md` = Bhagwan + Sagar cartoon,
`channels/main-channel/` = THE REAL SAGAR) are separate: never change their files or style from here.
Shared scripts in `ai-video-editor/scripts/`: only add new options, never break old behaviour.

**Before every edit read:** `Reference/rules-shorts.md` (rules, likes / dislikes) and `Reference/style-analysis.md`
(how the reference videos look, measured frame by frame).

## Setup of the channel (answers from Sagar, 2026-12-08)
1. Name `Sagarnewshortavideomotion`, topic YouTube tips + motivation.
2. Type: Shorts, Sagar on face cam + motion graphics like the 2 reference videos (`Reference/refs/`, not in git; HF
   dataset `sagar5582/Sagarnewshortavideomotion`: "How To Create Viral AI Vegetable videos" and "15 Hidden Faceless
   Channel Ideas for 2027"). Copy the editing style, never their logos, music, characters, sounds, screen footage, texts.
3. Raw: Sagar's webcam face cam (usually 16:9, centred face), screen recording only when needed. Upload to the HF dataset
   `sagar5582/Sagarnewshortavideomotion`, folder `raw/`. Finished full-quality files go to `final/` there.
4. **No channel name, logo, photo or channel card until Sagar says so.**
5. Sagar speaks Hindi (= Hinglish). **Captions and keyword text in Hinglish (Roman letters).**
6. Voice: Sagar's own recording only (clean + level). **Short 1: NO background music, NO sound effects** (Sagar, 2026-12-08). **Short 2 (Snapchat video): sound effects YES,
   NO cuts, very smooth professional graphics** (Sagar, 2026-12-09); SFX are synthesized (`scripts/synth_sfx.py`), never copied. Repeated takes of a line: keep only the best one, never the same thing twice.
   **Original light / colour only, no colour fix** (Sagar, after the demo).
7. Ending (about 3 s, no name / logo): 🔔 SUBSCRIBE (pressed) with ❤️ LIKE · 💬 COMMENT · ➕ FOLLOW below it. One file
   for YouTube + Instagram + Facebook.
8. Length: 30-60 s, follows the video. Best take of repeated lines, remove "umm", stumbles and set-up talk.

## Folders
| Folder | What goes in it |
|---|---|
| `Raw/` | Sagar's recordings (never modified / deleted, not in git). |
| `Reference/` | rule files, `style-analysis.md`, `refs/` (video copies, not in git). |
| `projects/<short>/` | One HyperFrames project per Short (working files). |
| `Export/` | Finished: `<short>-v1.mp4`, `-v2`, ... never overwrite. |
| `work/` | Analysis scratch (not in git). |

## Every Short (workflow)
1. Download raw from HF `raw/`, Whisper transcript (`scripts/transcribe.py`, language `hi`; `transcribe_hinglish.py`
   style for Roman-letter words), pick best takes (`scripts/pick_takes.py` idea), cut silence / fumbles.
2. Write a plan with timestamps (cuts, face crops, each graphic, keywords, sounds) and show it to Sagar.
3. First a short **demo** (8-15 s) for style approval, then the full Short.
4. Build with HyperFrames (skills in `ai-video-editor/.agents/skills/`): `check` + `snapshot`, look at the frames,
   then render 1080x1920 / 30 fps.
5. Check yourself: a frame every 5 s, text inside the safe area, face not squeezed, voice loudest, about -14 LUFS,
   peak < -1 dB. Fix mistakes before sending and say what you fixed.
6. Send a < 400 MB review copy; full quality to HF `final/`. Commit + push the project (never raw / recordings).
7. Give copy-paste captions + hashtags for YouTube / Instagram / Facebook.
8. Say clearly what was measured but not heard / seen.
