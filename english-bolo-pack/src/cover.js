// Listing cover variants (1280x720) with real page mockups.
const fs = require('fs');
const path = require('path');
const R = path.join(__dirname, '..');
const O = R + '/out';
const V = {
  A: { tag: '3 BOOKS · 1 PRICE', h: 'Interview ho ya school,<br><u>ab English mein jhijhak nahi.</u>', p: 'Bachche · Interview · Maa-Baap — 30 paath, Hindi + English' },
  B: { tag: 'ROZ 1 PAATH', h: 'English bolna seekho,<br><u>roz sirf 1 paath se.</u>', p: 'Teeno kitaabein ek saath — PDF, mobile par padho' },
  C: { tag: 'INTERVIEW READY', h: '"Tell me about yourself" ka<br><u>jawab ab ready.</u>', p: '+ Bachchon aur Maa-Baap ke liye bhi — 3 books, ek price' },
};
const css = `
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
body{margin:0;width:1280px;height:720px;background:radial-gradient(circle at 75% 40%,#27447a,#0e1a33 65%);position:relative;overflow:hidden;color:#fff;font-family:PP}
.l{position:absolute;left:56px;top:56px;width:610px;z-index:3}
.k{display:inline-block;background:#e63946;font-weight:700;font-size:22px;letter-spacing:2px;padding:8px 20px;border-radius:8px}
.t{font-family:PF;font-weight:700;font-size:88px;line-height:1;margin-top:24px}.t em{color:#f0c36a}
.h{font-size:42px;font-weight:700;line-height:1.28;margin-top:22px}.h u{text-decoration:none;color:#f0c36a}
.p{font-size:22px;margin-top:20px;color:#d5dded;line-height:1.5}
.pr{position:absolute;left:56px;bottom:44px;z-index:3;display:flex;gap:20px;align-items:center}
.pr .a{background:#f0c36a;color:#0e1a33;font-weight:700;font-size:46px;padding:8px 32px;border-radius:14px}
.pr .b{font-size:20px;color:#d5dded;line-height:1.4}
.ph{position:absolute;width:250px;height:444px;border-radius:26px;border:6px solid #0a1224;overflow:hidden;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.lb{position:absolute;z-index:5;background:#f0c36a;color:#0e1a33;font-weight:700;font-size:17px;padding:6px 14px;border-radius:99px;letter-spacing:1px}
`;
const items = [['bachche', 'BACCHE', 690, 150, -7], ['interview', 'INTERVIEW', 840, 70, 0], ['parents', 'MAA-BAAP', 985, 150, 7]];
(async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 2 });
  for (const [k] of items) {
    await p.goto(`file://${O}/book-${k}-pdf.html`);
    await p.evaluate(() => document.fonts.ready);
    const e = await p.$$('.page');
    await e[3].screenshot({ path: `${O}/mock-${k}.png` });
  }
  const q = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const [id, v] of Object.entries(V)) {
    const phs = items.map(([k, l, x, y, r], i) => {
      const yy = y + (i === 1 ? 60 : 0);
      return `<div class="ph" style="left:${x}px;top:${yy}px;transform:rotate(${r}deg);z-index:${i === 1 ? 4 : 2}"><img src="file://${O}/mock-${k}.png"></div><div class="lb" style="left:${x + 40}px;top:${yy + 470}px">${l}</div>`;
    }).join('');
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="l"><span class="k">${v.tag}</span><div class="t">English <em>Bolo</em></div><div class="h">${v.h}</div><div class="p">${v.p}</div></div><div class="pr"><div class="a">₹99</div><div class="b">Teeno kitaabein ek saath<br>PDF · Mobile par padho</div></div>${phs}</body></html>`;
    fs.writeFileSync(`${O}/cover-${id}.html`, html);
    await q.goto(`file://${O}/cover-${id}.html`);
    await q.evaluate(() => document.fonts.ready);
    await q.waitForTimeout(400);
    await q.screenshot({ path: `${O}/cover-${id}-1280x720.png` });
  }
  await b.close();
  console.log('ok');
})();
