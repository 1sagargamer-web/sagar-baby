// Posts M, N, O: relatable interview questions (salary, HR call, 5-year question). 4:5 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post9.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const { character } = require('./characters');
const R = path.join(__dirname, '..'), O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;
const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };
const SAL=find('As a fresher, I am open to discussion.'), H1=find('Hello, this is Rohan speaking.'), H2=find('Could you send the details on WhatsApp?'), H3=find('What time should I come?'), Y5=find('I see myself in a senior role here.');

const base = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:ND;font-weight:400;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:ND;font-weight:700;src:url('file://${R}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;font-family:PP,ND}
.abs{position:absolute}
.bub{position:absolute;background:#fff;border:3px solid #1b1b2f;border-radius:22px;padding:12px 20px;font-family:'Baloo 2',PP;font-weight:700;font-size:34px;line-height:1.15;color:#1b1b2f;text-align:center}
.bub:after{content:'';position:absolute;width:26px;height:26px;background:#fff;border:3px solid #1b1b2f;border-top:0;border-left:0;transform:rotate(45deg);bottom:-15px}
.bub.l:after{left:44px}.bub.r:after{right:44px}
.cvr{position:absolute;border-radius:14px;overflow:hidden;border:4px solid #fff;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.cvr img{width:100%;height:100%;display:block}
.rib{position:absolute;z-index:6;background:#ffd23f;color:#111;font-weight:700;font-size:24px;padding:4px 14px;border-radius:8px;box-shadow:0 4px 10px rgba(0,0,0,.4)}
.pill{position:absolute;background:#ffd23f;color:#111;font-weight:700;border-radius:99px;display:flex;align-items:center;justify-content:center;white-space:nowrap}
`;
const svg = (l, t, w, h, inner) => `<svg class="abs" style="left:${l}px;top:${t}px" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
const covers = (x, y, sc = 1) => `
<div class="cvr" style="left:${x + 120 * sc}px;top:${y + 22 * sc}px;width:${112 * sc}px;height:${199 * sc}px;transform:rotate(6deg)"><img src="${cv('bachche')}"></div>
<div class="cvr" style="left:${x + 190 * sc}px;top:${y + 12 * sc}px;width:${112 * sc}px;height:${199 * sc}px;transform:rotate(11deg)"><img src="${cv('parents')}"></div>
<div class="cvr" style="left:${x}px;top:${y}px;width:${150 * sc}px;height:${267 * sc}px;transform:rotate(-4deg);z-index:3"><img src="${cv('interview')}"></div>`;


const opt = (l, t, top, extra = '') => `<div class="abs" style="left:54px;top:${top}px;width:972px;height:88px;border-radius:18px;background:#fff;color:#0b1f3a;display:flex;align-items:center;padding:0 24px;font-weight:700;font-size:36px;${extra}"><span style="display:inline-flex;width:54px;height:54px;border-radius:50%;background:#0b1f3a;color:#ffd23f;align-items:center;justify-content:center;margin-right:20px;font-size:30px;flex:none">${l}</span><span style="white-space:nowrap">${t}</span></div>`;
const tail = (x, y, w) => `${covers(54, y, 0.98)}
  <div class="rib" style="left:290px;top:${y + 155}px">2 FREE</div>
  <div class="abs" style="left:480px;top:${y + 25}px;width:560px;font-weight:700;font-size:44px;line-height:1.2;color:#fff">Interview ke <span style="color:#ffd23f">10 lessons</span><br>+ 2 Books FREE</div>
  <div class="pill" style="left:480px;top:${y + 160}px;width:560px;height:90px;font-size:42px">Sirf ₹99 · Link neeche 👇</div>`;

// ---------- M: salary question, quiz options ----------
const M = {
  css: `body{background:radial-gradient(circle at 50% 25%,#14705a 0,#0a3d34 55%,#06201c 100%);color:#fff}
  .h{position:absolute;left:0;width:1080px;top:40px;text-align:center;font-family:PF;font-size:70px;line-height:1.05;white-space:nowrap}.h span{color:#ffd23f}
  .s{position:absolute;left:0;width:1080px;top:135px;text-align:center;font-size:30px;font-weight:600;color:#bfeee0}`,
  body: `
  <div class="h">Salary poochhi to <span>kya bologe?</span></div><div class="s">Interview ka woh sawal jo sabko ghuma deta hai 😵</div>
  ${svg(0, 200, 1080, 380, `<ellipse cx="540" cy="360" rx="420" ry="20" fill="#000" opacity=".3"/>` + character('sharma', { x: 880, y: 360, mood: 'open', flip: true, scale: 1.25 }) + character('rohan', { x: 220, y: 360, mood: 'worried', scale: 1.25 }) + `<text x="330" y="150" font-size="70">💸</text>`)}
  <div class="bub r" style="left:520px;top:215px;width:330px;font-size:32px">What is your expected salary?</div>
  <div class="bub l" style="left:40px;top:215px;width:320px;font-size:30px">Zyada bolun? Kam bolun? 😵</div>
  <div class="abs" style="left:54px;top:590px;font-weight:700;font-size:30px;color:#ffd23f;letter-spacing:2px">AAP KYA JAWAB DOGE? 👇</div>
  ${opt('A', 'Kuch bhi chalega, Sir.', 640)}
  ${opt('B', 'Jitna aap de do, Sir.', 745)}
  ${opt('C', SAL[0], 850, 'background:#ffd23f')}
  <div class="abs" style="left:54px;top:850px;width:972px;height:88px;border-radius:18px;background:#0d4a3f;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:34px;color:#ffd23f;border:3px dashed #ffd23f">🔒 Sahi jawab + Hindi matlab book mein</div>
  <div class="abs" style="left:54px;top:955px;font-size:28px;font-weight:600;color:#bfeee0">💬 Comment mein batao: aap kaunsa choose karte?</div>
  ${tail(0, 1030)}`
};

// ---------- N: HR phone call ----------
const note = (en, hi, l, t, rot, col) => `<div class="abs" style="left:${l}px;top:${t}px;width:320px;height:172px;background:${col};transform:rotate(${rot}deg);padding:18px 20px;box-shadow:6px 8px 16px rgba(0,0,0,.25);color:#2a2000"><div style="font-weight:700;font-size:28px;line-height:1.12">${en}</div><div style="font-family:ND;font-size:22px;margin-top:4px;color:#5a4a00">${hi}</div></div>`;
const N = {
  css: `body{background:linear-gradient(160deg,#fff1dc,#ffd9b8);color:#2b1400}
  .h{position:absolute;left:54px;top:40px;width:972px;font-family:PF;font-size:86px;line-height:1.04}.h span{color:#d1243a}
  .ph{position:absolute;left:90px;top:230px;width:340px;height:600px;background:#111;border-radius:48px;border:8px solid #222;transform:rotate(-5deg);box-shadow:0 24px 50px rgba(0,0,0,.4);overflow:hidden;color:#fff;text-align:center}
  .ph .n{position:absolute;top:92px;width:100%;font-weight:700;font-size:38px}
  .ph .t{position:absolute;top:150px;width:100%;font-size:24px;color:#aaa}
  .ph .av{position:absolute;left:110px;top:200px;width:120px;height:120px;border-radius:50%;background:#444;font-size:60px;line-height:120px}
  .ph .ring{position:absolute;top:60px;width:100%;font-size:22px;color:#6f6}
  .ph .bt{position:absolute;top:470px;width:100px;height:100px;border-radius:50%;font-size:46px;line-height:100px}
  .c2{position:absolute;left:0;top:1090px;width:1080px;height:260px;background:#2b1400}`,
  body: `
  <div class="h">HR ka phone aaya! <span>Ab kya bolun?</span> 😨</div>
  <div class="ph"><div class="ring">● Incoming call</div><div class="n">Sharma Sir (HR)</div><div class="t">Mobile</div><div class="av">👔</div>
    <div class="bt" style="left:50px;background:#e03131">📵</div><div class="bt" style="left:190px;background:#2f9e44">📞</div></div>
  ${svg(430, 230, 650, 620, `<ellipse cx="400" cy="590" rx="190" ry="16" fill="#000" opacity=".25"/>` + character('rohan', { x: 400, y: 590, mood: 'worried', scale: 1.7 }))}
  <div class="bub r" style="left:630px;top:250px;width:380px;font-size:36px">Hello?? Ab kya bolun? 😰</div>
  <div class="abs" style="left:54px;top:845px;font-weight:700;font-size:30px;color:#d1243a;letter-spacing:2px">PHONE PAR YE 3 LINE KAAM AATI HAIN 👇</div>
  ${note(H1[0], H1[1], 54, 885, -2, '#ffe066')}
  ${note(H2[0], H2[1], 380, 890, 1.5, '#ffb8d0')}
  ${note(H3[0], H3[1], 706, 885, -2, '#a5e8b8')}
  <div class="c2"></div>
  ${tail(0, 1086)}`
};

// ---------- O: 5-year question, quiz ----------
const O5 = {
  css: `body{background:radial-gradient(circle at 50% 30%,#3a2a7a 0,#1a1240 55%,#0b0722 100%);color:#fff}
  .k{position:absolute;left:54px;top:44px;background:#ffd23f;color:#111;font-weight:700;font-size:28px;padding:8px 20px;border-radius:10px}
  .h{position:absolute;left:54px;top:104px;width:972px;font-family:PF;font-size:68px;line-height:1.06}.h span{color:#ffd23f}`,
  body: `
  <div class="k">🤔 INTERVIEW KA TRICKY SAWAL</div>
  <div class="h">"5 saal baad aap <span>khud ko kahan dekhte hain?"</span></div>
  ${svg(0, 322, 1080, 300, `<ellipse cx="540" cy="285" rx="300" ry="14" fill="#000" opacity=".4"/>` + character('rohan', { x: 250, y: 285, mood: 'worried', scale: 1.05 }) + character('sharma', { x: 830, y: 285, mood: 'open', flip: true, scale: 1.05 }))}
  <div class="bub l" style="left:40px;top:280px;width:330px;font-size:34px">Pata nahi... 5 saal? 🤯</div>
  <div class="bub r" style="left:640px;top:268px;width:380px;font-size:30px">Where do you see yourself in five years?</div>
  ${opt('A', 'Pata nahi, Sir.', 612)}
  ${opt('B', 'Aapki kursi par! 😅', 710)}
  ${opt('C', 'Kisi aur company mein.', 808)}
  <div class="abs" style="left:54px;top:906px;width:972px;height:88px;border-radius:18px;background:#ffd23f;color:#111;display:flex;align-items:center;padding:0 24px;font-weight:700;font-size:36px"><span style="display:inline-flex;width:54px;height:54px;border-radius:50%;background:#111;color:#ffd23f;align-items:center;justify-content:center;margin-right:20px;font-size:30px;flex:none">D</span><span style="filter:blur(8px)">${Y5[0]}</span><span style="position:absolute;right:20px;background:#111;color:#ffd23f;border-radius:99px;padding:8px 20px;font-size:28px">🔒 Book mein</span></div>
  <div class="abs" style="left:54px;top:1008px;font-size:28px;font-weight:600;color:#d9c8ff">💬 Comment karo: aap kaunsa choose karte?</div>
  ${tail(0, 1060)}`
};

(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [k, d] of Object.entries({ M, N, O: O5 })) {
    const f = `${O}/post-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${base}${d.css}</style></head><body>${d.body}</body></html>`);
    await page.goto('file://' + f); await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-${k}-1080x1350.png` });
  }
  await b.close();
})();
