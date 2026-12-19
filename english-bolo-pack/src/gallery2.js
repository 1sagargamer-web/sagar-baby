// Hook-style gallery images (1280x720): real sentences from the lessons shown as chat cards.
// Usage: NODE_PATH=$(npm root -g) node src/gallery2.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const R = path.join(__dirname, '..');
const O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;

// Look up a real sentence [en, hi, say] from the lesson data so nothing is typed by hand.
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
*{box-sizing:border-box}
body{margin:0;width:1280px;height:720px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:radial-gradient(circle at 80% 20%,#2a4a8a,#0b1630 68%)}
.tag{position:absolute;left:54px;top:50px;font-weight:700;font-size:20px;letter-spacing:1.4px;padding:8px 18px;border-radius:8px;background:var(--c)}
.h{position:absolute;left:54px;top:122px;width:560px;font-family:PF;font-weight:700;font-size:50px;line-height:1.18}
.h u{text-decoration:none;color:#f0c36a}
.sub{position:absolute;left:54px;top:380px;width:520px;font-size:24px;line-height:1.45;font-weight:600;color:#d9e1f1}
.sub b{color:#f0c36a}
.foot{position:absolute;left:54px;bottom:42px;font-size:20px;font-weight:700;background:#f0c36a;color:#0b1630;padding:9px 18px;border-radius:10px}
.card{display:flex;flex-direction:column;justify-content:center;position:absolute;left:640px;top:48px;width:590px;height:624px;background:#fff;color:#111;border-radius:26px;box-shadow:0 22px 60px rgba(0,0,0,.55);padding:26px 28px;overflow:hidden}
.q{display:inline-block;background:#e8ecf5;border-radius:18px 18px 18px 4px;padding:11px 18px;font-weight:700;font-size:23px;margin-bottom:16px}
.q small{display:block;font-size:13px;letter-spacing:2px;color:#5a6a8a;margin-bottom:2px}
.a{background:#eaf7ee;border-radius:18px 18px 4px 18px;padding:11px 18px;margin:0 0 12px 36px}
.a .en{font-weight:700;font-size:22px;color:#0b3d1f}
.a .hi{font-family:ND;font-size:17px;color:#333;margin-top:1px}
.a .say{font-family:ND;font-weight:700;font-size:16px;color:#b5760b;margin-top:1px}
.row{border-bottom:1.5px solid #e6e1d2;padding:9px 0}
.row:last-child{border:0}
.row .en{font-weight:700;font-size:24px;color:#0b1630}
.row .hi{font-family:ND;font-size:17px;color:#444}
.row .say{font-family:ND;font-weight:700;font-size:16px;color:#b5760b}
.chip{display:inline-block;background:#eef1f8;border:1.5px solid #cdd5e8;border-radius:99px;padding:7px 15px;font-weight:600;font-size:18px;margin:0 8px 9px 0;color:#0b1630}
.x{display:flex;align-items:center;gap:14px;background:#fdecee;border-radius:14px;padding:13px 18px;margin-bottom:12px;font-weight:700;font-size:25px;color:#8a1020}
.x i{font-style:normal;font-size:28px}
.note{font-size:19px;line-height:1.45;font-weight:600;color:#222;margin-top:6px}
.lab{font-size:14px;font-weight:700;letter-spacing:2px;color:#5a6a8a;margin:8px 0 8px}
.cvr{position:absolute;border-radius:16px;overflow:hidden;border:3px solid #fff;box-shadow:0 18px 44px rgba(0,0,0,.6)}
.cvr img{width:100%;height:100%;display:block}
.lbl{position:absolute;text-align:center;font-weight:700;font-size:21px;line-height:1.3}
.lbl i{display:block;font-style:normal;font-size:15px;color:#f0c36a;letter-spacing:1.5px}
`;

const A = (en) => { const [e, h, s] = find(en); return `<div class="a"><div class="en">${e}</div><div class="hi">${h}</div><div class="say">${s}</div></div>`; };
const Rw = (en) => { const [e, h, s] = find(en); return `<div class="row"><div class="en">${e}</div><div class="hi">${h}</div><div class="say">${s}</div></div>`; };

const slides = {
  1: `<div class="tag" style="--c:#2f5fd0">📘 INTERVIEW KE SAWAL-JAWAB</div>
      <div class="h">HR ne poochha:<br><u>“Why should<br>we hire you?”</u></div>
      <div class="sub">Aap kya bologe?<br><b>Ready jawab andar hai.</b></div>
      <div class="foot">Hindi matlab + bolne ka tareeka saath mein</div>
      <div class="card"><div style="zoom:1.12"><div class="q"><small>HR</small>Why should we hire you?</div>
        ${A('I am a fast learner.')}${A('I will give my best every day.')}${A('I am honest and I follow rules.')}</div></div>`,
  2: `<div class="tag" style="--c:#2f5fd0">📘 INTERVIEW KE SAWAL-JAWAB</div>
      <div class="h">Salary ka sawal<br>aaya. <u>Ab kya<br>bolein?</u></div>
      <div class="sub">Jawab bhi, aur <b>HR se kaun se<br>sawal poochhne hain</b>, dono.</div>
      <div class="foot">Lesson 6: Salary ki baat</div>
      <div class="card"><div style="zoom:1.18"><div class="q"><small>HR</small>What is your expected salary?</div>
        ${A('As a fresher, I am open to discussion.')}
        <div class="lab">AAP BHI POOCHH SAKTE HAIN</div>
        <span class="chip">What are the working hours?</span><span class="chip">Is there any training?</span><span class="chip">Is there a bonus or incentive?</span><span class="chip">Is there a chance to grow?</span></div></div>`,
  3: `<div class="tag" style="--c:#d1243a">⚠️ NAQLI JOB OFFER</div>
      <div class="h">Naukri ke liye<br><u>paise maange?</u><br>Ruk jaiye.</div>
      <div class="sub">Interview Book ke aakhri lesson mein <b>naqli offer ki pehchaan</b> bhi hai.</div>
      <div class="foot">Lesson 10: Mock interview + naqli offer</div>
      <div class="card"><div style="zoom:1.32"><div class="lab" style="margin-top:0">YE SAB MAANGE TO SAVDHAAN</div>
        <div class="x"><i>✖</i>“Registration fee”</div><div class="x"><i>✖</i>“Security deposit”</div><div class="x"><i>✖</i>“Training fee”</div>
        <div class="note">Asli company naukri dene ke liye ye paise nahi maangti.</div>
        <div class="note" style="margin-top:14px;color:#0b3d1f">✔ Company ka pata aur website zaroor jaanchein.</div></div></div>`,
  4: `<div class="tag" style="--c:#e07a1f">🎁 FREE: BACHCHON KI BOOK</div>
      <div class="h">Kya aapka bachcha<br>ye <u>5 sentences</u><br>bol sakta hai?</div>
      <div class="sub">Class mein roz kaam aane wale<br>sentences, <b>Hindi matlab ke saath.</b></div>
      <div class="foot">Bachchon ki Book · 10 lessons · FREE</div>
      <div class="card"><div style="zoom:1.05">${Rw('May I come in, Madam?')}${Rw('May I sit down?')}${Rw('May I drink water?')}${Rw('May I go to the washroom?')}${Rw('Thank you, Teacher.')}</div></div>`,
  5: `<div class="tag" style="--c:#1f8a5b">🎁 FREE: MAA-BAAP KI BOOK</div>
      <div class="h">English nahi aati?<br><u>Aaj raat bachche se<br>ye 3 line bolo.</u></div>
      <div class="sub">Bolne ka tareeka <b>Hindi mein likha hai</b>, padhte jaiye.</div>
      <div class="foot">Maa-Baap ki Book · 10 lessons · FREE</div>
      <div class="card"><div style="zoom:1.6">${Rw('Have you done your homework?')}${Rw('Show me your notebook.')}${Rw('Good try. Try once more.')}</div></div>`,
  6: `<div class="tag" style="--c:#c8962e;color:#0b1630">📦 ₹99 MEIN 3 BOOKS</div>
      <div class="h">Ek khareed.<br><u>Ghar mein jo bhi<br>seekhna chahe.</u></div>
      <div class="sub">Naukri dhoondhne waale, school ke bachche, aur bachche ko padhane waale maa-baap.</div>
      <div class="foot">3 PDF · 30 lessons · Hindi + English</div>
      <div class="cvr" style="left:640px;top:80px;width:178px;height:316px;transform:rotate(-4deg)"><img src="${cv('interview')}"></div>
      <div class="cvr" style="left:828px;top:56px;width:210px;height:373px;z-index:3"><img src="${cv('bachche')}"></div>
      <div class="cvr" style="left:1050px;top:80px;width:178px;height:316px;transform:rotate(4deg)"><img src="${cv('parents')}"></div>
      <div class="lbl" style="left:626px;top:455px;width:210px"><i>NAUKRI KE LIYE</i>Interview ke<br>Sawal-Jawab</div>
      <div class="lbl" style="left:830px;top:455px;width:210px"><i>FREE</i>Bachchon ki Book</div>
      <div class="lbl" style="left:1036px;top:455px;width:210px"><i>FREE</i>Maa-Baap ki Book</div>
      <div class="lbl" style="left:626px;top:590px;width:610px;font-size:16px;font-weight:600;color:#d9e1f1">PDF sirf khareedne waale ke parivaar ke liye hai</div>`,
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  for (const [k, body] of Object.entries(slides)) {
    const f = `${O}/gallery2-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
    await page.goto('file://' + f);
    await page.waitForTimeout(400);
    const over = await page.evaluate(() => { const c = document.querySelector('.card'); return c ? c.scrollHeight > c.clientHeight + 1 : false; });
    await page.screenshot({ path: `${O}/gallery2-${k}-1280x720.png` });
    console.log('gallery2', k, over ? 'CARD OVERFLOW' : 'ok');
  }
  await browser.close();
})();
