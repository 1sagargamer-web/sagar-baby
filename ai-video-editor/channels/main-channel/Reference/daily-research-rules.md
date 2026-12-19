# Daily viral research: rules (Sagar, Dec 2026)

Routine: roz subah report, **8:00 baje tak ready** (scheduled task "THE REAL SAGAR daily viral research", research ~4:30 IST se shuru). Hinglish.

## Report ka format (SHORT aur CLEAR, faltu kuch nahi)
- Sirf **videos ki table**: Video title | Channel | Subscribers | Views | Channel ke average views | Kitne din pehle | Link.
- Sirf **last 15-20 din** ke videos (zyada se zyada 1 mahina). 1-2 saal purane kabhi nahi.
- Table ke baad sirf **"Kya banao"**: 1-2 line me clear type (jaise "Is type ka Short banao: ..."), Short ya Long.
- Lambi explanation, guess, "kyun viral hua" ki kahani, warnings: nahi. Maximum ek chhoti line agar zaroori ho.
- Har video ka **screenshot** (YouTube search results page se, jisme views/date dikhe) aur exact link.
- Jo number screenshot ya page me nahi dikha wo mat likho; views kabhi ghadna nahi.

## Research kaise
- **Har din alag creators.** Pichle dino ke creators `Reference/daily-research/creators-used.txt` me likho; aaj wahi mat repeat karo (naye creators dhundo).
- Ek search par mat ruko: kai channels ke /videos page dekho, chhote aur bade dono, reaction / meme / vlog reaction / triggered-fukra style comedy. Channel ke average views = uske last ~10 videos ke views ka average (jo page par dikhe).
- "Outlier" pakdo: jis video ke views channel ke average se bahut zyada hain.
- Instagram login-wall: nahi khula to ek line me likho "Instagram: data nahi mila".

## Screenshot kaise
- YouTube *watch* page captcha deta hai (bypass mat karo). `https://www.youtube.com/results?search_query=<exact title + channel>` ka screenshot lo
  (Playwright chromium, `NODE_PATH=$(npm root -g)`, `--no-sandbox`, viewport 1280x560, locale en-IN, 5 s wait).
- Save: `Reference/daily-research/YYYY-MM-DD-shots/`.
