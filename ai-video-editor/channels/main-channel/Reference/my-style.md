# THE REAL SAGAR: rules index

**Read the file for the job, they are separate on purpose (Sagar asked, so nothing gets mixed up):**
- Long YouTube video → `Reference/rules-long-video.md`
- Shorts / Reels → `Reference/rules-shorts.md`
- Thumbnails → `Reference/rules-thumbnail.md`
- YouTube SEO (title, description, tags) → `Reference/rules-seo.md`

Below: the detailed history and technical notes of how the long-video style was learned (for reference only; if
anything here disagrees with the three rule files, the rule files win).

---

# THE REAL SAGAR: editing style guide

**Approved baseline: `Export/demo-intro-v7.mp4`** (project `projects/demo-intro/`, spec `intro.json`). Sagar said
"abhi wala video sahi hai, aisa hi banana". Every new video copies v7's look, motion and sound. Only change a rule
when Sagar asks; then add it to the fix list below.

References (copies in `Reference/refs/`, not in git; list in `refs-list.txt`): ref-2 and ref-3 (meme reaction
videos, 1 host with headset) are the main style; ref-4 is Sagar's screen recording of ref-2's intro; ref-1
(2-host challenge video) only for layouts. Copy their *editing*, never their logos, channel cards, music, sound
files, fonts or exact text.

## Sagar's fix list (always follow, never undo)
1. Text bigger, bolder, glowing like the references.
2. Emoji = big 3D glossy emoji, many at once, behind Sagar.
3. Sagar's ORIGINAL background. No replaced room (looked fake/AI), no face glow (white halo + haze).
4. Text/emoji animation smooth like the references.
5. Sound effects like the references: real recorded-style CC0 sounds, no synthesised sounds, no per-letter blips.
6. Clean cut-out: no dark blurry ring around hair or hands.
7. Hair in front of bright smoke must not look chopped or blink.
8. Never invent viewer comments; ask for real comment screenshots when Sagar mentions comments.
9. Font Lilita One with glossy top, deep straight-down 3D and strong glow (not wide Poppins Black).
10. Every word enters fast with directional motion blur, then stays almost still. No wobble / 3D spinning.
11. Every big word = swish before + deep bass drop on the word.
12. Sagar sends 3 files per video: (1) his face + the reels together, (2) only the memes/reels with their
   sound, (3) only his face cam with his voice. Use (2) and (3) for the layout and the mix, (1) to check timing.
   Sync the files by their audio.
13. Sagar's voice is always clear and louder than the meme sound (meme audio ducked under his voice, about
   8-10 dB lower while he talks); bring his voice up if he speaks softly.
14. He records the intro 2-3 times: pick the best take (pick_takes-style scores) and tell him the scores.
15. Cut every pause where he stops to read the script or looks away, and every fumble/repeat.
16. Meme inserts: Sagar says he has the creators' permission to use the funny meme inserts (not the reacted reels)
   and sound effects from the reference videos. Their sounds are mixed with voice, so use matching CC0 sounds.
17. Never show the OBS window: when the screen recording shows OBS (not a reel), use the face layout instead.
18. Full-screen face shots: Sagar centred (crop around the tracked face, zoom >= 1.12) and always animated (slow
   push-in, punch-ins on key words, quick zoom/whip on layout changes). Reel shots: the card slides in with motion
   blur, Sagar zooms in on big laughs.
19. 3D words (intro style) through the WHOLE video on Sagar's key words, plus emoji pops; sound on every one.
20. Anything said or reacted to twice (same reel twice, same line twice) is kept only once; tell Sagar what was cut.
21. Cold open: the 1-2 funniest moments of the first reels as a teaser before the intro.

22. Sound effects always clearly BELOW Sagar's voice (about -12 dB under it), and not the same sound again and
   again: one soft sound per text, alternate pop / swish / bass, big sounds only on 2-3 big moments.
23. No edge fill / blur when centring: zoom crops only (Sagar a bit off-centre is fine). The smeared side looked
   like a blur when a hand or the head moved there.
24. Sad moment: face goes dark / black & white + a sad sound.
25. Girl / crush / shaadi / cringe moments: a big 3D sticker (girl, ring, bride, cringe face...) pops in with a bounce.
26. Cut talk that is not a reaction (setup, OBS, "next reel" filler), never the reaction itself; list what was cut.
27. Never cut Sagar mid-word or mid-reaction: generous padding around speech, short pauses kept.
## Format
- YouTube long video, 1920x1080, 30 fps export, 10-12 min (depends on the recording). No watermark.
- Meme / short-clip reaction: Sagar's face cam + the clip he reacts to.

## Footage
- Original room, only a light brightness fix (`eq=gamma=1.12:contrast=1.04:saturation=1.06`, slight unsharp).
- Cut pauses, "umm" and repeated lines; video starts on the first word.
- Cut-out for words behind Sagar: `hyperframes remove-background` → `scripts/clean_matte.py` (defaults: smoothstep
  0.38→0.85, 1.1 px feather, 3-frame temporal smoothing, edge colour from the person). Always check zoomed
  snapshots of hair and hands over bright words/smoke before rendering.

## Intro (most important)
Built with `scripts/make_reaction_intro.py projects/<video>/intro.json` (copy v7's `intro.json` and change words,
times and positions from the Whisper word timings).
- **One big 3D word per key spoken word**, exactly on the voice. Two words may share the screen (BIG + BOSS).
- **Look:** Lilita One, all caps, 225-430 px, glossy light top → bright colour → deeper colour at the bottom,
  3D extrusion straight down (8 layers in a darker shade + 3 darkest), soft drop shadow, 3-layer glow in the word's
  colour. Palettes: gold, pink, red, cyan, lime, neon (white/pink), purple; each word a different colour.
- **Placement:** fully inside the frame. Words behind Sagar (top, beside the head) may lose at most one letter
  behind the head; words at the bottom go in front. Mix behind/front.
- **Motion:** enter in 0.13 s with directional motion blur (fly-left/right: 60 px horizontal blur; fly-top:
  vertical; zoom/pop: round blur), tiny overshoot (1.04 → 1), hold almost still with a slow push (1 → 1.05),
  exit in 0.12 s with blur in the exit direction (left/right/up, or sink). First word and big bottom words may
  come letter by letter (0.03 s apart).
- **Big moment** (e.g. BIG BOSS, TAHALKA): yellow smoke burst behind the words (fades in over 0.1 s, flying
  shards) + fast punch-in zoom with a small shake.
- **Small captions** for the rest of the sentence: Poppins Black Italic, yellow `#ffe02e`, dark-brown edge, lower
  left, 92 px.
- **Channel card:** our own white card (Sagar's photo, "The Real Sagar", "@TheRealSagarr · 200K subscribers"),
  slides up with blur, cursor clicks Subscribe → "SUBSCRIBED ✓", slides down.
- **Emoji:** Microsoft Fluent 3D emoji (MIT, `@lobehub/fluent-emoji-3d`), thin white border. 🔥💯🤩 pops on a
  hype word; at the end a field of ~22 emoji (110-380 px) behind Sagar, fade+scale in, drift up ~1 s.
- **End:** white flash into the main video.
- **What is said** (reaction videos): greeting (0-5 s) → short chat/hook → "chalo dekhte hain" → first clip.

## Sound
- CC0 sounds from `sfx-library/` (SFXMint, see `SOURCE.md`), trimmed into `assets/sfx/r-*.wav`:
  - every big word: `r-swish` 0.26 s before the word + `r-drop` (bass drop) on the word;
  - big moment: `r-suck` (reverse impact ending on the word) + `r-boom` + `r-impact`;
  - word flying in from the side: `r-flyby`; small caption: quiet `r-pop`;
  - channel card `r-card`, Subscribe click `r-sub`, card out `r-exit`; emoji `r-sparkle` + `r-magic`;
    into the white flash `r-riser`.
- Light upbeat music (`scripts/make_music_hype.py`) at volume ~0.14 under the voice.
- Final mix about -14 LUFS (normalise the audio after the render if needed). Sounds are measured, not heard:
  tell Sagar.

## Main part (from the references; to be confirmed on the first real video)
- Reaction split: the vertical clip on the left as a rounded card with a thin white border, Sagar's face cam
  large on the right; Sagar full screen between clips with jump cuts and alternating zoom (100% ↔ 115-130%).
- Funny moments: punch-in zoom + small shake, short meme insert, emoji bursts, black & white for sad/awkward beats.
- Ending: bye → frame shrinks to a small black & white box → "BONUS" clip, and a "Like" tap that bursts into 3D
  like-bubbles (Sagar wants both).
- Thumbnail like the references (discuss with Sagar). Shorts later, only when Sagar asks.

## Thumbnails (ep01, from Sagar's reference channels; `projects/ep01/thumb/thumbs.html`, rendered with Playwright at 2x)
- Host face 40-50 % of the frame on one side, big expression (laugh / shock), warm-graded skin (no blue cast),
  sharpened, thick white outline + drop shadow; meme frames as tilted white-border cards on the other side;
  2-3 huge words in Anton (skewed, black stroke + shadow), one line white, one yellow; 3D emoji in corners;
  bright gradient background with rays. Deliver 1280x720 JPG (< 2 MB) + 2560x1440 PNG.
## Shorts (`scripts/make_short.py projects/<ep>/shorts/<name>/short.json`)
- 1080x1920: red pill banner "FULL VIDEO ON CHANNEL 👉 THE REAL SAGAR" on top the whole time; hook title for the
  first 3 s; reel card over a blurred copy of the reel, Sagar's face in the bottom 690 px; Sagar full screen for
  his talk after the reel; word captions; 2.5 s end card (POORI VIDEO DEKHO 👇 THE REAL SAGAR, photo, SUBSCRIBE
  click). Under 60 s. Same file for YouTube Shorts and Instagram Reels.
- **Shorts v2 (`scripts/make_short2.py`, Sagar's two reference Shorts; short 1 was rejected: face squeezed, weak font):**
  style "stack" = gradient bg, reel card on top + Sagar's face card (yellow border) big below, talk = tall face card;
  style "pop" = colourful tile bg, white caption bar + big reel card + face card overlapping bottom right, talk = big
  face card. Sagar's face always big. Captions Poppins Black, white, word being said turns yellow, thick black
  stroke. "WAIT FOR END 😂" tag, hook title, emoji bursts on laughs, soft sounds. Two endings per Short:
  YouTube = FULL VIDEO 👇 YOUTUBE PE DEKHO / THE REAL SAGAR / SUBSCRIBE click; Instagram = same + LIKE COMMENT FOLLOW.
  Crop the reel's player bar (reel_crop height 850).
