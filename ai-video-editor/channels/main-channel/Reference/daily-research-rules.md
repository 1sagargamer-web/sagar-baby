# Daily viral research: rules (Sagar, 20 Dec 2026)

Report **isi chat me**, roz subah **8:00 baje tak**. Sagar report nahi maangega; khud dena hai. Hinglish, chhota, clear.

## Din me 6 baar research (har 2-3 ghante)
- Trigger "research collect": 09:17, 12:17, 15:17, 18:17, 21:17, 00:17 IST. Har run me alag queries/channels (poora YouTube chhano: reaction, meme/reel reaction, vlog reaction, triggered-fukra style comedy, cricket/celebrity/news reactions, trending topics, chhote-bade creators).
- Har run ka note `Reference/daily-research/notes/YYYY-MM-DD.md` me append karo (video, channel, subs, views, channel avg, ratio, din, link, screenshot ka naam), commit + push.
- Tools: `scripts/daily_research.py "q1" "q2" ...` (views vs channel average, last ~20 din) aur `scripts/yt_search_shot.js` (screenshot; watch page captcha deta hai, search page se lo).
- Trigger "daily report 8am": 07:21 IST: din bhar ke notes + ek fresh scan se report banao, isi chat me do.

## Kya dikhana hai
- Sirf last 15-20 din ke videos (max 1 mahina). 1-2 saal purana kabhi nahi.
- Do tarah ke outlier, har ek me **channel ka average views** bhi likho:
  1. **Bada/popular creator** (cricketer, celebrity, bada YouTuber) jiska video uske average se bahut zyada chala.
  2. **Chhota creator** (kam subscribers, kam average) jiska ek video bahut chala.
- Table: Video | Channel | Subs | Views | Channel ka average | Kitne guna (views / average) | Din pehle | Link.
- Creator repeat: ek hafte tak naya creator pehle, **lekin** agar purane creator ka koi video uske average se bahut zyada (3x+) chala to wo bhi batao. Sirf average views wala video repeat mat karo.
- Har video ka screenshot (search page se, wahi video + views dikhna chahiye). Jo screenshot me nahi dikha wo mat likho.

## Final suggestion (zaroori, lekin sirf trend)
- Table ke neeche **"Final suggestion:"**: aaj kis TOPIC/TYPE ka content chal raha hai, data ke saath (kitne guna views), 1-2 options.
- Sagar khud tay karta hai ki kya banana hai, react kaise karna hai, Short ya Long. Claude **order/faisla nahi deta** ("ye banao", Short/Long tay karna, react kaise karo): sirf batata hai kya chal raha hai.
- Sagar jitna bole sirf utna karo, apne se kuch add mat karo.
- Faltu kuch nahi: lambi explanation, guess, warnings nahi. Subs/avg pata na ho to "pata nahi", kabhi ghadna nahi.
