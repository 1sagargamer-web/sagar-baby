# SagarisLive channel (live gaming) - FINAL setup answers, 15 Dec 2026

Talk to Sagar in simple Hinglish. Everything for this channel lives in `channels/live-gaming/`. The first channel
(Bhagwan + Sagar cartoon reels) is NOT touched. Shared tools in `../scripts/`, `../.agents/skills/`, `../models/`, `../sfx/`.

## Answers (15 Dec 2026)
1. Channel: "SagarisLive" (@SAGARRISLIVE on YouTube, ~56K subscribers; live streams, gaming, vlogs, reactions). Folder stays `live-gaming`.
   Brand look (from his banner): bold yellow-to-orange heavy text + white, red "LIVE" pill, dark background with teal/purple glow;
   tags GAMING / REACTIONS / LIVE CHAT. Use these colours for intro text, stamps, titles so the channel looks consistent.
2. Video type: gameplay + facecam, heavily edited like reference "Video 2" ("I Busted 40 Myths in GTA 6" style):
   kinetic intro, verdict stamps, replay effect, subtitles with a highlighted keyword, meme-style reactions (our OWN, not copied).
3. Platform: FIRST a YouTube LONG video, landscape 1920x1080, FULL QUALITY, 50-60 fps (60 fps if the source is 60).
   AFTER the long video: cut 3-4 best moments as Shorts (1080x1920).

4. Game: GTA (GTA 6 / Vice City style gameplay). Length: not fixed, whatever the raw video is; edit-time estimate after the raw video arrives.
   Reference videos: the 2 uploaded are enough for now (Sagar did not send more). Sagar will upload the raw video after ALL setup questions are done; then editing starts.

5. Recording: OBS, 3 separate files per session (names like `2026-12-15 01-08-19.mp4` = gameplay+facecam combined,
   `display<date time>.mkv` = gameplay only, `facecam-<date time>.mkv` = facecam only). Edit from the two .mkv files
   (facecam separate => resize/border/replay effects possible); the combined mp4 is only a backup/preview.
   Characters: Sagar's face comes from his own facecam video (no photo needed). Chosen by default: facecam + a small
   cartoon/mascot of Sagar only in intro/replays (Sagar did not pick a number, said "photo will come from my video").
   Never upload his face/video anywhere.

6. Script/text: Claude writes and chooses ALL of: subtitles (from transcript, keyword highlighted), intro text + video title,
   funny captions/verdict stamps, YouTube title/description/thumbnail text, and which moments get a replay. Show Sagar first; he may reject/change.
7. Voice: ONLY Sagar's real voice from the OBS recording (clean noise, even out volume, game sound must not cover him). No AI voice, no clone.

8. Subtitles: Hinglish (Roman letters), keyword highlighted. Music: mix (calm normally, energetic on funny/action moments), original synthesised.
   Sound effects: medium amount (Sagar did not answer C; default "beech ka"), all synthesised.
9. Watermark: NONE. No watermark text anywhere (Sagar, 15 Dec 2026). Channel name still unknown.

10. Outro: farewell like reference Video 1 (facecam full screen, animated Subscribe button clicks into "SUBSCRIBED"+bell) then an
    END-SCREEN (our own design, never copy the reference picture; ~20 s for YouTube end cards).
    Intro: big kinetic text, Claude writes it (brand colours), shown to Sagar first. Plus 2 logo/graphic fly-ins.
    Profanity: Sagar says none. If any slip appears, cover it with a SHORT, soft beep (never loud) and tell Sagar the time.
    CUTS: do NOT cut silences, "umm", pauses, game loading (Sagar is rarely silent; cutting would spoil it).
    ONLY cut the parts where YouTube ads ran and Sagar was quiet. Show Sagar the list of cuts (time ranges) BEFORE cutting.
    Title/description/thumbnail: LATER (Sagar will ask). Claude does not upload; Sagar uploads himself.
    Style source: `Reference/my-style.md` (read before every edit).

## Rules
- Reference videos are other creators' work: take principles only (see `Reference/study-ref-a-b.md`).
- Raw footage, recordings, exports, references never go to git (public repo). Sagar uploads files to the private
  Hugging Face dataset `sagar5582/live-gaming-raw`.
- Every change = new version (`name-v1.mp4`, `name-v2.mp4`), never overwrite.
- Render check: ffprobe duration/fps/resolution, loudness about -14 LUFS, frames looked at before the final render.

## STANDING TASK: Daily morning report (Sagar's order, 19 Dec 2026)
- Every morning ~8:00 IST give Sagar a daily report without being asked. He has no time to research.
- Research mainly YouTube (he uploads mainly there): what is trending today, which CATEGORY/niche and which TYPE of video can get more views for his channel, small creators who beat their own average (with proof links and numbers; never invent, write "pata nahi" if unverified).
- Suggest the category + the exact video type/idea to make, with proof. Instagram/Reels only secondary.
- Save to research/YYYY-MM-DD.md, push, and send it to him. Write in simple Hinglish. Scheduled task: "SagarisLive subah 8 ki report".
- PROOF RULE (Sagar, 19 Dec 2026): every report must come WITH SCREENSHOTS of the sources (e.g. YouTube search/channel page showing the video title, views, age, channel) so he can open the exact video. Send the screenshots to him (SendUserFile) together with the report, and give the direct video link next to each claim. If a screenshot can't be taken, say so plainly. Tool: `node scripts/yt_shot.js <url> <out.png>` (Playwright; YouTube watch pages show "sign in to confirm you're not a bot" in the cloud, so use search-result or channel /videos pages, which show views; the script scrolls and waits so THUMBNAILS load; thumbnails are REQUIRED in every screenshot, Sagar takes ideas from them. Check the image before sending). Never invent numbers.
- REPORT FORMAT RULE (Sagar, 19 Dec 2026): SHORT and CLEAR, no extra info, no long text. Only data from the LAST 15-20 days (max 30). No old (1-2 year) data.
  Format: (1) one-line verdict: "Is TYPE ki video banao". (2) a small table/list of 5-8 videos: thumbnail+title, views, channel subscribers, channel's average views, "kitna zyada" (x times average). Outliers (views far above channel average) are what matter. (3) max 3 lines: what to make and why.
  Research WIDE: many different creators/channels every day (never the same creator again and again), open channels and look at their recent videos, keep researching all day. Report ready at 8:00 IST next morning. Screenshots with thumbnails (see proof rule). If numbers are not found, say "pata nahi", do not invent.
- RESEARCH SCHEDULE (Sagar, 20 Dec 2026): research only 2 rounds a day (CHANGED 21 Dec: scheduled task "SagarisLive research runs", 11:00 and 18:00 IST, to save Sagar's credits; he said earlier 5-6 rounds used too much credit; results saved to research/data/, nothing sent to him), final report 8:00 IST. Repeat channels are fine if they still have good outlier views; include BOTH big channels (many subs) and small ones that beat their own average. Tools: scripts/research/.
- Sagar plans to record a "I Busted Myths in GTA 6" video on 20 Dec; reminder sent 18:00 IST. Do NOT make a compilation from the old EP02 recording again (he said repeating one video is bad).
- LINKS RULE (Sagar, 21 Dec 2026): in each report, give the direct youtu.be link of ONLY the videos shown in that report (clickable, right next to each video). Do NOT send lists of all researched videos; too many confuses him.

## GRAPH + CLICKABLE LINK FORMAT (Sagar's order, 22 Dec) - ab se har report aise
Report ab GRAPH jaisi banegi: ek bar chart (average se kitne guna views) + table: thumbnail, title, channel, subs, views, channel avg, guna, din, aur HAR video ka clickable link. Sab ek hi page me.
Kaise: data.json banao (format scripts/research/make_report.py ke docstring me), `python3 scripts/research/make_report.py data.json index.html`, phir artifact ke roop me publish karo (mcp__claude-artifacts publish_files/publish_version; thumbnails embedded hote hain), link Sagar ko do. research/YYYY-MM-DD.md me bhi save karo. Sirf PNG mat bhejo (PNG me link click nahi hota).
LINK KAHAN DENA (Sagar, 22 Dec): report ka link SIRF isi chat me message me likh kar do (aur har video ka link graph/table me bhi). Kisi aur jagah (alag page/card ke bharose) link mat chhodo; chat message me artifact ka URL zaroor likho.
