# EP01 plan (DRAFT v1, waiting for Sagar's OK) - GTA "600 crore ki deal"
Source (private HF dataset, never in git): OBS 15 Dec 2026 01-08-19: display.mkv (1920x1080, **30 fps**), facecam.mkv (1920x1080, 30 fps, mic),
both 924.4 s (15:24), AAC 48 kHz. Display audio = game/video sound, facecam audio = Sagar's mic (not mixed together: good).

## Findings
- The "gameplay" is another creator's YouTube video ("GTA 6 Hindi Dubbed | Full Story Gameplay Part 1", yellow gamepad badge top-right
  = "PROFANE GAMING"), played on Sagar's screen, with the source's own English subtitles at the bottom. Sagar comments on it.
- 0:00-0:53.5: display shows OBS window / YouTube page (no gameplay yet) while Sagar already talks (intro speech 0:01-0:28).
- Ads inside the playing video (badge disappears): 4:59.5-5:10.0 (Biscoff, 10.5 s), 11:44.5-12:13.0 (JioHotstar+Oreo, 28.5 s).
- 15:13.5-15:24.5: the source's "NEXT PART / SUBSCRIBE" end card, then OBS window (stop recording).
- Mic is quiet most of the time (median -46 dB, bursts to -20 dB, LRA 23.7 LU): needs levelling. Speaking ~46% of the time.
- Whisper (large-v3, Hindi) text has mistakes in noisy parts: subtitles must be reviewed; low-confidence words are not guessed.

## Edit decisions (proposed)
1. Output 1920x1080, **30 fps** (source is 30; 60 would only repeat frames). H.264 high bitrate (CRF ~16), AAC 192k, about -14 LUFS.
2. 0:00-0:53.5 -> facecam FULL SCREEN + kinetic intro text (his speech continues). Then gameplay full frame + facecam PiP.
3. Cuts (only ads/non-content, NOT silences): 4:59.5-5:10.0, 11:44.5-12:13.0, 15:13.5-end. New length about 14:34.
4. Facecam PiP: rounded, thin white border, ~21% width, grows to ~36% when Sagar explains. Position: top-LEFT proposed so the source creator's
   badge stays visible (we do not hide the original creator's credit). Needs Sagar's OK (reference style is top-right).
5. Intro text draft (flat, brand yellow/orange + white, slam + tilt + fly-out, ~5 s):
   "WELCOME" / "BACK!"  ->  "600 CRORE" / "KI DEAL"  ->  lower third "GTA 6 | KYA DEAL HOGI?"; two own-designed "GTA 6" chips fly in (no official logo).
6. Subtitles Hinglish, word by word, key word highlighted, above the source's own subtitles; Sagar reviews the text file before render.
7. Stamps (own words): "DEAL CONFIRM?" style blink after big beats; replay (shrink + black&white + own pop) candidates, to verify on frames:
   ~6:10 ("isi baat ka dar tha"), ~7:37 ("mar gaya"), ~9:44 (firing / "baith ja"), ~10:12 (plane crash), ~12:36+ (plane blast; time shifts after cuts).
8. Possible bad words to check/beep softly (Whisper heard, Sagar says he does not abuse): ~5:31, ~6:29, ~7:17, ~9:50. Beep only if real.
9. Music: calm bed, energetic on stamps/replays; ducked under voice; sfx medium. All synthesised. Quality measured, not heard.
10. Outro: facecam full screen farewell + animated Subscribe button, then own end-screen (~20 s). Source ends 15:13, so farewell is made from the last ~15 s of facecam (15:13-15:24)? NO: those are quiet; Sagar may need to record a short farewell (ask).
11. Title/description/thumbnail later. Credit to the source creator in the description (recommended).

## Open questions for Sagar
fps 30 OK? | creator-credit/ownership handling | facecam top-left OK? | beep spots | ad cuts OK | intro text OK | farewell recording.
