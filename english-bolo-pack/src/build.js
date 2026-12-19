// English Bolo Pack builder: lessons JSON -> HTML -> PDF (+ PNG previews)
// Usage: node src/build.js [--edition=pdf|audio] [--only=1,2] [--png]
const fs = require('fs');
const path = require('path');
const { scene } = require('./characters');

const ROOT = path.join(__dirname, '..');
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const [k, v] = a.replace(/^--/, '').split('='); return [k, v ?? true]; }));
const EDITION = args.edition === 'audio' ? 'audio' : 'pdf';
const ONLY = args.only ? String(args.only).split(',').map(Number) : null;

const SECTIONS = {
  bachche: { name: 'बच्चों के लिए', en: 'For Kids', color: '#f28a30', soft: '#fff1e2', icon: '🎒' },
  interview: { name: 'इंटरव्यू के लिए', en: 'For Interviews', color: '#2f6fd0', soft: '#e6f0ff', icon: '💼' },
  parents: { name: 'माँ-बाप के लिए', en: 'For Parents', color: '#23966a', soft: '#e3f6ee', icon: '🏠' },
};

// Drive links for audio (filled in by the seller later): content/audio-links.json  { "1": "https://drive.google.com/..." }
let AUDIO = {};
try { AUDIO = JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'audio-links.json'), 'utf8')); } catch (e) { /* none yet */ }

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

let lessons = [];
for (const f of fs.readdirSync(path.join(ROOT, 'content', 'lessons')).sort()) {
  const full = path.join(ROOT, 'content', 'lessons', f);
  if (f.endsWith('.json')) lessons.push(JSON.parse(fs.readFileSync(full, 'utf8')));
  else if (f.endsWith('.js')) lessons.push(...require(full));
}
for (const l of lessons) {
  if (l.s) l.sentences = l.s.map(([en, hi, say]) => ({ en, hi, say }));
}
lessons.sort((a, b) => a.id - b.id);
const ALL = lessons.slice();

const FRONT = 5; // cover, how-to, index x3
const startPage = {};

const fontCss = `
@font-face{font-family:'Noto Deva';font-weight:400;src:url('file://${ROOT}/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}
@font-face{font-family:'Noto Deva';font-weight:600;src:url('file://${ROOT}/fonts/noto-sans-devanagari-devanagari-600-normal.woff2')}
@font-face{font-family:'Noto Deva';font-weight:700;src:url('file://${ROOT}/fonts/noto-sans-devanagari-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:600;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF;src:url('file://${ROOT}/fonts/baloo-2-devanagari-600-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF;src:url('file://${ROOT}/fonts/baloo-2-devanagari-700-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:600;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;src:url('file://${ROOT}/fonts/baloo-2-latin-600-normal.woff2')}
@font-face{font-family:'Baloo 2';font-weight:700;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;src:url('file://${ROOT}/fonts/baloo-2-latin-700-normal.woff2')}
@font-face{font-family:'Poppins';font-weight:400;src:url('file://${ROOT}/fonts/poppins-latin-400-normal.woff2')}
@font-face{font-family:'Poppins';font-weight:600;src:url('file://${ROOT}/fonts/poppins-latin-600-normal.woff2')}
@font-face{font-family:'Poppins';font-weight:700;src:url('file://${ROOT}/fonts/poppins-latin-700-normal.woff2')}
`;

const css = `
${fontCss}
@page{size:360px 640px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:360px;background:#fff}
body{font-family:'Noto Deva','Poppins',sans-serif;font-size:16px;color:#24304f;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:360px;height:640px;overflow:hidden;position:relative;page-break-after:always;break-after:page;background:#fff}
.bar{height:8px;background:var(--c)}
.inner{padding:14px 18px 40px}
.foot{position:absolute;left:0;right:0;bottom:0;height:30px;display:flex;justify-content:space-between;align-items:center;padding:0 18px;font-size:11px;color:#8a93ad;border-top:1px solid #eef0f6;background:#fff}
.tag{display:inline-block;background:var(--c);color:#fff;font-family:'Baloo 2','Noto Deva',sans-serif;font-weight:700;font-size:13px;padding:2px 12px;border-radius:99px}
h1{font-family:'Baloo 2','Noto Deva',sans-serif;font-weight:700;font-size:28px;line-height:1.25;margin:10px 0 2px}
.en-title{font-family:'Poppins',sans-serif;font-weight:600;font-size:15px;color:var(--c)}
.intro{margin-top:12px;font-size:16px;line-height:1.7;background:var(--s);border-radius:14px;padding:12px 14px}
.scene{margin:12px 0 0;border-radius:16px;overflow:hidden;border:2px solid var(--s)}
.scene svg{display:block;width:100%;height:auto}
.sent{display:flex;gap:10px;margin-bottom:9px;padding:8px 12px;border:1.5px solid var(--s);border-radius:14px;background:#fff}
.num{flex:0 0 26px;height:26px;border-radius:50%;background:var(--c);color:#fff;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center;margin-top:2px;font-family:'Poppins',sans-serif}
.en{font-family:'Poppins',sans-serif;font-weight:600;font-size:19px;line-height:1.3;color:#16213e}
.hi{font-size:15px;line-height:1.4;margin-top:1px;color:#3d4766}
.say{font-size:14px;line-height:1.4;margin-top:1px;color:var(--c);font-weight:600}
.say b{font-weight:700}
.h2{font-family:'Baloo 2','Noto Deva',sans-serif;font-weight:700;font-size:19px;margin:4px 0 8px}
.practice{background:var(--s);border-radius:14px;padding:10px 14px;margin-bottom:12px}
.practice li{margin:0 0 6px 20px;font-size:15px;line-height:1.5}
.tip{border-left:5px solid var(--c);background:#f7f8fc;padding:8px 12px;border-radius:8px;font-size:14px;line-height:1.5;margin-bottom:12px}
.listen{display:block;text-align:center;text-decoration:none;background:var(--c);color:#fff;border-radius:99px;padding:11px 14px;font-family:'Baloo 2','Noto Deva',sans-serif;font-weight:700;font-size:19px}
.listen small{display:block;font-weight:600;font-size:12px;opacity:.9;font-family:'Noto Deva',sans-serif}
.recap{background:#f7f8fc;border-radius:14px;padding:10px 14px;margin-bottom:12px;font-size:14px;line-height:1.6}.recap b{color:var(--c)}.done{margin-top:12px;border:2px dashed var(--c);border-radius:14px;padding:10px;text-align:center;font-weight:600;font-size:15px;color:var(--c)}
.irow{display:flex;align-items:center;gap:8px;padding:4px 0;border-bottom:1px solid #f0f2f8;font-size:14px}.in{flex:0 0 22px;height:22px;border-radius:50%;color:#fff;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;font-family:'Poppins'}.it{flex:1}.ip{color:#8a93ad;font-size:12px}.ih{font-family:'Baloo 2','Noto Deva';font-weight:700;font-size:16px;margin:10px 0 4px}.grid{display:grid;grid-template-columns:repeat(10,1fr);gap:4px}.cell{border:1.5px solid;border-radius:6px;text-align:center;font-size:11px;font-weight:700;padding:5px 0;font-family:'Poppins'}
.locked{background:#f1f2f7;color:#6b7390;border-radius:14px;padding:10px 14px;font-size:13px;line-height:1.5;text-align:center}
.cover{background:linear-gradient(160deg,#fff7e8,#e8f0ff 60%,#e3f6ee)}
.cover .big{font-family:'Baloo 2','Noto Deva',sans-serif;font-weight:700;font-size:44px;line-height:1.05;color:#1d2b53}
`;

function foot(sec, n) {
  return `<div class="foot"><span>English Bolo Pack${EDITION === 'audio' ? ' · Audio Edition' : ''}</span><span>${n}</span></div>`;
}

function sentenceHtml(s, i) {
  return `<div class="sent"><div class="num">${i + 1}</div><div><div class="en">${esc(s.en)}</div><div class="hi">${esc(s.hi)}</div><div class="say">बोलिए: <b>${esc(s.say)}</b></div></div></div>`;
}

function listenBlock(l) {
  if (EDITION !== 'audio') return '';
  const link = AUDIO[String(l.id)];
  if (link) return `<a class="listen" href="${esc(link)}">▶ सुनिए (Suno)<small>बटन दबाइए, आवाज़ सुनकर दोहराइए</small></a>`;
  return `<a class="listen" href="https://example.com/audio-${l.id}">▶ सुनिए (Suno)<small>लिंक बाद में जोड़ा जाएगा</small></a>`;
}

const AVAIL = 584; // usable content height per page (px)

function blocksOf(l) {
  const bl = [];
  l.sentences.forEach((s, i) => bl.push({ kind: 'sent', n: i + 1, html: sentenceHtml(s, i) }));
  bl.push({ kind: 'h2', html: '<div class="h2">अभ्यास (Practice)</div>' });
  bl.push({ kind: 'blk', html: `<ul class="practice">${l.practice.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>` });
  if (l.tip_hi) bl.push({ kind: 'blk', html: `<div class="tip">💡 ${esc(l.tip_hi)}</div>` });
  bl.push({ kind: 'blk', html: `<div class="recap"><b>आज की 3 बातें याद रखिए</b><br>${l.sentences.slice(0, 3).map((s) => esc(s.en)).join(' · ')}</div>` });
  const lb = listenBlock(l);
  if (lb) bl.push({ kind: 'blk', html: lb });
  bl.push({ kind: 'blk', html: '<div class="done">☐ आज का पाठ पूरा हुआ — ✓ लगाइए</div>' });
  return bl;
}

// Pack blocks into pages using measured heights (h[i] aligned with blocks)
function pack(blocks, h, headH) {
  const pages = [];
  let cur = [], used = 0;
  const flush = () => { if (cur.length) pages.push(cur); cur = []; used = 0; };
  blocks.forEach((b, i) => {
    const needsHead = b.kind === 'sent' && !cur.some((x) => x.kind === 'sent') ? headH : 0;
    const keepWithNext = b.kind === 'h2' ? h[i + 1] || 0 : 0;
    if (used + needsHead + h[i] + keepWithNext > AVAIL && cur.length) flush();
    cur.push(b);
    used += (b.kind === 'sent' && !cur.slice(0, -1).some((x) => x.kind === 'sent') ? headH : 0) + h[i];
  });
  flush();
  return pages;
}

function introPage(l, pageNo) {
  const S = SECTIONS[l.section];
  return `<section class="page" style="--c:${S.color};--s:${S.soft}"><div class="bar"></div><div class="inner">
    <span class="tag">${S.icon} ${esc(S.name)} · पाठ ${l.id}</span>
    <h1>${esc(l.title_hi)}</h1><div class="en-title">${esc(l.title_en)}</div>
    <div class="scene">${scene(l.scene)}</div>
    <div class="intro">${esc(l.intro_hi)}</div>
  </div>${foot(S, pageNo)}</section>`;
}

function lessonPages(l, pageNo) {
  const S = SECTIONS[l.section];
  const style = `--c:${S.color};--s:${S.soft}`;
  let out = introPage(l, pageNo);
  l.packed.forEach((pg, k) => {
    const nums = pg.filter((b) => b.kind === 'sent').map((b) => b.n);
    const head = nums.length ? `<div class="h2">आज के वाक्य (${nums[0]}–${nums[nums.length - 1]})</div>` : '';
    out += `<section class="page" style="${style}"><div class="bar"></div><div class="inner">${head}${pg.map((b) => b.html).join('')}</div>${foot(S, pageNo + 1 + k)}</section>`;
  });
  return out;
}

function cover() {
  return `<section class="page cover" style="--c:#2f6fd0;--s:#e6f0ff"><div class="bar" style="background:linear-gradient(90deg,#f28a30,#2f6fd0,#23966a)"></div><div class="inner" style="padding-top:22px">
    <span class="tag">${EDITION === 'audio' ? '🔊 Audio Edition' : 'PDF Edition'}</span>
    <div class="big" style="margin-top:14px">English<br>Bolo Pack</div>
    <div style="font-size:19px;line-height:1.5;margin-top:10px;font-weight:600">अंग्रेज़ी बोलने की झिझक अब ख़त्म।</div>
    <div style="font-size:15px;line-height:1.6;margin-top:10px;color:#3d4766">बच्चे · इंटरव्यू देने वाले · माँ-बाप<br>एक किताब, पूरे घर के लिए।</div>
    <div style="margin-top:14px">${scene({ bg: 'home', chars: [{ who: 'sunita', x: 80, mood: 'smile' }, { who: 'chintu', x: 170, mood: 'open', wave: true }, { who: 'ramesh', x: 260, mood: 'smile', flip: true }], bubbles: [{ text: 'Hello! Let us speak English.', x: 60, y: 8, w: 220, tail: 'left' }] })}</div>
    <div style="font-size:12px;color:#6b7390;margin-top:10px;line-height:1.5">नोट: यह पीडीएफ़ सिर्फ़ आपके परिवार के लिए है। इसे आगे बेचना या शेयर करना मना है।</div>
  </div></section>`;
}


function howTo() {
  const steps = [
    ['1', 'रोज़ एक पाठ', 'हर दिन सिर्फ़ एक पाठ। 15–20 मिनट काफ़ी हैं।'],
    ['2', 'पहले देखिए', 'तस्वीर देखिए, फिर हिंदी में सार पढ़िए।'],
    ['3', 'फिर बोलिए', 'हर वाक्य ज़ोर से 3 बार बोलिए। "बोलिए" वाली लाइन से उच्चारण समझिए।'],
    ['4', 'अभ्यास कीजिए', 'पाठ के आख़िर में अभ्यास ज़रूर कीजिए। यहीं असली सीख होती है।'],
    ['5', 'परिवार के साथ', 'एक किताब, पूरा घर। बच्चे, माँ-बाप और नौकरी ढूँढने वाले सब साथ सीखिए।'],
  ];
  return `<section class="page" style="--c:#2f6fd0;--s:#e6f0ff"><div class="bar"></div><div class="inner">
    <span class="tag">शुरू करने से पहले</span><h1>इस किताब का इस्तेमाल</h1>
    <div style="margin-top:12px">${steps.map(([n, t, d]) => `<div class="sent"><div class="num">${n}</div><div><div class="en" style="font-family:'Baloo 2','Noto Deva';font-size:18px">${t}</div><div class="hi">${d}</div></div></div>`).join('')}</div>
    ${EDITION === 'audio' ? '<div class="tip">🔊 हर पाठ के आख़िर में "▶ सुनिए" बटन है। उसे दबाइए, आवाज़ सुनिए और दोहराइए।</div>' : ''}
  </div>${foot(null, 2)}</section>`;
}

function indexPages() {
  const row = (l) => `<div class="irow"><span class="in" style="background:${SECTIONS[l.section].color}">${l.id}</span><span class="it">${esc(l.title_hi)}</span><span class="ip">${startPage[l.id]}</span></div>`;
  const sec = (k) => `<div class="ih" style="color:${SECTIONS[k].color}">${SECTIONS[k].icon} ${SECTIONS[k].name}</div>${ALL.filter((l) => l.section === k).map(row).join('')}`;
  const tracker = `<div class="ih" style="color:#1d2b53;margin-top:18px">✅ 30 दिन का ट्रैकर</div><div class="grid">${ALL.map((l) => `<div class="cell" style="border-color:${SECTIONS[l.section].color};color:${SECTIONS[l.section].color}">${l.id}</div>`).join('')}</div><div style="font-size:12px;color:#6b7390;margin-top:6px">पाठ पूरा होने पर नंबर पर गोला / ✓ लगाइए।</div>`;
  const wrap = (body, n, title) => `<section class="page" style="--c:#2f6fd0;--s:#e6f0ff"><div class="bar"></div><div class="inner">${title ? '<h1 style="margin-top:0">विषय-सूची</h1>' : ''}${body}</div>${foot(null, n)}</section>`;
  return wrap(sec('bachche'), 3, true) + wrap(sec('interview'), 4, false) + wrap(sec('parents') + tracker, 5, false);
}

function closing(n) {
  return `<section class="page cover" style="--c:#23966a;--s:#e3f6ee"><div class="bar"></div><div class="inner" style="padding-top:60px;text-align:center">
    <div style="font-size:64px">🎉</div>
    <div class="big" style="font-size:34px;margin-top:10px">शाबाश!</div>
    <div style="font-size:17px;line-height:1.7;margin-top:14px">आपने 30 पाठ पूरे किए।<br>अब रोज़ थोड़ा-थोड़ा बोलते रहिए।<br>सबसे बड़ी बात: बोलना शुरू कीजिए, ग़लती से मत डरिए।</div>
    <div style="font-size:13px;color:#6b7390;margin-top:28px;line-height:1.6">यह किताब सीखने में मदद करती है। नतीजे आपकी रोज़ की प्रैक्टिस पर निर्भर करते हैं।<br>© English Bolo Pack. सिर्फ़ ख़रीदार के परिवार के लिए।</div>
  </div></section>`;
}

function build() {
  let pages = cover() + howTo() + indexPages();
  for (const l of ALL) pages += lessonPages(l, startPage[l.id]);
  pages += closing();
  return `<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><title>English Bolo Pack</title><style>${css}</style></head><body>${pages}</body></html>`;
}

(async () => {
  const { chromium } = require('playwright');
  const outDir = path.join(ROOT, 'out');
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 360, height: 640 }, deviceScaleFactor: args.png ? 2 : 1 });

  // 1) measure blocks of every lesson, then pack them into pages
  const measurePath = path.join(outDir, 'measure.html');
  fs.writeFileSync(measurePath, `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="inner" id="m" style="--c:#000;--s:#eee"></div></body></html>`);
  await page.goto('file://' + measurePath);
  await page.evaluate(() => document.fonts.ready);
  for (const l of ALL) {
    const blocks = blocksOf(l);
    const hs = await page.evaluate(async (htmls) => {
      const m = document.getElementById('m');
      m.innerHTML = htmls.map((h) => `<div class="blk">${h}</div>`).join('');
      await document.fonts.ready; await new Promise((r) => setTimeout(r, 50)); await document.fonts.ready;
      return [...m.children].map((el) => {
        const r = el.getBoundingClientRect();
        const cs = getComputedStyle(el.firstElementChild);
        return r.height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom);
      });
    }, blocks.map((b) => b.html));
    l.packed = pack(blocks, hs, 40);
  }
  { let n = FRONT + 1; for (const l of ALL) { startPage[l.id] = n; n += 1 + l.packed.length; } }

  // 2) build and render
  const htmlPath = path.join(outDir, `book-${EDITION}.html`);
  fs.writeFileSync(htmlPath, build());
  await page.goto('file://' + htmlPath);
  await page.evaluate(() => document.fonts.ready);
  const problems = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
    const inner = p.querySelector('.inner');
    const need = inner ? inner.scrollHeight + 8 + 30 - 40 : 0;
    return need > 640 ? `page ${i + 1}: content ${need}px > 640px` : null;
  }).filter(Boolean));
  if (problems.length) console.log('OVERFLOW:\n' + problems.join('\n')); else console.log('No overflow.');
  if (args.png) {
    const els = await page.$$('.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(outDir, `p${String(i + 1).padStart(3, '0')}.png`) });
  }
  await page.pdf({ path: path.join(outDir, `English-Bolo-Pack-${EDITION}.pdf`), width: '360px', height: '640px', printBackground: true });
  await browser.close();
  console.log('Built', EDITION, ALL.length, 'lessons,', Object.values(startPage).length ? (FRONT + 1 + ALL.reduce((a, l) => a + 1 + l.packed.length, 0)) : 0, 'pages');
})();
