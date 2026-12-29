# Creepy Crow Shorts - state (update after every run)
Source videos = GitHub Release `videos` in PRIVATE repo 1sagargamer-web/sagar-private (asset ids via `gh api repos/1sagargamer-web/sagar-private/releases --jq ...`).
Slots (IST, fixed by Sagar 29 Dec): 14:00 = 08:30Z and 17:00 = 11:30Z, 2 Shorts per day, ~60-70 s each (Sagar: 1 min, max 1.5 min). Part numbers continue Part 1,2,3... within a story/source.
| Part | Source | cut (s) | YouTube id | publishAt |
|---|---|---|---|---|
| 1 | default.mp4 | 0-66.2 | ISJ9bgB84NU | 2026-12-29T08:30Z |
| 2 | default.mp4 | 66.2-135.6 | gv267OtrnmU | 2026-12-29T11:30Z |
| 3 | default.mp4 | 135.6-203.5 | ZQSBld4miT8 | 2026-12-30T08:30Z |
| 4 | default.mp4 | 203.5-268.8 | swAHzOApqpU | 2026-12-30T11:30Z |
| 5 | 99.Part.1.to.10 (c.mp4) | 604.0-663.4 | 4bQBbsLMbP8 | 2026-12-31T08:30Z |
| 6 | c.mp4 | 663.4-724.7 | d2iHzG5nOeo | 2026-12-31T11:30Z |
| 7 | c.mp4 | 724.7-779.2 | Oaj9JQQNV1A | 2027-01-01T08:30Z |
| 8 | c.mp4 | 779.2-843.8 | D-nD73-u8Zw | 2027-01-01T11:30Z |
| 9 | c.mp4 | 843.8-905.0 | 81RQyuXG8VA | 2027-01-02T08:30Z |
NOTE story order found 29 Dec: c.mp4 (99.Part.1.to.10, 913 s) is the FULL story (Sunapur, aabaadi 99); default.mp4 = c.mp4 ~[333..602]; c.mp4 title card 'गिनती 99 पार्ट 7·8·9·10' at ~603 starts the next chapter, we continue from 604. c.mp4 content before 333 (~0-333 s, approx = a.mp4 '99.1.99.1.3') is the story BEGINNING that was NOT posted (our Part 1 starts mid-story at default); ask/offer Sagar to post it later as a prequel. Whisper transcripts: /home/user/work/raw/c.json (compile), default.json. c.mp4 is now fully used up (ends 905, outro 905-907 skipped). Next sources: b.mp4 (99.11.12.13, has 'अब तक की कहानी' recap) then video.5/6/7 (check order by frames/transcript), a.mp4 prequel last. Next Part number = 10.
Remaining sources (not started, older list): 99.1.99.1.3.mp4, 99.11.12.13.Hindi.Horror.Story.mp4, 99.Part.1.to.10.Horror.Story.in.Hindi.mp4 (320MB), video.5.mp4, video.6.mp4, video.7.mp4. Look at them first (frames + whisper) to find the right story order/Part numbers.
Tools: scripts/creepy_part.py (cut+layout), Whisper medium at /home/user/work/whisper-medium (download: huggingface_hub snapshot_download 'Systran/faster-whisper-medium'; pass numpy audio array, not a path), font /home/user/work/cc/FreeSansBold.ttf (copy from projects/*/assets/fonts/FreeSansBold.ttf).
