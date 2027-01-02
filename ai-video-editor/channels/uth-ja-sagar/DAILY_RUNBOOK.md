# Daily runbook: "Uth Ja Sagar" (2 Shorts per day)

Talk to Sagar in simple Hinglish. Read `CLAUDE.md` and `Reference/my-style.md` of THIS channel first. This channel is
separate from @Sagarkekrishna (`ai-video-editor/DAILY_RUNBOOK.md`): never touch that channel's files, schedule or login.
Run from `ai-video-editor/`. Do not ask Sagar questions unless something is blocked.

**Times (IST), chosen by Sagar (changed 2026-11-25):** Run 1 research + scripts **08:30**; Run 2 build + upload **12:10**
(recording cutoff = 12:10). Videos go public at **18:00** and at **08:00**. 18:00 IST = 12:30Z, 08:00 IST = 02:30Z.
The 08:00 slot is always before Run 2, so Run 2 uploads **video B for today 18:00 (12:30Z)** and **video A for TOMORROW
08:00 (02:30Z of the next day)**. Both are uploaded at 12:10.
First channel runs at 07:30 and 11:30: keep at least 20 minutes between runs (they share one chat/container).

## Run 1: 08:30 research + scripts
1. Read `CLAUDE.md`, `Reference/my-style.md`, `daily/log.md` (topics already made; never repeat).
2. Trends (real data, YouTube India): `python3 scripts/yt_trends.py --channel uth-ja-sagar --n 25`, plus `--category 22`
   (People & Blogs) and `--category 27` (Education). WebSearch only as a second source. Write the findings in 3 lines.
3. **Viral research + experiment (Sagar's order 2026-12-04, read the VIRAL PLAYBOOK in `Reference/my-style.md`):** once a day run
   `python3 scripts/yt_viral_research.py --channel uth-ja-sagar --out research/<date>.json`, update the playbook if something clearly changed,
   run `python3 scripts/yt_experiments.py --channel uth-ja-sagar` and look at the category table. Then pick TWO DIFFERENT categories for
   today's two videos (rotate through the list; `light-horror` at most once a week; double down on categories that beat the others over >= 3 videos
   and >= 72 h). For `facts-mystery` verify every fact with WebSearch. Write the chosen categories in the chat and in `daily/log.md`.
   After uploading, add each video: `python3 scripts/yt_experiments.py --channel uth-ja-sagar --add EPxx <date> A|B <category> "<title>" <youtube_id>`.
3b. Pick 2 topics. Motivation stories must start from a REAL, everyday situation of Indian 18-30 year olds (result ke
   baad ka darr, "log kya kahenge", naukri/paise, rejection, comparison, thakaan, 5 saal baad bhi wahin) and use the
   trend only as a twist. Test every script: "kya koi ise bhejke bolega: bhai ye meri baat hai?" If not, rewrite.
   Skip politics, real people, religion-bashing, medical or money-making promises.
4. Write `projects/epNN-<slug>/script.json` for both, **following the script rules in `Reference/my-style.md`**:
   question hook in the viewer's own thoughts with SUSPENSE (answer only at the end, one teaser in the middle) -> story -> `seekh` line -> emotional comment + follow ending
   (`"cta": true`). 35-45 s, 9-13 lines. Different pictures, music seed and scenes from yesterday.
5. Run `python3 scripts/make_story.py channels/uth-ja-sagar/projects/<ep>/script.json` (makes the pictures, then stops
   with the list of lines to record).
6. LOOK at every picture; re-roll bad ones (new `seed`).
7. Chat: for each video the topic + why, and **the exact lines Sagar should record** (with the emotion, each line 2 times).
   Say the cutoff is 12:10 IST, after that the clone is used.

## Run 2: 12:10 build, upload, hand over
1. Recordings: `/root/.claude/uploads/<this session>/` audio that arrived after Run 1. Transcribe, match to lines, pick
   the best take with `scripts/pick_takes.py` -> `channels/uth-ja-sagar/Raw/<ep>-line-NN.wav`, set `"audio"`, report scores.
   Update `hi` to what Sagar actually said.
2. Lines without a recording: `"allow_clone": true` (clone settings fixed to option A in `make_story.py`). A video with
   any cloned line is *synthetic*: upload with `--synthetic`.
3. Build, then in the project folder `check` and `snapshot` (LOOK at the frames), `render --quality looks --fps 30`,
   `python3 scripts/make_story.py --finish ...` (-14 LUFS), check duration (35-45 s) and loudness.
   Never `git add -A` while rendering (HyperFrames writes `work-*/`).
4. Thumbnail (MANDATORY: never upload a video without its thumbnail, Sagar's rule 2026-11-27). Make it CLICKBAIT but honest:
   `python3 scripts/make_thumb_story.py <best picture from projects/<ep>/assets/images> thumb.jpg "LINE1" "LINE2" "LINE3"`
   3 short lines (<= 9 characters each), a question/cliffhanger the video answers at the END (e.g. "AUNTY NE" / "POOCHHA" /
   "SALARY?"), strongest emotional picture, no real face. The tool makes a 1280x720 image with everything in the CENTRE,
   because YouTube also builds a 9:16 `shortsAspectRatio` version (405x720) by cropping the centre. LOOK at it and also at
   `ffmpeg -i thumb.jpg -vf crop=405:720:437:0 crop.jpg` (text must be fully visible in both). Upload with `--thumb thumb.jpg
   --require-thumb`; the print-out must say `thumbnail: ok`. If it fails, retry/fix; do not finish the run without it.
5. YouTube metadata: follow the title/description/tags format in the VIRAL PLAYBOOK (long description, 10-15 hashtags, 3-8 tags). Older rule for reference: `python3 scripts/yt_title_research.py --channel uth-ja-sagar "<topic> motivation hindi" "motivational shorts hindi"`.
   Rule: visible title <= 35 characters (<= 6 words), topic keyword first, 1-2 emoji, then 3-4 hashtags starting with
   `#shorts` (e.g. `#shorts #motivation #life`). Description: 2-3 Hinglish lines + "Made By Sagar Mishra" + 5-8
   hashtags. Tags 8-12. State the numbers you found.
6. Upload: `python3 scripts/yt_upload.py --channel uth-ja-sagar --video channels/uth-ja-sagar/Export/<ep>-v1.mp4 --meta meta.json --thumb thumb.jpg --require-thumb --publish-at <UTC> [--synthetic]`
   (B: today 12:30Z; A: tomorrow 02:30Z. If Run 2 is late and 18:00 is less than 30 min ahead, move B to 08:00 tomorrow and A to 18:00 tomorrow; never schedule in the past).
7. Verify: privacyStatus + publishAt in the print-out; next morning check `videos.list?part=status` that it became public.
8. Instagram package (not automatic): both videos via `SendUserFile`, each with a Hinglish caption (hook first line,
   1-2 emoji, 8-12 hashtags), best time (about 08:30 and 18:30 IST) and "Instagram app > + > Reel > Schedule".
9. Append to `channels/uth-ja-sagar/daily/log.md`; commit and push (never recordings, photos, voices, tokens).
10. Final chat message (short Hinglish): what was made, when it goes live, what Sagar must do (only if needed).

## Quota (one Google project shared with the first channel: 10,000 units/day)
Upload 1,600 + thumbnail 50 = 1,650 per video. This channel 2 videos = 3,300; first channel 2 videos = 3,300; title
research 2 searches x 100 = 200 per run. About 7,000 of 10,000 per day. **Never more than 6 uploads/day in total.**
Write the day's estimate in the log.

## Never
- Never put recordings, photos, voices or tokens in the public repo `sagar-baby`; tokens only in `sagar-private`
  (`secrets/youtube-uth-ja-sagar.json`). Never touch `secrets/youtube.json` (first channel).
- Never use Sagar's real face in pictures. Never fake accounts or bypass platform rules.
- Never overwrite an exported version (v2, v3). Never publish the same video twice.
- If something fails: fix it if you can, otherwise write it in the log and tell Sagar in one clear Hinglish line.

## NEW RULE (Sagar, 8 Dec 2026): ONLY HORROR "NIYAM" REELS
From now on EVERY video on this channel is a horror niyam reel in the style Sagar sent (see section HORROR "NIYAM" REELS in
`Reference/my-style.md`; builder `"layout": "horror"`, reference project `projects/ep28-lift-ka-button`). No more normal
categories (moral-animal, facts-mystery, krishna-kahani, relatable-family, motivation-quote are stopped). Experiment category
is `horror-niyam`; vary only the theme (lift, hostel, school, train, hospital, mirror, phone, lane, etc.), the hook and the thumbnail.
Suspense only, no gore, 47-65 s, 3 niyam + teaser + scare + seekh + follow ending. Voice = Sagar's (recording, else clone). Thumbnail mandatory.
Ep27 (Papa Ki Light) stays unused. The 1/week horror limit and the category rotation in Run 1 are cancelled.

## HORROR THUMBNAILS (Sagar, 10 Dec 2026: "horror video ka thumbnail normal nahi, HORROR banao, har ek alag")
Horror thumbnails must LOOK like horror: dark, grainy, glowing white eyes, blood-red text, no bright/cartoon colours.
`python3 scripts/make_thumb_horror.py <style> <picture> <out.jpg> "L1" "L2" ["L3"] [--zoom 1.5] [--eye x,y] [--fake-eyes]`
(NOT make_thumb_story.py). Styles: `blood` (red, dripping text), `eyes` (extreme eye close-up), `cctv` (REC 03:00 AM),
`night` (night-vision green), `glitch` (dark red/cyan split text). Use a picture with the creature (scene with the glowing eyes).
Every video uses a DIFFERENT style from the last 4 and different words; keep text in the centre 405 px. LOOK at the thumbnail and
the crop `crop=405:720:437:0` before uploading. Used: ep28 blood, ep29 eyes, ep30 cctv, ep31 night, ep32 glitch, ep33 blood, ep34 eyes -> next: any, not the same as the previous.

## SATISFYING SIM (Sagar, 11 Dec 2026)
Sagar chose thumbnail style 9: near-black background, one glowing ball in a ring (frame at ~2 s), hook text only
("1 BOUNCE" top, "= +1 BALL" bottom, white + gold), outside the ring. Same look for every satisfying video.
No voice. 40-55 s. A new concept every time (never a copy). Tool: `scripts/make_satisfying_bounce.py`.
Ep35 = sim01 (LHJmb8GE-Qw), public 12 Dec 18:00 IST. Whether horror stays the only category: waiting for Sagar.
11 Dec 2026 (Sagar): EP33 (5BVmcOUjVlQ) and EP34 (tyuic5_fjC4) were made PRIVATE and unscheduled (`scripts/yt_unschedule.py`),
replaced by satisfying sims: EP36 sim02 "Ball Grows" (H7uF7PQo7rc, 11 Dec 18:00 IST) and EP37 sim03 "Ring Shrinks"
(41HhaJHXBUk, 12 Dec 08:00 IST); EP35 sim01 (LHJmb8GE-Qw) stays 12 Dec 18:00 IST. Tool: `scripts/make_satisfying_modes.py`.

## CORRECTION (Sagar, 11 Dec 2026, later): original schedule is RESTORED
EP33 (5BVmcOUjVlQ) = 11 Dec 18:00 IST and EP34 (tyuic5_fjC4) = 12 Dec 08:00 IST are scheduled again (`scripts/yt_reschedule.py`).
New videos go AFTER the existing ones. Slots now: EP35 sim01 12 Dec 18:00, EP36 sim02 (H7uF7PQo7rc) 13 Dec 08:00,
EP37 sim03 (41HhaJHXBUk) 13 Dec 18:00 IST. Next free slot: 14 Dec 08:00 IST. Always check the taken slots first.
RULE (Sagar): NEVER repeat the same pattern/mechanic in satisfying sims. Used so far: bounce=+1 ball (sim01), ball grows (sim02),
ring shrinks (sim03). Every new one needs a NEW rule, shape, palette, sound and thumbnail look inside the same premium style.

## NEW RULE (Sagar, 11 Dec 2026): FROM NOW ON DAILY = SATISFYING SIMULATIONS ONLY (no voice). Horror stops (already scheduled EP33/EP34 stay).
Sagar: "har baar circle wala hi bana rhe, maine 7 video diye the, har baar alag alag TYPE banana". The 7 references
(`/root/.claude/uploads/.../Video_by_*.mp4`, frame strips seen earlier): battle-royale arena, saw blade getting more teeth, maze filling with
water, cup shuffle game, egg being cut with a cuts counter, balls escaping a ring, plus a counter-style physics clip.
RULES: 2 per day, 40-55 s, 1080x1920, no voice, sound design only, hook = on-screen text first 5 s, counter, a payoff at the end,
thumbnail = ONLY the hook text, premium dark style 9 look (adapt colours/shape to the video, never the same layout twice).
**A CIRCLE/RING IS ALLOWED AT MOST ONCE IN EVERY 5 VIDEOS.** Every video = a different MECHANIC, SHAPE (grid, bars, blade, cups, blocks,
lines, tiles, pegs ...), PALETTE, SOUND and THUMBNAIL. Done so far: sim01 ring +1 ball, sim02 ball grows, sim03 ring shrinks (3 circles = enough).
Concept pool (pick one not used yet, invent more): maze/pipe filling with water; cutting a block/fruit into halves with a cut counter;
saw blade that gains teeth each rotation; cup shuffle (guess where the ball is, reveal at the end); plinko/pegs with marbles into slots;
domino/falling blocks chain; tower stacking until it falls; sand/pixels pouring into a shape that fills; bars sorting themselves;
grid of tiles flipping/colouring in a wave; battle of colour squares taking over a board (territory); clock/hand sweeping and popping blocks;
elevator of balls through a funnel; magnet pulling shavings; rope/chain cut; bouncing DVD-logo square hitting the corner.
HOW: for each new concept write a new file `scripts/sim_<name>.py` (numpy+cv2 frames piped to ffmpeg; audio synthesised in numpy; reuse
`make_satisfying_bounce.py` helpers `blit`, `background`, `note_bank`, `hsv_bgr` by `import`), render, `--finish` to -14 LUFS, LOOK at a
frame strip (no white-out, readable counter, payoff works), thumbnail by PIL, upload with `--require-thumb`, register category `satisfying-sim`.
Slots: next free after the last scheduled one in `experiments.csv` (08:00 and 18:00 IST); the horror videos EP33/EP34 and sim01-03 are already
scheduled until 13 Dec 18:00 IST, so the next free slot is 14 Dec 08:00 IST. Never in the past, never on a taken slot, max 6 uploads/day.
Never copy a reference video's exact visuals; only the genre idea.

## SLOT TIMES CHANGED (Sagar, 11 Dec 2026): morning slot = 11:00 IST (05:30Z), evening slot = 18:00 IST (12:30Z, unchanged)
Everywhere above "08:00 IST (02:30Z)" now means 11:00 IST (05:30Z). Already moved: EP34 = 12 Dec 11:00 IST, EP36 = 13 Dec 11:00 IST.
Schedule now: EP33 11 Dec 18:00, EP34 12 Dec 11:00, EP35 12 Dec 18:00, EP36 13 Dec 11:00, EP37 13 Dec 18:00 (all IST).
Next free slot: 14 Dec 11:00 IST (05:30Z). Option A = tomorrow 11:00 IST, option B = today 18:00 IST.

## Sims done (update every day) - 12 Dec 2026
sim01 ring +1 ball | sim02 ball grows | sim03 ring shrinks | sim04 maze flooding with water (`sim_maze.py`, EP38 nxm8N5HWStc, 14 Dec 11:00 IST)
| sim05 cut a block in half 30 times (`sim_cuts.py`, EP39 3qP9pD0qFjs, 14 Dec 18:00 IST). Shared helpers: `sim_common.py`.
Next free slot: 15 Dec 11:00 IST. Still to do: saw blade teeth, cup shuffle, plinko, dominoes, tower stacking, tiles wave, territory war...

## Sims done - 13 Dec 2026
sim06 dominoes, each 17% bigger (`sim_dominoes.py`, EP40 wwk4QraK5LE, 15 Dec 11:00 IST) | sim07 cup shuffle, find the ball (`sim_cups.py`, EP41 EZvJ3RnQddo, 15 Dec 18:00 IST).
Next free slot: 16 Dec 11:00 IST. EP35 (ring +1 ball) got 1,012 views in under a day (best so far), so the genre works.
Still to do: saw blade teeth, plinko, tower stacking, tiles wave, territory war, magnet shavings, rope cut, DVD-logo corner...

## Sims done - 14 Dec 2026
sim08 territory war, 4 colour armies (`sim_territory.py`, EP42 M5JOhPnNA0M, 16 Dec 11:00 IST) | sim09 plinko / bell curve (`sim_plinko.py`, EP43 v8r1OfE6YcU, 16 Dec 18:00 IST).
Views at 14 Dec: EP35 1,044 | EP36 ball grows 1,128 | EP37 ring shrinks 811 (rings did fine, but Sagar wants variety).
Next free slot: 17 Dec 11:00 IST. Still to do: saw blade teeth, tower stacking, magnet shavings, rope cut, DVD-logo corner, bars sorting, sand fill...

## NEW RULE (Sagar, 14 Dec 2026): EVERY NEW VIDEO ENDS WITH A SUBSCRIBE CALL
Last 3.5 s of every new satisfying video: red SUBSCRIBE button + "UTH JA SAGAR" + "FOR MORE SATISFYING VIDEOS".
Use `subscribe_card(frame, t, T)` from `scripts/sim_common.py` in the frame loop (after the HUD text; it draws at y 1340-1590, so keep the
payoff/hook text out of that area in the last 3.5 s, e.g. move the final card up, and leave the sound's closing chord under it).
Videos already uploaded (EP35-EP43) stay as they are. Check a frame at T-1 s before uploading.

## UPDATE (Sagar, 14 Dec 2026): the subscribe call must be STRONG and DIFFERENT EVERY TIME
Not a plain "subscribe". Gold hook line above the red button + a pushy second line below, e.g. "YOU WATCHED TILL THE END / NOW SUBSCRIBE, YOU EARNED IT",
"ONLY 1 IN 10 WILL SUBSCRIBE / BE ONE OF THEM", "THE NEXT ONE IS EVEN BETTER / SUBSCRIBE TO SEE IT FIRST".
`subscribe_card(frame, t, T, variant=<EP number>)` in `scripts/sim_common.py` has 16 lines (`SUB_LINES`) and picks a new one per episode;
better still: pass `lines=("...", "...")` written for THIS video's payoff (e.g. a dominoes video: "THE NEXT ONE IS 1000x BIGGER / SUBSCRIBE"). Never reuse the
line of the previous 5 videos. Shown for the last 4 s. Lines used so far: none (EP44 onwards).

## Sims done - 15 Dec 2026
sim10 120 bars sorting themselves, quicksort (`sim_sort.py`, EP44 zaG4dQIJJAg, 17 Dec 11:00 IST) | sim11 golden angle sunflower (`sim_flower.py`, EP45 fuyHQ64IKxU, 17 Dec 18:00 IST).
Subscribe lines used: EP44 "DID YOU WATCH IT SORT? / SUBSCRIBE FOR MORE ORDER FROM CHAOS", EP45 "NATURE'S SECRET, YOU JUST SAW IT / SUBSCRIBE TO SEE WHAT'S NEXT". (Do not reuse for the next 5 videos.)
Views at 15 Dec: EP35 1,055 | EP36 1,131 | EP37 1,040 | EP38 maze 1,069 | EP39 cut 248 (new).
Next free slot: 18 Dec 11:00 IST. Note: the golden-angle flower is round; next ones should be clearly NOT round (grid, lines, blocks, waves, bars ...).
Ideas left: tower stacking, tiles wave, magnet shavings, rope cut, DVD-logo corner, sand fill, laser/mirror bounce, wave interference lines, pendulum wave.

## 16 Dec update
Sims done also: sim12 tower stacking (EP46), sim13 tile wave (EP47). Subscribe lines used: EP46 "YOU STAYED TILL THE TOP / NOW SUBSCRIBE, TAKE IT HIGHER"; EP47 "THAT WAVE FELT GOOD, RIGHT? / SUBSCRIBE OR MISS THE NEXT ONE".
Next free slot: 19 Dec 11:00 IST (2026-12-19T05:30:00Z). Unused ideas: magnet shavings, rope cut, DVD-logo corner, sand fill, laser/mirror bounce, wave lines, pendulum wave, saw blade.

## 17 Dec update
Sims done also: sim14 DVD corner (EP48), sim15 snake fills board (EP49). Subscribe lines used: EP48 "YOU WAITED FOR THAT CORNER / SUBSCRIBE, THE NEXT ONE IS WILDER"; EP49 "YOU JUST SAW A PERFECT SNAKE / SUBSCRIBE BEFORE IT GETS HUNGRY".
Next free slot: 20 Dec 11:00 IST (2026-12-20T05:30:00Z). Unused ideas: magnet shavings, rope cut, sand fill, laser/mirror bounce, wave lines, pendulum wave, saw blade, tetris autoplay.

## 18 Dec update
Sims done also: sim16 sand vs 3 rocks (EP50), sim17 perfect pack / tetris-style (EP51). Subscribe lines used: EP50 "THAT FILLED UP FAST, RIGHT? / SUBSCRIBE, MORE SAND IS COMING"; EP51 "PERFECT FIT, ZERO GAPS / SUBSCRIBE TO LOCK IN THE NEXT ONE".
Next free slot: 21 Dec 11:00 IST (2026-12-21T05:30:00Z). Unused ideas: magnet shavings, rope cut, laser/mirror bounce, wave lines, pendulum wave, saw blade.

## NEW RULE (Sagar, 18 Dec 2026): RESEARCH FIRST, THEN ILLUSION VIDEOS (views of the plain sims fell to 50-700)
Sagar: sims are "boring"; people want ILLUSIONS. EVERY DAY: (1) RESEARCH first (Run 1): `python3 scripts/yt_viral_research.py --channel uth-ja-sagar --days 60 --top 12 --out channels/uth-ja-sagar/research/<date>-illusion.json "optical illusion shorts" "oddly satisfying illusion loop" "illusion satisfying shorts" "mind blowing illusion" "hypnotic illusion shorts" "impossible illusion animation" ...` (once a day, ~900 quota; change some queries each day, e.g. "3d loop", "tusi couple", "moire", "spiral illusion", "impossible object", "perspective illusion").
Read the outliers (big views from small channels), pick the 2 formats that work, RECREATE the mechanism in our own way (never copy titles/pictures/clips), then make the videos.
(2) Videos = ILLUSIONS (brain-tricking, hypnotic, "wait what?"): 20-30 s is fine (research: median top length 21 s; 6-10 s seamless 3D loops got 2-38M views). Hook text first 5 s that poses the trick ("Smaller or deeper?", "Every ball moves in a straight line, so why a circle?"), a reveal/payoff, subscribe card in the last 4 s (different line each time), thumbnail = only the hook text (style 9 premium dark).
(3) Scripts are `scripts/ill_<name>.py` (reuse sim_common.py). Done: ill01 endless 3D tunnel (EP52), ill02 Tusi couple balls-on-lines (EP53). Research 18 Dec: best = "oddly satisfying illusion loop" (38.9M: dark square getting smaller or deeper 3D loop, 9 s, 14K-sub channel), "optical illusion shorts" (median 2.3M), impossible-object / 3D-print slide (16M), chalk-art 3D illusion, straight-line-to-circle (1.08M from a 4K channel). Hindi illusion queries are weak (median 14K): make it language-free, English text.
Ideas still to build: rotating-snakes style spiral motion, Troxler/after-image (stare then look away), Ames-like forced perspective sphere, moire circles/grids, rotating spiral hypnosis then freeze (motion aftereffect), checker-shadow, cafe-wall lines that look slanted, impossible staircase loop (Penrose) animation, infinite zoom fractal, Ouchi, "which line is longer", colour-change after 20 s stare (negative afterimage flag), wobbly lines (hollow-face style moving), mirror/kaleidoscope loops, pendulum wave.
Sims (old type) stop unless they have an illusion/'how is this possible' hook. Subscribe lines used: EP52 "YOUR EYES JUST GOT FOOLED / SUBSCRIBE FOR MORE BRAIN TRICKS"; EP53 "YOUR BRAIN JUST LOST / SUBSCRIBE, THE NEXT TRICK IS WORSE".
Next free slot: 22 Dec 11:00 IST (2026-12-22T05:30:00Z). (Last scheduled: EP52 21 Dec 11:00, EP53 21 Dec 18:00.)

## 18 Dec 2026 (late): schedule moved, illusions first (Sagar said yes)
Now: EP52 tunnel 19 Dec 11:00 IST, EP53 Tusi 19 Dec 18:00 IST; sims moved 2 days later: EP48 20 Dec 11:00, EP49 20 Dec 18:00, EP50 21 Dec 11:00, EP51 21 Dec 18:00.
Next free slot: 22 Dec 11:00 IST (2026-12-22T05:30:00Z) - unchanged.

## NEW RULE (Sagar, 19 Dec 2026): LOOP VIDEOS, NO END CARD, SMALL SUBSCRIBE POP-UP IN THE MIDDLE
Sagar: viewers replay a video 5-6 times if they cannot tell where it ends (retention 200-300%). The old end card tells them it ended. So:
(1) Videos are SEAMLESS LOOPS: last frame flows into the first frame (picture AND sound: use whole cycles per loop, fold the audio tail back to the start with `fold_loop`, no riser, no ending chord, no fade, no fade-out of text). Test: mean frame difference last->first must be about the same as between two normal frames.
(2) NO end card. Use `subscribe_popup(frame, t, T, at=T*0.5)` from scripts/sim_common.py: ONE small SUBSCRIBE button pop-up in the middle of the video (~2.6 s) + `popup_pop` sound. Never in the last 4 s. (`subscribe_card` is retired for new videos.)
(3) Research 19 Dec (research/2026-12-19-loops.json, 160 Shorts): top loops are SHORT: median 9 s (p75 17 s). Best: "loop satisfying animation" (median 1.8M, max 70M star-becomes-saw 20 s), "infinite loop 3d animation" (median 408K, glass dice 10M), seamless 3D loops of small channels (tunnel 38M, zombie loop 24M, cube roll 5M from a 2K channel). Titles carry the word "Loop"/"Satisfying 3D Loop". => make loops of 10-20 s (16 s tunnel/Tusi examples), a question or 'impossible' hook as a PERSISTENT caption (not one that disappears after 5 s), title with "Loop".
(4) Loop scripts: `scripts/loop_<name>.py` (examples loop_tunnel.py, loop_tusi.py). Every new idea starts with research (yt_viral_research.py with loop/illusion queries).
Done: loop01 tunnel (EP54, rcJbIknKQvk, 19 Dec 11:00 IST), loop02 Tusi (EP55, H0GXZpCIoCs, 19 Dec 18:00 IST). The first EP52/EP53 (with end card) were unscheduled and stay PRIVATE (Sagar can delete in Studio). EP48-EP51 (sims with end card, not loops) are still scheduled 20-21 Dec.
Next free slot: 22 Dec 11:00 IST (2026-12-22T05:30:00Z).

## 19 Dec 2026 (late): sims removed, 4 more loops (Sagar chose "sim videos hatao")
EP48-EP51 (sims with end card) unscheduled, private. New loops (scripts/loop_common.py = shared helper; loop_spiral/hex/saw/moire.py), 16 s, -14.0 LUFS, thumbnails loop-*.jpg:
EP56 spiral (9nUs1wbDWpQ, 20 Dec 11:00 IST), EP57 hexagons (2CgS7itavk4, 20 Dec 18:00 IST).
PENDING (6-uploads/day limit reached on 19 Dec Pacific day): upload after 08:00Z (13:30 IST) on 19 Dec: Export/loop-saw-v1.mp4 (thumb loop-saw.jpg, meta daily/meta/m-saw.json, slot 21 Dec 05:30Z, EP58) and Export/loop-moire-v1.mp4 (thumb loop-moire.jpg, meta daily/meta/m-moire.json, slot 21 Dec 12:30Z, EP59). If the scratchpad meta files are gone, write new Hinglish titles with 'Loop'.
Next free slot after those: 22 Dec 11:00 IST.

## 19 Dec 2026, 03:xx UTC (Run 1): research b + 2 more loops built; ALL UPLOADS WAIT FOR QUOTA RESET (08:00Z)
Research 19 Dec (research/2026-12-19b-loops.json): domino spiral loop (2.8M from a 1K channel), dice physics loops (5 s, 1-2M), infinite zoom loops (median 269K, "Last Cell Zoom" 1M), cube-in-cube transformation loop. Built: loop_domino.py, loop_squares.py (nested squares turned 45 deg, endless zoom).
PENDING UPLOADS (YouTube quota of the 18 Dec Pacific day is used up: 6 uploads; resets 08:00Z = 13:30 IST). Do NOT build more videos until these are uploaded; do NOT upload before 08:10Z:
 EP58 Export/loop-saw-v1.mp4 (thumb loop-saw.jpg, daily/meta/m-saw.json) -> 2026-12-21T05:30:00Z
 EP59 Export/loop-moire-v1.mp4 (thumb loop-moire.jpg, daily/meta/m-moire.json) -> 2026-12-21T12:30:00Z
 EP60 Export/loop-domino-v1.mp4 (thumb loop-domino.jpg, daily/meta/m-domino.json) -> 2026-12-22T05:30:00Z
 EP61 Export/loop-squares-v1.mp4 (thumb loop-squares.jpg, daily/meta/m-squares.json) -> 2026-12-22T12:30:00Z
 Command: python3 scripts/yt_upload.py --channel uth-ja-sagar --video <mp4> --meta <json> --thumb channels/uth-ja-sagar/assets/brand/thumbs/<jpg> --require-thumb --publish-at <UTC>; register yt_experiments.py --add EPxx <date> A|B optical-illusion "<title>" <id>.
After that the next free slot is 23 Dec 11:00 IST (2026-12-23T05:30:00Z).

## 19 Dec NEW RULE: PROOF WITH EVERY REPORT (Sagar's request)
Every report to Sagar (daily scheduled reports too, from 20 Dec on) must let him check each video himself on YouTube:
1. Run `cd scripts && python3 yt_report_card.py --channel uth-ja-sagar --last 8 --out <scratchpad>/cards` just before reporting. It draws report PNG cards (4 videos per image: thumbnail, EP, PUBLIC/SCHEDULED/PRIVATE, title, views, likes, comments, link) from the real YouTube API numbers.
2. Send the PNGs with SendUserFile, and write every `youtube.com/shorts/<id>` link in the message for each video mentioned (also videos only referenced for views).
3. For research outliers (other people's videos) also give the exact youtube.com link and the numbers as seen in the research JSON.
4. Be honest: a real YouTube screenshot is NOT possible from the cloud (Google shows a bot check, HTTP 429, to datacenter IPs). The card is drawn from the API, not a screenshot. Say this once, plainly. If Sagar ever runs a session on his own computer, real screenshots can be taken there.
5. Thumbnail host needs `i.ytimg.com` allowed in the environment network (already added).

## 19 Dec NEW RULE: SHORT MORNING REPORT AT 08:00 IST + ALL-DAY RESEARCH (Sagar)
Sagar gets confused by long text. His rules:
1. REPORT = SHORT, CLEAR, at 08:00 IST every day, covering ONLY the last 20 days (never older, never 1-2 years). Format (nothing else, no extra advice, no reminders, no explanations):
   - one title line, then a small table: Creator | Subs | Videos | Avg views | Best video link (top 6-8, from `python3 scripts/yt_morning_report.py --channel uth-ja-sagar --out <scratchpad>/cards`, send the PNG with SendUserFile),
   - then 2-3 lines: "IS TYPE PE BANAO: <type 1>, <type 2>" (what is working now, clear verdict),
   - then our own last videos in one line each: EP, views (links via yt_report_card.py card).
2. RESEARCH = all day, many creators, NEVER the same creator every time. Use `scripts/yt_channel_scan.py --channel uth-ja-sagar` (about 2 quota units per channel, remembers scanned channels in research/scanned.json and skips those scanned in the last 7 days) plus `yt_viral_research.py` once a day with CHANGED queries to find new channels. Scan new channels in several passes during the day (morning, noon, evening).
3. Report uses the newest channels-*.json only (20-day window). Do not mention research details Sagar did not ask for.

## 19 Dec 08:20Z: PENDING UPLOADS DONE
EP58 saw 3RLaohLFVdg (21 Dec 11:00 IST), EP59 moire MXXc-Hmwky0 (21 Dec 18:00), EP60 domino 9bbRCe7sUXE (22 Dec 11:00), EP61 squares l0aIIE6Bt8w (22 Dec 18:00). Thumbnails set ok. NEXT FREE SLOT: 23 Dec 11:00 IST (2026-12-23T05:30:00Z). Note: thumb paths are under channels/uth-ja-sagar/assets/brand/thumbs/ (yt_upload with a wrong thumb path uploads the video but fails the thumbnail; fix by thumbnails/set only).

## 20 Dec 07:00Z: PENDING UPLOADS (quota resets 08:00Z, do not upload before 08:10Z)
EP62 `Export/loop-slide-v1.mp4` (thumb loop-slide.jpg, meta m-slide.json) -> 2026-12-23T05:30:00Z
EP63 `Export/loop-bubbles-v1.mp4` (thumb loop-bubbles.jpg, meta m-bubbles.json) -> 2026-12-23T12:30:00Z
Thumb path: channels/uth-ja-sagar/assets/brand/thumbs/. Next free slot after: 24 Dec 11:00 IST (2026-12-24T05:30:00Z).

## 20 Dec 08:20Z: EP62 slide Am-Bn4exAM4 (23 Dec 11:00 IST), EP63 bubbles j1b8f52m7Ec (23 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 24 Dec 11:00 IST (2026-12-24T05:30:00Z).

## 20 Dec NEW RULE (Sagar, strict): MAKE THE SAME TYPE AS THE TOP COMPETITORS, NOT RANDOM IDEAS
Research is useless if we then build something different. Every day:
1. Take the TOP videos of the TOP creators from the newest research/channels-*.json (last 20 days, highest avg views). Pick the 2 best-performing FORMATS (the mechanism seen in their best videos: e.g. 3D cube rolls and fits, tables/objects glide in, spin and hop into place, dice rise into colour, iPhone/domino stacks in an endless spiral, 'dark square smaller or deeper', 'star becomes saw', infinite bubble/square layers, wheel climbs stairs).
2. Build THOSE formats (same mechanism, same length 7-20 s, same kind of title hook), with our own look (never copy titles, pictures, clips). No own random inventions. If we already built a format, build the next-best top format, or a better version of it. Repeat formats that the top creators repeat (they post the same mechanism with new colours/objects).
3. The daily report must say per video: 'copied format from <creator name, youtube link>' so Sagar can verify.
4. 3D formats are allowed and wanted: use isometric / pseudo-3D drawing with numpy+cv2 (see loop_tunnel.py), shading + shadows, objects that glide, spin, drop, bounce and fit.
Already built from top formats: saw, tunnel (smaller/deeper), tusi, domino spiral, squares zoom, bubbles zoom (Loop Cab), tiles glide/fit (Grid Loops). NEXT (top formats not built yet): cube roll and fit (Purr Physics), objects stacking in endless spiral (SimOrbit 3D / Xreder: iPhone-like blocks), dice rise into colour (Loop Pop), wheel climbs stairs (Sine Garden), shapes that grow too big then reset (PokeTest3D), 3D table/block glide-hop-fit (Grid Loops, make it 3D isometric with shadows).

## 21 Dec 03:00Z: PENDING UPLOADS (quota resets 08:00Z; upload after 08:10Z)
EP64 `Export/loop-shuffle-v1.mp4` (14 s; format of treetail youtube.com/shorts/Eepd4kVCQgc 'tiles shuffle into a hole'), thumb loop-shuffle.jpg, meta m-shuffle.json -> 2026-12-24T05:30:00Z
EP65 `Export/loop-beads-v1.mp4` (16 s; format of Marble Run Samurai youtube.com/shorts/SFg0Z4zcRfc 'reverse beads'), thumb loop-beads.jpg, meta m-beads.json -> 2026-12-24T12:30:00Z
Next free slot after: 25 Dec 11:00 IST (2026-12-25T05:30:00Z). NEXT top formats still unbuilt: cube roll-and-fit, endless block stack spiral, dice rise, wheel climbs stairs, 1x1 piece locking in (Tinkerie).

## 21 Dec NEW RULE (Sagar, latest, REPLACES the strict 'same type as competitors' rule): THINK LIKE A HUMAN VIEWER
Sagar gave full freedom: videos can come from research OR from my own idea. The ONLY test before building (and again after rendering, looking at real frames):
"Would a normal person who sees this video be satisfied and watch it to the END (and replay)?" Ask honestly: is the first second a hook, does something interesting keep happening, is it pretty/smooth/surprising, does it feel premium, not boring or cheap?
- Research shows a good video but it is 3D and a 2D version would look worse: do NOT build it. Build it only if I can make a real 3D/isometric version that looks as good (shading, shadows, depth), or skip it and pick another idea.
- If the 2D version is as good or better: build it in 2D.
- If I do not believe people will watch to the end: do not upload it; try another idea (research, or my own) until I am satisfied. Quality over quantity; 2 videos a day, but never upload a video I would not watch myself.
- Still: seamless loop, no end card, one mid-video subscribe pop-up, hook-only thumbnail, 7-20 s, upload slots as before.
- In the report/caption, say in one line why a human will watch it to the end, and whether the idea came from research (creator + link) or is my own.

## 21 Dec 08:20Z: EP64 shuffle hg56lLeFI5w (24 Dec 11:00 IST) and EP65 beads T4C0a-q9awQ (24 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 25 Dec 11:00 IST (2026-12-25T05:30:00Z).

## 22 Dec NEW RULE (Sagar, credits low): ONE DAILY RUN ONLY
Only trig_01UUPAtWhoKXKv9oHu51ZtC5 (08:00 IST) is active. Run 2 (12:10) and the evening research run are DISABLED. In that single run: research ONCE, send the short report, build 2 videos (human-viewer test), upload both, commit/push, send. No second check during the day, no repeated research, no extra reminders.

## 22 Dec: EP66 monster 3J-yhnxnnEE (25 Dec 11:00 IST) and EP67 puzzle UfnTRVv45Wk (25 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 26 Dec 11:00 IST (2026-12-26T05:30:00Z). Unbuilt top formats: cube roll-and-fit, dice rise, wheel climbs stairs, endless block-stack spiral (SimOrbit 3D), domino restart (SatisfyMotion3D).

## 23 Dec: NEW FORMAT FOUND: PIXEL ART mini-stories (Fixel, Warp Dive, Tiny Pixel Tales, Pixel Tonk, Bit Teardown: 14-16 s, avg 0.5-1.8M views, question titles). EP68 doll PUpGzAk1aqM (26 Dec 11:00 IST), EP69 jack-in-box qUKNKoYkkOU (26 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 27 Dec 11:00 IST (2026-12-27T05:30:00Z). Script ideas: loop_doll.py/loop_jack.py are the pixel-art pattern (low-res draw + INTER_NEAREST upscale).

## 24 Dec: EP70 drip MHERee5eOB8 (27 Dec 11:00 IST), EP71 piano qmm498BMik0 (27 Dec 18:00 IST) UPLOADED (pixel art, formats of Thimble Saga / Fixel). NEXT FREE SLOT: 28 Dec 11:00 IST (2026-12-28T05:30:00Z). More pixel-art ideas from research: nutcracker (Warp Dive), pencil that lost its point (Pixel Nudge), who took Green's cap (Tiny Pixel Tales). NOTE: picture must stay above y=1290 (caption band); low-res 108x192 with y<129.

## 25 Dec: EP72 pencil cd1IsHYhLhE (28 Dec 11:00 IST), EP73 highlighters eGvlYV-moUY (28 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 29 Dec 11:00 IST (2026-12-29T05:30:00Z). Ideas left: nutcracker (Warp Dive), who took Green's cap (Tiny Pixel Tales), NeoKlick (new top creator, check).

## 26 Dec: EP74 sheep Qr4DBZgqodk (29 Dec 11:00 IST), EP75 piping bag E1zev7n82Kk (29 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 30 Dec 11:00 IST (2026-12-30T05:30:00Z). EP67 puzzle did best of the newer ones (504 views in 1 day). Ideas left: nutcracker (Warp Dive), who took Green's cap (Tiny Pixel Tales).

## 27 Dec: EP76 cloud s78hSwqSNjY (30 Dec 11:00 IST), EP77 rainbow bW5DLhvJmuw (30 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 31 Dec 11:00 IST (2026-12-31T05:30:00Z). Top new idea: 'Who turned the yellow marker black' (Blot Did It, avg 4.5M), 'Octopus that only goes Doink' (Flat Note Arcade), 'Who stole Santa's beard' (Rossnator). EP69 jack 231 views day 1, EP67 puzzle 758.

## 28 Dec: EP78 chalk zBAfGy9r2B4 (31 Dec 11:00 IST), EP79 crayon IKmpGFezqOI (31 Dec 18:00 IST) UPLOADED. NEXT FREE SLOT: 1 Jan 11:00 IST (2027-01-01T05:30:00Z). Pixel art works: EP70 drip 829, EP71 piano 659 in ~1 day. Ideas left: yellow marker black (Blot Did It), octopus doink, Santa's beard, compass draws eggs, four rulers boat.

## 29 Dec: EP80 compass P3o8oSxeR78 (1 Jan 11:00 IST), EP81 umbrella 7IbrygxoM9o (1 Jan 18:00 IST) UPLOADED. NEXT FREE SLOT: 2 Jan 11:00 IST (2027-01-02T05:30:00Z). EP73 highlighters 1059 views day 1 (best). Ideas left: yellow marker black, octopus doink, Santa's beard, four rulers boat, eraser smudges, nutcracker.

## 30 Dec: EP82 cuckoo FiNARbK4BeM (2 Jan 11:00 IST), EP83 crayon spirals zEHvyqX9s20 (2 Jan 18:00 IST) UPLOADED. NEXT FREE SLOT: 3 Jan 11:00 IST (2027-01-03T05:30:00Z). Best so far: EP73 highlighters 1068, EP71 piano 911. Niche getting crowded (many tiny copycat channels): keep ideas fresh, 'The X that only Y' pattern. Ideas: paint tube squeezes ducks, door that squeaks, paintbrush only makes fluff, app only goes HONK, why isn't orange full.

## 31 Dec: EP84 cow MpNLBYgihaU (3 Jan 11:00 IST), EP85 candle 5yZa1oHRNWc (3 Jan 18:00 IST) UPLOADED. NEXT FREE SLOT: 4 Jan 11:00 IST (2027-01-04T05:30:00Z). EP77 rainbow 788 views day 1, EP73 1078. Ideas left: paint tube squeezes ducks, door that squeaks, paintbrush only fluff, who drank blue's water, which marker is dry, who drew on the wall.

## 1 Jan 2027: EP86 stairs LgLpFg16ra4 (4 Jan 11:00 IST), EP87 water GpDDGpQ71E4 (4 Jan 18:00 IST) UPLOADED. NEXT FREE SLOT: 5 Jan 11:00 IST (2027-01-05T05:30:00Z). EP79 crayon 898, EP78 chalk 781 day 1. Ideas left: wavy mirror (Thimble Saga), 5 alarm clocks vs 6:59 (PixelWink), every pencil writes but stubby, which marker is dry, who drew on the wall, paint tube ducks.

## 2 Jan 2027: EP88 alarm alSzBI0ti2s (5 Jan 11:00 IST), EP89 pink brush kjQ4_1SwX-g (5 Jan 18:00 IST) UPLOADED. NEXT FREE SLOT: 6 Jan 11:00 IST (2027-01-06T05:30:00Z). EP79 crayon 1010, EP77 rainbow 949, EP78 chalk 844, EP80 compass 798 in ~1 day. NOTE thumbnail crop: picture spans y~350-1250 of snap; check crop shows the subject. Ideas left: wavy mirror, stubby pencil, who took blue's hair, rainbow with a gap, littlest toothbrush, pulled one loose thread.
