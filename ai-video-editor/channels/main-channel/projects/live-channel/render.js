const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const out = process.argv[2] || '../../Export/live-channel';
  for (const [name, w, h, dbg] of [['banner', 2560, 1440, ''], ['banner', 2560, 1440, '#dbg'], ['profile', 800, 800, ''], ['profile', 800, 800, '#dbg']]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.resolve(name + '.html') + dbg);
    await p.waitForTimeout(700);
    await p.screenshot({ path: `${out}-${name}${dbg ? '-safe' : ''}.png` });
    await p.close();
  }
  await b.close();
})();
