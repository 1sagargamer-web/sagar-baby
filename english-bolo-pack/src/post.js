// Feed post ad (4:5, 1080x1350) for Meta. One idea: "HR asked X, here is the ready line" + offer strip.
// Usage: NODE_PATH=$(npm root -g) node src/post.js   -> out/post-A-1080x1350.png
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { character } = require('./characters');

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

const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };
const [EN, HI, SAY] = find('I am a fresher, but I am a quick learner.');

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:radial-gradient(circle at 50% 28%,#2a4a8a,#0b1630 72%)}
.tag{position:absolute;left:44px;top:44px;font-weight:700;font-size:30px;letter-spacing:1px;padding:10px 22px;border-radius:12px;background:#2f5fd0}
.free{position:absolute;right:44px;top:44px;font-weight:700;font-size:30px;padding:10px 22px;border-radius:12px;background:#f0c36a;color:#0b1630}
.h{position:absolute;left:44px;top:128px;width:992px;font-family:PF;font-weight:700;font-size:88px;line-height:1.13}
.h u{text-decoration:none;color:#f0c36a}
.stage{position:absolute;left:0;top:470px;width:1080px;height:450px}
.card{position:absolute;left:44px;top:930px;width:992px;background:#fff;color:#111;border-radius:30px;box-shadow:0 18px 50px rgba(0,0,0,.5);padding:20px 34px}
.card .en{font-weight:700;font-size:48px;line-height:1.15;color:#0b1630;text-wrap:balance}
.card .hi{font-family:ND;font-size:34px;color:#444;line-height:1.35;margin-top:4px}
.card .say{font-family:ND;font-weight:700;font-size:32px;color:#b5760b;line-height:1.35}
.bot{position:absolute;left:44px;right:44px;top:1196px;height:120px}
.bot .l{position:absolute;left:0;top:0;font-weight:700;font-size:35px;line-height:1.35}
.bot .l b{color:#f0c36a}
.coin{position:absolute;right:0;top:-8px;width:152px;height:152px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#0b1630;text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.5);border:4px solid #fff3cf;transform:rotate(-8deg)}
.coin s{display:block;text-decoration:none;font-weight:700;font-size:17px;letter-spacing:1.5px;margin-top:22px}
.coin big{display:block;font-weight:700;font-size:56px;line-height:1.05}
.coin small{display:block;font-weight:700;font-size:16px}
`;

const stage = `<svg class="stage" viewBox="0 0 720 300" xmlns="http://www.w3.org/2000/svg">
  <defs><radialGradient id="g" cx="50%" cy="65%" r="55%"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
  <ellipse cx="360" cy="195" rx="340" ry="95" fill="url(#g)"/>
  <ellipse cx="170" cy="292" rx="80" ry="10" fill="#000" opacity=".3"/><ellipse cx="550" cy="292" rx="80" ry="10" fill="#000" opacity=".3"/>
  ${character('sharma', { x: 170, y: 290, mood: 'smile', scale: 1.0 })}
  ${character('rohan', { x: 550, y: 290, mood: 'proud', flip: true, scale: 1.0 })}
  ${bubble('Tell me about yourself.', { x: 8, y: 0, w: 340, tail: 'left', size: 28 })}
  ${bubble('I am a fresher, but I am a quick learner.', { x: 372, y: 0, w: 340, tail: 'right', size: 26 })}
</svg>`;

const body = `
<div class="tag">📘 INTERVIEW KE SAWAL-JAWAB</div><div class="free">🎁 2 BOOKS FREE</div>
<div class="h">HR bole “Tell me<br>about yourself”?<br><u>Ye line yaad rakho.</u></div>
${stage}
<div class="card"><div class="en">${EN}</div><div class="hi">${HI}</div><div class="say">${SAY}</div></div>
<div class="bot"><div class="l">Aisi hi <b>30 lessons</b>, 3 books,<br>Hindi matlab + bolne ka tareeka</div>
<div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div></div>`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const f = `${O}/post-A.html`;
  fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
  await page.goto('file://' + f);
  await page.waitForTimeout(500);
  const m = await page.evaluate(() => {
    const c = document.querySelector('.card').getBoundingClientRect(), b = document.querySelector('.bot').getBoundingClientRect(), h = document.querySelector('.h').getBoundingClientRect();
    return { hBottom: Math.round(h.bottom), cardBottom: Math.round(c.bottom), botTop: Math.round(b.top) };
  });
  console.log(m);
  await page.screenshot({ path: `${O}/post-A-1080x1350.png` });
  await browser.close();
})();
