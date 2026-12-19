// Gallery images (1280x720) for the Superprofile listing: real book pages shown on a dark background.
// Usage: NODE_PATH=$(npm root -g) node src/gallery.js   (run build.js --png first)
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const R = path.join(__dirname, '..');
const O = R + '/out';
const pg = (book, n) => `file://${O}/png-${book}-pdf/p${String(n).padStart(2, '0')}.png`;
const cv = (b) => `file://${O}/cov-${b}.png`;

const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
*{box-sizing:border-box}
body{margin:0;width:1280px;height:720px;background:radial-gradient(circle at 75% 30%,#27447a,#0b1630 70%);position:relative;overflow:hidden;color:#fff;font-family:PP}
.tag{position:absolute;left:56px;top:56px;font-weight:700;font-size:21px;letter-spacing:1.5px;padding:8px 18px;border-radius:8px;background:var(--c)}
.h{position:absolute;left:56px;top:130px;width:500px;font-family:PF;font-weight:700;font-size:50px;line-height:1.2}
.h u{text-decoration:none;color:#f0c36a}
.ul{position:absolute;left:56px;top:380px;width:500px;font-size:25px;font-weight:600;line-height:1.55}
.ul b{color:#f0c36a;margin-right:10px}
.foot{position:absolute;left:56px;bottom:44px;font-size:20px;color:#d9e1f1;font-weight:600}
.page{position:absolute;top:50px;height:620px;width:349px;border-radius:18px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.55);border:3px solid rgba(255,255,255,.92);background:#fff}
.page img{width:100%;height:100%;display:block}
`;

const two = (book, a, b) => `
 <div class="page" style="left:545px;transform:rotate(-1.5deg)"><img src="${pg(book, a)}"></div>
 <div class="page" style="left:895px;top:70px;transform:rotate(1.5deg)"><img src="${pg(book, b)}"></div>`;

const slides = {
  1: `<div class="tag" style="--c:#2f5fd0">📘 INTERVIEW KE SAWAL-JAWAB</div>
      <div class="h">Har sawal ka<br><u>ready jawab.</u></div>
      <div class="ul"><div><b>✔</b>English jawab</div><div><b>✔</b>Hindi matlab saath mein</div><div><b>✔</b>Hindi mein bolne ka tareeka</div></div>
      <div class="foot">Andar ke asli pages</div>` + two('interview', 4, 5),
  2: `<div class="tag" style="--c:#e07a1f">🎁 FREE: BACHCHON KI BOOK</div>
      <div class="h">Class mein<br><u>bolne ki himmat.</u></div>
      <div class="ul"><div><b>✔</b>Tasveer wale scene</div><div><b>✔</b>Chhote, aasan sentences</div><div><b>✔</b>Hindi matlab aur bolne ka tareeka</div></div>
      <div class="foot">Andar ke asli pages</div>` + two('bachche', 4, 5),
  3: `<div class="tag" style="--c:#1f8a5b">🎁 FREE: MAA-BAAP KI BOOK</div>
      <div class="h">English nahi aati?<br><u>Phir bhi madad karein.</u></div>
      <div class="ul"><div><b>✔</b>Homework ke sentences</div><div><b>✔</b>Hindi mein bolne ka tareeka</div><div><b>✔</b>Roz ka chhota practice</div></div>
      <div class="foot">Andar ke asli pages</div>` + two('parents', 4, 5),
  4: `<div class="tag" style="--c:#c8962e;color:#0b1630">📦 ₹99 MEIN SAB KUCH</div>
      <div class="h">3 books,<br><u>3 PDF.</u></div>
      <div class="ul"><div><b>✔</b>Interview ke Sawal-Jawab</div><div><b>✔</b>Bachchon ki Book <span style="color:#f0c36a">(FREE)</span></div><div><b>✔</b>Maa-Baap ki Book <span style="color:#f0c36a">(FREE)</span></div></div>
      <div class="foot">30 lessons · Hindi + English · Mobile par padho</div>
      <div class="page" style="left:540px;top:70px;width:200px;height:355px;transform:rotate(-4deg)"><img src="${cv('interview')}"></div>
      <div class="page" style="left:775px;top:110px;width:240px;height:427px;z-index:3"><img src="${cv('bachche')}"></div>
      <div class="page" style="left:1020px;top:70px;width:200px;height:355px;transform:rotate(4deg)"><img src="${cv('parents')}"></div>`,
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  for (const [k, body] of Object.entries(slides)) {
    const f = `${O}/gallery-${k}.html`;
    fs.writeFileSync(f, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body>${body}</body></html>`);
    await page.goto('file://' + f);
    await page.waitForTimeout(400);
    await page.screenshot({ path: `${O}/gallery-${k}-1280x720.png` });
    console.log('gallery', k, 'ok');
  }
  await browser.close();
})();
