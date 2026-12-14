# SAGAR DIGITAL SELLER: ad video editor

Channel 2 of Sagar Mishra. Talk to Sagar in simple Hinglish.
**Never change the first channel (Bhagwan + Sagar cartoons, `../../CLAUDE.md`).** Everything of this channel stays in
`channels/sagar-digital-seller/`. Shared tools are reused from `../../scripts/`, `../../.agents/skills/` (HyperFrames),
`../../models/`, `../../sfx/`. If a shared script must change, add a new option/flag; never break channel 1.

## What this channel does
Sagar sells **digital product bundles (AI Reels bundles, Rs 49 / Rs 99)** from his own website.
Claude makes ONLY the **ad videos** (Instagram Reels + YouTube Shorts), NOT the bundles.
Sagar says which bundle type (e.g. "AI Sheru Bhai Reels Bundle, 2500+ reels, made by Sagar with AI"); Claude makes an
ad in the style of `Reference/my-style.md`, improved for the most sales. Sagar's first bundle: **AI Sheru Bhai Reels
Bundle, 2500+ reels, all made by Sagar himself.**

## Folders
`Raw/` Sagar's files (never modify) | `Reference/` style notes | `characters/` own SVG art | `projects/<ad-name>/` one
HyperFrames project per ad | `Export/` finished ads, always `name-v1.mp4`, `-v2`... never overwrite | `voices/` private
voice files (gitignored) | `assets/` logos, box mockups, sample clips Sagar sent.

## Fixed rules (Sagar's answers, 14 Dec 2026)
- Format: vertical **1080x1920, 30 fps, 25 to 35 s**, Instagram Reels + YouTube Shorts. Master = Full HD. Offer a **4K
  (2160x3840)** render of the approved version too (Instagram recompresses to 1080p; say so honestly).
- Style: **full animation, premium, realistic voice, strong hook, "click to buy"**. Sagar wants people to feel "buy now".
- Voice: **ONE fixed AI male ad voice** (energetic, Hinglish), same in every ad. Chosen from 2 to 3 samples by Sagar
  (status: see my-style.md). No recording or clone needed. Never upload anything of Sagar's own voice.
- Captions: Hinglish in Roman letters, word by word, bold with thick outline, key words ("2500+", "Rs 49", "Sheru Bhai") in
  yellow/green and bigger; screen middle-lower, outside the bottom 15%.
- Music: self-made hype/trap-like beat (`../../scripts/make_music.py`, new style for this channel), low under the voice.
  SFX (`../../scripts/make_sfx.py`): whoosh on hook, "ting" on numbers, cash-register on price, click + pop on Buy button.
- Colours: dark (black/deep navy) + gold + electric green, premium look.
- **No watermark** (Sagar chose option 1). Brand name shows only in the product/end card.
- Ending (every ad): big **BUY NOW** button + hand cursor click, lines like "Buy karo", "Buy now", "Buy and grow your
  channel", link = Sagar's own website. **Instant download link right after payment; download and upload everything.**
- Proof Sagar gave (CORRECTED 14 Dec: **500+ customers**, NOT 20000): **500+ customers** already, **full quality reels**. Use only true claims (Sagar's numbers, 2500+
  reels, Full HD, instant delivery). Never invent customer numbers, ratings, or earnings. No "lakhon kamao" income
  promises; say "grow your page", not guaranteed money.
- Inspired by the reference ads, never copied: no copy of their box art, names, logos, characters, music, exact lines.

## Per-ad workflow
1. Ask Sagar: bundle type, number of reels, price (49 or 99), website link text. 2. Plan with timestamps to Sagar.
3. Build (check + snapshot, LOOK at frames). 4. Render `--quality looks --fps 30`; check duration, loudness about -14 LUFS.
5. Send as `-v1`; every change = new version. 6. Commit + push (no recordings).
Say clearly what Claude measured vs. could not hear/see (e.g. music quality).

## Setup in a fresh container
Whisper model + `.venv-tts` (see `../../CLAUDE.md`). Chatterbox: `python3 -m venv ../../.venv-tts && ../../.venv-tts/bin/pip install chatterbox-tts "setuptools<81"`.

## Offer (Sagar, 14 Dec 2026)
Original price **Rs 499**, offer price **Rs 49 only for today** (about 90% off). Show Rs 499 struck, "AAJ SIRF Rs 49".
Say it in the voice: "aaj ke liye sirf 49 mein" so people buy now. NO website link in the video (Sagar, 14 Dec): end card + voice say "neeche click karke buy karo", with a down arrow and BUY NOW button.
