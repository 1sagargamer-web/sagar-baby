// Posts J, K, L: character-led, curiosity + engagement. 4:5 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post8.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const { character } = require('./characters');
const R = path.join(__dirname, '..'), O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;
const all = [require('../content/lessons/01.json')];
for (const f of ['bachche', 'interview', 'parents']) { const m = require(`../content/lessons/${f}.js`); all.push(...(m.lessons || m)); }
const S = (l) => l.s || l.sentences.map((o) => [o.en, o.hi, o.say]);
const find = (en) => { for (const l of all) for (const x of S(l)) if (x[0] === en) return x; throw new Error('missing: ' + en); };
const FR = find('I am a fresher, but I am a quick learner.');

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

// ---------- J: PEHLE / BAAD split, same Rohan ----------
const J = {
  css: `body{background:#0e1630;color:#fff}
  .top{position:absolute;left:0;top:0;width:1080px;height:200px;background:#0e1630;text-align:center;padding-top:30px}
  .top h1{margin:0;font-family:PF;font-size:66px;line-height:1.05;white-space:nowrap}.top h1 span{color:#ffd23f}
  .top p{margin:8px 0 0;font-size:30px;font-weight:600;color:#cbd5f5}
  .pan{position:absolute;left:40px;width:1000px;height:360px;border-radius:30px;overflow:hidden}
  .tag{position:absolute;left:380px;bottom:14px;font-weight:700;font-size:28px;padding:6px 20px;border-radius:10px;color:#fff;letter-spacing:1px}
  .bot{position:absolute;left:0;top:960px;width:1080px;height:390px;background:linear-gradient(#0e1630,#1a2a63)}
  .big{position:absolute;left:520px;top:1010px;width:520px;font-weight:700;font-size:48px;line-height:1.2;color:#fff}.big b{color:#ffd23f}
  .big small{display:block;font-size:26px;letter-spacing:3px;color:#ffd23f;margin-bottom:6px}`,
  body: `
  <div class="top"><h1>Same Rohan. <span>Bas ek line ka fark</span></h1><p>Interview mein HR ne wahi sawal poochha 👇</p></div>
  <div class="pan" style="top:210px;background:linear-gradient(135deg,#5a1420,#a0283a)">
    <div class="tag" style="background:#1b0a10">😰 PEHLE</div>
    ${svg(0, 0, 1000, 360, character('sharma', { x: 830, y: 350, mood: 'open', flip: true, scale: 0.95 }) + character('rohan', { x: 230, y: 350, mood: 'worried', scale: 0.95 }))}
    <div class="bub r" style="left:560px;top:30px;width:330px;font-size:32px">Tell me about yourself.</div>
    <div class="bub l" style="left:70px;top:50px;width:330px;font-size:36px;white-space:nowrap">Umm... uhh... 😓</div>
  </div>
  <div class="pan" style="top:590px;background:linear-gradient(135deg,#0f5132,#1f9d63)">
    <div class="tag" style="background:#06281a">😎 BAAD MEIN</div>
    ${svg(0, 0, 1000, 360, character('sharma', { x: 850, y: 350, mood: 'smile', flip: true, scale: 0.95 }) + character('rohan', { x: 200, y: 350, mood: 'proud', scale: 0.95 }))}
    <div class="bub l" style="left:30px;top:20px;width:560px;font-size:31px;padding:10px 16px">${FR[0]}</div>
    <div class="bub r" style="left:640px;top:40px;width:300px;font-size:34px;white-space:nowrap">Hmm, nice! 👍</div>
  </div>
  <div class="bot"></div>
  ${covers(54, 985, 1.15)}
  <div class="rib" style="left:300px;top:1220px">2 FREE</div>
  <div class="big"><small>CONFIDENT ENGLISH KIT</small>Interview ke <b>10 lessons</b><br>+ 2 Books FREE</div>
  <div class="pill" style="left:520px;top:1235px;width:520px;height:90px;font-size:40px">Sirf ₹99 · Link neeche 👇</div>`
};

// ---------- K: 3-panel comic strip with curiosity reveal ----------
const pan = (n, l, bg, inner) => `<div class="abs" style="left:${l}px;top:250px;width:330px;height:560px;background:${bg};border:6px solid #111;border-radius:14px;overflow:hidden;box-shadow:8px 8px 0 #111"><div class="abs" style="left:0;top:0;background:#111;color:#ffd23f;font-weight:700;font-size:28px;padding:4px 16px;z-index:5">${n}</div>${inner}</div>`;
const K = {
  css: `body{background:#ffd23f;color:#111;background-image:radial-gradient(#f0b800 3px,transparent 3px);background-size:26px 26px}
  .h{position:absolute;left:0;width:1080px;top:40px;text-align:center;font-family:PF;font-size:88px;line-height:1.05}
  .h2{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-size:34px;font-weight:700}
  .bub{font-size:30px;padding:10px 14px}
  .rev{position:absolute;left:40px;top:850px;width:1000px;background:#111;color:#fff;border-radius:26px;padding:22px 34px;box-shadow:8px 8px 0 #c8102e}
  .rev .l1{font-weight:700;font-size:30px;color:#ffd23f;letter-spacing:2px}
  .rev .l2{font-weight:700;font-size:46px;line-height:1.2;filter:blur(9px);margin-top:4px}
  .rev .lk{position:absolute;right:30px;top:50%;transform:translateY(-30%);background:#ffd23f;color:#111;font-weight:700;font-size:30px;border-radius:99px;padding:10px 24px}`,
  body: `
  <div class="h">Rohan ne kya bola? 😮</div><div class="h2">Interview ka ek minute, 3 panel mein</div>
  ${pan('1', 40, '#cfe8ff', svg(0, 0, 330, 560, character('sharma', { x: 165, y: 540, mood: 'open', scale: 1.75 })) + `<div class="bub l" style="left:20px;top:70px;width:290px">Tell me about yourself.</div>`)}
  ${pan('2', 375, '#ffd9d9', svg(0, 0, 330, 560, character('rohan', { x: 165, y: 540, mood: 'worried', scale: 1.75 }) + `<text x="30" y="260" font-size="60">💦</text><text x="255" y="250" font-size="50">💦</text>`) + `<div class="bub l" style="left:20px;top:70px;width:290px;font-size:46px">......</div>`)}
  ${pan('3', 710, '#d8f5e0', svg(0, 0, 330, 560, character('rohan', { x: 165, y: 540, mood: 'proud', scale: 1.75 })) + `<div class="bub l" style="left:20px;top:60px;width:290px;font-size:68px;color:#c8102e">???</div>`)}
  <div class="rev"><div class="l1">ROHAN KA JAWAB 👇</div><div class="l2">${FR[0]}</div><div class="lk">🔒 Book mein</div></div>
  ${covers(60, 1010, 1.05)}
  <div class="abs" style="left:490px;top:1020px;width:550px;font-weight:700;font-size:44px;line-height:1.2">Aise hi <span style="background:#111;color:#ffd23f;padding:0 10px">Interview ke 10 lessons</span> + 2 Books FREE</div>
  <div class="pill" style="left:490px;top:1220px;width:550px;height:96px;background:#111;color:#ffd23f;font-size:44px;box-shadow:6px 6px 0 #c8102e">Sirf ₹99 · Link neeche 👇</div>`
};

// ---------- L: thought-bubble fear map around worried Rohan ----------
const th = (t, l, tp, w, rot = 0) => `<div class="abs" style="left:${l}px;top:${tp}px;width:${w}px;transform:rotate(${rot}deg);background:#fff;color:#2b1b4a;border-radius:40px;padding:16px 20px;font-family:'Baloo 2',PP;font-weight:700;font-size:36px;line-height:1.15;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.4)">${t}</div>`;
const L = {
  css: `body{background:radial-gradient(circle at 50% 40%,#5b2a98 0,#2a1250 55%,#14082b 100%);color:#fff}
  .h{position:absolute;left:54px;top:46px;width:972px;font-family:PF;font-size:80px;line-height:1.06}.h span{color:#ffd23f}
  .sub{position:absolute;left:54px;top:250px;font-size:30px;font-weight:600;color:#d9c8ff}
  .card{position:absolute;left:54px;top:868px;width:972px;height:170px;background:#fff;color:#14082b;border-radius:26px;padding:16px 30px;box-shadow:0 20px 50px rgba(0,0,0,.5)}
  .card .a{font-weight:700;font-size:26px;letter-spacing:3px;color:#7b3fc4}
  .card .b{font-weight:700;font-size:40px;line-height:1.15}
  .card .c{font-family:ND;font-size:27px;color:#555}`,
  body: `
  <div class="h">Interview se pehle <span>dimaag mein ye chalta hai?</span></div>
  <div class="sub">Kai logon ke saath aisa hota hai 👇</div>
  ${svg(0, 300, 1080, 600, `<ellipse cx="540" cy="556" rx="190" ry="16" fill="#000" opacity=".4"/>` + character('rohan', { x: 540, y: 556, mood: 'worried', scale: 1.5 }))}
  ${th('Kya bolun? 😰', 40, 330, 330, -4)}
  ${th('Grammar galat hui to?', 700, 330, 340, 4)}
  ${th('Sawal hi samajh nahi aaya!', 30, 560, 360, 3)}
  ${th('HR hans dega? 😓', 730, 590, 310, -3)}
  <div class="card"><div class="a">AISI HI EK LINE SE SHURUAAT KARO ✨</div><div class="b">${FR[0]}</div><div class="c">${FR[1]}</div></div>
  ${covers(54, 1060, 0.98)}
  <div class="rib" style="left:290px;top:1215px">2 FREE</div>
  <div class="abs" style="left:480px;top:1085px;width:560px;font-weight:700;font-size:44px;line-height:1.2">Interview ke <span style="color:#ffd23f">10 lessons</span><br>+ 2 Books FREE</div>
  <div class="pill" style="left:480px;top:1225px;width:560px;height:90px;font-size:42px">Sirf ₹99 · Link neeche 👇</div>`
};

(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [k, d] of Object.entries({ J, K, L })) {
    const f = `${O}/post-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${base}${d.css}</style></head><body>${d.body}</body></html>`);
    await page.goto('file://' + f); await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-${k}-1080x1350.png` });
  }
  await b.close();
})();
