// Listing cover 1280x720. Uses real photos from photos/{interview,kids,parents}.jpg when present.
const fs=require('fs'),path=require('path');
const R=path.join(__dirname,'..');
const ph=(n)=>fs.existsSync(`${R}/photos/${n}.jpg`)?`file://${R}/photos/${n}.jpg`:null;
const html=`<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:PF;font-weight:700;src:url('file://${R}/fonts/playfair-display-latin-700-normal.woff2')}
@font-face{font-family:PP;font-weight:600;src:url('file://${R}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:PP;font-weight:700;src:url('file://${R}/fonts/poppins-latin-700-normal.woff2')}
body{margin:0;width:1280px;height:720px;background:#0e1a33;position:relative;overflow:hidden;color:#fff;font-family:PP}
.ph{position:absolute;top:0;height:720px;width:300px;background-size:cover;background-position:center}
.ph:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,26,51,0) 40%,rgba(14,26,51,.92))}
.ph span{position:absolute;left:18px;bottom:24px;z-index:2;font-weight:700;font-size:26px;line-height:1.15}
.ph span b{display:block;font-size:15px;letter-spacing:3px;color:#f0c36a;margin-bottom:4px}
.l{position:absolute;left:60px;top:70px;width:620px;z-index:3}
.k{display:inline-block;background:#e63946;font-weight:700;font-size:22px;letter-spacing:2px;padding:8px 20px;border-radius:8px}
.t{font-family:PF;font-weight:700;font-size:112px;line-height:1;margin-top:22px}.t em{color:#f0c36a}
.h{font-size:44px;font-weight:700;line-height:1.25;margin-top:20px}.h u{text-decoration:none;color:#f0c36a}
.p{font-size:24px;margin-top:18px;color:#d5dded}
.pr{position:absolute;left:60px;bottom:48px;z-index:3;display:flex;gap:18px;align-items:center}
.pr .a{background:#f0c36a;color:#0e1a33;font-weight:700;font-size:44px;padding:8px 30px;border-radius:14px}
.pr .b{font-size:22px;color:#d5dded}.pr .b s{opacity:.6}
</style></head><body>
<div class="l"><span class="k">3 BOOKS · 1 PRICE</span><div class="t">English<br><em>Bolo</em></div>
<div class="h">Interview ho ya school,<br><u>ab English mein jhijhak nahi.</u></div>
<div class="p">Bachche · Interview · Maa-Baap — 30 paath, Hindi + English</div></div>
<div class="pr"><div class="a">₹99</div><div class="b">Teeno kitaabein ek saath<br>PDF · Mobile par padho</div></div>
${[['interview','INTERVIEW','Interview<br>Ready'],['kids','BACCHE','School mein<br>Confidence'],['parents','MAA-BAAP','Bachche ko<br>Sikhao']].map(([n,a,b],i)=>{const u=ph(n);return `<div class="ph" style="left:${700+i*194}px;width:${i==2?386:300}px;${u?`background-image:url('${u}')`:'background:#243b66'};transform:skewX(-6deg);margin-left:${i?0:0}px;border-left:4px solid #0e1a33;"><span style="transform:skewX(6deg)"><b>${a}</b>${b}</span></div>`}).join('')}
</body></html>`;
fs.writeFileSync(`${R}/out/cover2.html`,html);
(async()=>{const {chromium}=require('playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto(`file://${R}/out/cover2.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:`${R}/out/cover2-1280x720.png`});await b.close();console.log('ok');})();
