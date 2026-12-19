# Daily viral research: rules (Sagar, Dec 2026)

Routine: roz subah ~8:44 IST (scheduled task "THE REAL SAGAR daily viral research"). Report in Hinglish.

## Proof rule (Sagar, 19 Dec 2026)
- Har idea ke saath **screenshot** do jahan se numbers uthaye (YouTube pe views / kitne din pehle / channel dikhe).
- Har idea ke saath **exact video ka link** (https://www.youtube.com/watch?v=<id>) do, taaki Sagar khud kholke dekh sake.
- Screenshot kaise: YouTube *watch* page captcha deta hai, isliye search results page screenshot lo
  (`https://www.youtube.com/results?search_query=<exact title + channel>`, Playwright chromium, viewport 1280x560,
  `NODE_PATH=$(npm root -g)`). Captcha ko bypass mat karo.
- Screenshots ko `Reference/daily-research/YYYY-MM-DD-shots/` me save karo aur Sagar ko bhejo (SendUserFile ya report me).
- Jo number screenshot me nahi dikha, wo report me mat likho. Instagram login-wall: agar screenshot nahi bana to saaf likho.
- Views kabhi ghadna nahi. "Kyun viral hua" / "kaise banao" = guess, aisa likho.
