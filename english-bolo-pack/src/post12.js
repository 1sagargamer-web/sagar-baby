// TOP 10: best-of mixes + "100 sawal-jawab in the book" count badge. 4:5 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post12.js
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

const lab = (t, l, tp, col = '#ffd23f') => `<div class="abs" style="left:${l}px;top:${tp}px;background:${col};color:#0b1f4a;font-weight:700;font-size:34px;padding:10px 22px;border-radius:14px;box-shadow:0 6px 14px rgba(0,0,0,.4);z-index:9">${t}</div>`;
const Z = {css:''};
const pn = (top, bg, inner) => `<div class="abs" style="left:40px;top:${top}px;width:1000px;height:520px;background:${bg};border:8px solid #111;border-radius:12px;overflow:hidden">${inner}</div>`;
const cap = (t, col = '#fff') => `<div class="abs" style="left:0;top:14px;width:100%;text-align:center;font-weight:700;font-size:62px;color:${col};-webkit-text-stroke:2px #000;text-shadow:4px 4px 0 #000;line-height:1.05">${t}</div>`;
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

const note = (en, hi, l, t, rot, col) => `<div class="abs" style="left:${l}px;top:${t}px;width:320px;height:172px;background:${col};transform:rotate(${rot}deg);padding:18px 20px;box-shadow:6px 8px 16px rgba(0,0,0,.25);color:#2a2000"><div style="font-weight:700;font-size:28px;line-height:1.12">${en}</div><div style="font-family:ND;font-size:22px;margin-top:4px;color:#5a4a00">${hi}</div></div>`;
const th = (t, l, tp, w, rot = 0) => `<div class="abs" style="left:${l}px;top:${tp}px;width:${w}px;transform:rotate(${rot}deg);background:#fff;color:#2b1b4a;border-radius:40px;padding:16px 20px;font-family:'Baloo 2',PP;font-weight:700;font-size:36px;line-height:1.15;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.4)">${t}</div>`;
const bubC = (t, l, tp, w, bg, col, extra = '') => `<div class="abs" style="left:${l}px;top:${tp}px;width:${w}px;background:${bg};color:${col};border-radius:26px;padding:20px 26px;font-weight:700;font-size:40px;line-height:1.2;box-shadow:0 8px 20px rgba(0,0,0,.3);${extra}">${t}</div>`;

const burst = (cx, cy, r, rot = -8, big = '250+', l1 = 'SAWAL-JAWAB', l2 = '3 books mein') => {
  const n = 16, pts = []; for (let i = 0; i < n * 2; i++) { const a = Math.PI * i / n, rr = i % 2 ? r * 0.84 : r; pts.push((r + rr * Math.cos(a)).toFixed(1) + ',' + (r + rr * Math.sin(a)).toFixed(1)); }
  return `<div class="abs" style="left:${cx - r}px;top:${cy - r}px;width:${2 * r}px;height:${2 * r}px;transform:rotate(${rot}deg);z-index:30;filter:drop-shadow(0 8px 14px rgba(0,0,0,.45))"><svg width="${2 * r}" height="${2 * r}"><polygon points="${pts.join(' ')}" fill="#e11d2e" stroke="#fff" stroke-width="5"/></svg><div class="abs" style="left:0;top:0;width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;font-weight:700;line-height:1"><span style="font-size:${r * 0.56}px">${big}</span><span style="font-size:${r * 0.16}px;letter-spacing:0;margin-top:2px">${l1}</span><span style="font-size:${r * 0.17}px;color:#ffe58a;margin-top:3px">${l2}</span></div></div>`;
};
const chip = (t, c) => `<span style="display:inline-block;border:2px solid ${c};color:${c};border-radius:99px;padding:3px 14px;font-weight:600;font-size:23px;margin-right:10px;letter-spacing:.5px">${t}</span>`;
const foot3 = (y, { txt = '#fff', hi = '#ffd23f', pillBg = '#ffd23f', pillTx = '#111' } = {}) => `${covers(54, y, 0.62)}
  <div class="rib" style="left:116px;top:${y + 125}px;font-size:18px;padding:2px 10px">2 FREE</div>
  <div class="abs" style="left:262px;top:${y - 12}px;width:780px;display:flex;align-items:baseline;gap:16px;color:${txt}">
    <span style="font-weight:700;font-size:72px;line-height:1;color:${hi}">250+</span>
    <span style="font-weight:700;font-size:30px;letter-spacing:2px;white-space:nowrap">QUESTIONS &amp; ANSWERS</span></div>
  <div class="abs" style="left:262px;top:${y + 66}px;width:790px;white-space:nowrap">${chip('Interview ke 10 lessons', hi)}${chip('Hindi matlab', hi)}</div>
  <div class="pill" style="left:262px;top:${y + 110}px;width:780px;height:64px;font-size:36px;background:${pillBg};color:${pillTx}">Sirf ₹99 · Link neeche 👇</div>`;
const band = (y, c) => `<div class="abs" style="left:0;top:${y}px;width:1080px;height:${1350 - y}px;background:${c}"></div>`;
const more = (t, col, bg, l, top, w = 560) => `<div class="abs" style="left:${l}px;top:${top}px;width:${w}px;background:${bg};color:${col};border-radius:16px;padding:10px 20px;font-weight:700;font-size:32px;line-height:1.15;z-index:9;box-shadow:0 6px 14px rgba(0,0,0,.35)">${t}</div>`;

// 1: product tour + count
const T1 = { css: Z.css0 || '', body: '' };
T1.css = `body{background:radial-gradient(circle at 50% 40%,#1b3f8f 0,#0b1f4a 60%,#07122b 100%);color:#fff}
 .h{position:absolute;left:54px;top:40px;font-family:PF;font-weight:700;font-size:84px;line-height:1.04}.h span{color:#ffd23f}
 .ph{position:absolute;left:300px;top:300px;width:470px;height:800px;border-radius:50px;border:10px solid #fff;overflow:hidden;transform:rotate(3deg);box-shadow:0 30px 70px rgba(0,0,0,.6);background:#fff}.ph img{width:100%;height:100%;display:block}`;
T1.body = `<div class="h">Interview mein <span>English nahi aati?</span> 👀</div>
 <div class="abs" style="left:54px;top:225px;font-weight:600;font-size:38px;color:#cfe0ff">Andar kya hai? Kit mein <b style="color:#ffd23f">250+ sawal-jawab</b> 👇</div>
 <div class="ph"><img src="file://${O}/png-interview-pdf/p05.png"></div>
 ${lab('English line', 40, 470)}${lab('Hindi matlab', 40, 610)}${lab('Bolne ka tareeka', 40, 750)}
 ${burst(905, 470, 130)}
 ${L_(`${ch('rohan', 'proud', 925, 1090, 1.6, true)}`)}
 ${band(1160, '#07122b')}${foot3(1172)}`;

// 2: yellow phones
const T2 = { css: `body{background:#ffca3a;color:#111}
 .h{position:absolute;left:54px;top:118px;font-weight:700;font-size:80px;line-height:1.08}.h span{background:#111;color:#ffca3a;padding:0 16px;border-radius:12px}
 .ph{position:absolute;border-radius:44px;border:10px solid #111;overflow:hidden;background:#fff;box-shadow:0 24px 50px rgba(0,0,0,.35)}.ph img{width:100%;height:100%;display:block}
 .ring{position:absolute;border:7px solid #d62839;border-radius:34px;z-index:8}
 .hw{position:absolute;font-family:'Baloo 2';font-weight:700;font-size:48px;color:#d62839;line-height:1;transform:rotate(-6deg);z-index:9}`,
 body: `${tg('Interview mein zubaan atak jaaye to?', '#d62839', 54, 40, '#fff', 30)}
 <div class="h">“Tell me about yourself” ka <span>ready jawab</span> 👇</div>
 <div class="ph" style="left:20px;top:420px;width:360px;height:640px;transform:rotate(-8deg)"><img src="file://${O}/png-interview-pdf/p04.png"></div>
 <div class="ph" style="left:300px;top:380px;width:440px;height:780px"><img src="file://${O}/png-interview-pdf/p05.png"></div>
 <div class="ring" style="left:314px;top:857px;width:412px;height:130px"></div>
 <div class="hw" style="left:770px;top:880px">Ye line<br>yaad rakho</div>
 ${burst(900, 560, 125)}
 <div class="abs" style="left:770px;top:720px;width:290px;font-weight:700;font-size:34px;line-height:1.2">+ Hindi matlab<br>+ Bolne ka tareeka</div>
 ${band(1170, '#111')}${foot3(1178)}` };

// 3: E-mix
const T3 = { css: `body{background:radial-gradient(circle at 50% 22%,#2f56a8 0,#12244d 42%,#080f22 100%);color:#fff}
 .h{position:absolute;left:54px;top:112px;font-family:PF;font-weight:700;font-size:112px;line-height:1.02;color:#f0c36a;white-space:nowrap}
 .cd{position:absolute;left:40px;top:700px;width:1000px;background:#fff;color:#0a1224;border-radius:28px;padding:20px 34px;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden}
 .cd .l{font-weight:700;font-size:26px;letter-spacing:4px;color:#b5760b}.cd .e{font-weight:700;font-size:52px;line-height:1.1;margin-top:4px}.cd .hi{font-family:ND;font-size:30px;color:#444}
 .bl{filter:blur(8px);font-weight:700;font-size:42px;padding:8px 0;border-top:2px solid #eee6d3;margin-top:10px}`,
 body: `${tg('⚠ INTERVIEW KA SABSE MUSHKIL SAWAL', '#d1243a', 54, 46, '#fff', 28)}
 <div class="h">Aap kya bologe?</div>
 ${L_(`<ellipse cx="540" cy="672" rx="440" ry="26" fill="#fff" opacity=".1"/>${ch('sharma', 'open', 230, 675, 1.4)}${ch('rohan', 'worried', 850, 675, 1.4, true)}`)}
 <div class="bub l" style="left:60px;top:240px;width:430px;font-size:36px;border-width:4px">Why should we hire you?</div>
 <div class="bub r" style="left:600px;top:235px;width:420px;font-size:36px;border-width:4px">Umm... uhh... kya bolun?</div>
 <div class="cd"><div class="l">BOOK MEIN YE JAWAB HAI</div><div class="e">I am a fast learner.</div><div class="hi">मैं जल्दी सीखता हूँ।</div>
  <div class="bl">I will give my best every day.</div><div class="bl">I am honest and I follow rules.</div>
  <div class="abs" style="left:50%;top:66%;transform:translate(-50%,-50%);background:#0a1224;color:#f0c36a;font-weight:700;font-size:32px;padding:14px 28px;border-radius:99px;border:2px solid #f0c36a;white-space:nowrap">🔒 Aise 99+ jawab aur andar</div></div>
 <div class="abs" style="left:300px;top:340px;width:480px;text-align:center;font-family:PF;font-weight:700;font-size:360px;line-height:1;color:#f0c36a;opacity:.18;z-index:1">?</div>
 <div class="abs" style="left:320px;top:385px;width:440px;height:270px;border-radius:50%;background:radial-gradient(circle,rgba(240,195,106,.28),rgba(240,195,106,0) 70%);z-index:1"></div>
 <div class="abs" style="left:300px;top:385px;width:480px;text-align:center;font-weight:700;font-size:22px;letter-spacing:4px;color:#f0c36a;z-index:3">✦ AISE HI MUSHKIL SAWAL ✦</div>
 ${[['What is your expected salary?', 428, -1, 0], ['Tell me about yourself.', 506, 1, 0], ['Why do you want this job?', 584, -1, 0]].map(a => `<div class="abs" style="left:${312 + a[3]}px;top:${a[1]}px;width:470px;transform:rotate(${a[2]}deg);z-index:3;display:flex;align-items:center;gap:12px;background:rgba(255,255,255,.12);border:2px solid rgba(240,195,106,.8);border-radius:18px;padding:11px 14px;white-space:nowrap;box-shadow:0 10px 26px rgba(0,0,0,.4);backdrop-filter:blur(4px)"><span style="width:34px;height:34px;border-radius:50%;background:#f0c36a;color:#0a1224;font-weight:700;font-size:24px;text-align:center;line-height:34px;flex:none">?</span><span style="font-weight:700;font-size:25px;color:#fff;line-height:1.15">${a[0]}</span></div>`).join('')}
 <div class="abs" style="left:292px;top:690px;width:500px;text-align:center;font-weight:700;font-size:26px;color:#cdd9ff;z-index:3;display:none">Sab ke jawab andar</div>
 ${burst(955, 690, 95)}
 ${band(1130, '#080f22')}${foot3(1150)}` };

// 4: L-mix
const T4 = { css: `body{background:radial-gradient(circle at 50% 40%,#5b2a98 0,#2a1250 55%,#14082b 100%);color:#fff}
 .h{position:absolute;left:54px;top:44px;width:972px;font-family:PF;font-weight:700;font-size:80px;line-height:1.06}.h span{color:#ffd23f}
 .cd{position:absolute;left:40px;top:890px;width:1000px;background:#fff;color:#14082b;border-radius:26px;padding:16px 30px;box-shadow:0 20px 50px rgba(0,0,0,.5)}
 .cd .a{font-weight:700;font-size:26px;letter-spacing:3px;color:#7b3fc4}.cd .b{font-weight:700;font-size:46px;line-height:1.15}.cd .c{font-family:ND;font-size:28px;color:#555}`,
 body: `<div class="h">Interview se pehle <span>dimaag mein ye chalta hai?</span></div>
 ${L_(`<ellipse cx="540" cy="860" rx="200" ry="16" fill="#000" opacity=".4"/>${ch('rohan', 'worried', 540, 860, 1.75)}`)}
 ${th('Kya bolun? 😰', 40, 330, 330, -4)}${th('Grammar galat hui to?', 700, 330, 340, 4)}${th('Sawal hi samajh nahi aaya!', 30, 560, 360, 3)}${th('HR hans dega? 😓', 730, 590, 310, -3)}
 <div class="cd"><div class="a">HAR DARR KA JAWAB BOOK MEIN HAI ✨ EK NAMUNA:</div><div class="b">I am a fresher, but I am a quick learner.</div><div class="c">मैं फ्रेशर हूँ, पर जल्दी सीखता हूँ।</div></div>
 ${burst(540, 430, 95)}
 ${band(1080, '#14082b')}${foot3(1115)}` };

// 5: N-mix
const T5 = { css: `body{background:linear-gradient(160deg,#fff1dc,#ffd9b8);color:#2b1400}
 .h{position:absolute;left:54px;top:40px;width:972px;font-family:PF;font-weight:700;font-size:84px;line-height:1.04}.h span{color:#d1243a}
 .ph{position:absolute;left:90px;top:230px;width:340px;height:580px;background:#111;border-radius:48px;border:8px solid #222;transform:rotate(-5deg);box-shadow:0 24px 50px rgba(0,0,0,.4);overflow:hidden;color:#fff;text-align:center}
 .ph .n{position:absolute;top:92px;width:100%;font-weight:700;font-size:38px}.ph .t{position:absolute;top:150px;width:100%;font-size:24px;color:#aaa}
 .ph .av{position:absolute;left:110px;top:200px;width:120px;height:120px;border-radius:50%;background:#444;font-size:60px;line-height:120px}
 .ph .ring{position:absolute;top:60px;width:100%;font-size:22px;color:#6f6}.ph .bt{position:absolute;top:450px;width:100px;height:100px;border-radius:50%;font-size:46px;line-height:100px}`,
 body: `<div class="h">HR ka phone aaya! <span>Ab kya bolun?</span> 😨</div>
 <div class="ph"><div class="ring">● Incoming call</div><div class="n">Sharma Sir (HR)</div><div class="t">Mobile</div><div class="av">👔</div><div class="bt" style="left:50px;background:#e03131">📵</div><div class="bt" style="left:190px;background:#2f9e44">📞</div></div>
 ${L_(`<ellipse cx="760" cy="800" rx="190" ry="16" fill="#000" opacity=".25"/>${ch('rohan', 'worried', 760, 800, 1.7)}`)}
 <div class="bub r" style="left:600px;top:260px;width:400px;font-size:36px">Hello?? Ab kya bolun? 😰</div>
 <div class="abs" style="left:54px;top:835px;font-weight:700;font-size:28px;color:#d1243a;letter-spacing:2px">PHONE PAR YE 3 LINE KAAM AATI HAIN 👇</div>
 ${note('Hello, this is Rohan speaking.', 'हेलो, मैं रोहन बोल रहा हूँ।', 54, 880, -2, '#ffe066')}${note('Could you send the details on WhatsApp?', 'क्या आप डिटेल्स व्हाट्सएप पर भेज सकते हैं?', 380, 885, 1.5, '#ffb8d0')}${note('What time should I come?', 'मुझे कितने बजे आना चाहिए?', 706, 880, -2, '#a5e8b8')}
 ${burst(960, 590, 88, 10)}
 ${band(1085, '#2b1400')}${foot3(1105)}` };
T5.body = T5.body; 

// 6: Q-mix chat
const T6 = { css: `body{background:linear-gradient(#075e54 0,#075e54 170px,#e9dfd0 170px,#e2d6c3 100%);color:#111}
 .hd{position:absolute;left:0;top:0;width:1080px;height:170px;display:flex;align-items:center;padding-left:40px;color:#fff;gap:24px}
 .av{width:100px;height:100px;border-radius:50%;background:#cfe3df;overflow:hidden}.hd b{font-size:42px}.hd small{display:block;font-size:26px;color:#b9e6dc;font-weight:600}`,
 body: `<div class="hd"><div class="av">${svg(0, 0, 100, 100, character('sharma', { x: 50, y: 150, mood: 'smile', scale: 0.6 }))}</div><div><b>Sharma Sir (HR)</b><small>online</small></div></div>
 <div class="abs" style="left:54px;top:195px;font-family:PF;font-weight:700;font-size:62px;line-height:1.1;color:#075e54">Interview mein aise jawab do 👇</div>
 ${bubC('Tell me about yourself.', 54, 340, 560, '#fff', '#111')}
 ${tg('PROBLEM', '#d63031', 600, 445)}
 ${bubC('Umm... kya bolun? 😰', 520, 500, 506, '#d9d9d9', '#777', 'text-decoration:line-through;text-decoration-color:#d63031;text-decoration-thickness:4px')}
 ${tg('SOLUTION', '#0a8f4d', 54, 640)}
 ${bubC('I am a fresher, but I am a quick learner. ✓✓', 150, 700, 876, '#d9fdd3', '#111', 'font-size:44px;border:4px solid #0a8f4d')}
 <div class="abs" style="left:150px;top:890px;font-family:ND;font-size:28px;color:#444">मैं फ्रेशर हूँ, पर जल्दी सीखता हूँ।</div>
 ${bubC('Ye to sirf 1 sawal tha! 😄<br>Kit mein aise <b style="color:#e11d2e">250+ sawal-jawab</b> hain 💪', 54, 950, 960, '#fff', '#111', 'font-size:36px;border:3px solid #e11d2e')}
 ${band(1130, '#075e54')}${foot3(1160, { pillBg: '#ffd23f' })}` };

// 7: W-mix meme
const T7 = { css: `body{background:#ffd23f}`,
 body: `${pn(30, '#e5484d', `<svg class="abs" width="1000" height="520" viewBox="0 0 1000 520">${ch('rohan', 'worried', 500, 600, 2.4)}${drop(330, 300, 1.8)}${drop(690, 320, 1.5)}</svg>${cap('Interview se pehle 😰')}`).replace('height:520px', 'height:470px')}
 ${pn(530, '#2fbf71', `<svg class="abs" width="1000" height="520" viewBox="0 0 1000 520">${ch('rohan', 'proud', 300, 600, 2.4)}${shades(300, 600, 2.4)}</svg>${cap('Ek line yaad hai 😎')}<div class="bub r" style="left:480px;top:190px;width:480px;font-size:42px;border-width:4px">I am a fresher, but I am a quick learner.</div>`).replace('height:520px', 'height:470px')}
 <div class="abs" style="left:40px;top:1010px;width:1000px;background:#111;color:#ffd23f;border-radius:18px;padding:14px 20px;text-align:center;font-weight:700;font-size:40px;line-height:1.15">Ye to sirf 1 line thi! Kit mein aise <span style="color:#fff;background:#e11d2e;padding:0 10px;border-radius:8px">250+</span> hain 👇</div>
 ${band(1110, '#111')}${foot3(1150)}` };

// 8: poster
const T8 = { css: Y.css, body: `<div class="cone"></div>${L_(`<ellipse cx="540" cy="940" rx="300" ry="26" fill="#f0c36a" opacity=".35"/>${ch('rohan', 'worried', 540, 940, 2.7)}${drop(390, 470, 1.5)}`)}
 <div class="tl" style="top:34px">EK GHABRAYA HUA LADKA. EK SAWAL.</div>
 <div class="t" style="top:90px">INTERVIEW</div>
 <div class="tl" style="top:960px;color:#ffd23f">AUR EK LINE JO SAB BADAL DE 🎬</div>
 <div class="abs" style="left:40px;top:1010px;width:1000px;text-align:center;font-family:PF;font-weight:700;font-size:44px;line-height:1.2;color:#fff">"I am a fresher, but I am a quick learner."</div>
 <div class="abs" style="left:40px;top:1090px;width:1000px;text-align:center;font-weight:700;font-size:29px;letter-spacing:2px;color:#fff;border-top:2px solid #f0c36a;border-bottom:2px solid #f0c36a;padding:8px 0"><span style="color:#f0c36a">250+ SAWAL-JAWAB</span> · 10 INTERVIEW LESSONS · 2 BOOKS FREE</div>
 ${band(1190, '#14141f')}
 ${covers(54, 1198, 0.5)}<div class="abs" style="left:230px;top:1205px;width:800px;font-weight:700;font-size:34px;color:#fff;line-height:1.15">Confident English Kit · Interview Edition</div>
 <div class="pill" style="left:230px;top:1258px;width:800px;height:70px;font-size:36px">Sirf ₹99 · Link neeche 👇</div>` };

// 9: class
const T9 = { css: AC.css, body: `<div class="h">Interview ki <span style="color:#ffd23f">class</span> 📚</div>
 <div class="bd"></div>
 <div class="ch" style="left:80px;top:285px;font-size:38px;color:#ffd23f">Aaj ka sabak <span style="background:#e11d2e;color:#fff;border-radius:8px;padding:0 12px;font-size:32px">1 / 250+</span></div>
 <div class="ch" style="left:80px;top:350px;font-size:62px;width:640px;line-height:1.1">Tell me about yourself.</div>
 <div class="ch" style="left:80px;top:520px;font-size:34px;color:#9fe6b8">Jawab ki shuruaat 👇</div>
 <div class="ch" style="left:80px;top:575px;font-size:46px;width:640px;line-height:1.15;background:rgba(255,255,255,.12);padding:10px 16px;border-radius:12px">I am a fresher, but I am a quick learner.</div>
 ${L_(`${ch('sharma', 'smile', 880, 810, 2.0, true)}${ch('rohan', 'proud', 250, 1130, 2.0, false, true)}`)}
 <div class="bub l" style="left:360px;top:850px;width:400px;font-size:38px;border-width:4px">Sir, aur sabak? 🙋<br><span style="font-size:32px;color:#e11d2e">bahut sabak baaki hain!</span></div>
 ${band(1160, '#3b2412')}${foot3(1172)}` };

// 10: offer poster
const T10 = { css: AD.css, body: `<div class="h" style="font-size:68px;white-space:nowrap">Interview ki <span style="color:#fff">poori tayari</span></div><div class="sub" style="top:150px">250+ sawal-jawab · Hindi matlab · Bolne ka tareeka</div>
 <div class="cvr" style="left:560px;top:300px;width:300px;height:533px;transform:rotate(12deg);z-index:1"><img src="${cv('parents')}"></div>
 <div class="cvr" style="left:430px;top:320px;width:300px;height:533px;transform:rotate(6deg);z-index:2"><img src="${cv('bachche')}"></div>
 <div class="cvr" style="left:210px;top:270px;width:420px;height:747px;transform:rotate(-4deg);z-index:3"><img src="${cv('interview')}"></div>
 <div class="rib" style="left:700px;top:420px;font-size:34px;z-index:10;transform:rotate(12deg)">FREE</div>
 <div class="ck" style="top:1050px;font-size:31px;color:#9fe6b8;width:990px;white-space:nowrap">✔ 250+ sawal-jawab ✔ 30 lessons ✔ 2 Books FREE</div>
 <div class="coin"><s>SIRF</s><big>₹99</big><small>ek baar ka</small></div>
 <div class="pill" style="left:54px;top:1160px;width:972px;height:130px;font-size:56px">Link neeche 👇 Abhi dekho</div>` };

(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const D = { T1, T2, T3, T4, T5, T6, T7, T8, T9, T10 };
  for (const [k, d] of Object.entries(D)) {
    const f = `${O}/post-top-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${base}${d.css}</style></head><body>${d.body}</body></html>`);
    await page.goto('file://' + f); await page.waitForTimeout(500);
    await page.screenshot({ path: `${O}/post-top-${k}-1080x1350.png` });
  }
  await b.close();
})();
