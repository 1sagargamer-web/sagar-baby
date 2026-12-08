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
- QR: `assets/qr.jpg` = NEW QR (sent 8 Dec, no name shown, no problem). Old one is `assets/qr-old.jpg`: do NOT use. Use as given, never regenerate.

## Daily input from Sagar (evening)
Day number, total collected today, total so far, top 3 (name + amount), number of other supporters (+names if given),
tomorrow's mini challenge, anything emotional to say.

## ALL RULES (final, 4 Dec; older notes were deleted, only these count)
1. VOICE = Sagar's OWN original recording, nothing added: no echo, no effects, no AI voice, no extra words. Raw file in `Raw/`
   (gitignored, private, never commit/upload/share).
2. START: no greeting (no hello/namaste/doston). Start with a HOOK (Day 2+: the money number, e.g. "Sirf 61 rupaye..."); Day 1 starts "Kabhi mere papa ke paas apna auto tha...". The top block already shows DAY N.
3. SPEED: only a TINY speed-up, `rubberband tempo=1.04` (formant preserved), on the whole take at once (never line by line, else it sounds cut).
   If Sagar says it sounds bad, use tempo 1.0 (no speed change). Only level-normalise (loudnorm -14), nothing else on the voice.
4. CUTS: cut lines in the middle of the natural pauses (fade 0.03/0.05, no silence trimming, GAP 0). Old line files go to `assets/audio/orig-vN/`.
5. MIX: voice_volume 1, music_volume 0.22, sfx_gain 0.45. Voice must always be clearly loudest. Lower music/sfx first if voice feels low.
6. MUSIC = SAD (slow minor piano + strings, no drums): `voices/make_music.py --mood sad --bpm 62`.
7. LOUDNESS: final mp4 -14 LUFS, peak <= -1.5 dB. Tell Sagar duration + LUFS every time.
8. VERSIONS: `Export/dayNN-vK.mp4`, never overwrite. Commit + push to `claude/busy-curie-wl53b0` (no recordings, QR, mp4 in git).
9. DATA: numbers/names only from Sagar. Captions = words she actually said (2-line Hinglish).
10. QR: only the QR image, no name, end card. No watermark. Nothing uploaded anywhere; only deliver the mp4 to Sagar.
11. LAYOUT: top block (hashtag, DAY N, progress bar, amount/goal) above y430, character in middle, captions y~1325, clear of bottom 15%.
12. HONEST: Claude cannot hear audio; say what could not be checked. Answer "kitna hua" with done/remaining/time.
13. BUILD: `python3 scripts/make_challenge.py channels/papa-ki-auto/projects/dayNN`, then `check`, `snapshot`, `render --quality looks --fps 30`, then `loudnorm`.
14. Talk in simple Hinglish. Never touch the first (Bhagwan + Sagar) channel.

Character: `characters/girl3.py` (girl v3, FINAL). GSAP vendored in `assets/gsap.min.js`.
Day 1 exports: v1 AI voice, v2 own voice, v3 faster/louder, v4 smooth, v5 starts at "Kabhi", tiny speed-up.
Day 2 built (v1). Beats now in make_challenge.py: hook, people, thanks, names_tmw, msg, papa_love, one_rupee, qr (`qr_hold:false` = not end card), challenge, tomorrow.
Still missing: podium with names (when Sagar gives names), battle result. data.json: `today`, `payments`, `collected` (total so far, assumed 500+61=561 on Day 2).
