// Confident English Kit: 3 separate books (Kids / Interview / Parents), each in PDF and Audio edition.
// Usage: node src/build.js [--book=bachche|interview|parents|all] [--edition=pdf|audio|both] [--png]
const fs = require('fs');
const path = require('path');
const { scene } = require('./characters');

const ROOT = path.join(__dirname, '..');
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const [k, v] = a.replace(/^--/, '').split('='); return [k, v ?? true]; }));
const OUT = path.join(ROOT, 'out');

const BOOKS = {
  bachche: {
    file: 'Kids', en: 'KIDS EDITION', hi: 'बच्चों के लिए',
    dark: '#1b3558', accent: '#d9711f', gold: '#f0c36a', soft: '#fbefe0',
    tagline: 'क्लास में English बोलने की हिम्मत, रोज़ एक पाठ से।',
    who: 'स्कूल जाने वाले बच्चे · कक्षा 2 से 8',
    cover: { bg: 'classroom', chars: [{ who: 'chintu', x: 105, mood: 'open', wave: true }, { who: 'priya', x: 245, mood: 'smile', flip: true }], bubbles: [{ text: 'Good morning, Teacher!', x: 40, y: 8, w: 170, tail: 'left' }] },
    last: 'रोज़ आईने के सामने और परिवार के सामने बोलिए। हर दिन थोड़ा-सा, पर रोज़।',
    step5: ['माँ-बाप साथ बैठें', 'बच्चा बोले, माँ-बाप सुनें और हौसला बढ़ाएँ। ग़लती पर डाँटें नहीं।'],
  },
  interview: {
    file: 'Interview', en: 'INTERVIEW EDITION', hi: 'इंटरव्यू के लिए',
    dark: '#14213d', accent: '#a97c1f', gold: '#e3bd62', soft: '#f6efdd',
    tagline: 'इंटरव्यू के कमरे में बोलने का आत्मविश्वास, रोज़ एक पाठ से।',
    who: 'फ्रेशर · नौकरी ढूँढने वाले · बारहवीं और ग्रेजुएशन के बाद',
    cover: { bg: 'office', chars: [{ who: 'sharma', x: 105, mood: 'smile' }, { who: 'rohan', x: 245, mood: 'proud', flip: true }], bubbles: [{ text: 'Tell me about yourself.', x: 40, y: 8, w: 170, tail: 'left' }] },
    last: 'असली इंटरव्यू से पहले किसी दोस्त के साथ मॉक इंटरव्यू ज़रूर कीजिए।',
    step5: ['आईने के सामने बोलिए', 'जवाब को अपने शब्दों में बदलिए। रटिए मत, मतलब याद रखिए।'],
  },
  parents: {
    file: 'Parents', en: 'PARENTS EDITION', hi: 'माँ-बाप के लिए',
    dark: '#1c4a3c', accent: '#27805e', gold: '#e8c56e', soft: '#e7f2ec',
    tagline: 'बच्चे के साथ घर पर English बोलना, बिना किसी ट्यूशन के।',
    who: 'वे माँ-बाप जो बच्चे की पढ़ाई में मदद करना चाहते हैं',
    cover: { bg: 'home', chars: [{ who: 'sunita', x: 80, mood: 'smile' }, { who: 'chintu', x: 170, mood: 'open', wave: true }, { who: 'ramesh', x: 262, mood: 'smile', flip: true }], bubbles: [{ text: 'Let us speak English!', x: 60, y: 8, w: 200, tail: 'left' }] },
    last: 'रोज़ 10 मिनट बच्चे के साथ बोलिए। छोटी शुरुआत ही असली शुरुआत है।',
    step5: ['बच्चे के साथ सीखिए', 'आप और बच्चा साथ सीखेंगे, तो डर भी दोनों का साथ ही जाएगा।'],
  },
};

let AUDIO = {};
try { AUDIO = JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'audio-links.json'), 'utf8')); } catch (e) { /* none yet */ }

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const pad = (n) => String(n).padStart(2, '0');

// ---- load lessons ----
let ALLL = [];
for (const f of fs.readdirSync(path.join(ROOT, 'content', 'lessons')).sort()) {
  const full = path.join(ROOT, 'content', 'lessons', f);
  if (f.endsWith('.json')) ALLL.push(JSON.parse(fs.readFileSync(full, 'utf8')));
  else if (f.endsWith('.js')) ALLL.push(...require(full));
}
for (const l of ALLL) if (l.s) l.sentences = l.s.map(([en, hi, say]) => ({ en, hi, say }));
ALLL.sort((a, b) => a.id - b.id);
// local numbering inside each book
for (const k of Object.keys(BOOKS)) ALLL.filter((l) => l.section === k).forEach((l, i) => { l.no = i + 1; });

const R = (f) => `file://${ROOT}/fonts/${f}`;
const fontCss = `
@font-face{font-family:'Noto Deva';font-weight:400;src:url('${R('noto-sans-devanagari-devanagari-400-normal.woff2')}')}
@font-face{font-family:'Noto Deva';font-weight:600;src:url('${R('noto-sans-devanagari-devanagari-600-normal.woff2')}')}
@font-face{font-family:'Noto Deva';font-weight:700;src:url('${R('noto-sans-devanagari-devanagari-700-normal.woff2')}')}
@font-face{font-family:'Noto Serif Deva';font-weight:600;src:url('${R('noto-serif-devanagari-devanagari-600-normal.woff2')}')}
@font-face{font-family:'Noto Serif Deva';font-weight:700;src:url('${R('noto-serif-devanagari-devanagari-700-normal.woff2')}')}
@font-face{font-family:'Playfair';font-weight:600;src:url('${R('playfair-display-latin-600-normal.woff2')}')}
@font-face{font-family:'Playfair';font-weight:700;src:url('${R('playfair-display-latin-700-normal.woff2')}')}
@font-face{font-family:'Baloo 2';font-weight:600;unicode-range:U+0900-097F,U+200C-200D,U+20B9,U+25CC;src:url('${R('baloo-2-devanagari-600-normal.woff2')}')}
@font-face{font-family:'Baloo 2';font-weight:700;unicode-range:U+0900-097F,U+200C-200D,U+20B9,U+25CC;src:url('${R('baloo-2-devanagari-700-normal.woff2')}')}
@font-face{font-family:'Baloo 2';font-weight:600;unicode-range:U+0000-00FF,U+2000-206F,U+20AC;src:url('${R('baloo-2-latin-600-normal.woff2')}')}
@font-face{font-family:'Baloo 2';font-weight:700;unicode-range:U+0000-00FF,U+2000-206F,U+20AC;src:url('${R('baloo-2-latin-700-normal.woff2')}')}
@font-face{font-family:'Poppins';font-weight:400;src:url('${R('poppins-latin-400-normal.woff2')}')}
@font-face{font-family:'Poppins';font-weight:600;src:url('${R('poppins-latin-600-normal.woff2')}')}
@font-face{font-family:'Poppins';font-weight:700;src:url('${R('poppins-latin-700-normal.woff2')}')}
`;

const css = `
${fontCss}
@page{size:360px 640px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:360px;background:#fff}
body{font-family:'Noto Deva','Poppins',sans-serif;font-size:15px;color:#1d2433;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:360px;height:640px;overflow:hidden;position:relative;page-break-after:always;break-after:page;background:#fcfaf5}
.hd{position:absolute;left:22px;right:22px;top:16px;display:flex;justify-content:space-between;align-items:center;font-family:'Poppins';font-size:8.5px;letter-spacing:1.6px;font-weight:600;color:var(--a);border-bottom:1px solid #e4dccb;padding-bottom:9px;height:24px}
.ft{position:absolute;left:0;right:0;bottom:14px;text-align:center;font-family:'Playfair';font-size:11px;color:#9a917e}
.inner{padding:52px 22px 44px}
.pn{font-family:'Playfair',serif;font-weight:700;font-size:64px;line-height:1;color:var(--a);opacity:.9}
h1{font-family:'Noto Serif Deva','Playfair',serif;font-weight:700;font-size:27px;line-height:1.3;margin-top:2px;color:var(--d)}
.en-title{font-family:'Playfair',serif;font-style:italic;font-weight:600;font-size:15px;color:#6a6454;margin-top:2px}
.scene{margin:14px 0 0;border-radius:16px;overflow:hidden;border:1px solid #e4dccb;box-shadow:0 6px 16px rgba(40,30,10,.08)}
.scene svg{display:block;width:100%;height:auto}
.intro{margin-top:16px;font-size:15px;line-height:1.75;color:#3a4254;padding-left:12px;border-left:3px solid var(--a)}
.lab{font-family:'Poppins';font-size:9px;font-weight:600;letter-spacing:1.6px;color:var(--a);text-transform:uppercase;margin-bottom:6px}
.h2{font-family:'Noto Serif Deva','Playfair',serif;font-weight:700;font-size:19px;margin:0 0 6px;color:var(--d)}
.sent{display:flex;gap:12px;padding:10px 0;border-bottom:1px solid #e9e2d2}
.num{flex:0 0 26px;font-family:'Playfair',serif;font-weight:700;font-size:17px;color:var(--a);padding-top:2px}
.en{font-family:'Poppins',sans-serif;font-weight:600;font-size:18px;line-height:1.3;color:var(--d)}
.hi{font-size:14px;line-height:1.45;margin-top:2px;color:#566078}
.say{font-size:13.5px;line-height:1.45;margin-top:3px;color:var(--a);font-weight:600}
.say i{font-style:normal;font-family:'Poppins';font-size:8px;letter-spacing:1.2px;font-weight:700;opacity:.75;margin-right:5px;vertical-align:1px}
.practice{background:#fff;border:1px solid #e4dccb;border-radius:12px;padding:10px 14px;margin:6px 0 12px}
.practice li{margin:0 0 6px 18px;font-size:14.5px;line-height:1.5;color:#2f3748}
.practice li::marker{color:var(--a)}
.tip{background:var(--s);border-radius:12px;padding:10px 14px;font-size:14px;line-height:1.55;margin-bottom:12px;color:#2f3748}
.recap{border-top:2px solid var(--a);padding-top:8px;margin-bottom:14px;font-size:14px;line-height:1.6;color:#2f3748}
.listen{display:flex;align-items:center;justify-content:center;gap:12px;text-decoration:none;background:var(--d);color:#fff;border-radius:99px;padding:11px 18px;margin-bottom:12px}
.listen .pl{width:30px;height:30px;border-radius:50%;background:var(--g);display:flex;align-items:center;justify-content:center}
.listen b{display:block;font-family:'Noto Serif Deva',serif;font-size:17px;line-height:1.2}
.listen small{display:block;font-size:11px;opacity:.8;margin-top:1px}
.done{border:1.5px dashed var(--a);border-radius:12px;padding:9px;text-align:center;font-weight:600;font-size:14px;color:var(--a)}
.irow{display:flex;align-items:center;gap:12px;padding:4px 0;border-bottom:1px solid #e9e2d2;font-size:15px}
.in{flex:0 0 28px;font-family:'Playfair';font-weight:700;font-size:18px;color:var(--a)}
.it{flex:1;font-family:'Noto Serif Deva',serif;font-weight:600;color:var(--d)}.ip{font-family:'Playfair';color:#9a917e;font-size:13px}
.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:6px}
.cell{border:1.5px solid var(--a);border-radius:10px;text-align:center;font-family:'Playfair';font-weight:700;font-size:15px;padding:6px 0;color:var(--a);background:#fff}
.step{display:flex;gap:14px;padding:7px 0;border-bottom:1px solid #e9e2d2}
.step .num{font-size:24px;flex:0 0 28px;line-height:1}
.step b{display:block;font-family:'Noto Serif Deva',serif;font-size:16.5px;color:var(--d)}
.step span{display:block;font-size:14px;line-height:1.5;color:#566078;margin-top:2px}
.cover{background:var(--d);color:#fff}
.cover .glow{position:absolute;inset:0;background:radial-gradient(circle at 80% 8%,rgba(255,255,255,.14),transparent 55%)}
.cover .brand{font-family:'Poppins';font-size:10px;letter-spacing:3px;font-weight:600;color:var(--g)}
.cover .big{font-family:'Playfair',serif;font-weight:700;font-size:46px;line-height:1.05;margin-top:12px}
.cover .big em{font-style:italic;color:var(--g)}
.cover .sub{font-family:'Noto Serif Deva',serif;font-weight:700;font-size:21px;margin-top:10px;color:#fff}
.cover .tag{display:inline-block;margin-top:14px;font-family:'Poppins';font-size:9px;letter-spacing:2px;font-weight:700;color:var(--d);background:var(--g);padding:5px 12px;border-radius:99px}
.cover .scenebox{margin-top:20px;border-radius:18px;overflow:hidden;border:2px solid rgba(255,255,255,.25)}
.cover .scenebox svg{display:block;width:100%;height:auto}
.cover p{font-size:14px;line-height:1.6;margin-top:16px;color:rgba(255,255,255,.88)}
.cover .note{position:absolute;left:22px;right:22px;bottom:18px;font-size:10.5px;line-height:1.5;color:rgba(255,255,255,.55)}
`;

function head(B, right) { return `<div class="hd"><span>CONFIDENT ENGLISH KIT · ${B.en}</span><span>${right}</span></div>`; }
const ft = (n) => `<div class="ft">${n}</div>`;
const vars = (B) => `--a:${B.accent};--d:${B.dark};--g:${B.gold};--s:${B.soft}`;

function makeCtx(key, edition) {
  const B = BOOKS[key];
  const L = ALLL.filter((l) => l.section === key);
  const startPage = {};
  const E = edition;

  const sentenceHtml = (s, i) => `<div class="sent"><div class="num">${pad(i + 1)}</div><div><div class="en">${esc(s.en)}</div><div class="hi">${esc(s.hi)}</div><div class="say"><i>बोलिए</i>${esc(s.say)}</div></div></div>`;

  const listenBlock = (l) => {
    if (E !== 'audio') return '';
    const ready = (AUDIO[key] || {})[String(l.no)];
    const link = ready || `https://example.com/${key}-${l.no}`;
    return `<a class="listen" href="${esc(link)}"><span class="pl"><svg width="12" height="14" viewBox="0 0 12 14"><path d="M1 1 L11 7 L1 13Z" fill="${B.dark}"/></svg></span><span><b>सुनिए · Listen</b><small>${ready ? 'बटन दबाइए, सुनिए और दोहराइए' : 'ऑडियो लिंक बाद में जोड़ा जाएगा'}</small></span></a>`;
  };

  const blocksOf = (l) => {
    const bl = [];
    l.sentences.forEach((s, i) => bl.push({ kind: 'sent', n: i + 1, html: sentenceHtml(s, i) }));
    bl.push({ kind: 'h2', html: '<div class="h2" style="margin-top:14px">अभ्यास</div>' });
    bl.push({ kind: 'blk', html: `<ul class="practice">${l.practice.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>` });
    if (l.tip_hi) bl.push({ kind: 'blk', html: `<div class="tip"><div class="lab">ध्यान दें</div>${esc(l.tip_hi)}</div>` });
    bl.push({ kind: 'blk', html: `<div class="recap"><div class="lab">आज के 3 वाक्य</div>${l.sentences.slice(0, 3).map((s) => esc(s.en)).join(' · ')}</div>` });
    const lb = listenBlock(l);
    if (lb) bl.push({ kind: 'blk', html: lb });
    bl.push({ kind: 'blk', html: '<div class="done">आज का पाठ पूरा हुआ · यहाँ ✓ लगाइए</div>' });
    return bl;
  };

  const AVAIL = 640 - 52 - 44;
  const pack = (blocks, h, headH) => {
    const pages = []; let cur = [], used = 0;
    const flush = () => { if (cur.length) pages.push(cur); cur = []; used = 0; };
    blocks.forEach((b, i) => {
      const first = b.kind === 'sent' && !cur.some((x) => x.kind === 'sent');
      const keep = b.kind === 'h2' ? h[i + 1] || 0 : 0;
      if (used + (first ? headH : 0) + h[i] + keep > AVAIL && cur.length) flush();
      const first2 = b.kind === 'sent' && !cur.some((x) => x.kind === 'sent');
      cur.push(b); used += (first2 ? headH : 0) + h[i];
    });
    flush();
    return pages;
  };

  const introPage = (l, n) => `<section class="page" style="${vars(B)}">${head(B, `पाठ ${l.no} / ${L.length}`)}<div class="inner">
    <div class="pn">${pad(l.no)}</div>
    <h1>${esc(l.title_hi)}</h1><div class="en-title">${esc(l.title_en)}</div>
    <div class="scene">${scene(l.scene)}</div>
    <div class="intro">${esc(l.intro_hi)}</div>
  </div>${ft(n)}</section>`;

  const lessonPages = (l, n) => {
    let out = introPage(l, n);
    l.packed.forEach((pg, k) => {
      const nums = pg.filter((b) => b.kind === 'sent').map((b) => b.n);
      const hd = nums.length ? `<div class="h2">आज के वाक्य <span style="font-family:Playfair;font-size:14px;color:${B.accent}">${pad(nums[0])}–${pad(nums[nums.length - 1])}</span></div>` : '';
      out += `<section class="page" style="${vars(B)}">${head(B, `पाठ ${l.no} · ${esc(l.title_hi)}`)}<div class="inner">${hd}${pg.map((b) => b.html).join('')}</div>${ft(n + 1 + k)}</section>`;
    });
    return out;
  };

  const cover = () => `<section class="page cover" style="${vars(B)}"><div class="glow"></div><div class="inner" style="padding-top:34px;position:relative">
    <div class="brand">CONFIDENT ENGLISH KIT${E === 'audio' ? ' · AUDIO' : ''}</div>
    <div class="big">Confident<br><em>English Kit</em></div>
    <div class="sub">${B.hi}</div>
    <span class="tag">${B.en}${E === 'audio' ? ' + AUDIO' : ''}</span>
    <div class="scenebox">${scene(B.cover)}</div>
    <p>${B.tagline}<br><span style="color:${B.gold};font-size:12.5px">${L.length} पाठ · हिंदी + English · बेसिक से आगे तक</span></p>
  </div><div class="note">${B.who}<br>यह किताब सिर्फ़ ख़रीदार के परिवार के लिए है। इसे आगे बेचना या शेयर करना मना है।</div></section>`;

  const howTo = () => {
    const steps = [
      ['रोज़ एक पाठ', 'हर दिन सिर्फ़ एक पाठ। 15–20 मिनट काफ़ी हैं।'],
      ['पहले देखिए', 'तस्वीर देखिए और हिंदी में सार पढ़िए।'],
      ['फिर बोलिए', 'हर वाक्य ज़ोर से 3 बार बोलिए। "बोलिए" वाली लाइन से उच्चारण समझिए।'],
      ['अभ्यास कीजिए', 'पाठ के आख़िर में अभ्यास ज़रूर कीजिए। असली सीख वहीं होती है।'],
      B.step5,
    ];
    return `<section class="page" style="${vars(B)}">${head(B, 'शुरू करने से पहले')}<div class="inner">
      <div class="lab">HOW TO USE</div><h1 style="font-size:25px">इस किताब का इस्तेमाल</h1>
      <div style="margin-top:4px">${steps.map(([t, d], i) => `<div class="step"><div class="num">${i + 1}</div><div><b>${t}</b><span>${d}</span></div></div>`).join('')}</div>
      ${E === 'audio' ? `<div class="tip" style="margin-top:8px;padding:7px 12px"><div class="lab">ऑडियो</div>हर पाठ के आख़िर में "सुनिए" बटन है। उसे दबाइए, आवाज़ सुनिए और दोहराइए।</div>` : ''}
    </div>${ft(2)}</section>`;
  };

  const indexPage = () => `<section class="page" style="${vars(B)}">${head(B, 'विषय-सूची')}<div class="inner">
    <div class="lab">CONTENTS</div><h1 style="font-size:25px;margin-bottom:6px">विषय-सूची</h1>
    ${L.map((l) => `<div class="irow"><span class="in">${pad(l.no)}</span><span class="it">${esc(l.title_hi)}</span><span class="ip">${startPage[l.id]}</span></div>`).join('')}
    <div class="lab" style="margin-top:14px">${L.length} DAY TRACKER</div>
    <div class="grid">${L.map((l) => `<div class="cell">${l.no}</div>`).join('')}</div>
    <div style="font-size:12px;color:#7b7462;margin-top:8px">हर पाठ पूरा होने पर नंबर पर ✓ लगाइए।</div>
  </div>${ft(3)}</section>`;

  const closing = () => `<section class="page cover" style="${vars(B)}"><div class="glow"></div><div class="inner" style="padding-top:150px;text-align:center;position:relative">
    <div class="brand">CONFIDENT ENGLISH KIT · ${B.en}</div>
    <div class="big" style="font-size:38px;margin-top:18px">शाबाश<em>!</em></div>
    <p style="font-size:16px;margin-top:18px">आपने ${L.length} पाठ पूरे किए।<br>${B.last}</p>
    <p style="font-size:12px;color:rgba(255,255,255,.6);margin-top:30px">यह किताब सीखने में मदद करती है। नतीजे आपकी रोज़ की प्रैक्टिस पर निर्भर करते हैं।</p>
  </div></section>`;

  return { B, L, startPage, blocksOf, pack, lessonPages, cover, howTo, indexPage, closing };
}

(async () => {
  const { chromium } = require('playwright');
  fs.mkdirSync(OUT, { recursive: true });
  const keys = !args.book || args.book === 'all' ? Object.keys(BOOKS) : [args.book];
  const editions = !args.edition || args.edition === 'both' ? ['pdf', 'audio'] : [args.edition];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 360, height: 640 }, deviceScaleFactor: args.png ? 2 : 1 });
  const measurePath = path.join(OUT, 'measure.html');
  fs.writeFileSync(measurePath, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="inner" id="m" style="--a:#000;--d:#000;--g:#000;--s:#eee"></div></body></html>`);

  for (const key of keys) for (const edition of editions) {
    const C = makeCtx(key, edition);
    await page.goto('file://' + measurePath);
    for (const l of C.L) {
      const blocks = C.blocksOf(l);
      const hs = await page.evaluate(async (htmls) => {
        const m = document.getElementById('m');
        m.innerHTML = htmls.map((h) => `<div class="blk">${h}</div>`).join('');
        await document.fonts.ready; await new Promise((r) => setTimeout(r, 60)); await document.fonts.ready;
        return [...m.children].map((el) => {
          const r = el.getBoundingClientRect();
          const cs = getComputedStyle(el.firstElementChild);
          return r.height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom);
        });
      }, blocks.map((b) => b.html));
      l.packed = C.pack(blocks, hs, 36);
    }
    { let n = 4; for (const l of C.L) { C.startPage[l.id] = n; n += 1 + l.packed.length; } }
    let pages = C.cover() + C.howTo() + C.indexPage();
    for (const l of C.L) pages += C.lessonPages(l, C.startPage[l.id]);
    pages += C.closing();
    const html = `<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><title>Confident English Kit - ${C.B.en}</title><style>${css}</style></head><body>${pages}</body></html>`;
    const htmlPath = path.join(OUT, `book-${key}-${edition}.html`);
    fs.writeFileSync(htmlPath, html);
    await page.goto('file://' + htmlPath);
    await page.evaluate(() => document.fonts.ready);
    const problems = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
      const inner = p.querySelector('.inner');
      return inner && inner.scrollHeight > 640 ? `page ${i + 1}: ${inner.scrollHeight}px` : null;
    }).filter(Boolean));
    const count = await page.evaluate(() => document.querySelectorAll('.page').length);
    console.log(key, edition, count, 'pages', problems.length ? 'OVERFLOW ' + problems.join(', ') : 'ok');
    if (args.png) {
      const dir = path.join(OUT, `png-${key}-${edition}`); fs.mkdirSync(dir, { recursive: true });
      const els = await page.$$('.page');
      for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(dir, `p${pad(i + 1)}.png`) });
    }
    await page.pdf({ path: path.join(OUT, `Confident-English-Kit-${C.B.file}-${edition === 'audio' ? 'Audio' : 'PDF'}.pdf`), width: '360px', height: '640px', printBackground: true });
  }
  await browser.close();
})();
