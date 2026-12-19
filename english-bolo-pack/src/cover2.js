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
