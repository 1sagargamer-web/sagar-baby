// Gallery v4: mobile-safe. Superprofile crops gallery photos to a centre SQUARE on phones,
// so every design lives inside the centre 720x720 of a 1280x720 canvas (works for 16:9 and 1:1 views).
// Big text, 2 sentences per photo. Files are named gal-01..gal-10 in the order they should appear.
// Usage: NODE_PATH=$(npm root -g) node src/gallery4.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { character } = require('./characters');
// local speech bubble: text baseline sits lower than in the PDF version so big text is not cut at the top
function bubble(text, { x, y, w, tail = 'left', size = 26 }) {
  const max = Math.max(8, Math.floor(w / (size * 0.56)));
  const lines = []; let cur = '';
  for (const wd of text.split(' ')) { if ((cur + ' ' + wd).trim().length > max) { lines.push(cur.trim()); cur = wd; } else cur += ' ' + wd; }
  if (cur.trim()) lines.push(cur.trim());
  const lh = size + 5, h = lines.length * lh + 20, tx = tail === 'left' ? 30 : w - 30;
  const t = lines.map((l, i) => `<text x="${w / 2}" y="${size + 8 + i * lh}" text-anchor="middle" font-family="Baloo 2, Poppins, sans-serif" font-weight="700" font-size="${size}" fill="#24304f">${l.replace(/&/g, '&amp;')}</text>`).join('');
  return `<g transform="translate(${x},${y})"><path d="M${tx - 9},${h - 1} L${tx},${h + 16} L${tx + 11},${h - 1}Z" fill="#fff" stroke="#d9d9e8" stroke-width="2"/><rect width="${w}" height="${h}" rx="16" fill="#fff" stroke="#d9d9e8" stroke-width="2"/><rect x="${tx - 8}" y="${h - 3}" width="18" height="5" fill="#fff"/>${t}</g>`;
}
const R = path.join(__dirname, '..');
const O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;

const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:radial-gradient(circle at 50% 30%,#2a4a8a,#0b1630 70%)}
.sq{position:absolute;left:280px;top:0;width:720px;height:720px}
.tag{position:absolute;left:20px;top:18px;font-weight:700;font-size:22px;letter-spacing:1px;padding:7px 16px;border-radius:8px;background:var(--c)}
.ref{position:absolute;right:20px;top:22px;font-weight:600;font-size:19px;color:#d9e1f1}
.h{position:absolute;left:20px;top:68px;width:690px;font-family:PF;font-weight:700;font-size:47px;line-height:1.16}
.h u{text-decoration:none;color:#f0c36a}
.stage{position:absolute;left:0;top:192px;width:720px;height:300px}
.card{position:absolute;left:20px;top:494px;width:680px;height:206px;background:#fff;color:#111;border-radius:22px;box-shadow:0 14px 40px rgba(0,0,0,.5);padding:6px 24px;display:flex;flex-direction:column;justify-content:center}
.row{padding:5px 0;border-bottom:2px solid #e6e1d2}
.row:last-child{border:0}
.row .en{font-weight:700;font-size:29px;line-height:1.15;color:#0b1630}
.row .hi{font-family:ND;font-size:22px;color:#444;line-height:1.3}
.row .say{font-family:ND;font-weight:700;font-size:21px;color:#b5760b;line-height:1.3}
.x{display:flex;align-items:center;gap:12px;background:#fdecee;border-radius:10px;padding:2px 14px;margin-bottom:5px;font-weight:700;font-size:26px;color:#8a1020}
.x i{font-style:normal;font-size:26px}
.note{font-size:21px;line-height:1.2;font-weight:600;color:#0b3d1f;margin-top:2px}
.cvr{position:absolute;border-radius:14px;overflow:hidden;border:3px solid #fff;box-shadow:0 16px 40px rgba(0,0,0,.6)}
.cvr img{width:100%;height:100%;display:block}
.rib{position:absolute;z-index:6;background:#f0c36a;color:#0b1630;font-weight:700;font-size:22px;padding:5px 14px 5px 10px;border-radius:0 10px 10px 0;box-shadow:0 4px 10px rgba(0,0,0,.45)}
.lbl{position:absolute;text-align:center;font-weight:700;font-size:22px;line-height:1.25;width:230px}
.lbl i{display:block;font-style:normal;font-size:16px;color:#f0c36a;letter-spacing:1.2px;margin-bottom:2px}
.coin{position:absolute;left:520px;top:62px;width:176px;height:176px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#0b1630;text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.5);border:4px solid #fff3cf;transform:rotate(-8deg)}
.coin s{display:block;text-decoration:none;font-weight:700;font-size:18px;letter-spacing:1.5px;margin-top:28px}
.coin big{display:block;font-weight:700;font-size:62px;line-height:1.05}
.coin small{display:block;font-weight:700;font-size:17px}
.chip{position:absolute;left:20px;bottom:18px;font-size:24px;font-weight:700;background:#f0c36a;color:#0b1630;padding:8px 18px;border-radius:10px}
`;

const Rw = (en) => { const [e, h, s] = find(en); return `<div class="row"><div class="en">${e}</div><div class="hi">${h}</div><div class="say">${s}</div></div>`; };
const rows = (a) => `<div class="card">${a.map(Rw).join('')}</div>`;
function stage(l, r, bl, br) {
  const bg = '<defs><radialGradient id="g" cx="50%" cy="65%" r="55%"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><ellipse cx="360" cy="250" rx="350" ry="130" fill="url(#g)"/>';
  const sh = '<ellipse cx="170" cy="292" rx="80" ry="10" fill="#000" opacity=".3"/><ellipse cx="550" cy="292" rx="80" ry="10" fill="#000" opacity=".3"/>';
  return `<svg class="stage" viewBox="0 0 720 300" xmlns="http://www.w3.org/2000/svg">${bg}${sh}
    ${character(l[0], { x: 170, y: 290, mood: l[1] || 'smile', wave: !!l[2], scale: 1.0 })}
    ${character(r[0], { x: 550, y: 290, mood: r[1] || 'smile', flip: true, wave: !!r[2], scale: 1.0 })}
    ${bubble(bl, { x: 8, y: 0, w: 340, tail: 'left', size: 26 })}
    ${bubble(br, { x: 372, y: 0, w: 340, tail: 'right', size: 26 })}
  </svg>`;
}
const T = (c, t, ref, col) => `<div class="tag" style="--c:${c}${col ? ';color:' + col : ''}">${t}</div>${ref ? `<div class="ref">${ref}</div>` : ''}`;
const H = (t) => `<div class="h">${t}</div>`;
const BLUE = '#2f5fd0', ORG = '#e07a1f', GRN = '#1f8a5b', RED = '#d1243a';

// key = final file number (order in which they should appear in the gallery)
const slides = {
  '01': T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB', 'Lesson 1') + H('Pehla sawal aaya<br><u>aur dimaag blank?</u>') +
        stage(['sharma'], ['rohan', 'worried'], 'Tell me about yourself.', 'Umm... uhh...') + rows(['My name is Rohan Verma.', 'I have completed my graduation.']),
  '02': T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB', 'Lesson 5') + H('“Why should we hire you?”<br><u>Aap kya bologe?</u>') +
        stage(['sharma', 'open'], ['rohan', 'worried'], 'Why should we hire you?', 'Umm... what to say?') + rows(['I am a fast learner.', 'I will give my best every day.']),
  '03': T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB', 'Lesson 6') + H('Salary ka sawal aaya.<br><u>Ab kya bolein?</u>') +
        stage(['sharma'], ['rohan', 'worried'], 'What is your expected salary?', 'Kitna bolun...?') + rows(['As a fresher, I am open to discussion.', 'What are the working hours?']),
  '04': T(ORG, '🎁 FREE: BACHCHON KI BOOK', 'Lesson 2') + H('Bachcha class mein<br><u>bolne se darta hai?</u>') +
        stage(['chintu', 'worried', true], ['priya'], 'May I go to the washroom?', 'Yes, you may go.') + rows(['May I come in, Madam?', 'May I go to the washroom?']),
  '05': T(GRN, '🎁 FREE: MAA-BAAP KI BOOK', 'Lesson 1') + H('English nahi aati?<br><u>Aaj raat ye 2 line bolo.</u>') +
        stage(['sunita', 'open'], ['chintu', 'smile', true], 'Have you done your homework?', 'Yes, Mummy. Please check it.') + rows(['Have you done your homework?', 'Show me your notebook.']),
  '06': T(RED, '⚠️ NAQLI JOB OFFER', 'Lesson 10') + H('Naukri ke liye paise<br><u>maange? Ruk jaiye.</u>') +
        stage(['sharma'], ['rohan', 'worried'], 'Job pakki! Pehle paise bhejo.', 'Kya ye asli hai?') +
        `<div class="card"><div class="x"><i>✖</i>“Registration fee”</div><div class="x"><i>✖</i>“Security deposit”</div><div class="x"><i>✖</i>“Training fee”</div><div class="note">✔ Asli company naukri ke liye ye paise nahi maangti.</div></div>`,
  '07': T(BLUE, '📘 INTERVIEW KE SAWAL-JAWAB', 'Lesson 7') + H('Sawal samajh nahi aaya?<br><u>Chup mat rahiye.</u>') +
        stage(['sharma', 'open'], ['rohan', 'worried'], 'Where do you see yourself in five years?', 'Samajh nahi aaya!') + rows(['Sorry, could you repeat that, please?', 'Let me think for a moment.']),
  '08': T(ORG, '🎁 FREE: BACHCHON KI BOOK', 'Lesson 3') + H('Teacher ne samjhaya,<br><u>par samajh nahi aaya?</u>') +
        stage(['chintu', 'worried', true], ['priya'], 'Madam, I do not understand.', 'Okay, I will explain again.') + rows(['I do not understand.', 'Please say it again.']),
  '09': T(GRN, '🎁 FREE: MAA-BAAP KI BOOK', 'Lesson 5') + H('Bachche ne galti ki?<br><u>Daantne ki jagah bolo:</u>') +
        stage(['chintu', 'worried'], ['sunita', 'smile', true], 'Sorry, I made a mistake.', 'It is okay. Try again.') + rows(['It is okay. Try again.', 'Mistakes help us learn.']),
  '10': T('#c8962e', '📦 ₹99 MEIN 3 BOOKS', '', '#0b1630') + H('Ek khareed.<br><u>Ghar mein jo bhi<br>seekhna chahe.</u>').replace('top:68px', '') +
        `<div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div>
         <div class="cvr" style="left:22px;top:252px;width:190px;height:338px;transform:rotate(-3deg)"><img src="${cv('interview')}"></div>
         <div class="cvr" style="left:262px;top:236px;width:200px;height:356px;z-index:3"><img src="${cv('bachche')}"></div>
         <div class="cvr" style="left:508px;top:252px;width:190px;height:338px;transform:rotate(3deg)"><img src="${cv('parents')}"></div>
         <div class="rib" style="left:258px;top:548px">🎁 FREE</div><div class="rib" style="left:504px;top:548px">🎁 FREE</div>
         <div class="lbl" style="left:5px;top:602px"><i>NAUKRI</i>Interview ke Sawal-Jawab</div>
         <div class="lbl" style="left:250px;top:602px"><i>BACHCHE</i>Bachchon ki Book</div>
         <div class="lbl" style="left:490px;top:602px"><i>MAA-BAAP</i>Maa-Baap ki Book</div>`,
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  for (const [k, body] of Object.entries(slides)) {
    const f = `${O}/gal-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="sq">${body}</div></body></html>`);
    await page.goto('file://' + f);
    await page.waitForTimeout(400);
    const over = await page.evaluate(() => { const c = document.querySelector('.card'); return c ? c.scrollHeight > c.clientHeight + 1 : false; });
    await page.screenshot({ path: `${O}/gal-${k}.png` });
    // phone-crop preview (centre square) for checking
    await page.screenshot({ path: `${O}/sq-${k}.png`, clip: { x: 280, y: 0, width: 720, height: 720 } });
    console.log('gal', k, over ? 'CARD OVERFLOW' : 'ok');
  }
  await browser.close();
})();
