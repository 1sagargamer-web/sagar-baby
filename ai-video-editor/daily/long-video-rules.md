# LONG VIDEO RULES (Sagar, 13 Dec 2026) - replaces the daily Shorts/reel flow

Sagar's words: "Ab mujhe shorts nhi banana, long video banana hai ... aisa hi 8-10 min ki daily cartoon video ... SAB KUCH KHUD BANAO IN JAISE VIDEO KE LIYE". Answers: characters = MIX (Krishna ji + Radha ji + janwar/animal friends), type = EK LAMBI KAHANI (one story, 8-10 min, with a lesson), upload = 1 long video daily at 18:00 IST (12:30Z), no Shorts.

Reference (private, local only, NOT in git): /home/user/sagar-private/reels/cartoonvideo/cv1-3.mp4 = Baby Bobo 3D nursery compilations (1920x1080, 34-39 min). Learn the STYLE only: bright colours, one scene per song/story beat, simple big-eyed characters, slow clear pacing, lyrics/captions on screen, scene change every 8-15 s, rich variety of places (farm, ghar, road, night forest, pond, party). NEVER copy their characters, songs, music or audio (copyright strike on long videos is serious).

Format: 1920x1080 landscape, 8-10 min, original story written by me (simple, kids moral, Hinglish/Hindi), narrator + character voices made by me (no clone of a real person's voice, no Baby Bobo audio), original background music (scripts/make_music.py) + sfx (make_sfx.py). Characters: our drawn Krishna ji, Radha ji + animal friends (gaay, ghoda, bandar, billi, mor, kachhua...). Scenes follow the story (ghar, meadow, forest, pond, bazaar, night etc.), real actions (running, giving, sharing, helping), no camera zoom.
Per video: title Hindi+English kids keywords, category Kids/Entertainment test (log in daily/experiments.md), made-for-kids NO unless proper; thumbnail new style each day; upload with scripts/yt_upload.py --publish-at 12:30Z of the day.
Pipeline TODO (build in order): 1) story + scene list (~40 scenes x 12-15 s), 2) narration audio + timestamps, 3) new 16:9 version of make_duo/scenes (1920x1080), 4) music+sfx, 5) render, check frames, 6) show Sagar the FIRST one before uploading more.

UPLOAD RULE (Sagar, 13 Dec): do NOT schedule. Upload every long video as UNLISTED (`yt_upload.py --unlisted`, no --publish-at). Sagar watches it himself and tells me when to publish. Never make it public/scheduled on my own.
