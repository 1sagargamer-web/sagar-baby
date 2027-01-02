# Daily log (one entry per day; newest at the bottom)

Already made (do not repeat these topics):
- Ep01 exam ka aashirwad (temple/park) | Ep02 naseeb mein girlfriend | Ep03 pasand ki ladki (story mute) | Ep04 pasand ki ladki 2 (bhaiya kaun)
- Ep05 shaadi season aunty (demo) | Ep06 reel ka nasha (demo)
- YouTube: Ep04 uploaded privately as a test (video id xq8w6m3Hjgw)

## 2026-11-21 (Sat)
- Run 1 done (7:28 IST). Trends seen (YouTube India): GTA 6 gameplay, Tulsi Vivah / Dev Uthani geet (festive), Hindi comedy shorts (My Life Nowadays, School Lunch, Shadi with siblings).
- Video A: Ep07 "GTA 6 cheat code" (trend, scene room, new expressions side + wink)
- Video B: Ep08 "Mahine ka end, Maggi moksh" (evergreen, scene city, heart eyes)
- Waiting for Sagar's recordings until 11:30 IST; otherwise clone + AI Bhagwan.
- Run 2 done (11:33 IST). No recordings arrived, so both videos used clone + AI Bhagwan (marked synthetic).
- Ep07 GTA 6 cheat code: YouTube id mSWWaeqh3BU, scheduled 13:30 IST (08:00Z), scene room, 23.2 s
- Ep08 Maggi moksh: YouTube id usjU3BozST0, scheduled 20:00 IST (14:30Z), scene city, 22.3 s
- Check later: did both become public by themselves at the slot? (un-audited API project; result goes here)
- Yesterday's scheduled videos: none (no daily run yesterday). Ep04 test upload xq8w6m3Hjgw stays private.
- Note: Hindi TTS mispronounces Latin "GTA 6"; write Hindi text as "जीटीए सिक्स" (caption keeps GTA 6).
- Title fix (21 Nov): Sagar said titles were too long. Analysed 60 top Krishna/comedy Shorts (India, last 90 days): top-20 visible title median 32 chars / 6 words; <=35 chars averaged 38M views vs 22M for >45; 85% emoji; ~4 to 5 hashtags. Re-titled Ep07 "GTA 6 vs Asli Zindagi 😭 #shorts #gta6 #comedy #krishna" and Ep08 "Mahine ka End = Maggi Moksh 🍜 #shorts #comedy #krishna". New rule in DAILY_RUNBOOK.md and my-style.md.
- CHECK 21 Nov 13:46 IST: Ep07 (mSWWaeqh3BU) became PUBLIC by itself at its 13:30 IST slot (no audit needed so far). Ep08 (usjU3BozST0) still private, scheduled 20:00 IST. The API did not echo containsSyntheticMedia back (shows None): verify the "altered/synthetic" label in YouTube Studio once.

## 2026-11-22 (Sun)
- Yesterday's result: both Ep07 (463 views) and Ep08 (82 views) went public by themselves at their slots. No manual step needed.
- Run 1 done (7:28 IST). Trends: Tulsi Vivah/Dev Uthani (shaadi season starts), GTA 6 still big, Hindi comedy shorts.
- Video A: Ep09 "Save the date" (trend: shaadi season, scene temple, heart eyes)
- Video B: Ep10 "Sunday raat ka darr" (evergreen, scene night, tears + wink)
- Run 2 done (11:33 IST, 22 Nov). No recordings arrived: clone + AI Bhagwan (marked synthetic). Fixed: "सोमवार" mispronounced by clone, so Hindi text uses "मंडे"; line 1 of Ep10 had stray babble, regenerated with exaggeration 0.5.
- Ep09 Save the Date: YouTube id j_3i8ul9phQ, "Shaadi Season: Save the Date 😭 #shorts #comedy #krishna #shaadi", slot 13:30 IST (08:00Z), scene temple, 22.6 s
- Ep10 Sunday night ka dard: YouTube id uxZJnQ0tJ68, "Sunday Night ka Dard 😭 #shorts #comedy #krishna #monday", slot 20:00 IST (14:30Z), scene night, 21.9 s
- Title research numbers today: shaadi/family comedy top-20 visible title median 36 chars / 7 words, hashtags 5, emoji 2; Sunday/Monday niche has few big videos (0.0M), pattern = short title, 1 emoji, #shorts.
- Titles of yesterday's videos could not be compared yet (views: Ep07 463, Ep08 82 on the morning of 22 Nov).

## 2026-11-23 (Mon)
- Performance on 23 Nov morning (views/likes): Ep08 Maggi moksh 1133/10, Ep10 Sunday night 661/15, Ep07 GTA 6 572/2, Ep09 Save the Date 423/1. Relatable everyday situations beat trend topics (small numbers, but matches Sagar's feedback). All four became public by themselves at their slots.
- Run 1 done (7:28 IST), first run with the new rules (relatable story, laugh ending, Krishna-world scenes, 12 to 18 s).
- Video A: Ep11 "Mummy ki chappal" (relatable, scene gokul, Maiya/okhli twist, Sagar's laugh at the end)
- Video B: Ep12 "Paper ke baad roll number yaad" (relatable, scene govardhan, Geeta twist, Bhagwan laughs at the end)
- Run 2 done (11:33 IST, 23 Nov). No recordings arrived: clone + AI Bhagwan (synthetic label), fixed laughs used (Sagar's in Ep11, Bhagwan's in Ep12). Fixed: Ep12 line 3 clone dropped "रोल नंबर" -> regenerated (exaggeration 0.5). Fixed: Govardhan mountain floated above the hills -> widened and joined to the ground in scripts/scenes.py.
- Ep11 Mummy ki chappal: YouTube id voWzeEx8dd4, "Mummy ki Chappal 😱😭 #shorts #funny #maa #krishna", slot 13:30 IST (08:00Z), scene gokul, 13.8 s
- Ep12 Paper ke baad roll number: YouTube id f9Y3rIFsmv8, "Paper ke Baad Roll Number 😭 #shorts #funny #exam #krishna", slot 20:00 IST (14:30Z), scene govardhan, 15.2 s
- Title research numbers today: mummy/chappal top-20 visible title median 38 chars / 8 words, hashtags 2, emoji 1 (e.g. "Are meri chappal 😱😭"); exam/paper top-20 median 34 chars / 6 words, hashtags 5, emoji 2 (e.g. "Students in Exam Hall 📝").

## 2026-11-24 (Tue)
- Performance morning of 24 Nov (views/likes): Ep10 Sunday night 1383/28, Ep08 Maggi 1142/10, Ep07 GTA 588/2, Ep09 Save the Date 567/2, Ep11 Mummy chappal 336/1 (posted 13:30 IST yesterday), Ep12 Roll number 138/2 (posted 20:00 IST yesterday, only ~11 h old). All six public by themselves.
- Run 1 done (7:28 IST). Trends: Avengers Doomsday trailer, Panchayat S5 trailer, GTA 6, Tulsi Vivah; winter starting.
- Video A: Ep13 "Sardi mein razai" (relatable, scene yamuna, Sagar-manthan pun on Sagar's name, Bhagwan laughs)
- Video B: Ep14 "Fridge baar baar" (relatable, scene vrindavan, makhan-chori twist, Sagar laughs)
- Run 2 done (11:33 IST, 24 Nov). No recordings arrived: clone + AI Bhagwan (synthetic label); fixed laughs used (Bhagwan's in Ep13, Sagar's in Ep14). Voice clarity 94 to 99 %.
- Ep13 Sardi mein razai: YouTube id YcPAIUED2iQ, "Sardi mein Razai se Nikalna 🥶😭 #shorts #funny #krishna", slot 13:30 IST (08:00Z), scene yamuna, 18.5 s. Thumbnail frame chosen at 80 % (earlier frames showed a tree trunk block behind the text).
- Ep14 Fridge baar baar: YouTube id 3ZshxLTi_rg, "Fridge Baar Baar Kholna 😭 #shorts #funny #relatable", slot 20:00 IST (14:30Z), scene vrindavan, 17.6 s.
- Title research numbers: winter/razai niche top-20 visible title median 53 chars (weak data, mostly tiny videos); fridge niche median 58 chars but nearly all under 1M views. Kept our titles at about 40 chars, 1 to 2 emoji, 3 hashtags (shorter titles did better in the 21 Nov analysis).
- Note for the next run: thumbnails with a tree at the top-left can show a brown block behind the text; check the frame at 0.5/0.8 and look at it before uploading.

## 2026-11-25 (Wed)
- Performance morning of 25 Nov (views/likes): Ep10 Sunday night 1514/28, Ep08 Maggi 1145/10, Ep12 Roll number 1117/12, Ep11 Mummy chappal 974/7, Ep09 Save the Date 581/3, Ep07 GTA 587/2, Ep14 Fridge 369/6 (12 h old), Ep13 Razai 340/1. All eight public by themselves. Exam/Mummy (shared school-home situations) beat seasonal/trend ones.
- Run 1 done (7:28 IST). Trends: Avengers Doomsday trailer, Panchayat S5 trailer, GTA 6, Tulsi Vivah, chess world championship.
- Video A: Ep15 "Bijli ka bill" (relatable, scene gokul, Sagar laughs)
- Video B: Ep16 "Group mein sabne seen kiya" (relatable, scene vrindavan, Sudama twist, Bhagwan laughs)
- Run 2 done (11:33 IST, 25 Nov). No recordings arrived: clone + AI Bhagwan (synthetic label), fixed laughs (Sagar's in Ep15, Bhagwan's in Ep16). Fixed stray words in Ep15 line 1 ("काय थी") and Ep16 line 3 ("चाहिए", 6 s) by regenerating at exaggeration 0.5; both videos shrank to about 16 s.
- Ep15 Bijli ka bill: YouTube id ie-6Cw2J_zs, "Bijli ka Bill 😱 #shorts #funny #comedy #krishna", slot 13:30 IST (08:00Z), scene gokul, 16.2 s
- Ep16 Group mein seen no reply: YouTube id KTMfnD1q-Qw, "Group mein Seen, No Reply 😭 #shorts #funny #relatable", slot 20:00 IST (14:30Z), scene vrindavan, 16.1 s
- Title research numbers: bijli-bill niche top titles are very short (e.g. "Ac ka bill" 10 chars 0.5M, "Tension nhi leni" 19 chars 0.3M), top-20 median 46 chars; group-chat niche has little data (8 videos). Kept ours at 30 to 40 chars.
- Thumbnail lessons added to DAILY_RUNBOOK.md (no emoji in thumbnail text, choose frame with both characters and no brown block).

## 2026-11-26 (Thu)
- Performance morning of 26 Nov (views/likes): Ep10 Sunday night 1537/29, Ep12 Roll number 1160/12, Ep08 Maggi 1145/10, Ep11 Mummy chappal 1032/8, Ep14 Fridge 873/9, Ep13 Razai 749/5, Ep07 587/2, Ep09 582/3, Ep15 Bijli bill 507/2, Ep16 Group seen only 1 view (published 20:00 IST, ~11 h): watch it, maybe the topic/title/thumbnail was weak. All public by themselves.
- Run 1 done (7:28 IST). Trends: Avengers Doomsday, Panchayat S5, GTA 6, Shinchan, Mummy ki galti comedy.
- Video A: Ep17 "Charger ek percent" (relatable, scene temple, Sudarshan Chakra 100% twist, Bhagwan laughs)
- Video B: Ep18 "Almari bhari, pehenne ko kuch nahi" (relatable, scene yamuna, Draupadi saree twist, Sagar laughs)
- Run 2 done (26 Nov, finished ~12:46 IST, later than usual). No recordings arrived: clone + AI Bhagwan (synthetic label); fixed laughs (Bhagwan's in Ep17, Sagar's in Ep18).
- BUG FIXED: one-pass ffmpeg chain (rubberband + areverse + loudnorm) hung forever on Ep18 line 3 (killed two background builds). scripts/make_reel.py clean() now runs 2 passes with a 180 s timeout each. If a build ever seems stuck, check `ps` for a hung ffmpeg.
- Ep17 Charger 1 percent: YouTube id JYyrbdP_l8E, "Charger 1 Percent 😭 #shorts #funny #relatable #krishna", slot 13:30 IST (08:00Z), scene temple, 17.6 s
- Ep18 Almari full pehenne ko kuch nahi: YouTube id FAoISpo7O3Q, "Almari Full, Pehenne Ko Kuch Nahi 😭 #shorts #funny #relatable", slot 20:00 IST (14:30Z), scene yamuna, 18.2 s
- Title research: almari niche top title "Kiya phnu... Pehenne Ko Kuch Nahi?!" 36 chars 1.4M; charger niche top titles 11 to 48 chars, mostly under 0.7M.
- NEW (Sagar, 26 Nov): reference reels ref-6/7/8 saved in sagar-private/reels, queue in daily/queue.md (F2, F3, F4 formats). From tomorrow: 2 videos a day made from the oldest reels in the queue, tell Sagar how many are left. Builder features still to add: top caption, tick-list overlay, situation scenes (exam hall, bedroom), sleep pose, meme-clip ending.

## 2026-11-27 (Fri)
- Status check 27 Nov ~11:35 IST: Ep17 public (263 views), Ep18 public (249), Ep16 Group seen 9 views (weak topic). Scheduled uploads become public by themselves.
- Run 1: built from queue reels. Builder now has: meme-clip ending, top_caption, ticks (green tick list), sleep (Zzz), krishna_present (Krishna with Sagar from frame 0), exam_hall scene.
- Ep19 "Itna kaam kyun?" (ref-6, F2): YouTube qqWaVCzzc-4, slot 13:30 IST (08:00Z), scene room, 18.6 s, meme-ref6 ending.
- Ep20 "Exam hall, padhna bhool gaya" (ref-8, F4): YouTube b0YkHrAu3xA, slot 20:00 IST (14:30Z), scene exam_hall, 14.3 s, meme-ref8 ending.
- Run 2: no recordings arrived, clone + AI Bhagwan (synthetic label). Titles "Itna kaam kyun? 😴" and "Exam Hall 📝😭". Thumbnails: make_thumb erase area now starts at y=160 (top caption).
- Queue: 1 reel left (ref-7, F3). Next: ref-7 (Krishna teases, Sagar hides under blanket; may need blanket pose) + 1 original video.

## 2026-11-28 (Sat)
- Run 1: queue reels used: ref-9 (Ep21 "Chappal", scene yamuna, Krishna laughs, no meme) and ref-7 (Ep22 "Dost ki sacchi mohabbat", scene room, new `blanket` option: Sagar hides under quilt, Krishna teases, Krishna laughs). Reels ref-9..14 (sent 27 Nov) studied by transcript + frames, formats noted in queue.md.
- Builder: new line option `blanket`. Top caption must stay one line (<= ~28 chars) or it overlaps the line caption.
- Queue after today: 5 reels left (ref-10..14).
- Status 28 Nov ~11:40 IST: Ep19 public (279 views), Ep20 public (373). Scheduled uploads become public by themselves.
- Ep21 "Chappal ka sawal": YouTube WRSMcNpSOEM, slot 13:30 IST (08:00Z), 18.8 s. Ep22 "Girlfriend kha gayi?": rpPBDhCtV50, slot 20:00 IST (14:30Z), 16.5 s. No recordings arrived: clone + AI Bhagwan (synthetic label), Krishna's fixed laugh.
- Title research: "Bhai ka Breakup hogya 😔" 23 ch 20.7M; "Mummy Ka Flying Chappal 2" 27 ch 14M; top-20 median 33 chars. Thumb note: make_thumb erase leaves a patch on tree backgrounds; pick a frame where the patch is on plain sky.

## 2026-11-29 (Sun)
- Run 1: queue reels ref-10 (Ep23 "Ghar mein rehna mushkil", scene room, phone/Mummy joke, Krishna Maya punchline, Krishna laughs) and ref-11 (Ep24 "Bro got too personal", scene night, ex-actress joke, Krishna laughs). Built, check passed, snapshots looked fine. No trend research today (queue mode). Queue left: 3 reels (ref-12, 13, 14).
- Status 29 Nov ~11:40 IST: Ep21 Chappal public (171 views), Ep22 Girlfriend kha gayi public but 0 views after ~15 h (watch it: maybe topic/thumbnail weak, or YouTube slow stats).
- Ep23 "Ghar mein rehna mushkil": YouTube gnF46Vz3zTM, 13:30 IST slot (08:00Z), 21.2 s. Ep24 "Fav actress? Meri ex": kBzIqBqSC-A, 20:00 IST slot (14:30Z), 15.8 s. No recordings: clone + AI Bhagwan (synthetic), Krishna's fixed laugh. Queue: 3 left (ref-12, 13, 14).

## 2026-11-30 (Mon)
- Run 1: queue reels ref-12 (Ep25 "Gyani baba", scene temple, 5 saal single joke, Sagar's fixed laugh) and ref-13 (Ep26 "Personal ho gaya", scene vrindavan, bachon ke naam sawal, clean version, Krishna laughs). Built, check passed. Queue left: 1 reel (ref-14, friendship bharosa). Tomorrow: ref-14 + 1 original video; tell Sagar the queue is nearly empty.
- Status 30 Nov ~11:40 IST: Ep23 Ghar mein rehna mushkil public 989 views (best of the new batch), Ep24 Fav actress? Meri ex public 224, Ep22 Girlfriend kha gayi public but only 1 view (weak: skip "girlfriend" topics?).
- Ep25 "5 Saal Single": YouTube UzH5fuOMQjc, 13:30 IST slot, 15.5 s. Ep26 "Bahut Personal Ho Gaya": 32I1NOMyeA4, 20:00 IST slot, 20.7 s. No recordings: clone + AI Bhagwan (synthetic), Sagar's fixed laugh in Ep25, Krishna's in Ep26. make_thumb.py now has --noerase (use on a late laugh frame when the scene has trees at the top). Queue: 1 left (ref-14).
- 30 Nov, after Sagar's new ending rule (laughing meme instead of our laugh): Ep25 and Ep26 rebuilt as v2 with meme endings (Ep25 meme-laugh-boy, Ep26 meme-ref6). Old uploads UzH5fuOMQjc (Ep25, was public, 0 views) and 32I1NOMyeA4 (Ep26, scheduled) DELETED with Sagar's OK. New: Ep25 8fVXDEok_Yg slot 20:00 IST (14:30Z), Ep26 NkBqJIDUr5w slot 21:30 IST (16:00Z). API delete works (HTTP 204).

## 2026-12-01 (Tue)
- Run 1: queue is now EMPTY. Ep27 "That one friendship" from ref-14 (scene gokul, Krishna: bharosa nahi hai, meme-ref8 ending). Ep28 "Subah ka alarm" is an original (scene vrindavan, snooze joke, meme-laugh-boy ending). Both end with a laughing meme (Sagar's rule 30 Nov, no laugh line). Trends today (Daddy Cool, GTA6 vice city, chess WCC, PMGC) not used for jokes. Told Sagar: "Aaj aapki reel nahi thi, isliye maine khud banayi" for Ep28.
- Status 1 Dec ~11:40 IST: Ep25 v2 (5 Saal Single) public 82 views, Ep26 v2 (Bahut Personal) public 196 views.
- Ep27 "That One Friendship": YouTube a-yHgGlzdos, 13:30 IST slot (08:00Z), 17.6 s, meme-ref8. Ep28 "Subah Ka Alarm": E-AAh8D01U4, 20:00 IST slot (14:30Z), 18.8 s, meme-laugh-boy. No recordings: clone + AI Bhagwan (synthetic). make_thumb.py now erases the caption by copying the background from frame 0 (works on trees too). Queue empty: from tomorrow original videos only (use trends / relatable evergreen), unless Sagar sends reels.

## 2026-12-02 (Wed)
- Run 1: queue empty, both videos original (told Sagar). Ep29 "Monday se diet" (scene yamuna, samosa/makhan joke, meme-ref8) and Ep30 "Chess ki chaal" (scene park, trend: Chess World Championship Gukesh vs Sindarov; pyaada/salary joke, meme-ref6). Built, check passed. Both end with a laughing meme.
- Status 2 Dec ~11:40 IST: Ep27 That one friendship public 326 views, Ep28 Subah ka alarm public 418 views.
- Ep29 "Monday Se Diet": YouTube l_sQr8E60aE, 13:30 IST slot (08:00Z), 17.5 s, meme-ref8. Ep30 "Chess Mein Haar": 4IXdGWLclog, 20:00 IST slot (14:30Z), 19.7 s, meme-ref6. No recordings: clone + AI Bhagwan (synthetic). Queue empty.

## 2026-12-03 (Thu)
- Run 1: queue empty, both videos original. Ep31 "GTA 6 mein police" (trend: GTA 6 gameplay #7 "police caught us"; scene city, helmet/mama/Chitragupta joke, meme-laugh-boy, 23.9 s) and Ep32 "Padosi ka Wi-Fi" (evergreen, scene city, Krishna "na password, na recharge", meme-ref8, 16 s). Ep31 first build was 25 s, shortened two lines. Check passed on both.
- Status 3 Dec ~11:40 IST: Ep29 Monday se diet public but only 2 views (weak), Ep30 Chess mein haar public 259 views.
- Ep31 "GTA 6 Mein Police": YouTube OJw97gZyUp8, 13:30 IST slot (08:00Z), 23.9 s, meme-laugh-boy. Ep32 "Padosi Ka WiFi": B9izvdgB1nw, 20:00 IST slot (14:30Z), 16 s, meme-ref8. No recordings: clone + AI Bhagwan (synthetic). Queue empty.

## 2026-12-04 (Fri)
- Run 1: queue empty, both original. Ep33 "Shaadi mein rishtedaar" (scene temple, "chachi ji, pehle apne bete ki naukri batao", meme-ref6, 21 s) and Ep34 "Weekend ka plan" (scene beach, Sunday alarm joke, meme-laugh-boy, 17.6 s). Check passed. Best performers so far: Ep23 phone/Mummy 989, Ep28 alarm 418, Ep20 exam 373: family/daily-life relatable topics work best, "girlfriend" topics and Monday diet flopped.
- Status 4 Dec ~11:40 IST: Ep31 GTA 6 mein police public 1243 views (new best: trend topic + meme ending), Ep32 Padosi ka WiFi public 53 views.
- Ep33 "Shaadi Mein Rishtedaar": YouTube OoQ1SNY6NK8, 13:30 IST slot (08:00Z), 21 s, meme-ref6. Ep34 "Weekend Ka Plan": sbGZdkyiEQY, 20:00 IST slot (14:30Z), 17.6 s, meme-laugh-boy. No recordings: clone + AI Bhagwan (synthetic). Queue empty. Lesson: trend keywords (GTA 6) beat generic topics.

## 2026-12-05 (Sat) - NEW RULE from Sagar
- Sagar's rule (5 Dec 2026): NO more videos made on my own, NO clone/AI voice. Only videos from reels Sagar sends (original audio kept), Radha-Krishna duo style. I upload + schedule them. Hourly reminder asks Sagar for a reel. The old daily Run 1 / Run 2 triggers (trig_01GNbWSG1r49eC6ZTYsxTBfQ, trig_01K4AaMMT5yXGHWaQ9HfmJGf) are DISABLED. No earlier video was scheduled (all were already public).
- Uploaded + scheduled for 5 Dec: duo1 "Chat Par Badi Baatein" NnGA4497CuM at 13:30 IST (08:00Z); duo2 "Valentine Day Pe Gift" QZRW0z4sJGY at 20:00 IST (14:30Z). Original reel audio (not synthetic). Thumbnails made from a clean frame (hook card hidden) with 2 big text lines.
- 5 Dec 2026 (Sagar): NEW SLOTS for all future videos: 11:00 IST (05:30Z) and 18:00 IST (12:30Z). Rescheduled: NnGA4497CuM -> 5 Dec 11:00 IST, QZRW0z4sJGY -> 5 Dec 18:00 IST (API videos.update OK).
- 5 Dec 2026: Sagar sent 9 reels ("abhi mat banao, bas save karo, daily banao"). Saved in sagar-private/reels (duo-q01..q09), queue in daily/duo-queue.md. Plan: 2 per day, built the evening before, uploaded for 11:00 and 18:00 IST. 9 reels = about 4.5 days (first build 5 Dec evening for 6 Dec).
- 5 Dec 2026 evening build: q01 -> duo3 "Best Friend Se Shaadi" Lj-MZ-ja74s (64 s, 6 Dec 11:00 IST, category 24, no-text thumbnail T3); q02 -> duo4 "Breakup bike" Yt61YNn0WNA (32 s, 6 Dec 18:00 IST, category 22, Devanagari title, thumbnail T4). Original audio, no clone. Speaker turns: gender classifier + Whisper; q02 checked on 2 fps strips; q01 less sure in 39-58 s (eating/laughing). 7 reels left (q03-q09).

## 6 Dec 2026 (evening build, 20:07 IST trigger)
- Built duo5 (q03 '4 saal ki shaadi', 31 s) and duo6 (q04 'school nahi gaye', 59 s) with original audio. Speakers by voice gender + pitch + Whisper (10-17 s of q03 is crying, no words; q04 12-27 s Whisper garbled, captions kept to clear words). Uncertain: q03 'Theek hai' (24.7 s) assumed wife; q04 26.2 'Haan!' short.
- Uploaded: BqtJlrWS-jY (7 Dec 11:00 IST), FHM-697Amq4 (7 Dec 18:00 IST). Experiments logged. Queue: 5 reels left (q05-q09).

## 7 Dec 2026 (evening build, 20:07 IST trigger)
- Built duo7 (q05 'Ye Ruhi kaun hai', 32 s) and duo8 (q06 'Ladki ki height', 48 s), original audio. q05: crying girl voice is misclassified as male by the gender model, speakers set from frames + Whisper; rant 5-21 s kept as 'Hu hu hu'. q06: Whisper 9-30 s partly garbled, so 29-34 s and a few short boy replies have no caption.
- Uploaded: NQpdabFlgGw (8 Dec 11:00 IST), OZdGesM_dww (8 Dec 18:00 IST). Queue: 3 reels left (q07-q09).

## 8 Dec
Sagar sent q10-q15 and set the NEW WAY (daily/scene-rules.md): scenes/actions follow the reel, old videos not redone. Built duo9 (q10) with new `ghar` scene + fx; uploaded for 9 Dec 11:00 IST.
- 8 Dec evening: q08 built NEW WAY (duo10, new `bazaar` scene) and uploaded for 9 Dec 18:00 IST. q07 (83 s) still being analysed.
- 8 Dec evening: q07 built NEW WAY (duo11, 83 s, ghar) and uploaded for 10 Dec 11:00 IST. Remaining waiting: q09, q11-q15 (6). Next free slot: 10 Dec 18:00 IST.
- 9 Dec evening: q11 built NEW WAY (duo12) and uploaded for 10 Dec 18:00 IST (category 1 test). q09 (62 s) in progress for 11 Dec 11:00 IST.
- 9 Dec evening: q09 built NEW WAY (duo13) and uploaded for 11 Dec 11:00 IST. Waiting: q12, q13, q14, q15 (4). Next free slot: 11 Dec 18:00 IST.

## 10 Dec (late build, daily trigger did not fire)
- q12 -> duo14 (ExBecLKH5TE, 11 Dec 18:00 IST), q13 -> duo15 (OOkiypkmWkk, 12 Dec 11:00 IST). Waiting: q14, q15.
- q13 whisper garbled in 15-18 s, 42-44 s (left uncaptioned); 'andar aao' interjections by gender flips.

## 11 Dec evening build
- q14 -> duo16 (NFHbpSOGO-U, 12 Dec 18:00 IST), q15 -> duo17 (np4yleB6LLY, 13 Dec 11:00 IST). Queue now EMPTY (0 waiting).
- q14 speaker uncertainty: 1.0-1.7 'Haan', 6.6-9.6 lines uncaptioned; 'mummy' lines assigned to boy by pitch (~200-290 Hz). q15: 'Kinder Joy' line by boy, 'Chal!' by girl.

## 13 Dec - LONG day1 "Krishna ji aur Bhookha Bandar" (3D, 8:22)
YouTube SBu3kU7RSbQ, UNLISTED (Sagar will say when to publish). Thumb: crying monkey frame + yellow/white text. Test: story with 3 morals, 5 dance interludes.

- 13 Dec: day1 SCHEDULED by Sagar order for 19:00 IST (13:30Z) today. Kids flag ON, Hindi+English SEO, chapters. Thumb: cow+calf+Krishna with glow text "KRISHNA JI AUR GAAY MAA" (Sagar: every Baby Bobo thumb has a cow; wants glow text kids like).

## 14 Dec - day-2 "Chiku ka Sach" (483 s)
Uploaded UNLISTED (id gGlnFyWLU8A), made-for-kids ON, no schedule. Thumbnail: cow+calf+Krishna, glow text "SACH BOLO! / CHIKU KA SACH".

## 14 Dec (baad me) - Sagar: "IS TYPE KI VIDEO NHI CHALEGA, AB MT BANANA, MAI SOUNGA KYA KARNA H TAB BANANA AUR UPLOAD KRNA". Day-2 PUBLIC kiya (gGlnFyWLU8A).
Daily trigger trig_01PnLRDvjkLPk9u8C2ZLAJiA DISABLED. Ab koi video banana/upload karna nahi jab tak Sagar naya order na de.

## 18 Dec - NEW JOB: daily trend research (no video making)
Sagar: daily research of what goes viral (YouTube + Instagram, small and big creators, Shorts vs Long, triggered/fukra-insaan style) and a daily report with video suggestions; he picks what to make. Channel he names: "The Real Sagar". Built scripts/yt_research.py (YouTube Data API); trigger trig_01FK3qVbL3YeSWKAXFNbU7os daily 08:07 IST. First report: daily/research/2026-12-18.md.

## 19 Dec - research report #2 sent (daily/research/2026-12-19.md). Web search gave no solid Instagram numbers (only general year-end articles).

## 19 Dec - Sagar's rule: every report must show proof (screenshot) of each video mentioned
YouTube blocks this container with a captcha (no real screenshots; never bypass). Built scripts/yt_proof.py: proof card per video (real thumbnail + API stats + exact link) + sheet. Trigger prompt updated. Allowed hosts added to the environment: img.youtube.com (youtube/ytimg/ggpht/instagram hosts already allowed).

## 19 Dec - Sagar: report SHORT + CLEAR, last 15 days only, different creators every day, research all day, report 8 AM
yt_research.py rewritten (collect/report, channel average views, 7-day creator rotation, pool.json). Triggers: collectors 10:13/13:13/16:13/19:13/22:13 IST (silent) + final report 07:40 IST (trig_01FK3qVbL3YeSWKAXFNbU7os). Search quota is ~100 searches/day: 5 collectors x 10 = 50.

## 19 Dec (late) - NICHE CHANGE by Sagar: only FACELESS content Claude can make alone (mystery/history/facts/stories/AI visuals), zero Sagar involvement. Comedy research dropped (old pool kept as pool-comedy-old.json). Query sets in yt_research.py replaced; collectors moved to 14:13/17:13/20:13/23:13/02:13 IST because the YouTube search quota resets at 13:30 IST.

## 20 Dec - Sagar: start making 2 faceless Shorts DAILY (science experiments + psychology), publish public, copy proven format (not content)
Built scripts/short_art.py + make_short.py + short_tts.py (Chatterbox, synthetic ref voices voices/bhagwan-options). Day 1: science-d1 (68 s, YouTube 8jwub-yeEEc, public 20 Dec 18:00 IST) and psych-d1 (74 s, see upload, public 20 Dec 17:00 IST). Daily production trigger trig_01SotCJUTzwoyH5xDixCqdJ6 at 09:03 IST. Notes: Reference/science-psych-style.md. Ideas to improve: longer science Shorts (1:40-3:00 like Vortex/Science Lab), more experiments per video, richer art.

## 20 Dec (production run) - day-2 research of top Shorts (API, last 15 days)
Science (Hindi, category 27): top = "विज्ञान के N हैरान कर देने वाले ... प्रयोग/ट्रिक्स 😱🔥 | Amazing Science Experiments", length 1:47-3:00, views 20-60 lakh, upload 12:00-12:30 UTC (17:30-18:00 IST). Thumbnails: collage of 5-6 experiments, big number + "हैरान कर देने वाले प्रयोग" yellow/white on deep blue, shocked kid, tagline "जादू नहीं ये है विज्ञान!".
Psychology (cat 27 or 22/24): short 37-60 s, title "N ... Psychology Tricks 🧠🔥 #shorts", uploads 12:30 UTC; thumbnail = one big bold word/phrase.
Built day-2: science-d2 (6 new experiments: lava lamp, milk+soap, elephant toothpaste, invisible ink, capillary, dancing raisins) and psych-d2 (6 effects: bystander, Dunning-Kruger, halo, mere exposure, foot-in-the-door, anchoring), new SUBSCRIBE end card ("subscribe" art) + like/comment bait.
- Day-2 uploaded: psych-d2 = PirWVpmRtsk (public 21 Dec 17:00 IST), science-d2 = hTlFcJlvwDM (public 21 Dec 18:00 IST). Both 81-83 s. Day-1 still scheduled for 20 Dec 17:00/18:00 IST.
- Notes: do not use `pgrep -f` in a waiter whose own command line contains the pattern (it waits forever). Run renders in the foreground (background renders die when the shell exits).
- 20 Dec: Sagar fixed upload times: 11:05 IST (psych) and 18:20 IST (science), every day. Rescheduled K9U4Msgnv1g 20 Dec 11:05, 8jwub-yeEEc 20 Dec 18:20, PirWVpmRtsk 21 Dec 11:05, hTlFcJlvwDM 21 Dec 18:20.

## 21 Dec (production run, day-3) - research same pattern as 20 Dec (science top: "विज्ञान के N हैरान..." 1:47-3:00 cat 27; psychology top: 37-60 s). Day-1 public: psych 66 views, science 102 views (first hours). Building science-d3 (7 tricks: paper clip, bottle vortex, yeast balloon, cereal iron, rainbow, ice+salt thread, spoon bell) and psych-d3 (barnum, placebo, serial position, cocktail party, sunk cost). Slots 22 Dec 11:05 / 18:20 IST.
- Day-3 uploaded: psych-d3 = da85XxMWy8M (22 Dec 11:05 IST), science-d3 = -3TvKmvnwjk (22 Dec 18:20 IST). 76 s / 95 s. Day-1 public (66 / 102 views at check).
- 21 Dec: Sagar ordered ENGLISH viral titles (no Hindi). All 6 videos retitled via API; rule 10/11 added.

## 21 Dec (night) - Sagar: only 2 checks a day to save his credit (11 AM and ~6 PM IST)
The 5 research collectors (A-E) are DISABLED. Only two scheduled runs remain: production 11:12 IST (trig_01SotCJUTzwoyH5xDixCqdJ6) and evening check+report 18:07 IST (trig_01FK3qVbL3YeSWKAXFNbU7os: collects all 5 sets, report, proof sheet, our Shorts' views). Upload slots unchanged: 11:05 IST psychology, 18:20 IST science.

## 22 Dec (production run, day-4) - research: top science English title "12 Mind-Blowing Science Experiments That Feel Like MAGIC! 🤯 #shorts" (2:14, cat 27); psychology tops are 22-60 s curiosity Shorts. Our views so far (22 Dec ~11:12 IST): psych-d1 94, sci-d1 326, psych-d2 165, sci-d2 154. Building science-d4 (bag, orange, cabbage, cans, comb, skewer, straw) and psych-d4 (Baader-Meinhof, confirmation bias, decoy, IKEA, reactance). Slots 23 Dec 11:05/18:20 IST.
Day-4 uploaded (scheduled): psych-d4 VbfHtaOAc44 (23 Dec 05:35Z, 72.9 s, "5 Dark Psychology Tricks Used On You Every Day 😈🧠 #shorts"), science-d4 awhKiZv7bIQ (23 Dec 12:50Z, 88.9 s, "7 Mind-Blowing Science Experiments That Feel Like MAGIC! 🤯🔬 #shorts"). New ART: bag, orange, cabbage, cans, comb, skewer, straw, baader, confirm, decoy, ikea, reactance.

## 23 Dec (production run, day-5) - views: psych-d1 97, sci-d1 368, psych-d2 218, sci-d2 280, psych-d3 16, sci-d3 149. Top science Shorts still English "12 Mind-Blowing Science Experiments That Feel Like MAGIC" 2:14 and Hindi list titles 1:50-2:50; psychology tops are name-letter/curiosity Shorts 37-60 s. Building science-d5 (8 tricks: pepper, droplens, rubber egg, coin hop, hot/cold, oobleck, cup phone, vortex) and psych-d5 (Pygmalion, Von Restorff, framing, Streisand, curse of knowledge). Slots 24 Dec 11:05/18:20 IST.
Day-5 uploaded (scheduled): psych-d5 BA_zDZEZ9kQ (24 Dec 05:35Z, 68.9 s, "5 Psychology Effects That Secretly Control Your Mind 🧠😱 #shorts"), science-d5 1mTsHbQIx8w (24 Dec 12:50Z, 91.7 s, "8 Crazy Science Tricks That Look Like Real Magic 🤯🔬 #shorts"). New ART: pepper, droplens, rubberegg, coinhop, hotcold, oobleck, cupphone, pygmalion, restorff, framing, streisand, curse.

## 24 Dec (production run, day-6) - views: psych-d1 101, sci-d1 374, psych-d2 222, sci-d2 319, psych-d3 23, sci-d3 181, psych-d4 8, sci-d4 68, psych-d5 0. Building science-d6 (Cartesian diver, bent pencil, soap boat, newspaper+ruler, vanishing coin, Newton disc, fan ball, ball stack) and psych-d6 (endowment, loss aversion, paradox of choice, Hawthorne, Mandela). Slots 25 Dec 11:05/18:20 IST.
Day-6 uploaded (scheduled): psych-d6 dIV3m3FsnIM (25 Dec 05:35Z, 65.6 s, "5 Weird Psychology Facts That Are Actually True 🤯🧠 #shorts"), science-d6 ieIbLb2T4QM (25 Dec 12:50Z, 99.9 s, "8 Mind-Blowing Science Experiments You Must Try Today 😱🔬 #shorts"). New ART: diver, bentpencil, soapboat, newsruler, vanishcoin, newtondisc, fanball, ballstack, endow, lossav, choice, hawthorne, mandela.

## 25 Dec (production run, day-7) - views: psych-d1 101, sci-d1 375, psych-d2 224, sci-d2 319, psych-d3 23, sci-d3 191, psych-d4 13, sci-d4 110, psych-d5 7, sci-d5 70, psych-d6 0. Building science-d7 (rain jar, lemon battery, ruler pitch, egg spin, pinhole, balloon rocket, rice lift, coin funnel) and psych-d7 (FAE, self-serving, contrast, illusory truth, optimism, spacing). Slots 26 Dec 11:05/18:20 IST.
Day-7 uploaded (scheduled): psych-d7 otah_GG79ks (26 Dec 05:35Z, 74.1 s, "6 Psychology Facts That Prove Your Brain Lies To You 🧠😱 #shorts"), science-d7 IWEupr8XHLg (26 Dec 12:50Z, 96.5 s, "8 Amazing Science Experiments With Everyday Things 🤯🔬 #shorts"). New ART: rainjar, lemonbat, rulerpitch, spinegg, pinhole, balrocket, ricelift, coinfunnel, fae, selfserv, contrast, illusory, optimism, spacing.

## 26 Dec (production run, day-8) - views: psych-d1 102, sci-d1 375, psych-d2 224, sci-d2 319, psych-d3 23, sci-d3 195, psych-d4 14, sci-d4 130, psych-d5 10, sci-d5 94, psych-d6 26, sci-d6 73, psych-d7 0. Building science-d8 (warm balloon, paper race, book+paper, three-hole bottle, singing glass, fork balance, needle compass, parachute) and psych-d8 (bandwagon, availability, gambler's fallacy, planning fallacy, hedonic adaptation). Slots 27 Dec 11:05/18:20 IST.
Day-8 uploaded (scheduled): psych-d8 DrS01YW5yNU (27 Dec 05:35Z, 68.2 s, "5 Mind Traps Your Brain Falls For Every Single Day 🧠😱 #shorts"), science-d8 x9WohWO3Pnk (27 Dec 12:50Z, 95.2 s, "8 Mind-Blowing Science Tricks Anyone Can Do At Home 🤯🔬 #shorts"). New ART: warmballoon, papers, galileo, holes, singglass, forkbal, floatneedle, parachute, bandwagon, availability, gambler, planning, hedonic. NOTE: in SVG art use svgOrigin (not transformOrigin) when scaling/rotating a <g>, otherwise the group jumps off-canvas (fixed in day-8 art; older arts may have the same issue).

## 27 Dec (production run, day-9) - views: psych-d1 102, sci-d1 375, psych-d2 224, sci-d2 319, psych-d3 23, sci-d3 195, psych-d4 14, sci-d4 129, psych-d5 10, sci-d5 101, psych-d6 29, sci-d6 113, psych-d7 5, sci-d7 80, psych-d8 0 (just public). Building psych-d9 (social loafing, hindsight, illusion of control, pareidolia, rosy retrospection) and science-d9 (bernoulli papers, ice race, hanger, butter, moon phases, celery, coin flick, air weight); slots 28 Dec 05:35Z / 12:50Z.
Day-9 uploaded (scheduled): psych-d9 ZpcKNFkbIOA (28 Dec 05:35Z, 62.2 s, "5 Secret Mind Tricks Your Brain Plays On You 🧠🤯 #shorts"), science-d9 J5IjhUGWLI0 (28 Dec 12:50Z, 90.5 s, "8 Easy Science Experiments That Look Like Magic 🤯🔬 #shorts"). New ART: bern, icewrap, hanger, butter, moonph, celery, cardflick, airweight, loafing, hindsight, control, pareid, rosy. Note: science-d9 is shorter than d8 (90 s vs 95 s); hanger art looks odd, improve. TTS must run with .venv-tts/bin/python.

## 28 Dec (production run, day-10) - views: psych-d1 103, sci-d1 378, psych-d2 224, sci-d2 319, psych-d3 23, sci-d3 195, psych-d4 14, sci-d4 129, psych-d5 10, sci-d5 102, psych-d6 29, sci-d6 124, psych-d7 8, sci-d7 115, psych-d8 13, sci-d8 34, psych-d9 0 (just public). Building psych-d10 (cognitive dissonance, negativity bias, ostrich, overjustification, fresh start) and science-d10 (9 experiments: air-sealed glass, paper bridge, rubber band guitar, egg arch, tablecloth, double cone, sugar dissolve, rubber heat, sundial); slots 29 Dec 05:35Z / 12:50Z.
Day-10 uploaded (scheduled): psych-d10 R1JCqUUEfns (29 Dec 05:35Z, 70.1 s, "5 Psychology Effects That Will Change How You Think 🧠😱 #shorts"), science-d10 EbZVLkZvEkc (29 Dec 12:50Z, 99.5 s, 9 experiments, "9 Crazy Science Experiments You Can Try At Home 😱🔬 #shorts"). New ART: airseal, bridge, rbguitar, eggarch, tablecloth, doublecone, sugar, rbheat, sundial, dissonance, negbias, ostrich, overjust, freshstart. Science now 9 experiments (longer). Todo: old hanger art looks odd; sundial shadow barely visible.

## 29 Dec - NEW PLAN (Sagar's order): crop his long horror videos (second channel CREEPY CROW) into Shorts parts, 2 per day, 14:30 IST (09:00Z) and 17:00 IST (11:30Z), upload on @Sagarkekrishna. Faceless science/psych production + research triggers DISABLED. Source files: GitHub Release `videos` in PRIVATE repo sagar-private (7 mp4: 99.1.99.1.3, 99.11.12.13.Hindi.Horror.Story, 99.Part.1.to.10.Horror.Story.in.Hindi, default, video.5, video.6, video.7); download with `gh api -H "Accept: application/octet-stream" repos/1sagargamer-web/sagar-private/releases/assets/<id>` into /home/user/work/raw (never into the public repo). Layout: 1080x1920, blurred bg, source crop 1536x864 (x192,y150) scaled to 1080x608 at y656, horror title overlay (Chrome PNG), PART n badge, bottom "SUBSCRIBE" + "Credit: CREEPY CROW"; description must credit CREEPY CROW (second channel). Whisper medium at /home/user/work/whisper-medium (use numpy array input). Demo: default.mp4 part 1 (0-112 s) uploaded m2Ct-bl4yOo, scheduled 30 Dec 09:00Z.
RULES from Sagar (29 Dec) for the Creepy Crow Shorts: NO credit text on the video itself, credit ONLY in the description ("Credit: CREEPY CROW (मेरा दूसरा चैनल)" + ask to subscribe there). In the LAST ~10 s of every Part show "PART N+1 चाहिए? कमेंट में लिखो PART N+1 + SUBSCRIBE". Demo corrected: old m2Ct-bl4yOo deleted, new bQjYCIu_N-E (v4, 112 s) scheduled 30 Dec 09:00Z. Overlay files in /home/user/work/cc (ov.html normal, ov2.html end card).
29 Dec (run 04:52Z): Parts 5-9 cut from c.mp4 and scheduled (31 Dec x2, 1 Jan x2, 2 Jan 08:30Z). Need 2 days ahead always: next run should schedule 2 Jan 11:30Z and 3 Jan from b.mp4 (Part 10+). See STATE.md.
30 Dec (run 04:52Z): Parts 10-13 cut from b.mp4 and scheduled (2 Jan 11:30Z, 3 Jan x2, 4 Jan 08:30Z). Part 1 public (0 views after ~20 h), Part 2 public (3 views). Next: Part 14 at 2027-01-04T11:30Z from v5/v6/v7 (find story order).
31 Dec (run 04:52Z): Parts 14-18 cut from v5.mp4 (video.5) and scheduled (4 Jan 11:30Z, 5 Jan x2, 6 Jan x2). Order b -> v5 -> v6 -> v7. Next: Part 19 at 2027-01-07T08:30Z from v6.
1 Jan 2027 (run 04:52Z): Parts 19-23 cut from v6.mp4 and scheduled (7 Jan x2, 8 Jan x2, 9 Jan 08:30Z). Next: Part 24 at 2027-01-09T11:30Z from v7 (finale).
2 Jan 2027 (run 04:52Z): Parts 24-30 cut from v7.mp4 (finale) and scheduled through 12 Jan 11:30Z; creepy_part.py got --final (Season 2 end card). Main story finished; a.mp4 prequel is the only unused source. Asked Sagar for next videos.
