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
`characters/girl3.py` = girl v3 (pink kurti, pigtails with bows, side-swept bangs, jhumka, bindi). Use ONLY this in every video; never change the design.
Older boy/girl/Krishna versions were NOT chosen; history only. Parts: `eyes_svg`, `mouth_svg`, `brows_svg`, arms, tears, sweat, blush.

## ALL RULES (final, 4 Dec) - follow in every video
1. VOICE = Sagar's OWN recording (never AI voice). Raw file goes in `Raw/` (gitignored, private, never commit/upload/share).
   NO greeting: never start with "hello / namaste / doston"; first words are straight the point ("Ye hai Day N").
   Process the WHOLE recording once (not line by line, else it sounds cut): highpass 80, rubberband tempo 1.08 (formant preserved),
   light compressor, tiny room echo, loudnorm -14. Only then cut at the middle of the pauses between lines (fade 0.03/0.05,
   no silence trimming, GAP 0 so the natural pauses stay). Keep old line files in `assets/audio/orig-vN/`. Keep her own voice, never AI.
2. MIX (voice must be clearly on top): voice `voice_volume` 1; music `music_volume` 0.22 (about 18 dB under voice);
   sfx `sfx_gain` 0.45 (sfx always well below voice). Never raise music/sfx without Sagar asking. If she says voice is low, lower music/sfx first.
3. MUSIC = SAD (slow minor piano + strings, no drums): `voices/make_music.py --mood sad --bpm 62`.
4. LOUDNESS: final mp4 normalised to -14 LUFS, peak <= -1.5 dB. Report duration + LUFS to Sagar every time.
5. VERSIONS: `Export/dayNN-vK.mp4`, never overwrite. Commit + push to `claude/busy-curie-wl53b0` (no recordings, QR, mp4 in git).
6. DATA: numbers/names only from Sagar. Captions = words she actually said (2-line Hinglish). No invented facts.
7. QR: only the QR image (no name), end card. No watermark. Nothing uploaded anywhere; only deliver mp4 to Sagar.
8. LAYOUT: top block (hashtag, big DAY N, progress bar, amount/goal) y<=430, character in middle, captions at y~1325, away from bottom 15%.
9. Be honest: Claude cannot hear audio; say what could not be checked (pronunciation, sync). Answer "kitna hua" with done/remaining/time.
10. Build: `python3 ../../scripts/make_challenge.py channels/papa-ki-auto/projects/dayNN`, then `check`, `snapshot`, `render --quality looks --fps 30`, then `loudnorm`.
11. Talk in simple Hinglish. Never touch the first (Bhagwan + Sagar) channel.

## Daily build notes
GSAP is vendored in `assets/gsap.min.js`. Day 1 built (v1 AI voice, v2 own voice, v3 faster + louder voice, v4 smooth whole-take voice, no greeting).
Beats for Day 2+ (podium, supporters, battle, totals) still to be added to make_challenge.py.
