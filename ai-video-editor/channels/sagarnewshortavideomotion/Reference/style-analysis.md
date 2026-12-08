# Sagarnewshortavideomotion: reference style analysis (v1, 2026-12-08)

Studied frame by frame from Sagar's 2 reference videos (private HF dataset `sagar5582/Sagarnewshortavideomotion`,
copies in `Reference/refs/`, not in git):
- ref-A "How To Create Viral AI Vegetable videos (Step By Step)": 7:29, 1080p/30, 52 hard cuts (avg shot ~8.6 s).
- ref-B "15 Hidden Faceless Channel Ideas for 2027": 22:16, 4K/50, 138 hard cuts (avg shot ~9.7 s).
Both: one talking host (English, face cam in a dark room with a bookshelf) + lots of motion graphics.
We copy the *editing style*, never their logos, channel names, music, characters, exact texts, or their screen footage.
Sagar will give his OWN videos; we edit them in this style (as Shorts).

## Look (measured / seen)
- **Background for graphics:** near-black (#050508) with a **purple radial glow rising from the bottom edge** (and a
  little at the sides): violet core ~#7a2cff to lilac-white at the very edge. Present on every graphic scene.
- **Cards:** dark glass rounded rectangles (radius ~16-24 px), 1-2 px lilac/purple border with soft outer glow,
  slight inner gradient. Screens / thumbnails / clips sit inside such a card (white-ish content, rounded corners).
  Small label chip under or inside the card ("Viral Topic - ...", "Scene 1", "Final Result"), green dot + small text.
- **Font:** geometric sans, semi-bold/bold (Montserrat-like; we use Montserrat / Poppins SemiBold, free via npm
  `@fontsource`). Text white; key words lilac (#d9a8ff) with a soft purple glow.
- **Key-phrase text on the face:** lower third, e.g. "Link is in Description", "Video Production": glowing lilac,
  word-by-word pop-in (each word scales 0.6 to 1 with a small overshoot, slight blur at the start), stays ~1.5-2.5 s.
- **Icon nodes / flow diagrams (ref-B):** circle icon (line icon, purple border, glow) + small "Step N" above and label
  below; a thin purple line **draws itself** from node to node; camera slowly pans to follow; finished steps get a
  filled purple check. Also: node-to-node connector lines (yellow/green), chips, counters.
- **Numbered list (ref-A):** 3 small rounded boxes "1 2 3" pop in (scale 0.3 to 1, 0.25 s, stagger 0.25 s),
  then each box grows sideways and its text is typed letter by letter.
- **Number counters / stat tiles (ref-B):** big white number ($6.88, 24 Hours, 17, 0.0% counting up) inside a glass
  tile, label small below; money-rain overlay on "earning" moments.
- **Typewriter text + mouse cursor clicks** for UI mock-ups (chat box, prompt typing).
- **Transitions:** face cam to graphic = quick **blur + cross-dissolve (about 0.3-0.5 s)**; graphic to graphic =
  card slides/scales out while the next scales in; whole scene fades through black when the card is a video preview
  (dim to black 0.4 s, then up). No flashy wipes.
- **Face cam:** the host is large and centred; crops/zooms are changed between cuts (wide to tight), slow
  push-in within a shot, hands gesturing. No burned-in subtitles on the face shots, only the key-phrase text above.
- **Clip cards (video previews):** the clip is shown inside a card with a thin border and a soft shadow that slowly
  scales (1.0 to 1.04) so it is never static.
- **Pace:** a graphic or a new face crop every ~3-8 s; nothing stays still longer than ~4 s.

## Sound (measured, NOT listened)
- Whole mix is voice-led. ref-A integrated loudness -17.9 LUFS (LRA 6.7, true peak +0.5 dBFS);
  ref-B (first 10 min) -25.6 LUFS (LRA 5.1, peak -2.6 dBFS). We will mix our Shorts to about -14 LUFS, peak < -1 dB.
- Spectrograms show speech only plus short broadband bursts exactly when a card or graphic enters (e.g. ref-A 28.5 s
  and 34.3 s): a soft whoosh / pop on each entry. Sounds sit clearly under the voice; I could not separate music.
  (I can measure, not hear. I cannot name the exact sounds, so we use our own CC0 library, never theirs.)

## Not yet decided (ask Sagar)
Shorts format (9:16 layout of the face + graphics), captions language / style, voice (his own), music mood,
logo / photo / end card, ending (Subscribe + Like / Comment / Follow in one video).
