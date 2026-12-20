// Post F: "naqli offer letter" hook (scam-fear, very relatable in India). Light paper-desk look, different from D/E.
// The sample letter is a fictional illustration (generic company, masked number). 4:5, 1080x1350.
// Usage: NODE_PATH=$(npm root -g) node src/post6.js  -> out/post-F-1080x1350.png
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const R = path.join(__dirname, '..');
const O = R + '/out';
const cv = (b) => `file://${O}/cov-${b}.png`;

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;src:url('file://${R}/fonts/baloo-2-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;font-family:PP;color:#111;
  background:radial-gradient(circle at 50% 35%,#f4efe4 0,#e6dfcf 70%,#d8cfba 100%)}
.h1{position:absolute;left:54px;top:46px;font-weight:700;font-size:78px;line-height:1.08;letter-spacing:-1px}
.h2{position:absolute;left:54px;top:218px;font-weight:700;font-size:112px;line-height:1;color:#d1243a;letter-spacing:-2px}
.h2 small{font-size:40px;color:#111;letter-spacing:0;margin-left:14px}
.doc{position:absolute;left:200px;top:356px;width:680px;height:590px;background:#fffefb;border-radius:6px;transform:rotate(-3deg);
  box-shadow:0 30px 60px rgba(60,40,10,.4),0 4px 10px rgba(0,0,0,.2);padding:30px 40px;overflow:hidden}
.doc:before{content:'';position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.55) 0,rgba(255,255,255,0) 40%)}
.lh{font-family:PF;font-weight:700;font-size:28px;color:#1a3d7a;border-bottom:3px solid #1a3d7a;padding-bottom:8px;letter-spacing:.5px}
.lh small{display:block;font-family:PP;font-size:15px;color:#777;font-weight:600;letter-spacing:1px}
.t{font-size:23px;line-height:1.45;color:#2b2b2b;margin-top:14px;font-weight:600}
.t b{color:#000}
.fee{margin-top:12px;font-size:27px;font-weight:700}
.fee div{display:flex;justify-content:space-between;padding:7px 12px;border-bottom:1px dashed #bbb}
.circ{position:absolute;left:20px;top:250px;width:640px;height:200px;border:6px solid #d1243a;border-radius:34px;transform:rotate(1deg)}
.stamp{position:absolute;right:20px;top:500px;border:6px solid #d1243a;color:#d1243a;font-weight:700;font-size:46px;padding:2px 18px;border-radius:10px;transform:rotate(-12deg);opacity:.92;background:rgba(255,255,255,.65)}
.note{position:absolute;left:70px;top:312px;font-family:'Baloo 2';font-weight:700;font-size:44px;color:#d1243a;transform:rotate(-5deg);z-index:6;text-shadow:0 2px 0 #fff}
.sol{position:absolute;left:54px;top:978px;width:972px;font-weight:700;font-size:43px;line-height:1.22}
.sol span{color:#1a7a4c}
.cvr{position:absolute;border-radius:14px;overflow:hidden;border:3px solid #fff;box-shadow:0 16px 36px rgba(60,40,10,.45)}
.cvr img{width:100%;height:100%;display:block}
.pr{position:absolute;right:54px;top:1160px;background:#111;color:#fff;border-radius:22px;padding:10px 30px;font-weight:700;font-size:64px;line-height:1.1;display:flex;align-items:baseline;gap:12px;box-shadow:0 12px 26px rgba(60,40,10,.4)}
.pr b{color:#ffd75a}.pr small{font-size:26px;font-weight:600;color:#ccc}
.free{position:absolute;left:290px;top:1215px;font-weight:700;font-size:30px;line-height:1.25;color:#333}
.free i{font-style:normal;background:#d1243a;color:#fff;border-radius:8px;padding:0 10px;margin-right:6px}
.cta{position:absolute;left:54px;top:1290px;font-weight:700;font-size:28px;color:#111}
`;

const body = `
<div class="h1">Naukri ke liye<br>paise maange?</div>
<div class="h2">Ruko.<small>Ye dekho 👇</small></div>

<div class="doc">
  <div class="lh">ABC GLOBAL SERVICES PVT. LTD.<small>OFFER LETTER · (udaharan / example)</small></div>
  <div class="t">Dear Candidate,<br>Congratulations! Aap <b>Data Entry Executive</b> ke liye select hue hain. Salary <b>₹35,000/month</b>.<br>Joining confirm karne ke liye:</div>
  <div class="fee"><div><span>Registration fee</span><span>₹1,500</span></div><div><span>Security deposit</span><span>₹3,000</span></div><div><span>Training fee</span><span>₹2,000</span></div></div>
  <div class="t" style="margin-top:12px;font-size:20px;color:#666">Payment UPI: 98XXXXXX10</div>
  <div class="circ"></div><div class="stamp">SAAVDHAAN!</div>
</div>

<div class="sol">Asli company aam taur par<br>naukri ke liye paise nahi maangti. <span>Pehchaan book mein.</span></div>

<div class="cvr" style="left:54px;top:1175px;width:105px;height:157px;transform:rotate(-4deg);z-index:3"><img src="${cv('interview')}"></div>
<div class="cvr" style="left:128px;top:1190px;width:85px;height:142px;transform:rotate(3deg)"><img src="${cv('bachche')}"></div>
<div class="cvr" style="left:190px;top:1195px;width:85px;height:142px;transform:rotate(7deg)"><img src="${cv('parents')}"></div>
<div class="free"><i>+</i>2 Books FREE<br><span style="font-weight:600;font-size:24px;color:#555">Interview ke 10 lessons</span></div>
<div class="pr"><b>₹99</b><small>ek baar ka</small></div>
`;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const f = `${O}/post-F.html`;
  fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
  await page.goto('file://' + f);
  await page.waitForTimeout(600);
  await page.screenshot({ path: `${O}/post-F-1080x1350.png` });
  await browser.close();
})();
