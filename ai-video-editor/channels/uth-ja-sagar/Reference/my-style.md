# "Uth Ja Sagar" style guide (second channel)

Motivation / life lessons. Learned from 5 reference reels (`Reference/ref-1.mp4` ... `ref-5.mp4`, private copies, not
in git). We take the *principles* only. Never reuse their pictures, characters, channel names, logos, music, voices or
exact lines.

## What the references do (measured 2026-11-18)
- Vertical 720x1280, 10-90 s, one narrator voice, soft emotional music, loudness about **-14 LUFS** (all five).
- Black frame. Big title at the top (one word yellow, rest white, plus an emoji). A **square illustration** in the
  middle, full width. Warm, golden / sunset palette, detailed storybook look.
- Picture changes every ~1-6 s (short reels change faster), slight slow zoom on each picture.
- Hindi word-by-word captions **under** the picture: spoken words white, the current word yellow, coming words faint.
- Channel name faint at the bottom of the picture.
- Hook in the first line (a bold claim or a question), short story, ends on a lesson or a question to the viewer.

## Our format (Sagar's answers, 2026-11-18)
- **Vertical 1080x1920, 30 fps, 30-45 seconds.**
- Layout (pixels on 1080x1920):
  - black background
  - title: centre, top 250 px, Baloo 2 ExtraBold 84 px, first word yellow `#ffcf3a`, rest white, one emoji at the end
    (title is per video, short, Hinglish in Roman letters, e.g. "**Haar** Mat Maan 🔥"; **keep it <= 18 characters incl. emoji**, longer titles wrap and leave the emoji alone on a second line)
  - picture: 1080x1080 at top 420 px, slow Ken Burns move (zoom in / zoom out / pan), short crossfade between pictures
  - watermark: **"Made By Sagar Mishra"**, centre, inside the bottom of the picture (top 1436 px), white 30 px on a
    light dark pill (a plain faint text failed the contrast check on bright pictures)
  - captions: centre, top 1560 px, Baloo 2 ExtraBold 62 px, **Hindi (Devanagari)**, word by word; spoken words white,
    current word yellow, coming words faint white. Up to 6 words (~32 characters) per caption page, so each page stays on screen long enough to read.
- Fonts: `assets/fonts/` (Baloo 2, SIL Open Font License). Emoji: Noto Color Emoji (installed).

## Pictures
- Made by the free open-source model **SDXL-Turbo** on the CPU (`scripts/make_image.py`, ~21 s per picture at 768 px,
  shown at 1080). Sagar chose this over hand-drawn SVG and over making them in ChatGPT personally.
- 8-12 pictures per video, one per narration line. Same style text on every picture (built into `make_image.py`):
  storybook digital illustration, Indian cartoon style, clean outlines, warm cinematic light.
- Because the AI changes faces a little between pictures, write scenes where that matters less (from behind, from far,
  hands, objects, silhouettes) and always use the same character description.
- Look at every picture before building. Re-roll (new seed) any picture with broken hands/faces, extra people, text
  or a wrong mood.

## Characters
- **Sagar** is the one fixed character in every video, as a **generic cartoon man, NOT Sagar's real face**. Sagar said
  "mera face mat lagao" (2026-11-18): never use Sagar's photos for face matching or to copy the face. Only the outfit stays
  the same every video: white t-shirt + open navy leather jacket + blue jeans. Description in `characters/sagar.json`
  (`{SAGAR}` in a scene prompt is replaced by it).
- Everyone else (boy, girl, maa, papa, dost, teacher...) changes with each story.

## Script (Sagar's rules after episode 1, 2026-11-18: apply to EVERY video)
- **Claude writes the script**, Sagar approves or rejects it before anything is built.
- 9-13 short lines in simple, spoken Hindi (how people really talk, not bookish), one line per picture, ~100-120 words
  for 35-45 s.
- **Shape (always this order):**
  1. **Hook = a question, in the viewer's own thoughts** (0-3 s). Say what people secretly think or feel, so they stop
     scrolling: "Kya tumhe bhi lagta hai... itni mehnat ke baad bhi kuch nahi badal raha?" / "Kabhi socha hai log
     tumpe hanste kyun hain?" Never start with the story itself.
  2. **The story / the whole point**, told simply, with feeling (small real-life moments, "main", "tum").
  3. **The lesson** (`"seekh": true`), one strong line.
  4. **Emotional ending that makes people comment AND follow**, then the video ends (no extra hold):
     ask them to comment something specific ("Comment mein likho 'main rukunga nahi'"), and give an emotional reason to
     follow ("Follow kar lo... kyunki jis din tum haar maanne wale hoge, us din meri agli video tumhe rok legi.").
     Use `"cta": true` on these last 1-2 lines.
- Never copy a reference's exact story or lines.

## What we make, and what keeps people watching (Sagar, 2026-11-25)
- Type: **story-based motivation Shorts** (35-45 s): one real, relatable situation told as a small story with AI-drawn
  pictures, Sagar's voice, Hindi captions, piano. Not lectures, not quotes.
- **Suspense (open loop) from line 1 to the end:** the hook is a question and it promises an answer that comes only at the
  END ("Is kahani ke aakhri 10 second mein ek baat hai jo tumhari soch badal degi..."). Never give the answer, the twist
  or the lesson early. Drop one small teaser in the middle ("par asli baat abhi baaki hai...") so people stay.
- Goal: viewers watch to the very end, then comment and follow (emotional ending, `"cta": true`).

## Thumbnail (every video; made by `scripts/make_thumb_story.py`)
- **MANDATORY on every video, never upload without it (Sagar, 2026-11-27).** It must make people click: **a question or a
  cliffhanger, 3 short lines (<= 9 characters), big yellow/white outlined letters, last line on a red bar, red "?" badge** ("5 SAAL BAAD" / "KYA HUA?", "SABSE BADI GALTI" / "KAUN SI?"). Never a label like "Motivation".
- Use the picture with the strongest emotion or surprise (the shocking/biggest moment), clear subject, high contrast,
  no real face. Never reveal the answer in the thumbnail.
- Note: in the Shorts feed the video just plays, so the FIRST 2 SECONDS of the video are the real hook; the thumbnail
  is shown on the channel page, in search and in suggestions. Do both well.

## Voice (narrator = Sagar, always Sagar's voice)
- With every script, send Sagar the list of lines to record, with how to say each one (calm, emotional, pause at "...").
  Ask Sagar to say each line 2 times. Pick the best take with `scripts/pick_takes.py` and report the scores.
- **If Sagar says there is no time to record**, use the clone of Sagar's voice (`voices/sagar-ref.wav`, cut from Sagar's 30-60 s recording;
  private, never in git) via Chatterbox (`scripts/clone_voice.py`). **Settings fixed: option "A"** (chosen by Sagar
  from 4 samples, 2026-11-18): exaggeration 0.5, cfg 0.4, temperature 0.75, seed 11, normal speed, reference
  `voices/sagar-ref.wav` (3.0-22.5 s of `Raw/sagar-rec-01.mp3`). Do not change them without asking. The clone still
  sounds a bit AI to Sagar, so always offer recording first; Sagar's real recording is the most natural. Set
  `"allow_clone": true` in script.json only when Sagar says so.

## Sound
- **Music: emotional piano** + soft strings, made by `scripts/make_piano.py` (synthesised, no licence issues). New tune
  per video (seed from the title). Swells on the lesson line. Ducked under the voice so it never covers it.
- **Sound effects: light, only sometimes**: a soft whoosh on 1-2 picture changes, a riser into the lesson line and a
  soft bell when the lesson lands. Made by `scripts/make_sfx.py --story`.
- Final mix about **-14 LUFS**, voice clearly on top.

## Ending
- Lesson line, then the emotional comment + follow line(s) (see Script), end on the last word with only a short
  breath (~0.6 s). No separate end card.

## VIRAL PLAYBOOK (Sagar's order, 2026-12-04: "research what goes viral, make that type, title/description/thumbnail like it, experiment daily across categories")
Source: `scripts/yt_viral_research.py` (148 Shorts, India, 30 days; data in `research/`). Learn the FORMAT, never copy: no one else's story,
title, character, picture, voice or channel name. Re-run the research once a day (about 1,250 quota units) and update this section.
- **What wins for small channels (2K-20K subs, 2-10M views):** animated stories. Animal moral stories ("Kachua / Kutta / Barahsinga ki
  kahani"), cartoon suspense/horror, 3D cartoon moral, relatable family, history/mystery facts. **Quote-style "life lesson" and "gyan"
  videos get almost nothing (median 3K-62K).** Median Short length of winners: 51 s (41-67 s).
- **Categories to rotate (log each in `experiments.csv`):** `moral-animal` (Panchatantra / Aesop / Jataka folk tales retold in our own
  words: they are public domain), `emotional-human` (our current stories), `facts-mystery` (a place / event / science fact, ONLY facts
  verified with WebSearch, no rumours), `krishna-kahani` (a Krishna / Mahabharat / Ramayan lesson story, respectful, never mocking),
  `relatable-family` (everyday Indian family situation), `light-horror` (**Sagar allowed it, max 1 per week: suspense/mystery only,
  no blood, no real person, no real crime, no religion or caste, nothing a child should not see**), `motivation-quote` (only as control).
  Two videos a day = two DIFFERENT categories; do not repeat a category on consecutive slots. After >= 3 videos and >= 72 h per category,
  compare median views/day (`python3 scripts/yt_experiments.py --channel uth-ja-sagar`), then give the winners more slots. Never judge on 1 video.
- **Length:** aim 45-55 s (our 40 s was short). 125-150 clone words, 9-11 lines.
- **Title (all categories):** topic or character FIRST, then ONE emoji (😱 😳 ❤️ 🥹 🐢 are common), then a short curiosity/moral tail:
  `<Character/Topic> Ki Kahani 🐢 | <moral or mystery hook> | Moral Story in Hindi #shorts #moralstory`. Visible part <= 55 chars, no question
  mark needed (the question lives in the video's first line and the thumbnail), 2-3 hashtags in the title. Examples of the SHAPE only:
  `Bolne Se Pehle Socho 🐢 | Moral Story in Hindi`, `Qile Ka Raaz 😱 | 3 Facts`.
- **Description (long, like the winners; median 986 chars):** 1) two-line hook, 2) 3-4 line summary of the story WITHOUT the ending,
  3) a line with search words in Hinglish (kahani, moral story, hindi story, <topic words>), 4) comment + follow line, 5) "Made By Sagar Mishra",
  6) 10-15 hashtags (#shorts #hindistory #moralstory + topic). 3-8 tags (winners use few).
- **Thumbnail:** same centre layout (`make_thumb_story.py`), 3 short lines. For cartoon stories use a close-up of the main character's
  EMOTION or the key object; the text is the question or the cliffhanger. Always check the 405x720 crop.
- **Hook:** first line is a question or a shocking claim, answer withheld until the end (already our rule). For animal stories the first line
  can name the dilemma ("Kachua ne apni zubaan se kya khoya?").
- **Kids caution:** animal stories attract children. Do not tag videos as made-for-kids unless Sagar says so; keep every story harmless.
- **Pictures:** animals and objects stay consistent better than faces; keep the SAME character description text in every scene prompt
  ("a small green tortoise with a red scarf"). Add "Indian village" or "Indian" cues for human scenes.
- **Analytics:** impressions / CTR / swiped-away are NOT readable by us (Google device login does not allow the analytics scope). Ask Sagar
  for a screenshot of Studio > Analytics (Reach: impressions, CTR; Engagement: viewed vs swiped away) when we need it.

## DECISION 2026-12-04 (Sagar): voice and content
- **The voice is ALWAYS Sagar's** ("voice meri rahega"): his real recording when he sends one (best take via `pick_takes.py`), otherwise the
  clone of his voice (option A, `"allow_clone": true`, synthetic label). No other voice, no other narrator, not even for animal or horror stories.
- **The videos are made from the research**, not from the old "motivation quote" idea: follow the VIRAL PLAYBOOK above, rotate categories,
  log every video in `experiments.csv`, judge only after >= 3 videos and >= 72 h per category.
- `krishna-kahani` stays in the rotation as one category (Sagar did not object); it is judged like every other category.
- **Clone voice APPROVED as it is (Sagar, 2026-12-04: "jaisa ab tak banate ho vahi sahi hai")**: keep option A settings in `make_story.py` (`CLONE`) unchanged; do not retune. A real recording from Sagar still replaces it.

## HORROR "NIYAM" REELS (Sagar's order, 2026-12-08: "ab tum is type horror reel banaoge, video ko ache se dekho: editing, hook, story, thumbnail, text")
Sagar sent 5 reference reels ("Kathaa Rahasya" style horror/rules reels, 47-108 s, 720x1280 flat-vector art, plus a 3D explainer). This format
REPLACES the old "max 1 horror per week" limit: Sagar wants this type because it runs better. Learn the FORMAT, never copy a story, line, picture or channel name.
What I saw (frames; I did not hear the audio): 
- **Whole screen is one dark flat-vector picture** (navy/purple, one red or yellow accent), slow zoom into a corridor/door, not a square picture in a black frame.
- **Top: small letter-spaced series name** + **a pill that always says where we are**: `RAAT 2:00 · SEEDHI`, then `NIYAM 1/3 · LIGHT MAT JALAO`, `NIYAM 2/3 · KADAM GINNA` ...
- **Bold ALL-CAPS colour line above the captions** (orange/red) that states the current idea in 2-4 words (`WO GHAR KA NAHI HAI`, `EK KADAM DOOR`).
- **Captions at the bottom, word by word, white with the key word coloured** (yellow/red).
- **Hook = second person + rules**: "Agar raat ke 2 baje seedhi par aahat ho, to ye 3 niyam yaad rakhna." Rules are numbered, short (one line each), each followed by the scary reason.
- **Diagram cards** for rules (insaan vs "wo": 1-2 vs 3 knocks; a counter, a lock, a hand), a **jump-scare face** at the climax, a **teaser** before the last rule,
  dark drone/heartbeat music, ending line + "follow karo, agli katha jald".
- Length: 47-108 s (our target 50-65 s). Voice is calm, slow, close; no shouting.
How WE build it (script option `"layout": "horror"` in `make_story.py`): per line `tag` (the pill), `label` (colour line), `label_color`, `scare: true` (red flash + punch-in),
portrait SDXL pictures with the flat-vector style (`HORROR_STYLE`), `scripts/make_drone.py` music (volume 0.45), series name in `"series"`.
Rules that stay: suspense only, no blood/gore, no real person/crime/religion/caste, nothing a child should not see, voice always Sagar's (clone option A unless he sends a recording).
Thumbnail for horror: same centre layout, 3 lines <= 9 chars, a question ("KAUN THA?"), the scariest picture WITHOUT gore.
