// Posts G, H, I (4:5, 1080x1350). Each a different idea and look:
//  G = phone "Notes" app with 5 real lines (orange-pink)   H = "10 second ki chuppi" timer ring (black/red)
//  I = GALAT vs SAHI neo-brutalist poster (cream/black)
// Usage: NODE_PATH=$(npm root -g) node src/post7.js  -> out/post-G|H|I-1080x1350.png
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const R = path.join(__dirname, '..');
const O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;

const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };

const base = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;font-family:PP,ND}
.cvr{position:absolute;border-radius:14px;overflow:hidden;border:3px solid #fff;box-shadow:0 14px 30px rgba(0,0,0,.45)}
.cvr img{width:100%;height:100%;display:block}
`;

// ---------- G: Notes app ----------
const G_LINES = ['Good morning, Sir. Thank you for this opportunity.', 'I am a fresher, but I am a quick learner.', 'I will give my best every day.', 'As a fresher, I am open to discussion.', 'Sorry, could you repeat that, please?'].map(find);
const G = {
  css: `
  body{background:linear-gradient(160deg,#ff8a4c 0,#ff4f6d 55%,#c92a5e 100%);color:#fff}
  .gh{position:absolute;left:54px;top:48px;width:980px;font-weight:700;font-size:74px;line-height:1.1;text-shadow:0 4px 18px rgba(120,20,40,.35)}
  .gh span{background:#111;color:#ffd75a;padding:0 14px;border-radius:12px}
  .note{position:absolute;left:60px;top:262px;width:960px;background:#fffbe3;border-radius:40px;box-shadow:0 36px 80px rgba(90,10,30,.5);overflow:hidden}
  .nb{display:flex;justify-content:space-between;align-items:center;padding:22px 34px 8px;font-size:30px;font-weight:600;color:#e0a100}
  .nt{padding:6px 34px 10px;font-weight:700;font-size:46px;color:#1b1b1b}
  .nl{padding:0 34px 18px}
  .nr{display:flex;gap:20px;align-items:flex-start;padding:15px 0;border-bottom:2px solid #efe6b8}
  .nr:last-child{border:0}
  .ck{flex:none;width:44px;height:44px;border-radius:50%;background:#f3b400;color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center;margin-top:4px}
  .en{font-weight:700;font-size:35px;line-height:1.2;color:#111}
  .hi{font-family:ND;font-size:25px;color:#666;line-height:1.35}
  .more{position:absolute;left:54px;top:1052px;width:972px;font-weight:700;font-size:44px;line-height:1.25;text-shadow:0 3px 14px rgba(120,20,40,.4)}
  .more b{background:#111;color:#ffd75a;padding:0 12px;border-radius:10px}
  .pr{position:absolute;left:54px;top:1198px;background:#111;color:#fff;border-radius:24px;padding:12px 34px;font-weight:700;font-size:72px;line-height:1.05;display:flex;align-items:baseline;gap:14px}
  .pr b{color:#ffd75a}.pr small{font-size:28px;font-weight:600;color:#ccc}
  .fr{position:absolute;left:520px;top:1204px;width:520px;font-weight:700;font-size:34px;line-height:1.3}
  .fr em{font-style:normal;display:block;font-weight:600;font-size:25px;opacity:.9}
  `,
  body: `<div class="gh">Interview se pehle <span>ye 5 line</span> yaad kar lo 📝</div>
  <div class="note"><div class="nb"><span>‹ Notes</span><span>⋯</span></div>
   <div class="nt">📝 Interview ke 5 jawab</div>
   <div class="nl">${G_LINES.map((x) => `<div class="nr"><div class="ck">✓</div><div><div class="en">${x[0]}</div><div class="hi">${x[1]}</div></div></div>`).join('')}</div></div>
  <div class="more">Aisi hi <b>280+ sentences</b>, Hindi matlab aur bolne ke tareeke ke saath 👇</div>
  <div class="pr"><b>₹99</b><small>ek baar ka · PDF</small></div>
  <div class="fr">+ 2 Books FREE<em>bachchon aur maa-baap ke liye</em></div>`,
};

// ---------- H: 10 second timer ----------
const H_L = find('I am a fresher, but I am a quick learner.');
const H = {
  css: `
  body{background:radial-gradient(circle at 50% 24%,#4a0d17 0,#17060a 55%,#070304 100%);color:#fff}
  .ring{position:absolute;left:290px;top:60px;width:500px;height:500px}
  .rt{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-family:PF;font-weight:700;font-size:250px;line-height:1;color:#fff}
  .rs{position:absolute;left:0;width:1080px;top:400px;text-align:center;font-weight:700;font-size:26px;letter-spacing:4px;color:#ff6b7d}
  .hh{position:absolute;left:54px;top:590px;width:972px;text-align:center;font-family:PF;font-weight:700;font-size:92px;line-height:1.08}
  .hh span{color:#ff6b7d}
  .hs{position:absolute;left:80px;top:790px;width:920px;text-align:center;font-weight:600;font-size:38px;line-height:1.35;color:#d9c9cc}
  .q{position:absolute;left:54px;top:900px;width:972px;background:rgba(255,255,255,.08);border:2px solid rgba(255,107,125,.6);border-radius:28px;padding:20px 34px}
  .q .l{font-weight:700;font-size:24px;letter-spacing:4px;color:#ff6b7d}
  .q .en{font-weight:700;font-size:44px;line-height:1.2}
  .q .hi{font-family:ND;font-size:30px;color:#d9c9cc;line-height:1.35}
  .q .say{font-family:ND;font-weight:700;font-size:28px;color:#ffd75a;line-height:1.35}
  .pr{position:absolute;left:54px;top:1190px;background:#ffd75a;color:#111;border-radius:22px;padding:12px 34px;font-weight:700;font-size:70px;line-height:1.05;display:flex;align-items:baseline;gap:12px}
  .pr small{font-size:28px;font-weight:600;color:#444}
  .fr{position:absolute;left:520px;top:1196px;width:520px;font-weight:700;font-size:34px;line-height:1.3}
  .fr em{font-style:normal;display:block;font-weight:600;font-size:25px;color:#d9c9cc}
  `,
  body: `<svg class="ring" viewBox="0 0 500 500"><circle cx="250" cy="250" r="225" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="22"/>
    <circle cx="250" cy="250" r="225" fill="none" stroke="#ff4d63" stroke-width="22" stroke-linecap="round" stroke-dasharray="1060 1414" transform="rotate(-90 250 250)"/>
    <g stroke="rgba(255,255,255,.35)" stroke-width="4">${Array.from({ length: 12 }, (_, i) => { const a = i * 30 * Math.PI / 180; return `<line x1="${250 + 190 * Math.sin(a)}" y1="${250 - 190 * Math.cos(a)}" x2="${250 + 172 * Math.sin(a)}" y2="${250 - 172 * Math.cos(a)}"/>`; }).join('')}</g></svg>
  <div class="rt">10</div><div class="rs">SECOND KI CHUPPI</div>
  <div class="hh">HR ke saamne ye<br><span>bahut lambi</span> lagti hai.</div>
  <div class="hs">Ek line pehle se yaad ho, to shuruaat aasaan ho sakti hai 👇</div>
  <div class="q"><div class="l">TELL ME ABOUT YOURSELF · JAWAB</div><div class="en">${H_L[0]}</div><div class="hi">${H_L[1]}</div><div class="say">${H_L[2]}</div></div>
  <div class="pr">₹99<small>ek baar ka · PDF</small></div>
  <div class="fr">Interview ke 10 lessons<em>+ 2 Books FREE (bachche, maa-baap)</em></div>`,
};

// ---------- I: GALAT vs SAHI ----------
const I_Q = find('Sorry, could you repeat that, please?'), I_S = find('As a fresher, I am open to discussion.'), I_W = find('My weakness is that I get nervous while speaking.');
const row = (tag, bad, good) => `<div class="rw"><div class="tg">${tag}</div>
  <div class="bx bad"><div class="lb">✖ GALAT</div><div class="tx">${bad}</div></div>
  <div class="bx good"><div class="lb">✔ SAHI</div><div class="tx">${good[0]}</div><div class="hi">${good[1]}</div></div></div>`;
const I = {
  css: `
  body{background:#f3efe4;color:#111}
  .ih{position:absolute;left:54px;top:46px;width:980px;font-weight:700;font-size:82px;line-height:1.06;letter-spacing:-1px}
  .ih span{background:#ffd75a;padding:0 12px;border:5px solid #111;border-radius:10px;box-shadow:8px 8px 0 #111;display:inline-block;margin-top:8px}
  .rw{position:absolute;left:54px;width:972px;display:grid;grid-template-columns:330px minmax(0,1fr);grid-template-rows:auto;gap:0 18px}
  .tg{grid-column:1/3;font-weight:700;font-size:28px;letter-spacing:3px;margin-bottom:8px}
  .bx{border:5px solid #111;border-radius:22px;padding:14px 20px;box-shadow:8px 8px 0 #111;min-height:150px}
  .bad{background:#ffb4bc}.good{background:#b8f0c8}
  .lb{font-weight:700;font-size:25px;letter-spacing:2px;margin-bottom:4px}
  .tx{font-weight:700;font-size:33px;line-height:1.2}
  .hi{font-family:ND;font-size:24px;color:#333;margin-top:3px;line-height:1.3}
  .pr{position:absolute;left:54px;top:1202px;background:#111;color:#fff;border-radius:22px;padding:12px 34px;font-weight:700;font-size:70px;line-height:1.05;display:flex;align-items:baseline;gap:12px;box-shadow:8px 8px 0 #ffd75a}
  .pr b{color:#ffd75a}.pr small{font-size:27px;font-weight:600;color:#ccc}
  .fr{position:absolute;left:520px;top:1206px;width:520px;font-weight:700;font-size:34px;line-height:1.3}
  .fr em{font-style:normal;display:block;font-weight:600;font-size:25px;color:#444}
  `,
  body: `<div class="ih">Chup rehne se<br>achha hai <span>ye bolna</span></div>
  <div class="rw" style="top:310px">${row('SAWAL SAMAJH NA AAYE', 'Chup ho jana', I_Q)}</div>
  <div class="rw" style="top:575px">${row('SALARY POOCHHE', '“Kuch bhi chalega, Sir.”', I_S)}</div>
  <div class="rw" style="top:840px">${row('KAMZORI POOCHHE', '“I have no weakness.”', I_W)}</div>
  <div class="pr"><b>₹99</b><small>ek baar ka · PDF</small></div>
  <div class="fr">Aise 280+ jawab, Hindi matlab ke saath<em>Interview ki book + 2 Books FREE</em></div>`,
};

const designs = { G, H, I };
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const [k, d] of Object.entries(designs)) {
    const f = `${O}/post-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${base}${d.css}</style></head><body>${d.body}</body></html>`);
    await page.goto('file://' + f);
    await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-${k}-1080x1350.png` });
    console.log(k, 'ok');
  }
  await browser.close();
})();
