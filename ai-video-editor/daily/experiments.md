# YouTube experiments (Sagar, 5 Dec 2026: "har video ke saath experiment, sab same mat rakho")

Rule: EVERY new video changes at least one thing (category, title style, description length/style, tags set) and is logged here.
Check results with `python3 scripts/yt_stats.py` (views per video after 24-48 h) and write the winner at the bottom.
Audience note: our videos look like cartoons, so kids/families search "krishna cartoon", "radha krishna cartoon",
"little krishna", "bal krishna cartoon", "hindi cartoon". Use those keywords in title/description/tags (only honest ones).
Default category is now People & Blogs (22), set by Sagar; other categories to test: 24 Entertainment, 23 Comedy, 1 Film & Animation.

Baseline (5 Dec 2026): all 31 earlier videos were category 23 (Comedy), title = topic + emoji + #shorts #comedy, description 160-330 chars, 7-11 tags.
Best earlier: Sunday Night 1558, Almari Full 1218, Paper ke baad Roll Number 1162, Chess 1134, GTA 6 Police 1131 views. All changed to category 22 on 5 Dec (to see if views change after the switch; compare views/day before vs after).

| Video | Slot | Category | Title style | Description | Tags |
|---|---|---|---|---|---|
| NnGA4497CuM Chat Par Badi Baatein (duo1) | 5 Dec 11:00 IST | 22 | keyword first: "Radha Krishna Cartoon Comedy" | long, keyword-rich (3 lines + 6 hashtags) | 12 cartoon-focused |
| QZRW0z4sJGY Valentine Day Pe Gift (duo2) | 5 Dec 18:00 IST | 22 | "Krishna Cartoon" + topic | short (1 line + 4 hashtags) | 8 mixed |

Thumbnail styles (Sagar 5 Dec: experiment on thumbnails too): T1 = big outlined 2-line text at the top (duo1 NnGA4497CuM); T2 = red banner with gold edges at the bottom, text 'GIFT MILA? / DORAEMON!' (duo2 QZRW0z4sJGY). Next: T3 = no text, only big faces; T4 = question + arrow; one new style per video.

| Lj-MZ-ja74s duo3 Best Friend Se Shaadi (q01, 64 s) | 6 Dec 11:00 IST | 24 Entertainment | keyword style, English | medium | 7 | T3 = no text, big faces + gold border |
| Yt61YNn0WNA duo4 Breakup bike (q02, 32 s) | 6 Dec 18:00 IST | 22 | Devanagari title | short | 7 incl. Hindi tags | T4 = 'BREAKUP?' + red ? badge |
| BqtJlrWS-jY duo5 4 Saal Ki Shaadi (q03, 31 s) | 7 Dec 11:00 IST | 22 | Hinglish topic + 'Krishna Cartoon Comedy' | VERY long (5 paragraphs + keyword list) | 17 | T5 = dark ribbon, gold '4 SAAL BAAD' + 'LADAI = CHAI' |
| FHM-697Amq4 duo6 School Nahi Gaye (q04, 59 s) | 7 Dec 18:00 IST | 1 Film & Animation | English keyword-first + question | short | only 5 | T6 = black bottom bar 'SCHOOL NAHI GAYE?' + red LOL badge |
| NQpdabFlgGw duo7 Ye Ruhi Kaun Hai (q05, 32 s) | 8 Dec 11:00 IST | 22 | emoji first + question + 'Radha Krishna Cartoon' | long, comment-bait question | 12 | T7 = white speech bubble 'YE RUHI KAUN HAI?' |
| OZdGesM_dww duo8 Ladki Ki Height (q06, 48 s) | 8 Dec 18:00 IST | 23 Comedy | Devanagari only | short | 6 | T8 = gold bottom bar 'BAUNA' + red 'MAT BOLNA!' tag |

Next videos: try category 24 for one, 1 (Film & Animation) for another, titles in Devanagari vs Roman, long vs short description, with/without trend keyword.

## Results
(fill in after 48 h)

| duo9 | FjQay4-nTMw | 9 Dec 11:00 IST | 22 | Roman title + emoji + 'Radha Krishna Cartoon Comedy' | long description | 9 cartoon tags | T9 red banner top + THAAP burst frame | first NEW-WAY (scene-matched, ghar) video |
| duo10 | y-x6GXlaT3s | 9 Dec 18:00 IST | 22 | Roman title + emoji, short | SHORT description | 5 tags | T10 navy bottom bar 'Tu meri mummy hai kya?' | NEW WAY, scene bazaar (mall) |
| duo11 | C177t56h8ko | 10 Dec 11:00 IST | 24 | Roman title + emoji | long description | 7 tags | T11 green banner top 'ON CALL vs REAL LIFE' | NEW WAY, ghar, long 83 s video (retention test) |
| duo12 | IClweSDScX8 | 10 Dec 18:00 IST | 1 (Film & Animation) | Devanagari+Roman title | medium description | 7 tags | T12 red bottom bar 'MAIN NAHI DARTA!' | NEW WAY, ghar (bedroom), 15 s short |
| duo13 | jC0n5cU0eT4 | 11 Dec 11:00 IST | 22 | Devanagari-first title + emoji | long description | 9 tags | T13 purple banner top 'BACCHA BUDHI PARTNER!' | NEW WAY, forest+meadow, 63 s |
| duo14 | ExBecLKH5TE | 11 Dec 18:00 IST | 22 | Roman title with question + emoji | medium description | 8 tags | T14 yellow banner top 'KITNE PAISE CHAHIYE? 500 RUPAY!' | NEW WAY, meadow (park), 17 s |
| duo15 | OOkiypkmWkk | 12 Dec 11:00 IST | 24 (Entertainment) | Roman title + emoji | long description with hashtags | 9 tags | T15 red bottom bar 'WIFE KE 50 MISS CALLS!' | NEW WAY, ghar, 54 s |
| duo16 | NFHbpSOGO-U | 12 Dec 18:00 IST | 22 | Devanagari title + emoji | medium description | 8 tags | T16 pink bottom bar 'MUMMY BOLNE KA MANN!' | NEW WAY, bazaar, 30 s |
| duo17 | np4yleB6LLY | 13 Dec 11:00 IST | 23 (Comedy) | Roman short title + emoji | SHORT description | only 4 tags | T17 black top bar, yellow text | NEW WAY, meadow, 11 s |

- 13 Dec long day1: thumbnail "BHOOKHA BANDAR!" (emotion frame). Check stats after publish.

- Thumbnail style: cutout + white outline + blurred bg (scripts/make_thumb3d.py) + glow text (scripts/glow_text.py). Sagar said still not like Baby Bobo; characters need upgrade (v2 eyes via CHARS_V2=1).

- 14 Dec: thumbnail shot H (t=200, cam -3.9,2.0,6.6) works well for cow+calf+Krishna; glow text at top slightly touches Krishna's head - use shorter 2nd line next time.
