# STYLE 4 (reference: "maze_irl" Short, 24.8 s) - measured notes
Reference video stays in Reference/refs/maze/ (not in git). Copy the *editing*, never their text, clip, logo or sound.

## What it is
A streamer-reaction clip: screen recording of a stream (a YouTube video playing + the streamer's own cam inset bottom-right).
One single continuous clip, no music, no SFX, no end card, no word-by-word captions.

## Measured
- File: 1080x1920 (9:16), **60 fps**, 24.77 s, audio AAC 44.1 kHz stereo, **-14.1 LUFS** (LRA 2.5, steady, speech only,
  96 % of the energy between 150 Hz and 4 kHz: no music, no bass hits).
- Canvas: **pure black**. Clip window = full width 1080 x about 855 px, placed at **y = 540 to 1395** (a bit above the middle).
  The window is NOT 16:9, it is roughly 5:4 (1.26:1): the stream clip is cropped to it.
- **One caption for the whole video**, static (no animation, no change): white, bold rounded sans (Poppins/Proxima-like), no outline/stroke,
  about 85-90 px, centred, on black above the clip (text centre y about 430). Text = 2 words + 3 emojis ("this guy" + crying face, broken heart, wilted rose).
  Lower case, casual, tells the viewer who/what to look at. Emojis are the Apple-style set.
- **Zoom = hard cuts, no animation, no ease.** Wide shot (1.0x) <-> tight punch-in on the reacting person (about 1.7-1.8x, centred on the
  streamer's cam in the bottom-right; template-match scale 1.8x / 1.4x / 1.7x, quality 0.56-0.66, so +-0.2).
  Cuts at: 1.63 s, 2.55 s, 4.20 s (to tight), 5.78 s (back to wide), 7.83 s (tight), 13.87 s (wide), 19.35 s (tight till the end).
  Tight segments last 1.6 s, 6.0 s, 5.4 s; wide segments 1.6-3.4 s. A tight segment starts when the reactor speaks/laughs, wide when the clip needs to be seen.
- Audio is the original clip audio, untouched, one level for the whole video (no ducking, no riser).
- Between cuts nothing is added: no flash, no whoosh, no shake.

## How to build it later (to confirm with Sagar first)
black 1080x1920 canvas -> clip window 1080x855 at y 540 -> one static caption at y about 430 -> hard-cut zoom list [(t, "wide"|"tight")] with tight = crop
1/1.75 of the window around the reactor -> 60 fps -> level -14 LUFS. Everything else (hook animation, music, laugh clip, subscribe card) only if Sagar asks.
