// Premium feed carousel (4 cards, 1080x1350) + single-image variant. ONE message per card.
// 1 HOOK (photo + emotion)  2 PAYOFF (one real line)  3 WHAT (4 big questions)  4 OFFER (3 covers + Rs 99)
// Usage: NODE_PATH=$(npm root -g) node src/post3.js  -> out/post-C-1..4.png, out/post-C-single.png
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
const cv = (b) => `file://${O}/cov-${b}.png`;

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:PP,ND;background:#0a1224}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 70% 12%,#243f78 0,#0a1224 62%)}
.brand{position:absolute;left:60px;top:54px;font-weight:700;font-size:24px;letter-spacing:6px;color:#f0c36a}
.rule{position:absolute;left:60px;top:100px;width:90px;height:3px;background:#f0c36a}
.pg{position:absolute;right:60px;top:56px;font-weight:700;font-size:24px;letter-spacing:3px;color:#8fa0c6}
.gold{color:#f0c36a}
.cue{position:absolute;left:60px;right:60px;bottom:58px;font-weight:700;font-size:32px;letter-spacing:1px;color:#f0c36a;display:flex;justify-content:space-between;align-items:center}
.cue i{font-style:normal;font-size:52px;line-height:1}
/* card 1 */
.photo{position:absolute;left:0;top:0;width:1080px;height:830px;background:url('file://${R}/photos/interview.jpg') center top/cover;filter:contrast(1.06) saturate(.88) brightness(.92)}
.fade{position:absolute;left:0;top:0;width:1080px;height:900px;background:linear-gradient(180deg,rgba(10,18,36,.7) 0,rgba(10,18,36,0) 22%),linear-gradient(180deg,rgba(10,18,36,0) 36%,rgba(10,18,36,.82) 66%,#0a1224 98%)}
.h1{position:absolute;left:60px;top:640px;width:980px;font-family:PF;font-weight:700;font-size:128px;line-height:1.02;text-shadow:0 4px 26px rgba(0,0,0,.65)}
.h2{position:absolute;left:60px;top:780px;width:980px;font-family:PF;font-weight:700;font-size:108px;line-height:1.06;color:#f0c36a;text-shadow:0 4px 26px rgba(0,0,0,.65)}
.strip{position:absolute;left:60px;right:60px;bottom:52px;height:112px;border-radius:20px;background:#f0c36a;color:#0a1224;display:flex;align-items:center;justify-content:space-between;padding:0 34px;font-weight:700;font-size:36px;line-height:1.2}
.strip big{font-size:60px}
/* card 2 */
.lab{position:absolute;left:60px;font-weight:700;font-size:28px;letter-spacing:5px;color:#8fa0c6}
.q{position:absolute;left:60px;top:270px;width:960px;font-family:PF;font-weight:700;font-size:112px;line-height:1.08}
.ans{position:absolute;left:60px;top:760px;width:960px;background:#fff;color:#0a1224;border-radius:34px;padding:44px 46px;box-shadow:0 26px 70px rgba(0,0,0,.55)}
.ans .en{font-weight:700;font-size:66px;line-height:1.15;text-wrap:balance}
.ans .hi{font-family:ND;font-size:42px;color:#444;line-height:1.4;margin-top:14px}
.ans .say{font-family:ND;font-weight:700;font-size:40px;color:#b5760b;line-height:1.4;margin-top:4px}
/* card 3 */
.t3{position:absolute;left:60px;top:210px;width:960px;font-family:PF;font-weight:700;font-size:96px;line-height:1.08}
.rows{position:absolute;left:60px;right:60px;top:560px}
.r{display:flex;align-items:center;gap:30px;padding:40px 0;border-bottom:2px solid rgba(255,255,255,.14)}
.r:last-child{border:0}
.r b{flex:none;width:84px;height:84px;border-radius:50%;background:#f0c36a;color:#0a1224;font-size:40px;display:flex;align-items:center;justify-content:center}
.r span{font-weight:700;font-size:54px;line-height:1.15}
.r.x span{color:#ff8a96}
.r.x b{background:#d1243a;color:#fff}
/* card 4 */
.cvr{position:absolute;border-radius:18px;overflow:hidden;border:4px solid #fff;box-shadow:0 24px 60px rgba(0,0,0,.65)}
.cvr img{width:100%;height:100%;display:block}
.rib{position:absolute;z-index:6;background:#f0c36a;color:#0a1224;font-weight:700;font-size:34px;padding:8px 24px 8px 16px;border-radius:0 14px 14px 0;box-shadow:0 6px 14px rgba(0,0,0,.5)}
.coin{position:absolute;right:50px;top:900px;width:250px;height:250px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#0a1224;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.6);border:6px solid #fff3cf;transform:rotate(-8deg);z-index:7}
.coin s{display:block;text-decoration:none;font-weight:700;font-size:26px;letter-spacing:4px;margin-top:34px}
.coin big{display:block;font-weight:700;font-size:100px;line-height:1.04}
.coin small{display:block;font-weight:700;font-size:24px}
.t4{position:absolute;left:60px;top:190px;width:960px;font-family:PF;font-weight:700;font-size:92px;line-height:1.08}
.last{position:absolute;left:60px;right:60px;bottom:60px;font-weight:700;font-size:44px;line-height:1.3;text-align:center}
`;

const head = (n) => `<div class="bg"></div><div class="brand">CONFIDENT ENGLISH KIT</div><div class="pg">${n}/4</div>`;
const hook = `<div class="photo"></div><div class="fade"></div><div class="brand">CONFIDENT ENGLISH KIT</div><div class="rule"></div>
  <div class="h1">Jawab pata tha.</div><div class="h2">Bas zubaan ne<br>saath nahi diya.</div>`;

const cards = {
  '1': hook + `<div class="pg">1/4</div><div class="cue"><span>SWIPE: ek line jo kaam aa sakti hai</span><i>→</i></div>`,
  '2': head(2) + `<div class="lab" style="top:200px">INTERVIEW MEIN HR POOCHHE</div>
    <div class="q">“Tell me<br>about <span class="gold">yourself.</span>”</div>
    <div class="lab" style="top:700px">AAP YE BOLO</div>
    <div class="ans"><div class="en">${EN}</div><div class="hi">${HI}</div><div class="say">${SAY}</div></div>
    <div class="cue"><span>Aisi hi har bade sawal ke liye</span><i>→</i></div>`,
  '3': head(3) + `<div class="t3">Har bade sawal ka<br><span class="gold">ready jawab.</span></div>
    <div class="rows"><div class="r"><b>1</b><span>Tell me about yourself</span></div>
    <div class="r"><b>2</b><span>Why should we hire you?</span></div>
    <div class="r"><b>3</b><span>Salary kitni bolein?</span></div>
    <div class="r x"><b>!</b><span>Naqli job offer ki pehchaan</span></div></div>
    <div class="cue"><span>Hindi matlab + bolne ka tareeka</span><i>→</i></div>`,
  '4': head(4) + `<div class="t4">3 books.<br><span class="gold">Ek hi price.</span></div>
    <div class="cvr" style="left:85px;top:470px;width:290px;height:516px;transform:rotate(-3deg)"><img src="${cv('interview')}"></div>
    <div class="cvr" style="left:395px;top:470px;width:290px;height:516px;transform:rotate(0deg)"><img src="${cv('bachche')}"></div>
    <div class="cvr" style="left:705px;top:470px;width:290px;height:516px;transform:rotate(3deg)"><img src="${cv('parents')}"></div>
    <div class="rib" style="left:391px;top:900px">FREE</div><div class="rib" style="left:701px;top:900px">FREE</div>
    <div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div>
    <div class="last">Neeche button dabaiye.<br><span class="gold">PDF email par aa jayegi.</span></div>`,
  single: hook + `<div class="strip"><span>30 lessons + 2 Books FREE</span><big>₹99</big></div>`,
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const [k, b] of Object.entries(cards)) {
    const f = `${O}/post-C-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${b}</body></html>`);
    await page.goto('file://' + f);
    await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-C-${k}.png` });
    console.log('card', k, 'ok');
  }
  await browser.close();
})();
