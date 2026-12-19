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

const lessonFiles = fs.readdirSync(path.join(ROOT, 'content', 'lessons')).filter((f) => f.endsWith('.json')).sort();
let lessons = lessonFiles.map((f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'lessons', f), 'utf8')));
if (ONLY) lessons = lessons.filter((l) => ONLY.includes(l.id));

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

function lessonPages(l, pageNo) {
  const S = SECTIONS[l.section];
  const style = `--c:${S.color};--s:${S.soft}`;
  const first = l.sentences.slice(0, 5);
  const rest = l.sentences.slice(5);
  const p1 = `<section class="page" style="${style}"><div class="bar"></div><div class="inner">
    <span class="tag">${S.icon} ${esc(S.name)} · पाठ ${l.id}</span>
    <h1>${esc(l.title_hi)}</h1><div class="en-title">${esc(l.title_en)}</div>
    <div class="scene">${scene(l.scene)}</div>
    <div class="intro">${esc(l.intro_hi)}</div>
  </div>${foot(S, pageNo)}</section>`;
  const p2 = `<section class="page" style="${style}"><div class="bar"></div><div class="inner">
    <div class="h2">आज के वाक्य (1–${first.length})</div>
    ${first.map((s, i) => sentenceHtml(s, i)).join('')}
  </div>${foot(S, pageNo + 1)}</section>`;
  const p3 = rest.length ? `<section class="page" style="${style}"><div class="bar"></div><div class="inner">
    <div class="h2">आज के वाक्य (${first.length + 1}–${l.sentences.length})</div>
    ${rest.map((s, i) => sentenceHtml(s, i + first.length)).join('')}
  </div>${foot(S, pageNo + 2)}</section>` : '';
  const p4 = `<section class="page" style="${style}"><div class="bar"></div><div class="inner">
    <div class="h2">अभ्यास (Practice)</div>
    <ul class="practice">${l.practice.map((p) => `<li>${esc(p)}</li>`).join('')}</ul>
    ${l.tip_hi ? `<div class="tip">💡 ${esc(l.tip_hi)}</div>` : ''}
    <div class="recap"><b>आज की 3 बातें याद रखिए</b><br>${l.sentences.slice(0, 3).map((s) => esc(s.en)).join(' · ')}</div>
    ${listenBlock(l)}
    <div class="done">☐ आज का पाठ पूरा हुआ — ✓ लगाइए</div>
  </div>${foot(S, pageNo + (rest.length ? 3 : 2))}</section>`;
  return p1 + p2 + p3 + p4;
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

function build() {
  let pages = cover();
  let n = 2;
  for (const l of lessons) { pages += lessonPages(l, n); n += l.sentences.length > 5 ? 4 : 3; }
  return `<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8"><title>English Bolo Pack</title><style>${css}</style></head><body>${pages}</body></html>`;
}

(async () => {
  const { chromium } = require('playwright');
  const outDir = path.join(ROOT, 'out');
  fs.mkdirSync(outDir, { recursive: true });
  const htmlPath = path.join(outDir, `book-${EDITION}.html`);
  fs.writeFileSync(htmlPath, build());
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 360, height: 640 }, deviceScaleFactor: args.png ? 2 : 1 });
  await page.goto('file://' + htmlPath);
  await page.evaluate(() => document.fonts.ready);
  // overflow check
  const problems = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
    const inner = p.querySelector('.inner');
    const need = inner ? inner.scrollHeight + 30 : 0;
    return need > 640 ? `page ${i + 1}: content ${need}px > 640px` : null;
  }).filter(Boolean));
  if (problems.length) console.log('OVERFLOW:\n' + problems.join('\n')); else console.log('No overflow.');
  if (args.png) {
    const els = await page.$$('.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(outDir, `p${String(i + 1).padStart(3, '0')}.png`) });
  }
  await page.pdf({ path: path.join(outDir, `English-Bolo-Pack-${EDITION}.pdf`), width: '360px', height: '640px', printBackground: true });
  await browser.close();
  console.log('Built', EDITION, lessons.length, 'lessons');
})();
