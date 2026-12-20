// Post E: characters + curiosity teaser (answer half-revealed) + 3 covers + Rs 99. Dark premium. 4:5, 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post5.js  -> out/post-E-1080x1350.png
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { character } = require('./characters');
const R = path.join(__dirname, '..');
const O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;

function bubble(text, { x, y, w, tail = 'left', size = 26 }) {
  const max = Math.max(8, Math.floor(w / (size * 0.56)));
  const lines = []; let cur = '';
  for (const wd of text.split(' ')) { if ((cur + ' ' + wd).trim().length > max) { lines.push(cur.trim()); cur = wd; } else cur += ' ' + wd; }
  if (cur.trim()) lines.push(cur.trim());
  const lh = size + 5, h = lines.length * lh + 20, tx = tail === 'left' ? 30 : w - 30;
  const t = lines.map((l, i) => `<text x="${w / 2}" y="${size + 8 + i * lh}" text-anchor="middle" font-family="Baloo 2, Poppins, sans-serif" font-weight="700" font-size="${size}" fill="#24304f">${l.replace(/&/g, '&amp;')}</text>`).join('');
  return `<g transform="translate(${x},${y})"><path d="M${tx - 9},${h - 1} L${tx},${h + 16} L${tx + 11},${h - 1}Z" fill="#fff" stroke="#d9d9e8" stroke-width="2"/><rect width="${w}" height="${h}" rx="16" fill="#fff" stroke="#d9d9e8" stroke-width="2"/><rect x="${tx - 8}" y="${h - 3}" width="18" height="5" fill="#fff"/>${t}</g>`;
}
const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };
const A1 = find('I am a fast learner.'), A2 = find('I will give my best every day.'), A3 = find('I am honest and I follow rules.');

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:radial-gradient(circle at 50% 22%,#2f56a8 0,#12244d 42%,#080f22 100%)}
.kick{position:absolute;left:54px;top:50px;background:#d1243a;color:#fff;font-weight:700;font-size:30px;padding:9px 22px;border-radius:12px;letter-spacing:.5px}
.h{position:absolute;left:54px;top:118px;width:980px;font-family:PF;font-weight:700;font-size:104px;line-height:1.05;white-space:nowrap}
.h span{color:#f0c36a}
.stage{position:absolute;left:0;top:250px;width:1080px;height:340px}
.card{position:absolute;left:54px;top:600px;width:972px;background:#fff;border-radius:30px;color:#0a1224;padding:16px 34px;box-shadow:0 24px 60px rgba(0,0,0,.55)}
.card .lbl{font-weight:700;font-size:24px;letter-spacing:4px;color:#b5760b;margin-bottom:4px}
.row{padding:8px 0;border-bottom:2px solid #eee6d3}
.row:last-of-type{border:0}
.row .en{font-weight:700;font-size:42px;line-height:1.15}
.row .hi{font-family:ND;font-size:29px;color:#444;line-height:1.3}
.row .say{font-family:ND;font-weight:700;font-size:27px;color:#b5760b;line-height:1.3}
.blur{filter:blur(7px);opacity:.9;user-select:none}
.lock{position:absolute;left:50%;top:70%;transform:translate(-50%,-50%);background:#0a1224;color:#f0c36a;font-weight:700;font-size:32px;padding:14px 30px;border-radius:99px;box-shadow:0 10px 26px rgba(0,0,0,.5);white-space:nowrap;border:2px solid #f0c36a}
.cvr{position:absolute;border-radius:16px;overflow:hidden;border:4px solid #fff;box-shadow:0 22px 50px rgba(0,0,0,.65)}
.cvr img{width:100%;height:100%;display:block}
.rib{position:absolute;z-index:6;background:#f0c36a;color:#0a1224;font-weight:700;font-size:26px;padding:5px 16px 5px 10px;border-radius:0 10px 10px 0;box-shadow:0 5px 12px rgba(0,0,0,.5)}
.coin{position:absolute;right:50px;top:960px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#0a1224;text-align:center;box-shadow:0 18px 46px rgba(0,0,0,.6);border:6px solid #fff3cf;transform:rotate(-8deg);z-index:7}
.coin s{display:block;text-decoration:none;font-weight:700;font-size:24px;letter-spacing:4px;margin-top:34px}
.coin big{display:block;font-weight:700;font-size:90px;line-height:1.04}
.coin small{display:block;font-weight:700;font-size:22px}
.cta{position:absolute;left:480px;right:54px;top:1225px;height:92px;border-radius:20px;background:#f0c36a;color:#0a1224;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:35px;box-shadow:0 12px 26px rgba(0,0,0,.5)}
.mid{position:absolute;left:500px;top:980px;width:300px;font-weight:700;font-size:44px;line-height:1.25}.mid i{font-style:normal;font-size:24px;letter-spacing:4px;color:#f0c36a}
.mid b{color:#f0c36a}
`;

const stage = `<svg class="stage" viewBox="0 0 720 240" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="360" cy="190" rx="330" ry="55" fill="#fff" opacity=".1"/>
  <ellipse cx="170" cy="236" rx="70" ry="8" fill="#000" opacity=".35"/><ellipse cx="550" cy="236" rx="70" ry="8" fill="#000" opacity=".35"/>
  ${character('sharma', { x: 170, y: 234, mood: 'open', scale: 0.78 })}
  ${character('rohan', { x: 550, y: 234, mood: 'worried', flip: true, scale: 0.78 })}
  ${bubble('Why should we hire you?', { x: 8, y: 0, w: 340, tail: 'left', size: 27 })}
  ${bubble('Umm... uhh... kya bolun?', { x: 372, y: 0, w: 340, tail: 'right', size: 27 })}
</svg>`;

const body = `
<div class="kick">⚠ INTERVIEW KA SABSE MUSHKIL SAWAL</div>
<div class="h"><span>Aap kya bologe?</span></div>
${stage}
<div class="card" style="overflow:hidden">
  <div class="lbl">BOOK MEIN YE JAWAB HAI</div>
  <div class="row"><div class="en">${A1[0]}</div><div class="hi">${A1[1]}</div><div class="say">${A1[2]}</div></div>
  <div class="blur">
    <div class="row"><div class="en">${A2[0]}</div></div>
    <div class="row"><div class="en">${A3[0]}</div></div>
  </div>
  <div class="lock">🔒 Baaki jawab PDF mein</div>
</div>
<div class="cvr" style="left:210px;top:1010px;width:150px;height:267px;transform:rotate(5deg);z-index:1"><img src="${cv('bachche')}"></div>
<div class="cvr" style="left:300px;top:1000px;width:150px;height:267px;transform:rotate(9deg);z-index:2"><img src="${cv('parents')}"></div>
<div class="cvr" style="left:54px;top:960px;width:200px;height:355px;transform:rotate(-4deg);z-index:3"><img src="${cv('interview')}"></div>
<div class="rib" style="left:300px;top:1180px;z-index:6">FREE</div><div class="rib" style="left:392px;top:1170px;z-index:6;display:none">FREE</div>
<div class="mid"><i>INTERVIEW KE</i><br><b>10 lessons</b><br>+ 2 Books <b>FREE</b></div>
<div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div>
<div class="cta"><span>👇 Neeche button dabaiye</span></div>
`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const f = `${O}/post-E.html`;
  fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
  await page.goto('file://' + f);
  await page.waitForTimeout(600);
  await page.screenshot({ path: `${O}/post-E-1080x1350.png` });
  await browser.close();
})();
