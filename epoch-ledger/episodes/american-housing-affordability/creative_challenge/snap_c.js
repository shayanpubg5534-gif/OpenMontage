// Renders the two ink layers of direction C (plate.html) to PNG at twice the delivery size.
//   node snap_c.js WORK_DIR [--preview]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const dir = path.resolve(process.argv[2]);
  const preview = process.argv.includes('--preview');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2560, height: 1440 }, deviceScaleFactor: preview ? 1 : 2 });
  await page.goto('file://' + path.join(dir, 'plate.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const layers = preview ? ['both'] : ['black', 'red'];
  for (const name of layers) {
    await page.evaluate((n) => { document.body.className = n; }, name);
    await page.screenshot({ path: path.join(dir, name + '.png') });
  }
  await browser.close();
})();
