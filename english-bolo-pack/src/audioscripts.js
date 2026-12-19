// Writes one ElevenLabs script per lesson into audio-scripts/NN.txt
// Flow per sentence: English -> pause (user repeats) -> Hindi meaning -> English again.
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
let lessons = [];
for (const f of fs.readdirSync(path.join(ROOT, 'content', 'lessons')).sort()) {
  const full = path.join(ROOT, 'content', 'lessons', f);
  if (f.endsWith('.json')) lessons.push(JSON.parse(fs.readFileSync(full, 'utf8')));
  else if (f.endsWith('.js')) lessons.push(...require(full));
}
for (const l of lessons) if (l.s) l.sentences = l.s.map(([en, hi, say]) => ({ en, hi, say }));
lessons.sort((a, b) => a.id - b.id);
const cnt = {};
for (const l of lessons) { cnt[l.section] = (cnt[l.section] || 0) + 1; l.no = cnt[l.section]; }
const out = path.join(ROOT, 'audio-scripts');
fs.rmSync(out, { recursive: true, force: true });
const BR = (s) => `<break time="${s}s" />`;
for (const l of lessons) {
  const lines = [];
  lines.push(`पाठ ${l.no}। ${l.title_hi}।`);
  lines.push(BR(1));
  lines.push('हर वाक्य पहले English में, फिर हिंदी में। रुकिए और दोहराइए।');
  lines.push(BR(1.5));
  l.sentences.forEach((s, i) => {
    lines.push(`वाक्य ${i + 1}।`);
    lines.push(BR(0.6));
    lines.push(s.en);
    lines.push(BR(2.5));
    lines.push(s.hi);
    lines.push(BR(0.8));
    lines.push(s.en);
    lines.push(BR(2.5));
  });
  lines.push('शाबाश! आज का पाठ पूरा हुआ। कल फिर मिलते हैं।');
  fs.mkdirSync(path.join(out, l.section), { recursive: true });
  fs.writeFileSync(path.join(out, l.section, `lesson-${String(l.no).padStart(2, '0')}.txt`), lines.join('\n') + '\n');
}
console.log('Wrote', lessons.length, 'audio scripts to', out);
