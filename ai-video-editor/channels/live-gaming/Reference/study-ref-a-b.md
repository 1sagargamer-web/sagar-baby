# Live Gaming channel: study of the 2 reference videos (15 Dec 2026)

Sagar uploaded 2 videos (private Hugging Face dataset `sagar5582/live-gaming-raw`, NOT in git).
Both are GTA 6 / Vice City gameplay. Both are other creators' videos: we take only the PRINCIPLES (layout, pacing,
kinds of effects). Never copy their faces, logos, exact text, jokes, music, or the meme clips inside them.

How this study was done: frame sheets (1 fps and 6 fps around key moments), whole-video overview (1 frame per 10 s
for ref-b, per 30 s for ref-a), scene-cut detection (ffmpeg, threshold 0.22), loudness (ebur128), spectrogram,
burst detection on the audio. I can MEASURE audio and SEE frames; I cannot "listen" to music quality or voice tone.

## Technical facts
| | ref-a ("I Explored Vice City GTA 6 Gameplay 11") | ref-b ("I Busted 40 Myths in GTA 6") |
|---|---|---|
| Length | 69 min 11 s | 22 min 8 s |
| Format | 1280x720, 60 fps, H.264 + AAC 44.1 kHz stereo | same |
| Loudness | -10.1 LUFS, LRA 9.1, peak +0.3 dBFS | -7.4 LUFS (very loud), LRA 7.8, true peak +5.2 dBFS (clipped) |
| Scene changes found | 174 (2.5 / min, nearly all just gameplay) | 250 (11.4 / min, = edits, memes, replays) |
| Edit level | almost none: raw playthrough, facecam overlay | heavy: kinetic text, stamps, replays, meme inserts, popups |

## ref-b (edited myth-busting video), what happens and when
Timeline (seconds):
- **0.0-4.2 s INTRO, full-frame studio shot of the host** (no gameplay yet), 16:9.
  - 0.2 s: huge flat-colour words slam in: "HAMLOG" (magenta, top) then "DUBARA" (yellow, bottom), edge-to-edge, heavy
    extra-bold font, no 3D depth, just flat blocks. They tilt / spin and fly out around 1.2-2.0 s (a whoosh-style move).
  - Audio bursts measured at 0.1 s, 1.2 s, 2.7 s line up with the text slams.
  - 1.2-3.0 s: small lower-third subtitles, word by word: "se karne wale", "myth busting" (white, thick black outline,
    game-logo-style font, bottom centre).
  - 2.4-4.2 s: two GTA VI logos fly in from the left and right, tilted, then settle and bob. Caption "GTA VI KE KUCHH AISE MYTH".
  - The host holds a game controller and talks with big hand gestures. No zoom on the face in the intro (static camera).
- **4.2-5.8 s TRANSITION**: a pixelated (mosaic) blurred gameplay frame sharpens into the real gameplay (about 1.5 s).
  A different small face-cam (a stock-looking reaction clip) is visible inside the blur at this moment only.
- **5.8 s onward: GAMEPLAY + FACECAM**. Full-frame gameplay, the host's facecam in the TOP-RIGHT corner:
  rounded rectangle, thin white border, about 21% of the frame width (about 270x195 px on 1280x720), about 8 px from the
  top/right edge. It never goes away.
- **Facecam size change**: when the host explains something (for example around 386-394 s) the facecam grows to
  about 36% of the width; it also grew right after the hearts burst (about 310-313 s) and went back to normal size. It returns to the small size.
- **"MYTH CONFIRM" stamp** (first at about 130.4 s): "MYTH" in white and "CONFIRM" in bright green, extra-bold, thick black
  outline, stacked, centre/left over the gameplay. It flashes on and off 4-5 times in about 2 s (blink), then disappears.
  This is the verdict of each myth. (Other verdict words likely exist; I have not seen all 40.)
- **Subtitles** (about 62-135 s onward): English subtitles at the bottom, white, bold, black outline, appear word by word
  ("YOU CAN LITERALLY THROW THE"); the KEY word is restyled: "Dog Shit" in light blue with a white outline, mixed case.
  A funny comment can also appear as a caption: "THE REALISM ON ITS PEAK".
- **Title card (about 61.5-63.7 s)**: full-frame cartoon-style card "2000 YEARS LATER" over a tribal-pattern background
  (a time-skip joke, 2.2 s). We will make our own card, not this one.
- **Replay effect (first at about 91.8-94 s; seen again in the 10-second samples at about 210 s, 250-260 s, 680 s, 800 s, 1210 s)**: the gameplay shrinks inside a
  black border (about 90% size), turns black-and-white (the facecam too), and the funny moment plays again.
  Then a hard cut to a meme reaction clip (1.5-2 s) of a film actor in a white kurta; later memes: an old man in a green
  turban, a man with a tilak holding a phone. These meme clips belong to other people: we use OUR OWN reactions (see below).
- **Sticker overlays**: a red troll-face emoji pops in the top-left a few times (about 149-151 s), a pink hearts burst
  over the gameplay (about 308-310 s), a short black flash frame at about 127 s (right after an old-man meme clip at about
  126 s). The red "WASTED" text near 1000 s is the game's own, not an edit.
- **Glitch / blur on game menus**: when the game shows its menu the frame is blurred with a slight RGB split.
- **Like / Subscribe popup** (first seen at about 770 s = 12:50, again at the end, from about 1290 s): a small white bar with thumbs-up, thumbs-down, red
  "Subscribe" button and bell, bottom centre, a mouse cursor clicks it. It repeats several times at the end.
- **No separate outro** in ref-b: it ends on gameplay at about 22:07 with the popup.
- **Audio**: loud, a constant bass/music bed under the voice from the first second (spectrogram), the voice is Hindi,
  full of energy. 176 sudden loud bursts above the local level; most are voice shouts or game explosions, so I do NOT
  claim they are all sound effects. Clear effect hits are tied to text slams (0.1, 1.2, 2.7 s).

## ref-a (almost unedited live-style playthrough), what happens
- **0-69 min**: full-frame gameplay, no cuts, no text. Facecam top-right (about 15% of the width, plain rectangle with a
  neon/RGB room, yellow shirt streamer with headset). No border, no captions, no sound-effect overlays visible.
- Cutscenes (story dialogue) have the game's own white subtitles at the bottom.
- **Last ~33 s (about 68:38 to 69:11)**: the facecam goes FULL SCREEN for a farewell (waves, thumbs-up); an animated red
  "SUBSCRIBE" button appears bottom-left, the cursor clicks it, it becomes "SUBSCRIBED" with a bell.
  Then a cyan wipe transition into a still end-screen picture (a copyrighted animated-movie art, about 20 s) for YouTube
  end cards. We will make our own end screen.

## What we take as principles (not copies)
1. Gameplay full-frame 16:9 with a facecam in the top-right corner (rounded, thin border), that can grow when we talk.
2. A short studio intro with huge flat kinetic text + 2 logo flies, then a pixel-mosaic or flash into gameplay.
3. A verdict stamp that blinks (our own wording and colours, same idea).
4. Replay of the funny moment: shrink + black border + black-and-white + our own reaction.
5. Subtitles word by word with one highlighted keyword.
6. Time-skip cards, sticker pops (emoji), subscribe popup near the end, a farewell facecam outro.
