# Channel: Papa Ki Auto (100 Days Challenge)

Owner: Sagar Mishra. Talk in simple Hinglish. This channel is SEPARATE from the Bhagwan + Sagar channel
(`../../CLAUDE.md`). Never change that channel's files/style. Shared tools live in `../../scripts/`,
`../../.agents/skills/`, `../../models/`, `../../sfx/`; to change a shared script add a new flag/option only.

## Story (REAL, so honest)
Sagar's papa has no auto. Sagar is raising Rs 3,00,000 in 100 days (internet support) to buy papa an auto and make papa happy.
Emotional tone, but never fake. **All amounts, supporter names and counts come ONLY from Sagar each evening. Never invent,
round up or add numbers/names.** Nothing is uploaded anywhere by Claude; Claude only delivers the mp4 to Sagar.

## Format
- 1080x1920 vertical, 30 fps, 35-60 s, one continuous shot, one cartoon character (Sagar's own), no watermark.
- See `Reference/my-style.md` for layout, captions, music, voice. Read it before every video.
- Builder: `../../scripts/make_challenge.py` (to be written), project in `projects/dayNN/` with `data.json`.
- Exports: `Export/dayNN-v1.mp4`, never overwrite (v2, v3...).
- QR: `assets/qr.jpg` (Sagar's real UPI QR, gitignored). Use the image as given, never regenerate it.

## Daily input from Sagar (evening)
Day number, total collected today, total so far, top 3 (name + amount), number of other supporters (+names if given),
tomorrow's mini challenge, anything emotional to say.

## Character (FINAL, chosen by Sagar)
`characters/boy.py` = v2 chibi boy (teal hoodie, glossy eyes). Use ONLY this in every video; never change the design.
v1 (`expressions-v1.png`) and v3 Krishna-style (`kanha.py`, `v3/`) were NOT chosen; keep for history only.
Expressions: eyes open|happy|closed|sad|cry|shock|wink|star, mouth smile|grin|open|o|sad|wobble|cat, brows normal|sad|up|angry,
arms down|cheer|pointL|pointR|heart|wave. Sheet: `characters/expressions-v2.png`.

## Voice (FINAL, chosen by Sagar: option B)
Girl voice = Kokoro Hindi `hf_beta` reference (`voices/girl-ref.wav`, synthetic) cloned with Chatterbox (exaggeration 0.42, cfg 0.3).
Per line: `voices/make_lines.py gen` (run with `.venv-tts`) then `pick` (Whisper picks the best of 3 seeds). Never change the voice.
Music: own synth `voices/make_music.py` (warm, hopeful). GSAP is vendored in `assets/gsap.min.js` (the proxy blocks the CDN).
Daily build: write `projects/dayNN/data.json`, run the two voice steps, `python3 scripts/make_challenge.py channels/papa-ki-auto/projects/dayNN`,
then in that folder `check`, `snapshot`, `render --quality looks --fps 30 -o ../../Export/dayNN-v1.mp4`.
Day 1 built (v1). Beats for Day 2+ (podium, supporters, battle, totals) still to be added to make_challenge.py.

## UPDATE (Sagar, 4 Dec): VOICE = Sagar's OWN recording; MUSIC = SAD
- The AI girl voice was rejected. The owner now records every line herself (script in `Reference/day01-script-recording.md`,
  with how to say each line). Recordings go in `Raw/` (gitignored, private: never commit, upload or share).
- Pick the best take per line (`../../scripts/pick_takes.py` or Whisper scoring), clean/trim, tell her the scores, and update
  each line's `hi`/`cap` in `data.json` to the words she actually said.
- Background music is now SAD (slow minor piano + strings): `voices/make_music.py ... --mood sad --bpm 62`. Keep the voice on top (music about 14 dB under it).
