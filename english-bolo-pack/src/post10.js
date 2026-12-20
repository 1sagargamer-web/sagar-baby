// Posts P-T: problem -> solution, minimal text, 5 styles. 4:5 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post10.js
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



const place = (who, mood, cx, base, sc, flip = false) => svg(cx - 300, base - 520, 600, 520, character(who, { x: 300, y: 520, mood, scale: sc, flip }));
const footer = (y, { txt = '#fff', hi = '#ffd23f', pillBg = '#ffd23f', pillTx = '#111' } = {}) => `${covers(54, y, 0.98)}
  <div class="rib" style="left:290px;top:${y + 155}px">2 FREE</div>
  <div class="abs" style="left:480px;top:${y + 22}px;width:560px;font-weight:700;font-size:44px;line-height:1.2;color:${txt}">Interview ke <span style="color:${hi}">10 lessons</span><br>+ 2 Books FREE</div>
  <div class="pill" style="left:480px;top:${y + 160}px;width:560px;height:92px;font-size:42px;background:${pillBg};color:${pillTx}">Sirf ₹99 · Link neeche 👇</div>`;
const tagp = (t, col, l, tp, tx = '#fff') => `<div class="abs" style="left:${l}px;top:${tp}px;background:${col};color:${tx};font-weight:700;font-size:30px;letter-spacing:2px;padding:8px 22px;border-radius:10px;z-index:9">${t}</div>`;
const EN1 = 'I am a fresher, but I am a quick learner.', HI1 = 'मैं फ्रेशर हूँ, पर जल्दी सीखता हूँ।';

// ---------- P: 3 bands PROBLEM / SOLUTION / BUY ----------
const P = {
  css: `body{background:#14161f;color:#fff}
  .b1{position:absolute;left:0;top:0;width:1080px;height:470px;background:#14161f}
  .b2{position:absolute;left:0;top:470px;width:1080px;height:570px;background:#fff6dc}
  .b3{position:absolute;left:0;top:1040px;width:1080px;height:310px;background:#0b2a5b}
  .hh{position:absolute;left:54px;top:110px;width:600px;font-weight:700;font-size:70px;line-height:1.1}.hh span{color:#ff5d5d}
  .sh{position:absolute;left:400px;top:600px;width:640px;font-weight:700;font-size:58px;line-height:1.12;color:#0b2a5b}
  .sh span{color:#0a8f4d}
  .eng{position:absolute;left:380px;top:790px;width:660px;background:#0a8f4d;color:#fff;border-radius:22px;padding:22px 28px;box-shadow:8px 8px 0 #0b2a5b}
  .eng b{display:block;font-size:40px;line-height:1.18}.eng i{display:block;font-style:normal;font-family:ND;font-size:27px;margin-top:6px;color:#d5ffe6}`,
  body: `<div class="b1"></div><div class="b2"></div><div class="b3"></div>
  ${tagp('PROBLEM', '#ff5d5d', 54, 44)}
  <div class="hh">Interview mein <span>zubaan atak</span> jaye to?</div>
  ${place('rohan', 'worried', 850, 470, 1.45)}
  <div class="bub r" style="left:690px;top:70px;width:300px;font-size:38px;white-space:nowrap">Umm... uhh... 😓</div>
  ${tagp('SOLUTION', '#0a8f4d', 54, 510)}
  ${place('rohan', 'proud', 190, 1040, 1.5)}
  <div class="sh">Bas <span>ek line</span> yaad rakho 👇</div>
  <div class="eng"><b>${EN1}</b><i>${HI1}</i></div>
  ${footer(1075)}`
};

// ---------- Q: chat style ----------
const bubC = (t, l, tp, w, bg, col, extra = '') => `<div class="abs" style="left:${l}px;top:${tp}px;width:${w}px;background:${bg};color:${col};border-radius:26px;padding:20px 26px;font-weight:700;font-size:40px;line-height:1.2;box-shadow:0 8px 20px rgba(0,0,0,.3);${extra}">${t}</div>`;
const Q = {
  css: `body{background:linear-gradient(#075e54 0,#075e54 190px,#e9dfd0 190px,#e2d6c3 100%);color:#111}
  .hd{position:absolute;left:0;top:0;width:1080px;height:190px;display:flex;align-items:center;padding-left:40px;color:#fff;gap:24px}
  .av{width:104px;height:104px;border-radius:50%;background:#cfe3df;overflow:hidden}
  .hd b{font-size:42px}.hd small{display:block;font-size:26px;color:#b9e6dc;font-weight:600}`,
  body: `
  <div class="hd"><div class="av">${svg(0, 0, 104, 104, character('sharma', { x: 52, y: 150, mood: 'smile', scale: 0.62 }))}</div><div><b>Sharma Sir (HR)</b><small>online</small></div></div>
  <div class="abs" style="left:54px;top:215px;font-family:PF;font-weight:700;font-size:64px;line-height:1.1;color:#075e54">Interview mein<br>aise jawab do 👇</div>
  ${bubC('Tell me about yourself.', 54, 400, 560, '#fff', '#111')}
  ${tagp('PROBLEM', '#d63031', 570, 522)}
  ${bubC('Umm... kya bolun? 😰', 520, 580, 506, '#d9d9d9', '#777', 'text-decoration:line-through;text-decoration-color:#d63031;text-decoration-thickness:4px')}
  ${tagp('SOLUTION', '#0a8f4d', 54, 715)}
  ${bubC(EN1 + ' ✓✓', 150, 775, 876, '#d9fdd3', '#111', 'font-size:46px;border:4px solid #0a8f4d')}
  <div class="abs" style="left:150px;top:975px;font-family:ND;font-size:28px;color:#444">${HI1}</div>
  ${footer(1075, { txt: '#075e54', hi: '#0a8f4d', pillBg: '#075e54', pillTx: '#fff' })}`
};

// ---------- R: big question poster ----------
const R2 = {
  css: `body{background:#fff3d6;color:#10224a}
  .q{position:absolute;left:54px;top:90px;width:972px;font-family:PF;font-weight:700;font-size:128px;line-height:1.02}.q span{color:#d62839}
  .ar{position:absolute;left:470px;top:560px;font-size:90px;transform:rotate(15deg)}
  .ans{position:absolute;left:330px;top:600px;width:696px;background:#10224a;color:#fff;border-radius:26px;padding:30px 34px;box-shadow:10px 10px 0 #d62839}
  .ans small{display:block;font-weight:700;font-size:26px;letter-spacing:3px;color:#ffd23f;margin-bottom:6px}
  .ans b{display:block;font-size:64px;line-height:1.1}.ans i{display:block;font-style:normal;font-family:ND;font-size:29px;color:#cbd7ff;margin-top:8px}`,
  body: `
  ${tagp('INTERVIEW KA SABSE POPULAR SAWAL', '#d62839', 54, 40).replace('font-size:30px','font-size:26px')}
  <div class="q">Why should we <span>hire you?</span></div>
  ${place('rohan', 'worried', 170, 990, 1.95)}
  <div class="bub l" style="left:120px;top:440px;width:320px;font-size:42px">Kya bolun? 😰</div>
  <div class="ans"><small>SAHI JAWAB 👇</small><b>I am a fast learner.</b><i>मैं जल्दी सीखता हूँ।</i></div>
  ${footer(1075, { txt: '#10224a', hi: '#d62839', pillBg: '#10224a', pillTx: '#fff' })}`
};

// ---------- S: video-call tiles ----------
const tile = (l, nm, bg, ch, mood, bad) => `<div class="abs" style="left:${l}px;top:270px;width:490px;height:470px;border-radius:26px;overflow:hidden;background:${bg};${bad ? 'border:6px solid #ff5d5d' : ''}">${svg(0, 0, 490, 470, character(ch, { x: 245, y: 520, mood, scale: 1.7 }))}<div class="abs" style="left:16px;bottom:14px;background:rgba(0,0,0,.65);color:#fff;font-weight:700;font-size:26px;padding:4px 14px;border-radius:8px">${nm}</div></div>`;
const Sx = {
  css: `body{background:#0d1b2a;color:#fff}`,
  body: `
  ${tagp('VIDEO INTERVIEW', '#2f6df6', 54, 44)}
  <div class="abs" style="left:54px;top:110px;width:972px;font-weight:700;font-size:76px;line-height:1.1">Video call par <span style="color:#ff5d5d">atak gaye?</span></div>
  ${tile(40, 'Sharma Sir (HR)', '#27496d', 'sharma', 'open', false)}
  ${tile(550, 'Rohan', '#3a2530', 'rohan', 'worried', true)}
  <div class="bub r" style="left:650px;top:285px;width:290px;font-size:34px;z-index:5">Umm... sawal samajh nahi aaya 😓</div>
  ${tagp('SOLUTION', '#0a8f4d', 54, 775)}
  <div class="abs" style="left:54px;top:835px;width:972px;background:#fff;color:#0d1b2a;border-radius:24px;padding:22px 30px;box-shadow:8px 8px 0 #2f6df6"><b style="font-size:50px;line-height:1.15;display:block">Sorry, could you repeat that, please?</b><span style="font-family:ND;font-size:28px;color:#555">माफ़ कीजिए, क्या आप दोहरा सकते हैं?</span></div>
  ${footer(1085, { pillBg: '#ffd23f' })}`.replace('width:972px;font-weight:700;font-size:76px','width:972px;font-weight:700;font-size:72px')
};

// ---------- T: A vs B, HR choice ----------
const card = (l, ab, col, bgc, mood, say, mark) => `<div class="abs" style="left:${l}px;top:330px;width:480px;height:600px;border-radius:30px;background:${bgc};border:8px solid ${col};box-shadow:0 0 40px ${col}55">
  <div class="abs" style="left:18px;top:14px;width:70px;height:70px;border-radius:50%;background:${col};color:#fff;font-weight:700;font-size:40px;text-align:center;line-height:70px">${ab}</div>
  <div class="abs" style="right:20px;top:6px;font-size:80px">${mark}</div>
  ${svg(0, 0, 480, 600, character('rohan', { x: 240, y: 590, mood, scale: 1.55 }))}
  <div class="bub l" style="left:30px;top:110px;width:420px;font-size:40px;z-index:3">${say}</div></div>`;
const T = {
  css: `body{background:linear-gradient(#1b1340,#0e0a26);color:#fff}`,
  body: `
  <div class="abs" style="left:54px;top:50px;width:972px;font-family:PF;font-weight:700;font-size:86px;line-height:1.06">Aap HR ho to <span style="color:#ffd23f">kise pasand</span> karoge?</div>
  ${card(40, 'A', '#ff5d5d', '#3b2142', 'worried', 'Umm... uhh... 😓', '❌')}
  ${card(560, 'B', '#2ee59d', '#143b3a', 'proud', 'I am a fast learner.', '✅')}
  <div class="abs" style="left:54px;top:955px;width:972px;text-align:center;font-weight:700;font-size:36px;color:#ffd23f">B jaisa jawab book mein hai · 💬 Comment: A ya B?</div>
  ${footer(1040, {})}`
};

(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [k, d] of Object.entries({ P, Q, R: R2, S: Sx, T })) {
    const f = `${O}/post-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${base}${d.css}</style></head><body>${d.body}</body></html>`);
    await page.goto('file://' + f); await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-${k}-1080x1350.png` });
  }
  await b.close();
})();
