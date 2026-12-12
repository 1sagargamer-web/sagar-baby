const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [svg, out, w, h] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: +h } });
  const s = fs.readFileSync(svg, 'utf8').replace(/width="\d+" height="\d+"/, `width="${w}" height="${h}"`);
  await p.setContent(`<body style="margin:0;background:transparent">${s}</body>`);
  await p.screenshot({ path: out, omitBackground: true }); await b.close();
})();
