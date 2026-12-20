// Posts U..AD: 10 bigger, richer, character-led styles. 4:5 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post11.js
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



const L_ = (inner) => `<svg class="abs" style="left:0;top:0" width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
const ch = (who, mood, x, y, sc, flip = false, wave = false) => character(who, { x, y, mood, scale: sc, flip, wave });
const shades = (x, y, sc) => `<g transform="translate(${x},${y}) scale(${sc})"><rect x="-27" y="-170" width="23" height="14" rx="5" fill="#111"/><rect x="4" y="-170" width="23" height="14" rx="5" fill="#111"/><path d="M-4,-164 H4" stroke="#111" stroke-width="3"/><path d="M-27,-166 L-34,-172 M27,-166 L34,-172" stroke="#111" stroke-width="3"/></g>`;
const drop = (x, y, sc = 1) => `<path transform="translate(${x},${y}) scale(${sc})" d="M0,-22 C12,-6 14,4 0,10 C-14,4 -12,-6 0,-22Z" fill="#7fd4ff" stroke="#2b8ac9" stroke-width="2"/>`;
const foot2 = (y, { txt = '#fff', hi = '#ffd23f', pillBg = '#ffd23f', pillTx = '#111' } = {}) => `${covers(54, y, 0.62)}
  <div class="rib" style="left:116px;top:${y + 125}px;font-size:18px;padding:2px 10px">2 FREE</div>
  <div class="abs" style="left:262px;top:${y + 2}px;width:780px;font-weight:700;font-size:38px;line-height:1.15;color:${txt}">Interview ke <span style="color:${hi}">10 lessons</span> + 2 Books FREE</div>
  <div class="pill" style="left:262px;top:${y + 84}px;width:780px;height:82px;font-size:40px;background:${pillBg};color:${pillTx}">Sirf ₹99 · Link neeche 👇</div>`;
const tg = (t, col, l, tp, tx = '#fff', fs = 30) => `<div class="abs" style="left:${l}px;top:${tp}px;background:${col};color:${tx};font-weight:700;font-size:${fs}px;letter-spacing:2px;padding:8px 22px;border-radius:10px;z-index:9">${t}</div>`;
const sol = (bg, col, top, h = 190, sh = '#000') => `<div class="abs" style="left:40px;top:${top}px;width:1000px;min-height:${h}px;background:${bg};color:${col};border-radius:26px;padding:30px 34px 24px;box-shadow:8px 8px 0 ${sh}"><div style="font-weight:700;font-size:50px;line-height:1.15">I am a fresher, but I am a quick learner.</div><div style="font-family:ND;font-size:30px;margin-top:8px;opacity:.85">मैं फ्रेशर हूँ, पर जल्दी सीखता हूँ।</div></div>`;
const EN1 = 'I am a fresher, but I am a quick learner.';

// 1 U: giant close-up Rohan, sky-blue halftone
const U = { css: `body{background:#3ab7ff;background-image:radial-gradient(#2a9be0 4px,transparent 4px);background-size:30px 30px}
 .band{position:absolute;left:0;top:1160px;width:1080px;height:190px;background:#0b1f4a}`,
 body: `${L_(`<ellipse cx="540" cy="700" rx="470" ry="470" fill="#fff" opacity=".18"/>${ch('rohan', 'worried', 540, 1010, 3.4)}${drop(330, 400, 2)}${drop(760, 470, 1.6)}${drop(300, 560, 1.2)}`)}
 <div class="bub r" style="left:560px;top:40px;width:470px;font-size:46px;border-width:5px">HR: Tell me about yourself.</div>
 <div class="bub l" style="left:50px;top:290px;width:360px;font-size:62px;border-width:5px;color:#d62839">Umm... uhh... 😰</div>
 ${tg('SOLUTION', '#0a8f4d', 40, 880)}
 ${sol('#ffd23f', '#111', 925, 190, '#0b1f4a')}
 <div class="band"></div>${foot2(1175)}` };

// 2 V: interview room scene
const V = { css: `body{background:#dfeeff}
 .h{position:absolute;left:54px;top:36px;font-family:PF;font-weight:700;font-size:92px;line-height:1.02;color:#0b2a5b}.h span{color:#e8590c}
 .desk{position:absolute;left:0;top:720px;width:1080px;height:34px;background:#8b5a2b}
 .desk2{position:absolute;left:0;top:754px;width:1080px;height:120px;background:#6f4520}
 .fl{position:absolute;left:0;top:874px;width:1080px;height:476px;background:#b7c6e6}
 .win{position:absolute;left:60px;top:300px;width:200px;height:230px;border:10px solid #6d7fa8;background:#bfe0f7}`,
 body: `<div class="fl"></div><div class="win"></div>
 ${L_(`<rect x="835" y="330" width="170" height="130" rx="8" fill="#fff" stroke="#6d7fa8" stroke-width="10"/><path d="M850,445 L900,380 L935,420 L965,365 L995,445Z" fill="#8fb4e8"/>${ch('sharma', 'open', 790, 735, 2.1, true)}`)}
 <div class="desk"></div><div class="desk2"></div>
 ${L_(`${ch('rohan', 'worried', 300, 1060, 2.5)}`)}
 <div class="h">Yahan kya <span>bologe?</span></div>
 <div class="bub r" style="left:520px;top:215px;width:400px;font-size:42px;border-width:4px">Tell me about yourself.</div>
 <div class="bub l" style="left:60px;top:560px;width:260px;font-size:46px;border-width:4px">...😰</div>
 ${tg('SOLUTION', '#0a8f4d', 540, 905)}
 <div class="abs" style="left:540px;top:955px;width:500px;background:#fff;color:#0b2a5b;border-radius:22px;padding:18px 22px;box-shadow:6px 6px 0 #e8590c"><b style="font-size:38px;line-height:1.15;display:block">${EN1}</b><span style="font-family:ND;font-size:24px;color:#555">मैं फ्रेशर हूँ, पर जल्दी सीखता हूँ।</span></div>
 <div class="abs" style="left:0;top:1170px;width:1080px;height:180px;background:#0b2a5b"></div>${foot2(1177)}` };

// 3 W: meme two panels
const pn = (top, bg, inner) => `<div class="abs" style="left:40px;top:${top}px;width:1000px;height:520px;background:${bg};border:8px solid #111;border-radius:12px;overflow:hidden">${inner}</div>`;
const cap = (t, col = '#fff') => `<div class="abs" style="left:0;top:14px;width:100%;text-align:center;font-weight:700;font-size:62px;color:${col};-webkit-text-stroke:2px #000;text-shadow:4px 4px 0 #000;line-height:1.05">${t}</div>`;
const W = { css: `body{background:#ffd23f}`,
 body: `${pn(30, '#e5484d', `<svg class="abs" width="1000" height="520" viewBox="0 0 1000 520">${ch('rohan', 'worried', 500, 610, 2.5)}${drop(330, 300, 1.8)}${drop(690, 320, 1.5)}</svg>${cap('Interview se pehle 😰')}`)}
 ${pn(570, '#2fbf71', `<svg class="abs" width="1000" height="520" viewBox="0 0 1000 520">${ch('rohan', 'proud', 300, 610, 2.5)}${shades(300, 610, 2.5)}</svg>${cap('Ek line yaad hai 😎')}<div class="bub r" style="left:480px;top:200px;width:480px;font-size:42px;border-width:4px">${EN1}</div>`)}
 <div class="abs" style="left:0;top:1115px;width:1080px;height:235px;background:#111"></div>${foot2(1150)}` };

// 4 X: fill in the blank
const X = { css: `body{background:radial-gradient(circle at 50% 30%,#6b35b8 0,#2a1250 60%,#14082b 100%);color:#fff}
 .h{position:absolute;left:54px;top:50px;font-family:PF;font-weight:700;font-size:92px;line-height:1.04}.h span{color:#ffd23f}
 .cd{position:absolute;left:40px;top:430px;width:1000px;background:#fff;color:#14082b;border-radius:30px;padding:40px 40px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
 .cd .q{font-weight:700;font-size:34px;color:#7b3fc4;letter-spacing:2px}.cd .l{font-weight:700;font-size:66px;line-height:1.35;margin-top:8px}
 .bl{display:inline-block;min-width:210px;border-bottom:8px solid #e8590c;text-align:center;color:#e8590c}`,
 body: `<div class="h">Khali jagah <span>bharo!</span></div>
 ${L_(`${ch('rohan', 'worried', 910, 420, 1.5, true)}`)}
 <div class="bub l" style="left:650px;top:60px;width:340px;font-size:40px;display:none"></div>
 <div class="cd"><div class="q">INTERVIEW MEIN YE LINE BOLNI HAI</div><div class="l">I am a <span class="bl">?</span>, but I am a quick <span class="bl">?</span>.</div><div style="font-family:ND;font-size:34px;color:#555;margin-top:10px">मैं ___ हूँ, पर जल्दी ___ हूँ।</div></div>
 <div class="pill" style="left:40px;top:830px;width:1000px;height:96px;font-size:42px">🔒 Jawab book mein hai</div>
 <div class="abs" style="left:40px;top:950px;width:1000px;text-align:center;font-weight:700;font-size:36px;color:#d9c8ff">💬 Comment mein bataao: kya aate hain ye 2 shabd?</div>
 <div class="abs" style="left:0;top:1060px;width:1080px;height:290px;background:#14082b"></div>${foot2(1120)}` };

// 5 Y: movie poster
const Y = { css: `body{background:#07070c;color:#fff}
 .cone{position:absolute;left:290px;top:0;width:500px;height:1000px;background:linear-gradient(rgba(255,226,150,.5),rgba(255,226,150,0));clip-path:polygon(40% 0,60% 0,100% 100%,0 100%)}
 .t{position:absolute;left:0;top:70px;width:1080px;text-align:center;font-family:PF;font-weight:700;font-size:150px;letter-spacing:10px;color:#f0c36a;text-shadow:0 6px 0 #7a4b00}
 .tl{position:absolute;left:0;width:1080px;text-align:center;font-weight:600;font-size:36px;letter-spacing:6px;color:#e5e5ee}`,
 body: `<div class="cone"></div>${L_(`<ellipse cx="540" cy="1000" rx="300" ry="26" fill="#f0c36a" opacity=".35"/>${ch('rohan', 'worried', 540, 1000, 3.0)}${drop(380, 480, 1.6)}`)}
 <div class="tl" style="top:34px">EK GHABRAYA HUA LADKA. EK SAWAL.</div>
 <div class="t" style="top:90px">INTERVIEW</div>
 <div class="tl" style="top:1010px;color:#ffd23f">AUR EK LINE JO SAB BADAL DE 🎬</div>
 <div class="abs" style="left:40px;top:1062px;width:1000px;text-align:center;font-family:PF;font-weight:700;font-size:44px;line-height:1.2;color:#fff">"${EN1}"</div>
 <div class="abs" style="left:0;top:1195px;width:1080px;height:155px;background:#14141f"></div>
 ${covers(54, 1180, 0.55)}<div class="abs" style="left:240px;top:1190px;width:800px;font-weight:700;font-size:34px;color:#fff;line-height:1.15">Interview ke <span style="color:#ffd23f">10 lessons</span> + 2 Books FREE</div>
 <div class="pill" style="left:240px;top:1255px;width:800px;height:70px;font-size:36px">Sirf ₹99 · Link neeche 👇</div>` };

// 6 Z: product tour with real PDF page
const lab = (t, l, tp, col = '#ffd23f') => `<div class="abs" style="left:${l}px;top:${tp}px;background:${col};color:#0b1f4a;font-weight:700;font-size:34px;padding:10px 22px;border-radius:14px;box-shadow:0 6px 14px rgba(0,0,0,.4);z-index:9">${t}</div>`;
const Z = { css: `body{background:radial-gradient(circle at 50% 40%,#1b3f8f 0,#0b1f4a 60%,#07122b 100%);color:#fff}
 .h{position:absolute;left:54px;top:46px;font-family:PF;font-weight:700;font-size:86px;line-height:1.04}.h span{color:#ffd23f}
 .ph{position:absolute;left:300px;top:250px;width:470px;height:835px;border-radius:50px;border:10px solid #fff;overflow:hidden;transform:rotate(3deg);box-shadow:0 30px 70px rgba(0,0,0,.6);background:#fff}.ph img{width:100%;height:100%;display:block}`,
 body: `<div class="h">Interview mein <span>English nahi aati?</span> Ye dekho 👀</div>
 <div class="ph"><img src="file://${O}/png-interview-pdf/p05.png"></div>
 ${lab('English line', 40, 420)}${lab('Hindi matlab', 40, 560)}${lab('Bolne ka tareeka', 40, 700)}
 ${L_(`<path d="M300,445 L400,470" stroke="#ffd23f" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M270,585 L380,590" stroke="#ffd23f" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M330,725 L390,700" stroke="#ffd23f" stroke-width="6" fill="none" stroke-linecap="round"/>${ch('rohan', 'proud', 940, 1085, 1.6, true)}`)}
 <div class="abs" style="left:0;top:1160px;width:1080px;height:190px;background:#07122b"></div>${foot2(1175)}` };

// 7 AA: night before interview
const AA = { css: `body{background:linear-gradient(#0a0f2c,#1c1a4f);color:#fff}
 .h{position:absolute;left:54px;top:44px;width:972px;font-family:PF;font-weight:700;font-size:76px;line-height:1.08}.h span{color:#ffd23f}
 .lamp{position:absolute;left:520px;top:520px;width:560px;height:540px;background:linear-gradient(rgba(255,214,102,.35),rgba(255,214,102,0));clip-path:polygon(35% 0,65% 0,100% 100%,0 100%)}
 .dk{position:absolute;left:0;top:930px;width:1080px;height:230px;background:#4a2e1a}`,
 body: `${L_(`<circle cx="900" cy="330" r="70" fill="#fff3c4"/><circle cx="930" cy="310" r="62" fill="#0a0f2c" opacity=".0"/>${[[120,480],[300,420],[450,520],[700,430],[990,520],[200,640],[820,640]].map(a => `<circle cx="${a[0]}" cy="${a[1]}" r="4" fill="#fff"/>`).join('')}`)}
 <div class="h">Raat ke 11 baje.<br><span>Kal interview hai.</span></div><div class="lamp"></div><div class="dk"></div>
 ${L_(`<rect x="610" y="870" width="260" height="60" rx="8" fill="#cfd6ee"/><rect x="630" y="700" width="220" height="170" rx="8" fill="#2b3a67"/><rect x="640" y="710" width="200" height="150" fill="#9bd1ff" opacity=".9"/>${ch('rohan', 'worried', 400, 1010, 2.4)}`)}
 <div class="bub l" style="left:60px;top:340px;width:480px;font-size:48px;border-width:4px">Kya bolunga? 😰</div>
 ${tg('SOLUTION', '#0a8f4d', 40, 955)}
 <div class="abs" style="left:40px;top:1005px;width:1000px;background:#ffd23f;color:#111;border-radius:22px;padding:14px 26px;box-shadow:6px 6px 0 #000"><b style="font-size:44px;line-height:1.12;display:block">${EN1}</b></div>
 <div class="abs" style="left:0;top:1160px;width:1080px;height:190px;background:#07091e"></div>${foot2(1175)}` };
// 8 AB: mood meter
const mood = (cx, who, md, t1, bg, sh) => `<div class="abs" style="left:${cx - 120}px;top:300px;width:240px;height:480px;background:${bg};border-radius:30px;box-shadow:0 12px 26px rgba(0,0,0,.2)"></div>${L_(ch(who, md, cx, 700, 1.25) + (sh ? shades(cx, 700, 1.25) : ''))}<div class="abs" style="left:${cx - 120}px;top:722px;width:240px;text-align:center;font-weight:700;font-size:30px;color:#10224a;line-height:1.15;white-space:nowrap">${t1}</div>`;
const AB = { css: `body{background:#fff1d6;color:#10224a}
 .h{position:absolute;left:0;width:1080px;top:46px;text-align:center;font-family:PF;font-weight:700;font-size:88px;line-height:1.05}.h span{color:#d62839}
 .ar{position:absolute;left:70px;top:820px;width:940px;height:34px;border-radius:99px;background:linear-gradient(90deg,#ff5d5d,#ffd23f,#2fbf71)}
 .ah{position:absolute;right:50px;top:810px;font-size:60px}`,
 body: `<div class="h">Aapka interview <span>mood</span> kaunsa hai?</div>
 ${mood(165, 'rohan', 'worried', 'Ghabraya 😰', '#ffd9d9')}${mood(420, 'sharma', 'open', 'Confused 🤔', '#ffeec2')}${mood(675, 'priya', 'smile', 'Thoda ready 🙂', '#e0f5c8')}${mood(915, 'rohan', 'proud', 'Confident 😎', '#c6f3dc', true)}
 <div class="ar"></div>
 <div class="abs" style="left:40px;top:895px;width:1000px;text-align:center;font-weight:700;font-size:40px;line-height:1.2">Ye wala mood chahiye? <span style="color:#0a8f4d">Ek line se shuru 👇</span></div>
 ${sol('#10224a', '#fff', 990, 130, '#d62839').replace('font-size:50px', 'font-size:40px').replace('font-size:30px', 'font-size:0').replace('padding:30px 34px 24px', 'padding:22px 34px;min-height:0')}
 <div class="abs" style="left:0;top:1160px;width:1080px;height:190px;background:#10224a"></div>${foot2(1175)}` };

// 9 AC: chalkboard class
const AC = { css: `body{background:#b5793e;background-image:repeating-linear-gradient(90deg,#a96d36 0,#a96d36 3px,transparent 3px,transparent 90px)}
 .bd{position:absolute;left:40px;top:250px;width:1000px;height:560px;background:#24493c;border:18px solid #6f4520;border-radius:10px;box-shadow:inset 0 0 60px rgba(0,0,0,.4)}
 .h{position:absolute;left:0;width:1080px;top:40px;text-align:center;font-family:PF;font-weight:700;font-size:92px;color:#fff;text-shadow:4px 4px 0 #6f4520}
 .ch{position:absolute;color:#f4f4ee;font-family:'Baloo 2';font-weight:700}`,
 body: `<div class="h">Interview ki <span style="color:#ffd23f">class</span> 📚</div>
 <div class="bd"></div>
 <div class="ch" style="left:80px;top:290px;font-size:40px;color:#ffd23f">Aaj ka sabak:</div>
 <div class="ch" style="left:80px;top:350px;font-size:62px;width:640px;line-height:1.1">Tell me about yourself.</div>
 <div class="ch" style="left:80px;top:520px;font-size:34px;color:#9fe6b8">Jawab ki shuruaat 👇</div>
 <div class="ch" style="left:80px;top:575px;font-size:46px;width:640px;line-height:1.15;background:rgba(255,255,255,.12);padding:10px 16px;border-radius:12px">${EN1}</div>
 ${L_(`${ch('sharma', 'smile', 880, 810, 2.0, true)}${ch('rohan', 'proud', 250, 1130, 2.0, false, true)}`)}
 <div class="bub l" style="left:360px;top:850px;width:380px;font-size:42px;border-width:4px">Sir, mujhe aata hai! 🙋</div>
 <div class="abs" style="left:0;top:1170px;width:1080px;height:180px;background:#3b2412"></div>${foot2(1177)}` };

// 10 AD: offer poster, product hero
const AD = { css: `body{background:radial-gradient(circle at 50% 40%,#3a1c1c 0,#150909 70%);color:#fff}
 .h{position:absolute;left:0;width:1080px;top:42px;text-align:center;font-family:PF;font-weight:700;font-size:84px;line-height:1.05;color:#f0c36a}
 .sub{position:absolute;left:0;width:1080px;top:200px;text-align:center;font-weight:600;font-size:36px;color:#fff}
 .coin{position:absolute;right:50px;top:700px;width:250px;height:250px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe29a,#e0a93a);color:#14090a;text-align:center;box-shadow:0 18px 46px rgba(0,0,0,.6);border:7px solid #fff3cf;transform:rotate(-8deg);z-index:20}
 .coin s{display:block;text-decoration:none;font-weight:700;font-size:28px;letter-spacing:4px;margin-top:38px}.coin big{display:block;font-weight:700;font-size:110px;line-height:1}.coin small{display:block;font-weight:700;font-size:24px}
 .ck{position:absolute;left:54px;font-weight:700;font-size:44px}`,
 body: `<div class="h">Interview ki poori tayari</div><div class="sub">Hindi matlab + bolne ka tareeka, sab ek jagah</div>
 <div class="cvr" style="left:560px;top:300px;width:300px;height:533px;transform:rotate(12deg);z-index:1"><img src="${cv('parents')}"></div>
 <div class="cvr" style="left:430px;top:320px;width:300px;height:533px;transform:rotate(6deg);z-index:2"><img src="${cv('bachche')}"></div>
 <div class="cvr" style="left:210px;top:270px;width:420px;height:747px;transform:rotate(-4deg);z-index:3"><img src="${cv('interview')}"></div>
 <div class="rib" style="left:700px;top:420px;font-size:34px;z-index:10;transform:rotate(12deg)">FREE</div><div class="rib" style="left:600px;top:470px;font-size:34px;z-index:10;transform:rotate(6deg);display:none">FREE</div>
 <div class="ck" style="top:1050px;font-size:40px;color:#9fe6b8">✔ 10 lessons ✔ 290+ sentences ✔ 2 Books FREE</div>
 <div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div>
 <div class="pill" style="left:54px;top:1160px;width:972px;height:130px;font-size:56px">Link neeche 👇 Abhi dekho</div>` };

(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [k, d] of Object.entries({ U, V, W, X, Y, Z, AA, AB, AC, AD })) {
    const f = `${O}/post-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${base}${d.css}</style></head><body>${d.body}</body></html>`);
    await page.goto('file://' + f); await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-${k}-1080x1350.png` });
  }
  await b.close();
})();
