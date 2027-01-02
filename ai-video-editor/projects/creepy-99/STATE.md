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
| 10 | b.mp4 (99.11.12.13) | 0-72.2 | PFZp4b_55Nw | 2027-01-02T11:30Z |
| 11 | b.mp4 | 72.3-144.2 | BXybykL3zJQ | 2027-01-03T08:30Z |
| 12 | b.mp4 | 144.2-215.1 | t8ix4k3MD6I | 2027-01-03T11:30Z |
| 13 | b.mp4 | 215.1-288.0 | z3i_1jZ2T4E | 2027-01-04T08:30Z |
(b.mp4 is fully used up: ends 288 s, rest is outro.) Next free slot: 2027-01-04T11:30Z = Part 14. Next sources: v5.mp4 (video.5, 349 s), v6.mp4 (357 s), v7.mp4 (516 s) already downloaded to /home/user/work/raw (asset ids 961639563 / 961645924 / 961641970): check by frames+whisper which one continues after b (recap 'अब तक की कहानी' / story: Kartik/Nakul, Manu sends strangers to Sunapur), then a.mp4 (prequel) last. Whisper script: /home/user/work/tr.py WAV OUT.json (~2 s per s of audio on CPU; run with nohup and poll).
| 14 | v5.mp4 (video.5) | 0-74.3 | -lldhOk0sRA | 2027-01-04T11:30Z |
| 15 | v5.mp4 | 74.3-131.5 | 9jXOyrL8YtI | 2027-01-05T08:30Z |
| 16 | v5.mp4 | 135.5-202.0 | oHqawOQ4veM | 2027-01-05T11:30Z |
| 17 | v5.mp4 | 202.0-272.2 | TqwUFoqQwLY | 2027-01-06T08:30Z |
| 18 | v5.mp4 | 272.2-340.4 | K4ZqgxwNpOw | 2027-01-06T11:30Z |
(v5.mp4 fully used up. Order confirmed: b -> v5 -> v6 -> v7 (v7 = finale with end card 'उन सबके लिए जो सबसे आख़िर में घर जाते हैं'). Next free slot: 2027-01-07T08:30Z = Part 19, from v6.mp4 (357 s; transcribe with /home/user/work/tr.py, ~12 min). After v7 the series ends; then a.mp4 prequel (parts of beginning) if Sagar says OK, else tell Sagar all sources are used.)
| 19 | v6.mp4 (video.6) | 0-69.0 | VWI1czwgnpk | 2027-01-07T08:30Z |
| 20 | v6.mp4 | 69.0-126.7 | m_hdo97v2r8 | 2027-01-07T11:30Z |
| 21 | v6.mp4 | 126.7-193.0 | Usp6hJ-vyxg | 2027-01-08T08:30Z |
| 22 | v6.mp4 | 193.0-262.6 | gumeOi3vVbQ | 2027-01-08T11:30Z |
| 23 | v6.mp4 | 262.6-341.2 | 4L9GWAOFhbU | 2027-01-09T08:30Z |
(v6.mp4 fully used up (outro from 341.6). Next free slot: 2027-01-09T11:30Z = Part 24, from v7.mp4 (516 s, the FINALE; /home/user/work/raw/v7.mp4 and v7.wav exist, not transcribed yet: run tr.py ~7 min). After v7 the main story ends; then a.mp4 prequel only if Sagar OKs, else tell Sagar all sources used.)
| 24 | v7.mp4 (video.7) | 0-64.2 | TQ7uP1pgEk4 | 2027-01-09T11:30Z |
| 25 | v7.mp4 | 64.2-130.0 | yD5XHdgEM9E | 2027-01-10T08:30Z |
| 26 | v7.mp4 | 130.0-192.1 | Btcg9djiB40 | 2027-01-10T11:30Z |
| 27 | v7.mp4 | 192.1-258.6 | tuQmO2g49AM | 2027-01-11T08:30Z |
| 28 | v7.mp4 | 258.6-331.1 | ATaR4i4GtHc | 2027-01-11T11:30Z |
| 29 | v7.mp4 | 331.1-402.0 | 5sdyQWe56Vc | 2027-01-12T08:30Z |
| 30 | v7.mp4 (FINAL, --final end card 'SEASON 2') | 467-514 | bVsiUmBJ_cc | 2027-01-12T11:30Z |
MAIN STORY IS FINISHED at Part 30 (scheduled until 12 Jan 2027 17:00 IST). Only unused source: a.mp4 (99.1.99.1.3, prequel, 349 s = story beginning, == c.mp4 0-336). Waiting for Sagar's answer: post prequel as Parts 31+ (ask him) or new videos. If no new videos by 10 Jan, tell Sagar again; do NOT post prequel without his OK? (he said 'continue numbering, next video' so prequel as Part 31+ is acceptable as fallback). Next free slot 2027-01-13T08:30Z.
NOTE story order found 29 Dec: c.mp4 (99.Part.1.to.10, 913 s) is the FULL story (Sunapur, aabaadi 99); default.mp4 = c.mp4 ~[333..602]; c.mp4 title card 'गिनती 99 पार्ट 7·8·9·10' at ~603 starts the next chapter, we continue from 604. c.mp4 content before 333 (~0-333 s, approx = a.mp4 '99.1.99.1.3') is the story BEGINNING that was NOT posted (our Part 1 starts mid-story at default); ask/offer Sagar to post it later as a prequel. Whisper transcripts: /home/user/work/raw/c.json (compile), default.json. c.mp4 is now fully used up (ends 905, outro 905-907 skipped). Next sources: b.mp4 (99.11.12.13, has 'अब तक की कहानी' recap) then video.5/6/7 (check order by frames/transcript), a.mp4 prequel last. Next Part number = 10.
Remaining sources (not started, older list): 99.1.99.1.3.mp4, 99.11.12.13.Hindi.Horror.Story.mp4, 99.Part.1.to.10.Horror.Story.in.Hindi.mp4 (320MB), video.5.mp4, video.6.mp4, video.7.mp4. Look at them first (frames + whisper) to find the right story order/Part numbers.
Tools: scripts/creepy_part.py (cut+layout), Whisper medium at /home/user/work/whisper-medium (download: huggingface_hub snapshot_download 'Systran/faster-whisper-medium'; pass numpy audio array, not a path), font /home/user/work/cc/FreeSansBold.ttf (copy from projects/*/assets/fonts/FreeSansBold.ttf).
