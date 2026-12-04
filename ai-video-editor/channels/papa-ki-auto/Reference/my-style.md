# Papa Ki Auto: style guide

Learned from 5 reference reels (Day 1 to Day 5 of another creator's "car in N days" challenge; 36-57 s, 720x1280,
-14.2 LUFS). We take the PRINCIPLES only. Never copy their character, art, hashtag, creator name, QR, exact
lines/jokes or music. Art-style inspiration pics (cute chibi look, big shiny eyes, pink cheeks) are in
`Reference/art-style-ref-*.jpg` (private, someone else's art, never copy; our character is original).

## Look (premium, clean)
- Warm one-room set: soft striped wall + wooden floor (own colours/pattern, not the same peach/brown). One cartoon boy
  (Sagar's character) bottom, always on screen, everything else is graphics that pop in beside him.
- Fixed TOP block all video: hashtag, big "DAY N", progress bar, "Rs collected / Rs 3,00,000".
- Beat graphics in the middle (spring pop-in): number-change card (kal -> aaj), supporters chips, podium Top 3 with crown,
  jar/auto icon, "kal ka challenge" card, QR card, "KAL MILTE HAIN! DAY N+1".
- Two-line caption at the bottom third (line 1 gold, line 2 white, bold outlined Hinglish font), changes every phrase.
- Camera: one continuous shot, small pushes/shakes on emotional beats, confetti on money jumps. No watermark.

## Story structure of one daily video (35-60 s)
1. Hook (0-5 s): Day N + what happened yesterday (one big number, e.g. "kal ek din mein X payment").
2. Emotion line (papa ki auto, "aap sab ne mujhe rula diya").
3. Today's Top 3 (3 -> 2 -> 1, crown for no. 1), then "baaki N superstars ka bhi shukriya" with name chips.
4. Mini challenge/battle result (if Sagar gives one).
5. Totals: "ab tak jama Rs X", "abhi bhi baaki Rs Y", "sirf Z din".
6. Tomorrow's challenge, "QR yahan hai, Rs 1 bhi chalega", "kal milte hain Day N+1".
Day 1 (intro) is different: story of papa, goal Rs 3,00,000 in 100 days, "Rs 1 bhi do = naam kal ki video mein",
"top par crown", QR, "kal milte hain Day 2".

## Voice
- Male, realistic, natural Hindi/Hinglish, warm and emotional; ONE fixed voice for every video (not Sagar's voice).
- 2-3 options are made and Sagar chooses; chosen reference saved in `voices/` and never changed.

## Captions / text language
- Hinglish in Roman letters, short, same words as the voice. Money always as "Rs"/rupee sign with Indian commas.

## Sound
- Reference-like: light upbeat background music under the voice (original, synthesised), pop/ding/whoosh/confetti sfx on
  each graphic. Loudness about -14 LUFS, music never covers the voice.

## Hard rules
- Real data only (from Sagar). No invented amounts/names. No watermark. No uploading by Claude. Versions v1, v2, never overwrite.

## UPDATE 4 Dec (final rules, see CLAUDE.md "ALL RULES")
- Voice: Sagar's own recording, sped up 1.1x. Music: sad piano/strings. Mix: voice 1, music 0.22, sfx x0.45 (voice always clearly loudest).
- Character: girl v3 (`characters/girl3.py`). Safe layout: top block above y430, captions y~1325.
- Final loudness -14 LUFS, peak <= -1.5 dB.
