// Gallery v3 (1280x720): hook headline + cartoon characters on the left, real lesson sentences on the right.
// Usage: NODE_PATH=$(npm root -g) node src/gallery3.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { character, bubble } = require('./characters');
const R = path.join(__dirname, '..');
const O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;

const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:400;src:url('file://${R}/fonts/poppins-latin-400-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:radial-gradient(circle at 80% 20%,#2a4a8a,#0b1630 68%)}
.tag{position:absolute;left:54px;top:46px;font-weight:700;font-size:20px;letter-spacing:1.4px;padding:8px 18px;border-radius:8px;background:var(--c)}
.h{position:absolute;left:54px;top:108px;width:560px;font-family:PF;font-weight:700;font-size:46px;line-height:1.17}
.h u{text-decoration:none;color:#f0c36a}
.stage{position:absolute;left:30px;top:292px;width:570px;height:336px}
.foot{position:absolute;left:54px;bottom:30px;font-size:19px;font-weight:700;background:#f0c36a;color:#0b1630;padding:9px 18px;border-radius:10px}
.card{display:flex;flex-direction:column;justify-content:center;position:absolute;left:640px;top:48px;width:590px;height:624px;background:#fff;color:#111;border-radius:26px;box-shadow:0 22px 60px rgba(0,0,0,.55);padding:26px 28px;overflow:hidden}
.lab{font-size:14px;font-weight:700;letter-spacing:2px;color:#5a6a8a;margin:0 0 10px}
.row{border-bottom:1.5px solid #e6e1d2;padding:9px 0}
.row:last-child{border:0}
.row .en{font-weight:700;font-size:24px;color:#0b1630}
.row .hi{font-family:ND;font-size:17px;color:#444}
.row .say{font-family:ND;font-weight:700;font-size:16px;color:#b5760b}
.x{display:flex;align-items:center;gap:14px;background:#fdecee;border-radius:14px;padding:13px 18px;margin-bottom:12px;font-weight:700;font-size:25px;color:#8a1020}
.x i{font-style:normal;font-size:28px}
.note{font-size:19px;line-height:1.45;font-weight:600;color:#222;margin-top:6px}
.cvr{position:absolute;border-radius:16px;overflow:hidden;border:3px solid #fff;box-shadow:0 18px 44px rgba(0,0,0,.6)}
.cvr img{width:100%;height:100%;display:block}
.lbl{position:absolute;text-align:center;font-weight:700;font-size:21px;line-height:1.3}
.lbl i{display:block;font-style:normal;font-size:15px;color:#f0c36a;letter-spacing:1.5px}
.rib{position:absolute;z-index:6;background:#f0c36a;color:#0b1630;font-weight:700;font-size:19px;padding:5px 14px 5px 10px;border-radius:0 10px 10px 0;box-shadow:0 4px 10px rgba(0,0,0,.45)}
.chk{position:absolute;left:54px;top:350px;font-size:25px;font-weight:600;line-height:1.7}
.chk b{color:#f0c36a;margin-right:10px}
.coin{position:absolute;left:402px;top:452px;width:158px;height:158px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#0b1630;text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.5);border:4px solid #fff3cf;transform:rotate(-8deg)}
.coin s{display:block;text-decoration:none;font-weight:700;font-size:15px;letter-spacing:1.5px;margin-top:26px}
.coin big{display:block;font-weight:700;font-size:52px;line-height:1.05}
.coin small{display:block;font-weight:700;font-size:14px}
`;

const Rw = (en) => { const [e, h, s] = find(en); return `<div class="row"><div class="en">${e}</div><div class="hi">${h}</div><div class="say">${s}</div></div>`; };
const rows = (arr, z) => `<div class="card"><div style="zoom:${z}">${arr.map(Rw).join('')}</div></div>`;

// stage: two characters (left asks, right answers) with speech bubbles, drawn at large size.
function stage(l, r, bl, br) {
  const bgc = '<defs><radialGradient id="g" cx="50%" cy="60%" r="55%"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><ellipse cx="285" cy="240" rx="280" ry="150" fill="url(#g)"/>';
  const sh = '<ellipse cx="130" cy="325" rx="72" ry="9" fill="#000" opacity=".3"/><ellipse cx="440" cy="325" rx="72" ry="9" fill="#000" opacity=".3"/>';
  return `<svg class="stage" viewBox="0 0 570 336" xmlns="http://www.w3.org/2000/svg">${bgc}${sh}
    ${character(l[0], { x: 130, y: 322, mood: l[1] || 'smile', wave: !!l[2], scale: 1.1 })}
    ${character(r[0], { x: 440, y: 322, mood: r[1] || 'smile', flip: true, wave: !!r[2], scale: 1.1 })}
    ${bubble(bl, { x: 8, y: 0, w: 270, tail: 'left', size: 21 })}
    ${bubble(br, { x: 292, y: 10, w: 270, tail: 'right', size: 21 })}
  </svg>`;
}
const T = (c, t, color) => `<div class="tag" style="--c:${c}${color ? ';color:' + color : ''}">${t}</div>`;
const H = (t) => `<div class="h">${t}</div>`;
const F = (t) => `<div class="foot">${t}</div>`;

const BLUE = '#2f5fd0', ORG = '#e07a1f', GRN = '#1f8a5b', RED = '#d1243a';
const slides = {
  1: T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB') + H('Interview ka pehla<br>sawal aaya.<br><u>Aur dimaag blank?</u>') +
     stage(['sharma'], ['rohan', 'worried'], 'Tell me about yourself.', 'Umm... uhh...') + F('Lesson 1: Tell me about yourself') +
     rows(['Good morning, Sir. Thank you for this opportunity.', 'My name is Rohan Verma.', 'I have completed my graduation.', 'I am a fresher, but I am a quick learner.'], 1.12),
  2: T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB') + H('HR ne poochha:<br><u>“Why should<br>we hire you?”</u>') +
     stage(['sharma', 'open'], ['rohan', 'worried'], 'Why should we hire you?', 'Umm... what to say?') + F('Lesson 5: Why should we hire you?') +
     rows(['I am a fast learner.', 'I will give my best every day.', 'I am honest and I follow rules.', 'I am ready to learn new skills.'], 1.3),
  3: T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB') + H('Salary ka sawal<br>aaya. <u>Ab kya<br>bolein?</u>') +
     stage(['sharma'], ['rohan', 'worried'], 'What is your expected salary?', 'Kitna bolun...?') + F('Lesson 6: Salary ki baat') +
     rows(['As a fresher, I am open to discussion.', 'I expect a salary as per company norms.', 'What are the working hours?', 'Is there a chance to grow?'], 1.2),
  4: T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB') + H('Sawal samajh<br>nahi aaya?<br><u>Chup mat rahiye.</u>') +
     stage(['sharma', 'open'], ['rohan', 'worried'], 'Where do you see yourself in five years?', 'Samajh nahi aaya!') + F('Lesson 7: Could you repeat that?') +
     rows(['Sorry, could you repeat that, please?', 'Could you speak a little slowly?', 'Let me think for a moment.', 'I am not sure, but I can learn it.'], 1.3),
  5: T(RED, '⚠️ NAQLI JOB OFFER') + H('Naukri ke liye<br><u>paise maange?</u><br>Ruk jaiye.') +
     stage(['sharma'], ['rohan', 'worried'], 'Job pakki! Pehle paise bhejo.', 'Kya ye asli hai?') + F('Lesson 10: Mock interview + naqli offer') +
     `<div class="card"><div style="zoom:1.3"><div class="lab">YE SAB MAANGE TO SAVDHAAN</div>
        <div class="x"><i>✖</i>“Registration fee”</div><div class="x"><i>✖</i>“Security deposit”</div><div class="x"><i>✖</i>“Training fee”</div>
        <div class="note">Asli company naukri dene ke liye ye paise nahi maangti.</div>
        <div class="note" style="margin-top:14px;color:#0b3d1f">✔ Company ka pata aur website zaroor jaanchein.</div></div></div>`,
  6: T(ORG, '🎁 FREE: BACHCHON KI BOOK') + H('Class mein bachcha<br><u>bolne se darta</u><br>hai?') +
     stage(['chintu', 'worried', true], ['priya'], 'May I go to the washroom?', 'Yes, you may go.') + F('Bachchon ki Book · 10 lessons · FREE') +
     rows(['May I come in, Madam?', 'May I sit down?', 'May I drink water?', 'May I go to the washroom?', 'Thank you, Teacher.'], 1.05),
  7: T(ORG, '🎁 FREE: BACHCHON KI BOOK') + H('Teacher ne samjhaya,<br><u>par samajh<br>nahi aaya?</u>') +
     stage(['chintu', 'worried', true], ['priya'], 'Madam, I do not understand.', 'Okay, I will explain again.') + F('Bachchon ki Book · Lesson 3') +
     rows(['Madam, I have a doubt.', 'I do not understand.', 'Please say it again.', 'Please speak slowly.'], 1.25),
  8: T(GRN, '🎁 FREE: MAA-BAAP KI BOOK') + H('English nahi aati?<br><u>Aaj raat bachche se<br>ye 3 line bolo.</u>') +
     stage(['sunita', 'open'], ['chintu', 'smile', true], 'Have you done your homework?', 'Yes, Mummy. Please check it.') + F('Maa-Baap ki Book · 10 lessons · FREE') +
     rows(['Have you done your homework?', 'Show me your notebook.', 'Good try. Try once more.'], 1.55),
  9: T(GRN, '🎁 FREE: MAA-BAAP KI BOOK') + H('Bachche ne galti ki.<br><u>Daantne ki jagah</u><br>kya bolein?') +
     stage(['chintu', 'worried'], ['sunita', 'smile', true], 'Sorry, I made a mistake.', 'It is okay. Try again.') + F('Maa-Baap ki Book · Lesson 5') +
     rows(['It is okay. Try again.', 'Mistakes help us learn.', 'Do not be afraid.', 'Let us say it together.'], 1.25),
  10: T('#c8962e', '📦 ₹99 MEIN 3 BOOKS', '#0b1630') + H('Ek khareed.<br><u>Ghar mein jo bhi<br>seekhna chahe.</u>') +
     `<div class="chk"><div><b>✔</b>Interview ke Sawal-Jawab</div><div><b>✔</b>Bachchon ki Book <span style="color:#f0c36a">FREE</span></div><div><b>✔</b>Maa-Baap ki Book <span style="color:#f0c36a">FREE</span></div></div>
      <div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div>` + F('3 PDF · 30 lessons · Hindi + English') +
     `<div class="cvr" style="left:640px;top:80px;width:178px;height:316px;transform:rotate(-4deg)"><img src="${cv('interview')}"></div>
      <div class="cvr" style="left:828px;top:56px;width:210px;height:373px;z-index:3"><img src="${cv('bachche')}"></div>
      <div class="cvr" style="left:1050px;top:80px;width:178px;height:316px;transform:rotate(4deg)"><img src="${cv('parents')}"></div>
      <div class="rib" style="left:824px;top:384px">🎁 FREE</div><div class="rib" style="left:1046px;top:352px">🎁 FREE</div>
      <div class="lbl" style="left:626px;top:455px;width:210px"><i>NAUKRI KE LIYE</i>Interview ke<br>Sawal-Jawab</div>
      <div class="lbl" style="left:830px;top:455px;width:210px"><i>BACHCHON KE LIYE</i>Bachchon ki Book</div>
      <div class="lbl" style="left:1036px;top:455px;width:210px"><i>MAA-BAAP KE LIYE</i>Maa-Baap ki Book</div>
      <div class="lbl" style="left:626px;top:590px;width:610px;font-size:16px;font-weight:600;color:#d9e1f1">PDF sirf khareedne waale ke parivaar ke liye hai</div>`,
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  for (const [k, body] of Object.entries(slides)) {
    const f = `${O}/gallery3-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
    await page.goto('file://' + f);
    await page.waitForTimeout(400);
    const over = await page.evaluate(() => { const c = document.querySelector('.card'); return c ? c.scrollHeight > c.clientHeight + 1 : false; });
    await page.screenshot({ path: `${O}/gallery3-${k}-1280x720.png` });
    console.log('gallery3', k, over ? 'CARD OVERFLOW' : 'ok');
  }
  await browser.close();
})();
