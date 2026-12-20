# Daily log: Uth Ja Sagar (newest at the bottom)

Already made (do not repeat these topics):
- Ep01 "Sabr Rakho": bamboo ki kahani, v1 (not uploaded; first test video)

## 2026-11-24
- Setup day. Decisions by Sagar: 2 videos/day, public at 19:00 and 21:30 IST, research 08:30, build 12:10 (cutoff),
  Instagram package every day. YouTube channel not created yet; login + schedule pending.

## 2026-11-25
- Channel created: Uth Ja Sagar, handle @uthjasagar, channel id UCiqYieQjg26EG7NbJTw7XlQ, Google account utajasagar@gmail.com.
- Login done (device-code); token saved ONLY in sagar-private/secrets/youtube-uth-ja-sagar.json. channels?mine=true shows the right channel.
- Test upload (private, synthetic): Ep01 "Sabr Rakho" video id ffV5lAgZKME. Stays private (test).
- Custom thumbnail: 403 forbidden (channel not phone-verified yet). Sagar must verify at youtube.com/verify. scripts/make_thumb_story.py ready.
- API did not echo containsSyntheticMedia (same as the first channel): check the label once in YouTube Studio.
- Scheduled tasks created: Run 1 daily 08:30 IST (trig_01UUPAtWhoKXKv9oHu51ZtC5), Run 2 daily 12:10 IST (trig_01VDwNc8tpmaTnbVD1ddD7Kq). First channel runs at 07:27 and 11:33 (gap >= 37 min).
- Phone verified by Sagar; custom thumbnail upload tested OK on ffV5lAgZKME (50 units).

## 2026-11-25 (later)
- Sagar changed the public times to 08:00 and 18:00 IST. Run 2 (12:10) uploads B for today 18:00 and A for tomorrow 08:00. First 08:00 video: 2026-11-27 (first Run 2 is 2026-11-26).

- Channel settings set via API (2026-11-25): description, keywords, country IN, language hi, banner (assets/brand/banner.jpg). Profile picture cannot be set by API: Sagar sets assets/brand/avatar.jpg by hand. Rules added: suspense hook + question thumbnail (my-style.md).

## 2026-11-26
- Run 1 done (08:30 IST). Trends (YouTube India): shaadi season vlogs, purana ghar, Panchayat S5, GTA 6, Avengers. Category 27 (education) has no trending chart in India (404).
- Video B (today 18:00): Ep03 "Last Bench Wala" (evergreen, late bloomer). Video A (tomorrow 08:00): Ep02 "Aunty Ka Sawal" (shaadi season). Pictures generated; waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST). No recordings arrived, so both videos used the clone (option A) and are marked synthetic (`--synthetic`).
- Ep03 "Last Bench Wala" (video B): YouTube id T_etu-tH-3w, scheduled today 18:00 IST (12:30Z), 46.0 s, -14.0 LUFS. Title "Last Bench Wala 🥹 Emotional Story" (33 chars).
- Ep02 "Aunty Ka Sawal" (video A): YouTube id AQ7IxqJPdBw, scheduled tomorrow 27 Nov 08:00 IST (02:30Z), 45.1 s, -14.1 LUFS.
- Thumbnails (question style) uploaded OK on both. Title research (49 Shorts, niche motivation/story): top-20 visible title median 58 chars/12 words, 3 hashtags, 2 emoji; we kept titles at 33 chars (Sagar's short-title rule).
- Quota estimate today: this channel 2 x 1,650 = 3,300 + title research 200; first channel 3,300 => about 6,800 / 10,000. Uploads today: 2 here + 2 first channel = 4 (limit 6).
- Check tomorrow morning: did Ep03 become public at 18:00 and Ep02 at 08:00 by themselves? Also check the synthetic label in Studio (API does not echo it).

## 2026-11-27
- Yesterday check: Ep03 (T_etu-tH-3w) and Ep02 (AQ7IxqJPdBw) both became public by themselves at their slots. Views so far 1 and 0 (new channel).
- Run 1 done (08:30 IST). Trends: shaadi season vlogs, ghar ko alvida, Panchayat S5, GTA 6, Avengers, comedy shorts.
- Video B (today 18:00): Ep04 "Maa Ki Parchi" (ghar chhodna, trend). Video A (tomorrow 08:00): Ep05 "Tulna Ka Rule" (comparison). Pictures being generated; waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST). No recordings arrived, so both videos used the clone (option A), marked synthetic.
- Ep04 "Maa Ki Parchi" (video B): YouTube id sVh7yCpM-Ts, scheduled today 18:00 IST (12:30Z), 43.2 s, -14.0 LUFS.
- Ep05 "Tulna Ka Rule" (video A): YouTube id zLrrCH9ZgrA, scheduled tomorrow 28 Nov 08:00 IST (02:30Z), 45.4 s, -14.1 LUFS.
- Question thumbnails uploaded OK on both. Title research (50 Shorts): top-20 median 55 chars/10 words, 2 hashtags, 2 emoji; our titles stay at ~33 chars.
- Quota estimate today: 2 x 1,650 = 3,300 + research 200 here; first channel 3,300 => about 6,800 / 10,000. Uploads today: 4 (limit 6).
- Check tomorrow: did Ep04 become public at 18:00 and Ep05 at 08:00? Look at views/likes/comments of all Uth Ja Sagar videos.
- Thumbnail fix (27 Nov, Sagar: thumbnails must be clickbait and on every video): the tall 1080x1920 thumbnails were cropped by YouTube (it also makes a 9:16 shortsAspectRatio 405x720 from the centre). New centre layout 1280x720 (make_thumb_story.py), set on Ep02/03/04/05 (API returned maxres 1280x720 + shortsAspectRatio 405x720). Could not download them back from ytimg (blocked), so not seen on YouTube itself. yt_upload.py got --require-thumb; runbook says never upload without thumbnail.

## 2026-11-28
- Check: Ep02 1 view, Ep03 1, Ep04 1, Ep05 0; channel total 2 views, 0 subscribers, 4 videos (all 4 public). Analytics (impressions) not readable: token has no yt-analytics scope.
- Run 1 done (08:30 IST). Trends: Daddy Cool (SRK), Avengers, comedy/nostalgia shorts, Mummy ki galti.
- Video B (today 18:00): Ep06 "Papa Ki Cycle". Video A (tomorrow 08:00): Ep07 "Reject Mail". Pictures generating; waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST, 28 Nov). No recordings, clone (option A), synthetic.
- Ep06 "Papa Ki Cycle" (video B): YouTube id BNuHV322Emw, scheduled today 18:00 IST (12:30Z), 40.1 s, -14.1 LUFS.
- Ep07 "Reject Mail" (video A): YouTube id THTr1VS3EVs, scheduled tomorrow 29 Nov 08:00 IST (02:30Z), 42.3 s, -14.1 LUFS.
- PROBLEM: thumbnails.set returned 429 uploadRateLimitExceeded ("too many thumbnails recently") for both, caused by my 8 test uploads on 27 Nov (4 x 2). Videos are uploaded and scheduled WITHOUT thumbnail. Thumbnails ready: assets/brand/thumbs/ep06.jpg, ep07.jpg. Retry with scripts/yt_set_thumb.py. LESSON: never re-upload thumbnails for testing; set each thumbnail once.
- Rule (Sagar): never publish without thumbnail. If Ep06 still has no thumbnail close to 18:00 IST, move its publishAt to tomorrow 18:00 IST (12:30Z on 29 Nov) instead of publishing without one.
- Thumbnail retry OK at 13:40 IST (28 Nov): Ep06 BNuHV322Emw and Ep07 THTr1VS3EVs both have their thumbnail now (YouTube returned shortsAspectRatio too). Rate limit had cleared within about 6 hours. Ep06 keeps its 18:00 IST slot.

## 2026-11-29
- Check: 6 videos public, channel total 8 views, 0 subscribers. Ep06 "Papa Ki Cycle" 5 views (best, first one with custom thumbnail set before going public), others 0-1. Tiny numbers, no conclusions yet.
- Run 1 done (08:30 IST). Trends unchanged (Daddy Cool, GTA 6, Avengers, family comedy shorts).
- Video B (today 18:00): Ep08 "Sunday Shaam Ghabrahat". Video A (tomorrow Mon 08:00): Ep09 "Topper Ka Raaz". Waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST, 29 Nov). No recordings, clone (option A), synthetic.
- Ep08 "Sunday Shaam Ka Dar" (video B): YouTube id tToW0aKKRDY, scheduled today 18:00 IST (12:30Z), 43.8 s, -14.1 LUFS, thumbnail ok at upload.
- Ep09 "Topper Ka Raaz" (video A): YouTube id lGAIIISou4k, scheduled tomorrow Mon 30 Nov 08:00 IST (02:30Z), 42.6 s, -14.1 LUFS, thumbnail ok at upload.
- Thumbnails were set once each (no re-uploads): no rate-limit problem this time. Title-heading of Ep08 shortened ("Sunday Ghabrahat") because the longer one wrapped to two lines.
- Quota estimate today: 2 x 1,650 = 3,300 + research 200 here; first channel 3,300 => about 6,800 / 10,000. Uploads today: 4 (limit 6).

## 2026-11-30
- Check: 8 videos public, channel total 16 views, 0 subscribers. Ep06 Papa Ki Cycle 15 views (outlier), Ep02 3, Ep07 2, rest 0-1. One outlier only: no conclusion.
- Run 1 done (08:30 IST). Trends: Daddy Cool, GTA 6, family comedy ("Typical Indian Papa on Sunday").
- Video B (today 18:00): Ep10 "Dadi Ka Message". Video A (tomorrow Tue 08:00): Ep11 "Chhota Shehar Bada Sapna". Waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST, 30 Nov). No recordings, clone (option A), synthetic.
- Ep10 "Dadi Ka Message" (video B): YouTube id 9_g3kAxpXxw, scheduled today 18:00 IST (12:30Z), 45.8 s, -14.0 LUFS, thumbnail ok at upload.
- Ep11 "Chhota Shehar" (video A): YouTube id LpjIu_5kTvU, scheduled tomorrow Tue 1 Dec 08:00 IST (02:30Z), 41.8 s, -14.1 LUFS, thumbnail ok at upload.
- Lesson: the on-video heading must stay short (<= ~18 characters incl. emoji) or it wraps and the emoji lands alone on line 2 (happened to Ep08 and Ep11, fixed by shortening and re-rendering). Ep11 had European-looking pictures at first; add "Indian" cues (auto-rickshaw, Indian houses) to prompts for Indian settings.
- Quota estimate today: 2 x 1,650 = 3,300 + research 200 here; first channel 3,300 => about 6,800 / 10,000. Uploads today: 4 (limit 6).

## 2026-12-01
- Check: 10 videos public, channel total 27 views, 0 subscribers. Ep06 Papa Ki Cycle 24 views (outlier, +9 in one day), Ep02/Ep07/Ep09 3 each, others 0-1. Family-theme is not enough on its own (Maa Ki Parchi 1, Dadi Ka Message 0).
- Run 1 done (08:30 IST). Trends: Daddy Cool, GTA 6, family comedy (Typical Indian Papa on Sunday).
- Video B (today 18:00): Ep12 "Papa Ka Note" (experiment: another father story). Video A (tomorrow Wed 08:00): Ep13 "Phone Ka Rang" (concrete curiosity hook). Waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST start, finished about 14:45 IST because of a build hang, 1 Dec). No recordings, clone (option A), synthetic.
- Ep12 "Papa Ka Note" (video B): YouTube id 1iUR54rkJF0, scheduled today 18:00 IST (12:30Z), 44.2 s, -14.1 LUFS, thumbnail ok at upload.
- Ep13 "Phone Ka Rang" (video A): YouTube id pEtE16UPfQ0, scheduled tomorrow Wed 2 Dec 08:00 IST (02:30Z), 41.3 s, -14.0 LUFS, thumbnail ok at upload.
- INCIDENT: the clone cleaning step (one long ffmpeg chain: silenceremove + areverse + loudnorm) hung forever on one clone file (Ep13 line 2); each stage alone was fine. It blocked the build for ~1.5 h. Fix in make_story.py: clean() now runs two separate ffmpeg steps with a timeout and stdin closed (-nostdin / stdin=DEVNULL). If a run is ever slow: look at `ps -ef | grep ffmpeg` for a stuck ffmpeg before waiting.
- Quota estimate today: 2 x 1,650 = 3,300 + research 0 here (skipped); first channel 3,300 => about 6,600 / 10,000. Uploads today: 4 (limit 6).

## 2026-12-02
- Check: 12 videos public, channel total 38 views, 0 subscribers, 0 likes, 0 comments. Ep06 Papa Ki Cycle 27 views (71% of all), Ep09 4, Ep07 3, Ep02 3, rest 0-1. No restrictions on videos (status/processing fine).
- containsSyntheticMedia: videos.update accepts it (response shows true) but reads back None; cannot be verified via API. Sagar should confirm the "altered content" label in YouTube Studio.
- Run 1 done (08:30 IST). Video B (today 18:00): Ep14 "Bhaiya Ki Scooter". Video A (tomorrow Thu 08:00): Ep15 "Band Lifafa". Waiting for recordings until 12:10 IST.
- Honest assessment sent to Sagar: 8 days, 12 videos, 38 views, 0 subs. Options proposed (pause or fewer videos, real voice, analytics scope).
- Run 2 done (12:10 IST start, 2 Dec). No recordings, clone (option A), synthetic (flag sent; API cannot read it back).
- Ep14 "Bhaiya Ki Scooter" (video B): YouTube id tybIZO9Cmsk, scheduled today 18:00 IST (12:30Z), 43.0 s, -14.1 LUFS, thumbnail ok at upload.
- Ep15 "Band Lifafa" (video A): YouTube id Svo37m1fcyQ, scheduled tomorrow Thu 3 Dec 08:00 IST (02:30Z), 42.8 s, -14.2 LUFS, thumbnail ok at upload.
- Build took 24 min (no hang after the make_story.py clean() fix). Title research skipped today.
- Quota estimate today: 2 x 1,650 = 3,300 here; first channel 3,300 => about 6,600 / 10,000. Uploads today: 4 (limit 6).

## 2026-12-03
- Check: 14 videos public, channel total 40 views, 0 subscribers, 0 likes, 0 comments. Ep06 Papa Ki Cycle 30 views; the last 6 videos (Ep10-Ep15) have 0 views each. No answer from Sagar in 2 days to the analytics/real-voice/fewer-videos questions; no recording since 18 Nov.
- Run 1 done (08:30 IST). Video B (today 18:00): Ep16 "Mummy Ka Khana". Video A (tomorrow Fri 08:00): Ep17 "Ek Galti Ka Fal". Waiting for recordings until 12:10 IST.
- Recommendation to Sagar: pause or cut to 1 video/day until he checks Analytics and sends real recordings (saves his credits).
- Run 2 done (12:10 IST start, 3 Dec). No recordings, clone (option A), synthetic flag sent.
- Ep16 "Mummy Ka Khana" (video B): YouTube id mj3zbxgaFBc, scheduled today 18:00 IST (12:30Z), 45.9 s, -14.0 LUFS, thumbnail ok at upload.
- Ep17 "Ek Galti Ka Fal" (video A): YouTube id K3ojFw_cBK0, scheduled tomorrow Fri 4 Dec 08:00 IST (02:30Z), 43.5 s, -14.1 LUFS, thumbnail ok at upload.
- Quota estimate today: 2 x 1,650 = 3,300 here; first channel 3,300 => about 6,600 / 10,000. Uploads today: 4 (limit 6). Sagar has not answered the pause/analytics/real-voice questions yet; Run 1 and Run 2 keep running until he says "rok do".

## 2026-12-04
- Check: 16 videos public, channel total 45 views, 0 subscribers. Ep06 30 views; Ep09 4; Ep12 4; rest 0-3. Sagar has not answered for 3 days; tasks keep running as announced ("rok do" pauses them).
- Run 1 done (08:30 IST). Video B (today 18:00): Ep18 "Purana Dost". Video A (tomorrow Sat 08:00): Ep19 "Fail Ki Mithai". Waiting for recordings until 12:10 IST.
- Run 2 done (12:10 IST start, 4 Dec). No recordings, clone (option A), synthetic flag sent.
- Ep18 "Purana Dost" (video B): YouTube id wlSkfQfHHY8, scheduled today 18:00 IST (12:30Z), 43.9 s, -14.1 LUFS, thumbnail ok at upload.
- Ep19 "Fail Ki Mithai" (video A): YouTube id NYJ_bHEoaT8, scheduled tomorrow Sat 5 Dec 08:00 IST (02:30Z), 38.9 s, -14.1 LUFS, thumbnail ok at upload.
- Quota estimate today: 2 x 1,650 = 3,300 here; first channel 3,300 => about 6,600 / 10,000. Uploads today: 4 (limit 6). Sagar still silent (4 days); tasks continue until he writes "rok do".

## 2026-12-04 (later): viral research (Sagar asked: find what goes viral, copy the FORMAT, experiment daily across categories)
- Tool: scripts/yt_viral_research.py (public data only, ~1,250 quota units per run, once a day). Data saved in channels/uth-ja-sagar/research/2026-12-04.json (148 Shorts <= 90 s, India, last 30 days, 12 queries).
- Findings: winners from SMALL channels (2K-20K subs) with 2-10M views are mostly ANIMATED STORIES: animal moral stories ("Baatooni Kachua / Bolne Se Pehle Socho! | Moral Story in Hindi" 3.0M from a 2K-sub channel; "Lalchi Kutte Ki Kahani" 1.4M; "Barahsinga Ki Kahani" 4.9M), cartoon horror ("True Horror Story | bhoot wala cartoon" 2-4M each from 4-9K-sub channels), 3D cartoon moral ("Sunehri Patang Ka Raaz" 9.8M from 16K), relatable family ("Reality of Working Mothers" 8.0M from 12K), history/mystery facts ("Mehrangarh Fort Mystery" 9.5M from 20K). Quote-style "life lesson / gyan" and psychology facts have low medians (62K, 173K, 3K).
- Best categories by median views: moral story 2.8M, emotional story 2.65M, kahani animation 2.1M, interesting facts 2.0M, history story 1.15M, motivational story 1.3M, Krishna 0.8M, success story 0.67M, life lesson 0.06M, gyan 0.003M.
- Format patterns (top 37): length median 51 s (41-67), visible title median 51 chars / 10 words, 1 emoji (😱 😳 very common), 2 hashtags in title, NO question marks, topic/character first ("<Character> Ki Kahani 🐢 | <moral> | Moral Story in Hindi"), description long (median 986 chars) with hashtags in 33/37, tags few (median 3). Our videos: 40 s, ~35 char titles, 300-char descriptions.
- Limits: thumbnails of other videos cannot be downloaded (ytimg blocked); impressions/CTR of OUR channel need the analytics scope (not granted yet).

## 2026-12-05 Run 1
- Kal ke numbers: Ep02-Ep19 emotional-human median 0.2 views/day, motivation-quote 0.1 (n=8 / n=4). Best: Ep17 7.8/day, Ep06 4.5/day. Still nothing useful from these two categories.
- Research (159 Shorts, 12 queries): winners again = animated animal moral stories, cartoon horror, mystery/history facts (Mehrangarh, empty village). Quote videos weak.
- Today's experiment: Ep20 `moral-animal` (Sher aur Khargosh, own retelling of the Panchatantra hare-and-lion tale, 56 s) + Ep21 `facts-mystery` (Kuldhara, 47 s). Facts verified by WebSearch: about 18 km from Jaisalmer, Paliwal Brahmins, abandoned about 200 years ago, reasons unproven (minister legend = no proof, water shortage, earthquake). Script says clearly which parts are legend.
- Pictures checked; Ep20 re-rolled 4 pictures and cut one line (61 s -> 56 s).

## 2026-12-05 Run 2
- No new recordings from Sagar: both videos use the clone (option A), uploaded with the synthetic label.
- Ep20 moral-animal "Sher Aur Khargosh Ki Kahani": 56.4 s, -14.1 LUFS, id 469e8jDI6hw, public 5 Dec 18:00 IST (12:30Z), thumbnail ok.
- Ep21 facts-mystery "Khaali Gaon Ka Raaz" (Kuldhara): 47.5 s, -14.0 LUFS, id Mbz9-jGooKg, public 6 Dec 08:00 IST (02:30Z), thumbnail ok.
- Incident: first Ep20 render was cancelled when the parallel shell exited; re-rendered in foreground.
- Quota estimate: research ~1,250 + 2 uploads x 1,650 = ~4,550 units (this channel); first channel runs separately.

## 2026-12-06 Run 1
- Kal ke numbers: Ep20/Ep21 public but 0 views (stats can lag); older: emotional-human n=10 median 0.2 views/day, motivation-quote n=4 median 0.1. Honest: nothing is working yet; too early for moral-animal and facts-mystery (n=1 each).
- Research (145 Shorts): same picture again. Top small-channel hits: horror cartoon (11.5M, 6.8M), Mehrangarh mystery 9.8M, stag-reflection animal story 5.4M, relatable-family median very low (3K), krishna median 265K.
- Today: Ep22 `light-horror` "Raat 2 Baje Kaun Tha?" (suspense only, ends with a puppy at the door, 47 s) + Ep23 `krishna-kahani` "Sudama Ki Dosti" (Sudama and Krishna, respectful, 48 s). Light-horror used now: next one not before 13 Dec.
- Ep23 pictures: Krishna look is not always consistent (SDXL), re-rolled twice; kept the better set.

## 2026-12-06 Run 2
- No new recordings: both videos use the clone (option A), uploaded with the synthetic label.
- Ep22 light-horror "Raat 2 Baje Kaun Tha": 47.1 s, -14.1 LUFS, id CdJmOqIlzIM, public 6 Dec 18:00 IST (12:30Z), thumbnail ok.
- Ep23 krishna-kahani "Sudama Ki Dosti": 47.9 s, -14.0 LUFS, id V2Q2gCqylbo, public 7 Dec 08:00 IST (02:30Z), thumbnail ok.
- Ep22 pictures are cozy rather than scary (SDXL), the suspense lives in the words. Light-horror used on 6 Dec: next not before 13 Dec.
- Quota estimate: research ~1,250 + 2 uploads x 1,650 = ~4,550 units (this channel).

## 2026-12-07 Run 1
- Kal ke numbers (views): Ep21 facts-mystery 9 (8.8/day, best of the new ones), Ep16 emotional 19 (5.3/day), Ep20 moral-animal 0, Ep22 light-horror 0, Ep23 krishna 0 (public only hours). Categories older than 3 days: emotional-human n=11 median 0.3/day, motivation-quote n=5 median 0.3/day. Still very weak; n=1 per new category, no conclusion.
- Research (150 Shorts): same as before; Mehrangarh fort mystery video 10M from a 21K channel, stag-reflection animal story 5.7M, relatable-family median 2K (weak), krishna median 621K.
- Today: second sample for the two categories that had 1 video each: Ep24 `moral-animal` "Pyaasa Kauwa Aur Ghada" (Aesop crow and pitcher, own words, 43 s) + Ep25 `facts-mystery` "Mehrangarh Itna Ooncha?" (47 s -> 55 s after one line was cut to fit). Facts verified by WebSearch: Rao Jodha founded Jodhpur and the fort on 12 May 1459 (some sources 1460), hill about 122 m (400 ft), Fateh Pol marks a victory over the Mughals (Ajit Singh, 1707); gate count differs between sources, so the script says "kai darwaze"; "ऊँचाई = defence" is worded as "maana jaata hai".
- Pictures are generic fort drawings, not an exact copy of Mehrangarh. Ep24: two crow pictures re-rolled (toucan-like beak).

## 2026-12-07 Run 2
- No new recordings: both videos use the clone (option A), synthetic label.
- Ep25 facts-mystery "Mehrangarh Ka Raaz": 55.2 s, -14.0 LUFS, id a4i2GvYClmY, public 7 Dec 18:00 IST (12:30Z). Thumbnail 403 right after upload (transient), second try with yt_set_thumb.py: ok (shorts version yes).
- Ep24 moral-animal "Pyaasa Kauwa Aur Ghada": 43.3 s, -14.1 LUFS, id FPXZmEiECU0, public 8 Dec 08:00 IST (02:30Z), thumbnail ok.
- Fix: both headings wrapped to 2 lines (emoji alone on line 2); shortened to "Kauwa Aur Ghada" / "Qila Itna Ooncha?" and re-rendered. Lesson: keep heading <= ~17 chars of wide letters.
- Quota estimate: research ~1,250 + 2 uploads x 1,650 + 1 thumbnail retry 50 = ~4,600 units (this channel).

## 2026-12-08 Run 1
- Kal ke numbers (views): Ep25 facts-mystery 13 in < 1 day (21.5/day, best of all), Ep21 facts-mystery 14 (6.9/day), Ep16 emotional 26 (5.6/day). Moral-animal Ep20/Ep24, light-horror Ep22, krishna Ep23 all 0. Categories older than 3 days: emotional-human n=13 median 0.3/day, motivation-quote n=5 median 0.3/day.
- First signal: facts-mystery is the only new category with views (2 videos; need a 3rd and 72 h before calling it a winner). Others have 0 views, possibly no impressions at all (needs Studio screenshot).
- Research (150 Shorts): same as before; interesting-facts median 3.3M, moral story 3.7M (n=2), relatable-family median 2K.
- Today: Ep26 `facts-mystery` "Hawa Mahal 953 Khidki?" (3rd sample, 49 s) + Ep27 `relatable-family` "Papa Ki Raat Ki Light" (43 s, first try of this category). Hawa Mahal facts verified by WebSearch: built 1799 by Maharaja Sawai Pratap Singh, designed by Lal Chand Ustad, 953 jharokhas, purpose = royal women could watch street life under purdah (worded "kaha jaata hai"), airflow/cooling.
- Ep27 pictures: 4 re-rolled for consistency; father/son look still varies a bit.

## 2026-12-08 Run 2
- Ep28 "Lift Mein Extra Button" (horror-niyam, NEW format, 50.7 s, -14.1 LUFS): 9Bx6kDlgfj0, public 18:00 IST today.
- Ep26 "Hawa Mahal 953 Khidki" (facts-mystery, 48.8 s): ZeN5cDvdhfA, public 08:00 IST 9 Dec.
- Ep27 "Papa Ki Raat Ki Light": built, NOT rendered/uploaded (spare for a later slot).
- Quota est: 2 uploads+2 thumbs ~3,300 + research. Voice (clone) and drone music only measured, not heard.

## 2026-12-09 Run 1 + Run 2 (done together in the morning, horror-only rule)
- Numbers: Ep28 horror-niyam 423 views in a few hours (~700/day), far above every other category (best other 8.7/day). Ep26 Hawa Mahal public 08:00 today.
- Research: no new pattern; same.
- Ep29 "Hostel Mein 3 Baje Khatkhata" (52.5 s, -14.1 LUFS): 0pONCdaduhk, public 9 Dec 18:00 IST. Ep30 "Train Mein Koi Hai?" (47.8 s, -14.0 LUFS): 7MbEmEAUyKQ, public 10 Dec 08:00 IST. Thumbnails ok, clone voice, synthetic label.
- Run 2 (12:10 IST) found work already done; only recordings, if any arrive, could replace the clone.
- Quota est: research ~1,250 + 2 x 1,650 = ~4,550.
- Not heard: clone voice and drone music only measured.

## 2026-12-10 Run 1 + Run 2 (done together in the morning)
- Numbers: Ep29 hostel 980 views (~1,600/day), Ep28 lift 508; Ep30 train goes public 08:00 today. Facts-mystery best 11.7/day. Horror niyam is by far the winner (still n=2-3, but 100x the rest).
- Research: horror cartoon Shorts from small channels reach 1-5M views; same pattern.
- Ep31 "Hospital Mein Raat 2 Baje" (53.9 s, -14.0 LUFS): CY4M7j_E29U, public 10 Dec 18:00 IST. Ep32 "Raat 2 Baje Anjaan Message" (51.5 s, -14.0 LUFS): jvjovMfNarU, public 11 Dec 08:00 IST. Thumbnails ok, clone voice, synthetic.
- Quota est: research ~1,250 + 2 x 1,650 = ~4,550.
- Not heard: clone voice and drone music only measured.

## 2026-12-11 Run 1 + Run 2 (done together in the morning)
- Numbers: Ep28 lift 705 views, Ep29 hostel 988, Ep31 hospital 592 (public ~12 h), Ep30 train 180; Ep32 public 08:00 today. Horror niyam still far above every other category.
- Ep33 "School Ki Aakhri Bench" (51.7 s, -14.0 LUFS): 5BVmcOUjVlQ, public 11 Dec 18:00 IST, thumbnail style blood. Ep34 "Sheeshe Mein Koi Hai?" (50.0 s, -14.0 LUFS): tyuic5_fjC4, public 12 Dec 08:00 IST, thumbnail style eyes. Clone voice, synthetic.
- Quota est: research ~1,250 + 2 x 1,650 = ~4,550. Voice and drone music only measured, not heard.

## 12 Dec 2026 (Run 1+2 together)
Views: horror EP28 707, EP29 1010, EP30 202, EP31 695, EP33 53; sims not public yet. New: EP38 maze water (nxm8N5HWStc, 14 Dec 11:00 IST),
EP39 cut in half (3qP9pD0qFjs, 14 Dec 18:00 IST); both thumbnails ok; loudness -13.9/-13.7 LUFS. Quota about 3,300 units. Sound only measured, not heard.

## 13 Dec 2026 (Run 1+2 together)
Views: EP35 sim ring +1 ball 1,012 (best), horror EP29 1,017, EP31 728, EP28 707, EP30 203, EP34 81. New: EP40 dominoes (wwk4QraK5LE, 15 Dec 11:00 IST),
EP41 cup shuffle (EZvJ3RnQddo, 15 Dec 18:00 IST); thumbnails ok; loudness -14.5 / -14.0 LUFS. Quota about 3,300 units. Sound only measured, not heard.

## 14 Dec 2026 (Run 1+2 together)
Views: EP35 1,044, EP36 1,128, EP37 811 (sims work), horror EP29 ~1,017. New: EP42 territory (M5JOhPnNA0M, 16 Dec 11:00 IST),
EP43 plinko (v8r1OfE6YcU, 16 Dec 18:00 IST); thumbnails ok; loudness -13.9 / -14.0 LUFS. Quota about 3,300. Sound only measured, not heard.

## 15 Dec 2026 (Run 1+2 together)
Views: EP35 1,055, EP36 1,131, EP37 1,040, EP38 1,069, EP39 248. New (with the strong subscribe call): EP44 sorting bars (zaG4dQIJJAg, 17 Dec 11:00 IST),
EP45 golden angle (fuyHQ64IKxU, 17 Dec 18:00 IST); thumbnails ok; loudness -14.1 / -13.9 LUFS. Quota about 3,300. Sound only measured, not heard.

## 16 Dec 2026 (Run 1+2 together)
Views: EP35 1,063, EP36 1,131, EP37 1,139, EP38 1,124, EP39 350, EP40 315, EP41 259. New (with subscribe call): EP46 tower stacking (cqV8UpGKpQM, 18 Dec 11:00 IST),
EP47 tile wave (q75z7_T1Zzc, 18 Dec 18:00 IST); thumbnails ok; loudness -13.8 / -14.1 LUFS. Quota about 3,300. Sound only measured, not heard.

## 17 Dec 2026 (Run 1+2 together)
Views: EP42 territory 697 (best per day), EP38 1,224, EP36 1,131, EP37 1,138, EP39 368, EP40 405, EP41 315, EP43 365. New (with subscribe call): EP48 DVD corner (CWVZ16_SjJY, 19 Dec 11:00 IST),
EP49 snake fills board (6t2pqVnHBp4, 19 Dec 18:00 IST); thumbnails ok; loudness -13.7 / -14.3 LUFS. Quota about 3,300. Sound only measured, not heard.

## 18 Dec 2026 (Run 1+2 together)
New (with subscribe call): EP50 sand vs 3 rocks (A22VH2Rh8c0, 20 Dec 11:00 IST), EP51 tetris-style perfect pack (EoQnLstU2o4, 20 Dec 18:00 IST);
thumbnails ok; loudness -13.9 / -14.2 LUFS. Sand sim first tried as a jar-fill with shelves: sand piled on the shelf, so it became "sand vs 3 rocks" (honest text, jar not full). Quota about 3,300. Sound only measured, not heard.

## 18 Dec 2026 (Sagar's change: research + illusions)
Sagar said views fell (50-700 each), sims are boring, wants illusion videos made from daily research. Research file research/2026-12-18-illusion.json (illusion loops dominate). New: EP52 endless 3D tunnel (-3JrEnbLxm0, 21 Dec 11:00 IST), EP53 Tusi straight lines -> circle (qfPJtDsWE30, 21 Dec 18:00 IST); thumbnails ok; 28 s / 30 s; loudness -13.9 / -14.0 LUFS. Sound only measured, not heard.

## 19 Dec 2026 (Sagar: loops, no end card, subscribe pop-up in the middle)
Research loops (research/2026-12-19-loops.json): short 7-20 s loops win. New seamless-loop versions: EP54 tunnel (rcJbIknKQvk, 19 Dec 11:00 IST), EP55 Tusi (H0GXZpCIoCs, 19 Dec 18:00 IST), 16 s each, loudness -14.0 LUFS, thumbnails ok. EP52/EP53 (end card) unscheduled, private. Sound only measured, not heard.
- 19 Dec: EP48-51 sims unscheduled (private). EP56 spiral (9nUs1wbDWpQ) 20 Dec 11:00 IST, EP57 hexagons (2CgS7itavk4) 20 Dec 18:00 IST. EP58 saw + EP59 moire pending upload after quota reset (08:00Z) to 21 Dec 11:00/18:00 IST.
- 19 Dec 03Z: built loop-domino + loop-squares; EP58-EP61 uploads PENDING until 08:10Z (see runbook). Run 2 should only upload these, not build new ones.
- 19 Dec 08:20Z: uploaded EP58-EP61 (scheduled 21-22 Dec), thumbnails ok.
- 20 Dec: uploaded EP62-63 (23 Dec).
