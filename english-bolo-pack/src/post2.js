// Premium emotional feed post (4:5, 1080x1350): real interview-room photo + one emotional hook + one real line + offer.
// Usage: NODE_PATH=$(npm root -g) node src/post2.js  -> out/post-B-1080x1350.png
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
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
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:#0a1224}
.photo{position:absolute;left:0;top:0;width:1080px;height:810px;background:url('file://${R}/photos/interview.jpg') center top/cover;filter:contrast(1.06) saturate(.88) brightness(.92)}
.fade{position:absolute;left:0;top:0;width:1080px;height:830px;background:
  linear-gradient(180deg,rgba(10,18,36,.72) 0,rgba(10,18,36,0) 24%),
  linear-gradient(180deg,rgba(10,18,36,0) 38%,rgba(10,18,36,.78) 64%,#0a1224 96%)}
.brand{position:absolute;left:54px;top:50px;font-weight:700;font-size:24px;letter-spacing:6px;color:#f0c36a}
.brand i{font-style:normal;color:#fff;opacity:.75;margin-left:14px}
.rule{position:absolute;left:54px;top:96px;width:90px;height:3px;background:#f0c36a}
.h1{position:absolute;left:54px;top:488px;width:980px;font-family:PF;font-weight:700;font-size:104px;line-height:1.05;text-shadow:0 4px 24px rgba(0,0,0,.6)}
.h2{position:absolute;left:54px;top:612px;width:980px;font-family:PF;font-weight:700;font-size:86px;line-height:1.08;color:#f0c36a;text-shadow:0 4px 24px rgba(0,0,0,.6)}
.sub{position:absolute;left:54px;top:838px;width:972px;font-size:35px;font-weight:600;line-height:1.35;color:#e6ebf7}
.sub b{color:#f0c36a}
.card{position:absolute;left:54px;top:920px;width:972px;border:2px solid rgba(240,195,106,.55);border-radius:26px;background:rgba(255,255,255,.07);padding:22px 36px 22px 36px}
.card .en{font-weight:700;font-size:46px;line-height:1.2;text-wrap:balance}
.card .hi{font-family:ND;font-size:33px;color:#cfd8ec;line-height:1.4;margin-top:6px}
.card .say{font-family:ND;font-weight:700;font-size:31px;color:#f0c36a;line-height:1.4}
.bot{position:absolute;left:54px;right:54px;top:1190px;height:130px}
.bot .l{position:absolute;left:0;top:2px;font-size:34px;font-weight:700;line-height:1.38}
.bot .l span{color:#f0c36a}
.bot .l em{display:block;font-style:normal;font-weight:600;font-size:27px;color:#aab6d1;margin-top:2px}
.coin{position:absolute;right:0;top:-16px;width:158px;height:158px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#0a1224;text-align:center;box-shadow:0 12px 34px rgba(0,0,0,.55);border:4px solid #fff3cf;transform:rotate(-8deg)}
.coin s{display:block;text-decoration:none;font-weight:700;font-size:17px;letter-spacing:2px;margin-top:24px}
.coin big{display:block;font-weight:700;font-size:58px;line-height:1.05}
.coin small{display:block;font-weight:700;font-size:16px}
`;

const body = `
<div class="photo"></div><div class="fade"></div>
<div class="brand">CONFIDENT ENGLISH KIT</div><div class="rule"></div>
<div class="h1">Jawab pata tha.</div>
<div class="h2">Bas zubaan ne<br>saath nahi diya.</div>
<div class="sub">Agle interview se pehle, <b>ye ek line</b> yaad kar lo 👇</div>
<div class="card"><div class="en">${EN}</div><div class="hi">${HI}</div><div class="say">${SAY}</div></div>
<div class="bot"><div class="l">Aisi hi <span>30 lessons</span> + <span>2 Books FREE</span><em>Hindi matlab · bolne ka tareeka · PDF</em></div>
<div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div></div>`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const f = `${O}/post-B.html`;
  fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
  await page.goto('file://' + f);
  await page.waitForTimeout(600);
  const m = await page.evaluate(() => {
    const r = (s) => { const b = document.querySelector(s).getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom)]; };
    return { h1: r('.h1'), h2: r('.h2'), sub: r('.sub'), card: r('.card'), bot: r('.bot') };
  });
  console.log(JSON.stringify(m));
  await page.screenshot({ path: `${O}/post-B-1080x1350.png` });
  await browser.close();
})();
