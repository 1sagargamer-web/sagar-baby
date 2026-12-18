# SagarisLive: style guide (from Sagar's choice: "Video 2" style). Read before EVERY edit.
Details of what was seen in the reference videos: `study-ref-a-b.md`. We take principles only, never copy faces, logos,
exact text, music or the meme clips of the references.

## Format
- YouTube LONG video, landscape **1920x1080, 60 fps** (50 if the source is 50), H.264 + AAC, full quality (high bitrate).
  Check the source resolution/fps first; never upscale and pretend it is sharper. Report the real source quality to Sagar.
- Sources: OBS files `display*.mkv` (gameplay) + `facecam-*.mkv` (face + mic). Game: GTA. Length: whatever the recording is.
- After the long video: 3-4 best moments as Shorts (1080x1920), only when Sagar asks.

## Layout
- Gameplay full frame. Facecam top-right: rounded rectangle, thin white border, ~21% of width, ~8 px from the edges, always on.
- When Sagar explains/gestures, the facecam grows smoothly to ~36% of width, then returns (ease in/out, ~0.3 s).
- Farewell at the end: facecam full screen + animated Subscribe button, then our own end-screen (~20 s).
- No watermark text anywhere (Sagar's rule).

## Intro (first ~5 s)
- Full-frame facecam shot of Sagar. Huge flat kinetic words slam in (extra-bold, brand colours: yellow-to-orange + white,
  magenta/teal accents allowed), tilt and fly out; small lower-third words; two graphic fly-ins from left and right.
  Text written by Claude and approved by Sagar. Then a pixel-mosaic/flash transition into gameplay.
- Brand: bold yellow/orange + white heavy text, red "LIVE" pill, dark background with teal/purple glow (from his banner).
- NOT 3D: the references use flat text with thick outlines; keep it flat (3D only if Sagar asks later).

## During the video
- Subtitles: Hinglish (Roman letters), word by word, bottom, white bold, thick black outline; one KEY word per line in a
  highlight colour. Keep them out of the facecam and HUD area. Subtitles come from Whisper (Sagar's real words, spelled correctly).
- Verdict/emphasis stamp (like "MYTH CONFIRM"): two-line stacked text, blinks 4-5 times in ~2 s. Our own words per video.
- Replay of funny moments: gameplay shrinks into a black border, goes black-and-white (facecam too), plays again, then
  our OWN original reaction pop (sticker/emoji/zoom), never a copied meme clip. Claude chooses the moments; Sagar approves.
- Time-skip card, emoji/sticker pops (hearts, troll-style faces drawn by us), menu blur with slight RGB split, black flash frame.
- Like/Subscribe popup (thumbs up/down, red Subscribe, bell, cursor click) a few times, mainly near the end.
- Cuts: NONE for silence/umm/loading. Only cut ad breaks where Sagar was quiet; show the list first.

## Sound
- Voice: only Sagar's real voice (clean noise, even loudness). No AI voice, no clone.
- Music: original, synthesised (`scripts/make_music.py` style, new tune for this channel): calm bed normally, energetic on funny/action moments.
  Music must never cover Sagar's voice (duck it under speech).
- Sound effects: medium amount, all synthesised (`scripts/make_sfx.py`): whoosh/impact on text slams, stamp hit on verdicts,
  rewind on replays, pop/boing on funny moments, light beep only if a bad word slips.
- Final loudness about -14 LUFS (references were louder, -7 to -10; we do not copy that). Say clearly that sound quality was
  measured, not listened to.

## Process for every video
1. Sagar uploads the OBS files to the private HF dataset `sagar5582/live-gaming-raw` and says so.
2. Claude downloads them (never into git), checks fps/resolution/audio tracks, transcribes with Whisper, writes a PLAN
   (intro text, subtitle style, replay moments, stamps, ad-break cuts, music/sfx moments) with timestamps and shows it.
3. After Sagar's OK: build, check + snapshot frames (look at them), render `name-v1.mp4` (new version each time).
4. ffprobe duration/fps/resolution, loudness check, send to Sagar, commit+push notes (never video/recordings).
5. Title/description/thumbnail only when Sagar asks.

## Sagar's feedback notes (17 Dec 2026, EP02) - FOLLOW IN EVERY LIVE-GAMING VIDEO
- **Text: ONE word at a time** (intro cards AND subtitles). Never several words together.
- Every word is **bold, thick, big** (big but never filling the whole screen), **glowing**, and the **colour changes each time**
  (yellow, orange, cyan, green, pink, red ...). 3D tumbling-in motion for the intro words; subtitles pop in.
- Less text overall: only what is needed; intro = few cards.
- **No background music at all** (it hides the game sound).
- **Sound effects: Sagar's own pack** (`sfx-pack/`, private, never in git). Use only where needed (text moments, facecam grow,
  popups), NOT everywhere; keep them below his voice (peak about -8 dBFS) but still audible.
- **Game sound must be heard ONCE** (no double voice): mic echo-cancelled against the game track (per-block lag) + gate. Keep his voice
  original (no denoise/compressor, only gain).
- Facecam small top-right, sometimes grows while he talks (not always).
- Gameplay is another creator's YouTube video: commentary/reaction framing; Sagar credits in the description. Do not cover their logo.
- Always show a 1-minute sample first; each change = new version.

## Shorts rules (18 Dec 2026)
- Face on top, gameplay below, 40-47 s, one-word captions at the seam.
- Shorts text is WHITE and smaller (not coloured).
