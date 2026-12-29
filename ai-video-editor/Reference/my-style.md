# Sagar ki reel style guide

Learned from 5 reference reels (`Reference/ref-1.mp4` ... `ref-5.mp4`, 10-22 s each). We take the
*principles* only. Never reuse their characters, drawings, watermarks, voices or exact jokes.

## Format
- 2D flat cartoon comedy, vertical 1080x1920, 30 fps, **10-20 seconds**.
- Exactly **2 characters**: **Bhagwan** (Krishna ji) and **Sagar** (the owner).
  Character art lives in `characters/krishna.svg` and `characters/sagar.svg`; reuse them every time.
- One simple outdoor scene (sky, clouds, hills, bushes in front). Both characters face camera, side by side,
  Sagar left, Bhagwan right.

## Story shape (from the references)
1. **Hook in the first line** (0-3 s): Sagar asks Bhagwan for something everyday (job, result, breakup, money).
2. **Bhagwan appears** with a soft divine flash and replies calmly.
3. **Back and forth**, 3-6 short lines total, Hindi/Hinglish, everyday words.
4. **Twist / punchline from Bhagwan** (camera push-in on him, smug half-closed eyes).
5. **Sagar's reaction** (shocked eyes, "O" mouth, sweat drop, small camera shake), hold ~1 s, end.

## Voices
- **Sagar's lines: Sagar records them by default.** After each reel's script is ready, send Sagar the
  list of Sagar's lines to record and wait for the recordings (`"audio"` in script.json). Use the cloned voice
  (`voices/sagar-ref.wav`, private, never in git; Chatterbox, sped up 1.15x) **only when Sagar says he cannot
  record** for that reel.
- **Bhagwan's lines: always the same voice, `voices/bhagwan-ref.wav` ("Shaant Gehri", option 1, chosen by
  Sagar; synthetic, no real person's voice). Never change it.**
  - Default: Sagar records Bhagwan's lines too (calm, slow, a smile in the voice, pause at "..."), and they are
    converted into that voice with Chatterbox VC (`"audio": "Raw/...", "vc": true` on the krishna line).
    Ask for these recordings together with Sagar's own lines.
  - If Sagar cannot record Bhagwan's lines, Chatterbox TTS speaks them from the same reference (seed 7).
  - Other options tried and not chosen are kept in `voices/bhagwan-options/` (only if Sagar asks again).
- Listener reactions: `"sagar_face"` / `"krishna_face"` on a line set how the other character reacts.

## Captions
- One caption per line in **Hinglish (Roman letters)**, white rounded box with black outline, bold Poppins,
  near the top (y = 330 px), pops in with each line. Bhagwan's box is light gold.

## Motion
- Lip-flap from the voice, blinks every ~3-4 s, gentle breathing, head nods while talking.
- Camera: push-in on the punchline, shake on the shock. No fast cuts; it is one continuous shot.

## Sound
- **Every reel gets background music**: an original tune made by `scripts/make_music.py` (bansuri + tanpura +
  soft keherwa tabla, all synthesised, no licence issues). A new tune per reel (seed from the title), volume 0.25
  under the voices. `"music": {"seed": 5, "bpm": 100, "volume": 0.3}` in script.json changes it,
  `"music": false` turns it off (e.g. to add trending audio in Instagram).
- Sagar's cloned voice is sped up 1.15x (rubberband, formant preserved). Mix around -14 LUFS.

## Sound effects (every reel, automatic)
- Made by `scripts/make_sfx.py` into `sfx/` (all synthesised). Bhagwan appears -> whoosh + shimmer;
  thumbs-up -> pop; punchline push-in -> short whoosh; shock + shake -> boom.
- Extra on any line: `"sfx": [{"name": "ding", "at": 0.2}]`. `"sfx": false` at the top turns them off.

## Watermark (every reel)
- "Made By Sagar Mishra", small pill at the top centre (y = 196 px, just under the phone status bar), whole video.
  Change the text with `"watermark": "..."` in script.json.

## Sagar's recordings
- **Sagar may change words while recording (Sagar's own wording). Always transcribe the chosen take and update that
  line's `hi` and `caption` in script.json to what Sagar actually said.** Tell Sagar which lines changed.
- Sagar often says each line 2+ times. Run `python3 scripts/pick_takes.py Raw/<file> "<hi text>" Raw/<reel>-sagar-<n>.wav`:
  it splits the takes, scores them (Whisper confidence, completeness, clipping), saves the best de-clipped, and
  prints the scores to report to Sagar.

## Variety in every video (Sagar's rule: never repeat the same look and sounds)
- **Background**: a different theme each reel: park, temple, night, city, room, beach (`"scene": "..."` in
  script.json, otherwise rotated by title). Pick the one that fits the story (temple for aashirwad, night for
  late-night reels, room for phone/bed jokes, city for shaadi/office, beach for holiday). Do not use the same
  theme as the previous reel. Add new themes in `scripts/scenes.py` when a topic needs one.
- **Funny sound effects**, different per reel (`scripts/make_sfx.py`): scratch, boing, dundun, bonk, airhorn on
  the punchline; bassdrop ("sigma moment" vibe, original), boom, slip, sad trombone on the shock. Picked from the
  title, or choose by hand with `"sfx": [{"name": "bassdrop", "at": 0.1}]`. Never copy a real meme audio.
- **Expressions**: Sagar eyes `heart`, `side` (suspicious), Krishna eyes `wink`, plus the existing ones. Use a
  fresh expression whenever the joke allows. **Keep improving**: every new reel should add or improve something
  (a new expression, effect, background, camera move) instead of repeating the last one.

## How to make a new reel
1. Write `projects/<name>/script.json` (see `projects/demo-result/script.json`).
2. Put Sagar's recordings in `Raw/` and set `"audio"` on each of Sagar's lines.
3. `python3 scripts/make_reel.py projects/<name>/script.json`
4. Check, snapshot, render to `Export/<name>-v1.mp4` (see CLAUDE.md).

## YouTube titles (Sagar's rule, 21 Nov 2026)
Short titles, chosen by comparing the most-viewed recent Shorts in the niche (see DAILY_RUNBOOK.md step 5 and
`scripts/yt_title_research.py`): visible title <= 35 chars / <= 6 words, topic keyword first, 1 to 2 emojis, then
3 to 4 hashtags starting with #shorts. Never long sentences.

## Feedback of 22 Nov 2026 (applies to every future reel)
1. Jokes must be genuinely funny and relatable (real everyday situations, see DAILY_RUNBOOK.md step 3).
2. After Bhagwan's punchline, END with a funny laugh (Sagar's or Bhagwan's), not a flat voice line.
3. Backgrounds from Krishna's world only (vrindavan, gokul, yamuna, govardhan, temple, park). No buildings.
4. Study the 5 reference reels and the top niche Shorts before writing: skit-style, one clear relatable situation,
   fast short lines, 10 to 22 s.

## New style from reference reel 6 (`Reference/ref-6.mp4`, 15 s, real people, 24 Nov+): "philosophy skit + sleep + meme ending"
Structure seen (from transcript + frames): fixed TOP CAPTION all video ("Ye soch kahan se aati hai? 🤣"); person A asks a
lazy-philosophy question ("bhai hum itna kaam kyun kar rahe hain?"); person B answers with a "wise" lazy reason ("taaki
budhape mein baith ke kha sakein"); A hits back with the twist ("aur jawani mein mar gaye toh?"); both agree and give up
("haan!") and go to sleep / lie down; a funny last line ("itna khat rahe the, kis liye?"); END = a reaction-meme clip.
Sagar's mapping: Sagar asks the question, Krishna ji always gives the answer; Sagar asks the twist; both give up and
sleep (eyes closed, "Zzz"); funny last line; original funny ending (zoom + boom/airhorn + big laugh text), NOT a
copied third-party meme clip (copyright). Sagar will send 2 to 3 more examples; build this format after seeing them.

## Reference reel 7 (`Reference/ref-7.mp4`, 8 s, one real person, music only, no speech): "late-night heartbreak confession"
Text on screen all video: "Sone ja raha tha, dost ki sacchi mohabbat yaad aa gayi, bahut bura kaat ke gayi hai
(mere se bhabhi bulwata tha)". Visual: person in bed smiles, then pulls the blanket over his head (cries / hides).
Sagar's mapping: Krishna ji asks in a playful voice "kya hua, teri girlfriend kha gayi? bahut bhabhi bhabhi bulwata tha"
(roast, not mean); Sagar goes sad (sad face, tears, hides under blanket); then a funny meme ending (original, not copied).
Pattern shared with ref 6: ONE relatable heartbreak/lazy situation, Krishna teases, Sagar's reaction, meme ending.

## Reference reel 8 (`Reference/ref-8.mp4`, 19.6 s, two real students in an exam hall): "checklist skit with a forgotten thing"
Top caption all video: "In Exam Hall ☠️ My situation 🤔". Person A lists what he brought, and each item appears on screen as a
green-tick checklist ("Admit card ✅ / Extra pen ✅ / Mummy ka ashirvad ✅ / I'd card ✅"). Then: "oh yaar, ek cheez bhool gaya".
B: "kya?" A: "padhna hi bhool gaya" (sad close-up). END = reaction-meme clip.
Sagar's mapping: scene = exam hall (classroom); Sagar lists items (tick appears per item), Krishna ji sits next to him and asks
"kya?" Sagar: "padhna hi bhool gaya". Original funny ending.

## FORMAT RULES (Sagar, 26 Nov 2026) - apply to every video made "in the style of a reference reel"
1. Sagar sends a reference video; recreate its SITUATION and JOKE STRUCTURE with Sagar + Krishna ji. **Krishna ji is always
   with Sagar in every video** (he is Sagar's partner/friend, not only a god who appears).
2. **Background = the situation of the video** (exam hall, bedroom, office, road, etc.), not only Krishna's world. Add a new
   theme to `scripts/scenes.py` for each new situation. (This replaces the "Krishna-world only" rule when the story needs another place.)
3. **Top caption** that stays all video (e.g. "In Exam Hall ☠️ My situation 🤔") and **on-screen text per beat** (green-tick checklist
   items, labels), matching the reference.
4. **Background music and sound** must fit the situation (funny/tense/sad) and match the reference's feel; add the right sfx per beat.
5. End with a funny meme-style ending (original, never a copied clip).
6. Sagar will keep sending example reels; each one teaches a new FORMAT. Keep a format list in this file.

## Format list so far
- F1 "Sagar asks, Krishna answers wisely, twist, laugh" (the current daily format).
- F2 philosophy skit + give up + sleep (ref 6).
- F3 Krishna teases Sagar's heartbreak, Sagar hides under blanket (ref 7).
- F4 exam-hall checklist, "forgot the main thing" (ref 8).

## NEW ENDING RULE (Sagar, 30 Nov 2026): laughing MEME clip, not our own laugh
- STOP ending videos with Sagar's or Bhagwan's laugh (`voices/sagar-laugh.wav`, `sfx/laugh-bhagwan.wav` are retired). Sagar finds the
  laughing reaction-meme clips funnier (the ones used at the end of Ep19/Ep20).
- Every video now ends with a laughing meme clip: the last story line is Bhagwan's/Sagar's punchline, then `"meme": "memes/<clip>.mp4"` at the top level of script.json.
  Clips live in the PRIVATE repo `sagar-private/memes/` (copied to `memes/` by the setup script / by hand): `meme-laugh-boy.mp4` (laughing boy, from ref-13),
  `meme-ref6.mp4` and `meme-ref8.mp4` (laughing man at the mic). Rotate them, do not use the same one twice in a row.
  More clips can be cut from Sagar's reels (last scene cut of each reel).
- Do NOT write a laugh line anymore. Sad/tears ending of Sagar's last face can stay on the punchline line.

## NEW STYLE "Radha-Krishna duo" (Sagar, 5 Dec 2026) - for reels that have a boy and a girl
Sagar sends a reel with 2 people. We redo it with Krishna ji (boy) and Radha ji (girl); the reel's ORIGINAL audio
(voice + song) is used unchanged. Status: Sagar approved the look of v6 ("video sahi hai"); the speaker timing was
fixed in v7. He has NOT yet said to switch the daily 2 videos to this style - ask/confirm before the next daily run.
- Build: `python3 scripts/make_duo.py projects/<name>/duo.json` (spec in the file's docstring), then HyperFrames check,
  snapshot (LOOK), render `--quality looks --fps 30`.
- Characters: OWN drawings `characters/krishna_full.svg` + `radha_full.svg` (generated by `scripts/gen_chars.py`), cute
  chibi style inspired by Nishita's Animation (Sagar has her permission, but we do not copy her art; copying/cutting
  her footage looked worse and Sagar asked for our own characters). Expressions: eyes open/closed/happy/half/sad/wide,
  brows, mouths smile/flat/aa/o/grin/frown, arms down/pray/wave. Lip-sync = 3 mouth shapes from the loudness.
- Backgrounds: our painterly scenes `meadow`, `forest`, `pond` in `scripts/scenes.py` (old Vrindavan look, never a car/house).
  Use ONE scene per video unless the reel itself changes place.
- WHO SPEAKS WHEN: NEVER GUESS. Run `.venv-tts/bin/python scripts/who_speaks.py audio.wav out.json 0.6` (wav2vec2 gender
  classifier, `models/gender`, weights only: `snapshot_download("prithivMLmods/Common-Voice-Gender-Detection",
  allow_patterns=["config.json","model.safetensors","preprocessor_config.json"])`), use 1.0 s windows too, merge into turns,
  and confirm with frames (2 fps crops). Male voice -> Krishna ji speaks, female voice -> Radha ji speaks. In the first test
  (car reel) a wrong guess put the man's lines on Radha ji and Sagar noticed. Transcribe with `scripts/transcribe.py`
  (Whisper words are only roughly timed) and write Roman Hinglish captions from what was really said.
- CAMERA: NO zoom. The shot follows the reel's framing: both characters together while both are in the reel's frame; only
  Radha ji / only Krishna ji when only that person is in the frame (e.g. the man walks out: Krishna ji walks out with
  `"moves"`). Never switch to one character just because they talk.
- TEXT: top = a premium hook card (gold border, key words in gold `<b>`), written cleanly (not a copy of the reel's
  typos); NO "Faceoff hogya"-type end texts; watermark "Made By Sagar Mishra" small at the top-left; spoken captions at the
  bottom in the speaker's colour (Krishna blue, Radha pink), keep them as they are.
- Moods per segment: neutral happy sad shock angry smug (+ listener's mood), so the story's feelings show.

### Duo video 2 (6 Dec 2026) - speaker check + acting
- Speaker rule: `who_speaks.py` (voice gender) is the main source; `scripts/mouth_track.py` (Haar face + mouth motion) is only a weak cross-check (real people, camera moves). Always confirm turns with frame strips (`ffmpeg fps=3,crop`), especially crying/laughing parts (a crying boy can sound female).
- If the speaker is out of frame (boy walked off but his voice goes on): show only the person in frame, caption in the speaker's colour, her mouth stays idle.
- Builder now has per-segment `left` (who stands on the left), `prop` ({who: phone|money|bag}, use with arms `pray`), `tears` for any mood, and `moves` with `hold`/`back` (hug = walk close, then back).
- Project: projects/duo2-valentine-gift (park = meadow, cafe/game = forest, bench = pond).
