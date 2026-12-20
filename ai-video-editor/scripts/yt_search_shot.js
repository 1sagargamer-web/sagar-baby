const { chromium } = require('playwright');
(async () => {
  const [,, url, out, q] = process.argv;
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await (await b.newContext({ viewport: { width: 1280, height: 560 }, locale: 'en-IN', deviceScaleFactor: 1 })).newPage();
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
  try { await p.click('button[aria-label*="Accept"], button:has-text("Accept all")', { timeout: 3000 }); } catch (e) {}
  await p.waitForTimeout(5000);
  await p.screenshot({ path: out });
  console.log(await p.title());
  await b.close();
})();
