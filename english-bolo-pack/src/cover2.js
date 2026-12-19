// Photo-based listing covers (1280x720), 3 layouts to A/B test. Photos in photos/ (not committed).
const fs = require('fs');
const path = require('path');
const R = path.join(__dirname, '..');
const O = R + '/out';
const P = (n) => `file://${R}/photos/${n}.jpg`;
const M = (n) => `file://${O}/mock-${n}.png`;

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1280px;height:720px;background:radial-gradient(circle at 70% 30%,#27447a,#0b1630 70%);position:relative;overflow:hidden;color:#fff;font-family:PP}
.k{display:inline-block;background:#e63946;font-weight:700;font-size:21px;letter-spacing:2px;padding:8px 18px;border-radius:8px}
.brand{font-family:PF;font-weight:700;font-size:30px;color:#f0c36a}
.h{font-weight:700;line-height:1.22}.h u{text-decoration:none;color:#f0c36a}
.chk{font-size:25px;font-weight:600;line-height:1.5;margin-top:22px}.chk b{color:#f0c36a;margin-right:10px}
.price{display:flex;align-items:center;gap:18px}
.price .a{background:#f0c36a;color:#0b1630;font-weight:700;font-size:54px;padding:6px 30px;border-radius:14px;line-height:1.2}
.price .b{font-size:20px;line-height:1.4;color:#d9e1f1}.price .b s{opacity:.7}
.card{position:absolute;border-radius:20px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.5);border:3px solid rgba(255,255,255,.9);background:#000}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.card:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,22,48,0) 45%,rgba(11,22,48,.95))}
.cap{position:absolute;left:16px;right:12px;bottom:16px;z-index:3;font-weight:700;font-size:22px;line-height:1.25}
.cap i{display:block;font-style:normal;font-size:14px;letter-spacing:2.5px;color:#f0c36a;margin-bottom:4px}
.pill{background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.4);font-weight:700;font-size:22px;padding:7px 16px;border-radius:99px}
.free{position:absolute;top:14px;left:-4px;z-index:5;background:#f0c36a;color:#0b1630;font-weight:700;font-size:21px;padding:5px 16px 5px 12px;border-radius:0 10px 10px 0;box-shadow:0 4px 10px rgba(0,0,0,.4)}
.mk{position:absolute;width:150px;height:267px;border-radius:16px;border:4px solid #0a1224;overflow:hidden;box-shadow:0 12px 26px rgba(0,0,0,.55);z-index:6}
.mk img{width:100%;height:100%;object-fit:cover;display:block}
`;

const cap = (a, b) => `<div class="cap"><i>${a}</i>${b}</div>`;
const L = {
  // 1: text left, three photo cards right
  1: `<div style="position:absolute;left:52px;top:44px;width:620px">
      <span class="k">3 BOOKS · 1 PRICE</span>
      <div class="brand" style="margin-top:20px">ENGLISH BOLO</div>
      <div class="h" style="font-size:54px;margin-top:8px">English bolne ki<br><u>jhijhak khatam karo.</u></div>
      <div class="chk"><div><b>✔</b>Interview ke jawab, <span style="color:#f0c36a">ready</span></div><div><b>✔</b>Bachchon ke liye class ki English</div><div><b>✔</b>Maa-Baap bhi sikha sakein ghar par</div><div><b>✔</b>30 paath · Hindi + English · PDF</div></div>
    </div>
    <div class="price" style="position:absolute;left:52px;bottom:40px"><div class="a">₹99</div><div class="b">Teeno kitaabein ek saath<br>Mobile par turant padho</div></div>
    <div class="card" style="left:690px;top:70px;width:180px;height:580px"><img src="${P('interview')}" style="object-position:50% 50%">${cap('INTERVIEW', 'Jawab ready,<br>darr nahi')}</div>
    <div class="card" style="left:888px;top:50px;width:180px;height:580px"><img src="${P('kids')}">${cap('BACCHE', 'Class mein<br>himmat')}</div>
    <div class="card" style="left:1086px;top:70px;width:180px;height:580px"><img src="${P('parents')}" style="object-position:30% 50%">${cap('MAA-BAAP', 'Bachche ko<br>sikhao')}</div>`,
  // 2: interview-led, big photo left, text right
  2: `<div class="card" style="left:0;top:0;width:520px;height:720px;border-radius:0;border:0"><img src="${P('interview')}" style="object-position:50% 40%"></div>
    <div style="position:absolute;left:0;top:0;width:640px;height:720px;background:linear-gradient(90deg,rgba(11,22,48,0) 55%,#0b1630 95%)"></div>
    <div style="position:absolute;left:560px;top:44px;width:690px">
      <span class="k">INTERVIEW MEIN YE POOCHHA JAATA HAI</span>
      <div class="h" style="font-size:60px;margin-top:20px">"Tell me about<br>yourself."</div>
      <div class="h" style="font-size:40px;margin-top:10px"><u>Iska jawab ab ready.</u></div>
      <div class="chk" style="font-size:23px"><div><b>✔</b>Salary, HR call, email — sab Hinglish mein</div><div><b>✔</b>Naqli job offer se bachna bhi</div><div><b>✔</b>Saath mein Bachche + Maa-Baap ki books</div></div>
    </div>
    <div class="mk" style="left:560px;top:455px;transform:rotate(-5deg)"><img src="${M('interview')}"></div>
    <div class="mk" style="left:700px;top:470px;transform:rotate(2deg)"><img src="${M('bachche')}"></div>
    <div class="mk" style="left:840px;top:455px;transform:rotate(7deg)"><img src="${M('parents')}"></div>
    <div class="price" style="position:absolute;left:1010px;bottom:44px;flex-direction:column;align-items:flex-start;gap:8px"><div class="a">₹99</div><div class="b">3 books · ek price<br>PDF · Mobile par</div></div>`,
  // 3: family-led, photos in tilted frames + big Hinglish line
  3: `<div style="position:absolute;left:52px;top:40px;width:640px">
      <div class="brand">ENGLISH BOLO</div>
      <div class="h" style="font-size:64px;margin-top:12px">Ek book nahi,<br><u>teen books.</u></div>
      <div class="h" style="font-size:36px;margin-top:14px;font-weight:600">Ghar ke har member ke liye —<br>ek hi ₹99 mein.</div>
      <div class="chk" style="font-size:24px"><div><b>📘</b>Bachche: class mein bolne ki himmat</div><div><b>💼</b>Interview: jawab ready, Hinglish mein</div><div><b>🏠</b>Maa-Baap: bachche ko ghar par sikhao</div></div>
    </div>
    <div class="price" style="position:absolute;left:52px;bottom:40px"><div class="a">₹99</div><div class="b">30 paath · Hindi + English<br>PDF · Mobile par turant</div></div>
    <div class="card" style="left:700px;top:60px;width:260px;height:330px;transform:rotate(-5deg)"><img src="${P('kids')}" style="object-position:50% 25%">${cap('BACCHE', 'Class mein himmat')}</div>
    <div class="card" style="left:940px;top:40px;width:300px;height:300px;transform:rotate(4deg);z-index:3"><img src="${P('interview')}">${cap('INTERVIEW', 'Jawab ready')}</div>
    <div class="card" style="left:790px;top:370px;width:420px;height:300px;transform:rotate(-2deg);z-index:4"><img src="${P('parents')}" style="object-position:50% 38%">${cap('MAA-BAAP', 'Bachche ko ghar par sikhao')}</div>`,
  4: `<div style="position:absolute;left:48px;top:38px;width:640px">
      <span class="k" style="font-size:24px;padding:9px 20px">🔥 INTERVIEW SPECIAL</span>
      <div class="h" style="font-size:70px;margin-top:16px;line-height:1.1">Interview ke<br>sawal ka<br><u style="font-size:88px;white-space:nowrap">JAWAB READY</u></div>
      <div style="margin-top:14px;font-size:26px;font-weight:700;line-height:1.3">Hinglish mein · <span style="color:#f0c36a">Ratna nahi, samajh ke bolo</span></div>
      <div style="display:flex;gap:10px;margin-top:14px">
        <span class="pill">📘 Bachche</span><span class="pill">🏠 Maa-Baap</span><span class="pill" style="background:#f0c36a;color:#0b1630">+ 2 BONUS BOOKS</span></div>
    </div>
    <div class="price" style="position:absolute;left:48px;bottom:34px"><div class="a" style="font-size:64px;padding:4px 34px">₹99</div><div class="b" style="font-size:24px;font-weight:700;color:#fff">TEENO BOOKS<br><span style="font-size:18px;font-weight:600;color:#d9e1f1">30 paath · PDF · turant download</span></div></div>
    <div class="card" style="left:720px;top:34px;width:520px;height:400px;transform:rotate(-2deg);z-index:3"><img src="${P('interview')}" style="object-position:50% 35%">${cap('INTERVIEW', 'Har sawal ka jawab ready')}</div>
    <div class="card" style="left:700px;top:455px;width:250px;height:230px;transform:rotate(-4deg);z-index:2"><img src="${P('kids')}" style="object-position:50% 25%">${cap('BACCHE', 'Class mein himmat')}</div>
    <div class="card" style="left:985px;top:455px;width:260px;height:230px;transform:rotate(3deg);z-index:2"><img src="${P('parents')}" style="object-position:50% 38%">${cap('MAA-BAAP', 'Ghar par sikhao')}</div>`,
  5: `<div style="position:absolute;left:48px;top:36px;width:640px">
      <span class="k" style="font-size:24px;padding:9px 20px">🔥 INTERVIEW SPECIAL</span>
      <div class="h" style="font-size:62px;margin-top:16px;line-height:1.1">Interview ke<br><u>Sawal-Jawab</u></div>
      <div class="h" style="font-size:96px;margin-top:0;line-height:1;color:#fff;letter-spacing:1px">READY<span style="color:#f0c36a">.</span></div>
      <div style="margin-top:12px;font-size:25px;font-weight:700;line-height:1.35;color:#f0c36a">Hinglish mein · Ratna nahi, samajh ke bolo</div>
      <div style="margin-top:18px;display:inline-flex;align-items:center;gap:14px;background:linear-gradient(90deg,#f0c36a,#ffd98a);color:#0b1630;border-radius:14px;padding:12px 20px;font-weight:700;font-size:26px;line-height:1.2"><span style="font-size:38px">🎁</span><span>SAATH MEIN 2 BOOKS<br><span style="font-size:30px">BILKUL FREE!</span></span></div>
    </div>
    <div class="price" style="position:absolute;left:48px;bottom:34px"><div class="a" style="font-size:64px;padding:4px 34px">₹99</div><div class="b" style="font-size:24px;font-weight:700;color:#f0c36a">Sirf ek price<br><span style="font-size:18px;font-weight:600;color:#fff">3 books · 30 paath · PDF · turant download</span></div></div>
    <div class="card" style="left:716px;top:26px;width:528px;height:410px;transform:rotate(-2deg);z-index:3;border:5px solid #f0c36a;box-shadow:0 0 0 6px rgba(240,195,106,.25),0 0 60px rgba(240,195,106,.55),0 18px 40px rgba(0,0,0,.5)"><img src="${P('interview')}" style="object-position:50% 35%">${cap('INTERVIEW BOOK', 'Har sawal ka jawab, ready')}</div>
    <div style="position:absolute;left:920px;top:420px;z-index:9;width:56px;height:56px;border-radius:50%;background:#f0c36a;color:#0b1630;font-weight:700;font-size:44px;line-height:52px;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,.5)">+</div>
    <div class="card" style="left:700px;top:462px;width:252px;height:226px;transform:rotate(-3deg);z-index:2;border-color:#f0c36a"><img src="${P('kids')}" style="object-position:50% 25%"><div class="free">🎁 FREE</div>${cap('BACCHE BOOK', 'Class mein himmat')}</div>
    <div class="card" style="left:985px;top:462px;width:262px;height:226px;transform:rotate(3deg);z-index:2;border-color:#f0c36a"><img src="${P('parents')}" style="object-position:50% 38%"><div class="free">🎁 FREE</div>${cap('MAA-BAAP BOOK', 'Ghar par sikhao')}</div>`,
  6: `<div style="position:absolute;left:48px;top:36px;width:640px">
      <span class="k" style="font-size:24px;padding:9px 20px">🔥 INTERVIEW SPECIAL</span>
      <div class="h" style="font-size:62px;margin-top:16px;line-height:1.1">Interview ke<br><u>Sawal-Jawab</u></div>
      <div class="h" style="font-size:96px;margin-top:0;line-height:1;color:#fff;letter-spacing:1px">READY<span style="color:#f0c36a">.</span></div>
      <div style="margin-top:12px;font-size:25px;font-weight:700;line-height:1.35;color:#f0c36a">Hinglish mein · Ratna nahi, samajh ke bolo</div>
      <div style="margin-top:18px;display:inline-flex;align-items:center;gap:14px;background:linear-gradient(90deg,#f0c36a,#ffd98a);color:#0b1630;border-radius:14px;padding:12px 20px;font-weight:700;font-size:26px;line-height:1.2"><span style="font-size:38px">🎁</span><span>SAATH MEIN 2 BOOKS<br><span style="font-size:30px">BILKUL FREE!</span></span></div>
    </div>
    <div style="position:absolute;left:48px;bottom:30px;display:flex;align-items:center;gap:20px">
      <div style="width:176px;height:176px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe3a0,#f0c36a 60%,#d9a83f);color:#0b1630;text-align:center;box-shadow:0 0 0 6px rgba(240,195,106,.3),0 10px 30px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid #fff;transform:rotate(-6deg)"><div style="font-size:20px;font-weight:700;letter-spacing:3px">SIRF</div><div style="font-size:70px;font-weight:700;line-height:1">₹99</div><div style="font-size:15px;font-weight:700;letter-spacing:1px">3 BOOKS</div></div>
      <div style="font-size:23px;font-weight:700;line-height:1.45;color:#fff"><span style="color:#f0c36a">✔</span> 30 paath · Hindi + English<br><span style="color:#f0c36a">✔</span> PDF · turant download<br><span style="color:#f0c36a">✔</span> Ek baar do, teeno paao</div></div>
    <div class="card" style="left:716px;top:26px;width:528px;height:410px;transform:rotate(-2deg);z-index:3;border:5px solid #f0c36a;box-shadow:0 0 0 6px rgba(240,195,106,.25),0 0 60px rgba(240,195,106,.55),0 18px 40px rgba(0,0,0,.5)"><img src="${P('interview')}" style="object-position:50% 35%">${cap('INTERVIEW BOOK', 'Har sawal ka jawab, ready')}</div>
    <div style="position:absolute;left:920px;top:420px;z-index:9;width:56px;height:56px;border-radius:50%;background:#f0c36a;color:#0b1630;font-weight:700;font-size:44px;line-height:52px;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,.5)">+</div>
    <div class="card" style="left:700px;top:462px;width:252px;height:226px;transform:rotate(-3deg);z-index:2;border-color:#f0c36a"><img src="${P('kids')}" style="object-position:50% 25%"><div class="free">🎁 FREE</div>${cap('BACCHE BOOK', 'Class mein ab<br>haath uthao!')}</div>
    <div class="card" style="left:985px;top:462px;width:262px;height:226px;transform:rotate(3deg);z-index:2;border-color:#f0c36a"><img src="${P('parents')}" style="object-position:50% 38%"><div class="free">🎁 FREE</div>${cap('MAA-BAAP BOOK', 'Ghar par sikhao,<br>bina tuition')}</div>`,
  7: `<div style="position:absolute;left:48px;top:36px;width:640px">
      <span class="k" style="font-size:24px;padding:9px 20px">🔥 INTERVIEW SPECIAL</span>
      <div class="h" style="font-size:62px;margin-top:16px;line-height:1.1">Interview ke<br><u>Sawal-Jawab</u></div>
      <div class="h" style="font-size:96px;margin-top:0;line-height:1;color:#fff;letter-spacing:1px">READY<span style="color:#f0c36a">.</span></div>
      <div style="margin-top:12px;font-size:25px;font-weight:700;line-height:1.35;color:#f0c36a">Hinglish mein · Ratna nahi, samajh ke bolo</div>
      <div style="margin-top:18px;display:inline-flex;align-items:center;gap:14px;background:linear-gradient(90deg,#f0c36a,#ffd98a);color:#0b1630;border-radius:14px;padding:12px 20px;font-weight:700;font-size:26px;line-height:1.2"><span style="font-size:38px">🎁</span><span>SAATH MEIN 2 BOOKS<br><span style="font-size:30px">BILKUL FREE!</span></span></div>
    </div>
    <div style="position:absolute;left:48px;bottom:30px;display:flex;align-items:center;gap:20px">
      <div style="width:176px;height:176px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe3a0,#f0c36a 60%,#d9a83f);color:#0b1630;text-align:center;box-shadow:0 0 0 6px rgba(240,195,106,.3),0 10px 30px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;justify-content:center;border:4px solid #fff;transform:rotate(-6deg)"><div style="font-size:20px;font-weight:700;letter-spacing:3px">SIRF</div><div style="font-size:78px;font-weight:700;line-height:1">₹99</div><div style="font-size:15px;font-weight:700;letter-spacing:1px">EK BAAR KA</div></div>
      <div style="font-size:25px;font-weight:700;line-height:1.5;color:#fff"><div><span style="font-size:27px">📚</span> <span style="color:#f0c36a">30 Paath</span> · Hindi + English</div><div><span style="font-size:27px">📲</span> Mobile par <span style="color:#f0c36a">turant</span> download</div><div><span style="font-size:27px">🎁</span> <span style="color:#f0c36a">3 Books</span> · ek hi price mein</div></div></div>
    <div class="card" style="left:716px;top:26px;width:528px;height:410px;transform:rotate(-2deg);z-index:3;border:5px solid #f0c36a;box-shadow:0 0 0 6px rgba(240,195,106,.25),0 0 60px rgba(240,195,106,.55),0 18px 40px rgba(0,0,0,.5)"><img src="${P('interview')}" style="object-position:50% 35%">${cap('INTERVIEW BOOK', 'Har sawal ka jawab, ready')}</div>
    <div style="position:absolute;left:920px;top:420px;z-index:9;width:56px;height:56px;border-radius:50%;background:#f0c36a;color:#0b1630;font-weight:700;font-size:44px;line-height:52px;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,.5)">+</div>
    <div class="card" style="left:700px;top:462px;width:252px;height:226px;transform:rotate(-3deg);z-index:2;border-color:#f0c36a"><img src="${P('kids')}" style="object-position:50% 25%"><div class="free">🎁 FREE</div>${cap('BACCHE BOOK', 'Class mein sabse<br>tez bano!')}</div>
    <div class="card" style="left:985px;top:462px;width:262px;height:226px;transform:rotate(3deg);z-index:2;border-color:#f0c36a"><img src="${P('parents')}" style="object-position:50% 38%"><div class="free">🎁 FREE</div>${cap('MAA-BAAP BOOK', 'Bina tuition,<br>khud padhao')}</div>`,
  8: `<div style="position:absolute;left:44px;top:30px;width:660px">
      <span class="k" style="font-size:30px;padding:10px 24px">🔥 INTERVIEW SPECIAL</span>
      <div class="h" style="font-size:80px;margin-top:10px;line-height:1.04">Interview ke<br><u>Sawal-Jawab</u></div>
      <div class="h" style="font-size:118px;line-height:1;letter-spacing:1px">READY<span style="color:#f0c36a">.</span></div>
      <div style="margin-top:14px;display:inline-flex;align-items:center;gap:16px;background:linear-gradient(90deg,#f0c36a,#ffd98a);color:#0b1630;border-radius:18px;padding:12px 26px;font-weight:700;font-size:42px;line-height:1.1"><span style="font-size:56px">🎁</span><span>2 BOOKS FREE!</span></div>
    </div>
    <div style="position:absolute;left:44px;bottom:10px;display:flex;align-items:center;gap:22px">
      <div style="width:190px;height:190px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe3a0,#f0c36a 60%,#d9a83f);color:#0b1630;text-align:center;box-shadow:0 0 0 7px rgba(240,195,106,.3),0 10px 30px rgba(0,0,0,.5);display:flex;flex-direction:column;align-items:center;justify-content:center;border:5px solid #fff;transform:rotate(-6deg)"><div style="font-size:26px;font-weight:700;letter-spacing:3px">SIRF</div><div style="font-size:84px;font-weight:700;line-height:1">₹99</div><div style="font-size:19px;font-weight:700;letter-spacing:1px">EK BAAR KA</div></div>
      <div style="font-size:30px;font-weight:700;line-height:1.35;color:#fff">3 Books · 30 Paath<br><span style="color:#f0c36a">Hindi + English · PDF</span></div></div>
    <div class="card" style="left:730px;top:24px;width:520px;height:420px;transform:rotate(-2deg);z-index:3;border:6px solid #f0c36a;box-shadow:0 0 0 7px rgba(240,195,106,.25),0 0 70px rgba(240,195,106,.6),0 18px 40px rgba(0,0,0,.5)"><img src="${P('interview')}" style="object-position:50% 35%">${cap('INTERVIEW BOOK', 'Har sawal ka jawab')}</div>
    <div style="position:absolute;left:935px;top:424px;z-index:9;width:62px;height:62px;border-radius:50%;background:#f0c36a;color:#0b1630;font-weight:700;font-size:50px;line-height:58px;text-align:center;box-shadow:0 6px 16px rgba(0,0,0,.5)">+</div>
    <div class="card" style="left:712px;top:466px;width:258px;height:232px;transform:rotate(-3deg);z-index:2;border-color:#f0c36a"><img src="${P('kids')}" style="object-position:50% 25%"><div class="free" style="font-size:30px;padding:6px 20px 6px 14px">🎁 FREE</div>${cap('BACCHE', 'Class mein sabse tez')}</div>
    <div class="card" style="left:994px;top:466px;width:262px;height:232px;transform:rotate(3deg);z-index:2;border-color:#f0c36a"><img src="${P('parents')}" style="object-position:50% 38%"><div class="free" style="font-size:30px;padding:6px 20px 6px 14px">🎁 FREE</div>${cap('MAA-BAAP', 'Bina tuition')}</div>`,

};

(async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch();
  const q = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const id of Object.keys(L)) {
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${L[id]}</body></html>`;
    fs.writeFileSync(`${O}/photo-cover-${id}.html`, html);
    await q.goto(`file://${O}/photo-cover-${id}.html`);
    await q.evaluate(() => document.fonts.ready);
    await q.waitForTimeout(500);
    await q.screenshot({ path: `${O}/photo-cover-${id}-1280x720.png` });
  }
  await b.close();
  console.log('ok');
})();
