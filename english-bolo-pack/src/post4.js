// "Native" realistic feed post (4:5, 1080x1350): real product pages in a phone mockup, marker-style annotations,
// Interview is the hero; the two FREE books are only a small line. No AI photo.
// Usage: NODE_PATH=$(npm root -g) node src/post4.js  -> out/post-D-1080x1350.png
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const R = path.join(__dirname, '..');
const O = R + '/out';
const pg = (n) => `file://${O}/png-interview-pdf/p${n}.png`;

const css = `
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;font-family:PP;background:radial-gradient(circle at 50% 38%,#ffd75a 0,#ffca3a 55%,#f2b61a 100%)}
.kick{position:absolute;left:56px;top:52px;background:#d1243a;color:#fff;font-weight:700;font-size:32px;padding:10px 24px;border-radius:12px;letter-spacing:.5px}
.h{position:absolute;left:56px;top:128px;width:980px;font-weight:700;font-size:70px;line-height:1.18;color:#111;letter-spacing:-1px;white-space:nowrap}
.h mark{background:#111;color:#ffd75a;padding:0 14px;border-radius:12px;margin-left:-2px}
.ph{position:absolute;background:#0d0d0f;border-radius:64px;padding:16px;box-shadow:0 40px 80px rgba(60,35,0,.45),0 6px 14px rgba(0,0,0,.35)}
.ph .scr{position:relative;width:100%;height:100%;border-radius:50px;overflow:hidden;background:#fff}
.ph .scr img{width:100%;height:100%;display:block;object-fit:cover}
.ph .notch{position:absolute;left:50%;top:12px;width:120px;height:30px;border-radius:20px;background:#0d0d0f;transform:translateX(-50%);z-index:3}
.circ{position:absolute;border:7px solid #d1243a;border-radius:46px;z-index:4;box-shadow:0 0 0 3px rgba(255,255,255,.6)}
.pill{position:absolute;background:#111;color:#fff;font-weight:700;font-size:27px;padding:12px 18px;white-space:nowrap;border-radius:16px;line-height:1.1;box-shadow:0 8px 18px rgba(60,35,0,.35)}
.pill b{color:#ffd75a}
.hand{position:absolute;font-family:'Baloo 2';font-weight:700;color:#d1243a;font-size:50px;line-height:1;transform:rotate(-6deg);text-shadow:0 2px 0 rgba(255,255,255,.55)}
.price{position:absolute;left:56px;top:1196px;background:#111;color:#fff;border-radius:22px;padding:14px 34px;font-weight:700;font-size:70px;line-height:1.05;display:flex;align-items:baseline;gap:16px;box-shadow:0 12px 26px rgba(60,35,0,.4)}
.price b{color:#ffd75a}
.price small{font-size:30px;font-weight:600;color:#cfcfcf}
.free{position:absolute;left:500px;top:1196px;width:530px;font-weight:700;font-size:40px;line-height:1.3;color:#111}
.free i{font-style:normal;background:#d1243a;color:#fff;border-radius:8px;padding:0 10px;margin-right:6px}
`;

const body = `
<div class="kick">Interview mein zubaan atak jaaye to?</div>
<div class="h">“Tell me about yourself”<br>ka <mark>ready jawab</mark> 👇</div>

<div class="ph" style="left:24px;top:480px;width:330px;height:586px;transform:rotate(-9deg);z-index:1;opacity:.96"><div class="scr"><img src="${pg('04')}"></div></div>

<div class="ph" style="left:300px;top:330px;width:450px;height:800px;transform:rotate(-2.5deg);z-index:2">
  <div class="notch"></div>
  <div class="scr"><img src="${pg('05')}">
    <div class="circ" style="left:3%;top:62.5%;width:94%;height:16.5%"></div></div>
</div>

<div class="pill" style="left:754px;top:380px;z-index:5">✔ <b>Hindi</b> matlab</div>
<div class="pill" style="left:754px;top:456px;z-index:5">✔ <b>Bolne</b> ka tareeka</div>
<div class="hand" style="left:778px;top:770px;z-index:5">Ye line<br>yaad rakho</div>
<svg style="position:absolute;left:722px;top:700px;z-index:5;width:120px;height:110px" viewBox="0 0 150 130" fill="none" stroke="#d1243a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M120 100 C 90 110, 40 100, 22 58"/><path d="M8 78 L22 54 L44 70"/></svg>

<div class="price"><b>₹99</b><small>ek baar ka</small></div>
<div class="free"><i>+</i>2 Books FREE<br><span style="font-weight:600;font-size:26px;color:#3a2a00">bachchon aur maa-baap ke liye</span></div>
`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const f = `${O}/post-D.html`;
  fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
  await page.goto('file://' + f);
  await page.waitForTimeout(600);
  await page.screenshot({ path: `${O}/post-D-1080x1350.png` });
  await browser.close();
})();
