#!/usr/bin/env node
// Review stills of a built composition at given times (QA only): seeks the master timeline like layout_check does.
//   node epoch-ledger/scripts/snap_times.mjs WS/index.html OUT_DIR 1.5,7.2,12 [--scale 0.5]
import { createRequire } from 'node:module';
import path from 'node:path';
import { SEEK, compositionURL } from './lib/frame_state.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [file, out, times] = process.argv.slice(2);
const si = process.argv.indexOf('--scale'); const scale = si > 0 ? +process.argv[si + 1] : .5;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 2560, height: 1440 }, deviceScaleFactor: scale });
const errs = []; page.on('pageerror', e => errs.push(String(e))); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await page.goto(await compositionURL(file)); await page.waitForTimeout(2500);
for (const t of times.split(',').map(Number)) {
  await page.evaluate(`(${SEEK.toString()})(${t})`); await page.waitForTimeout(150);
  await page.screenshot({ path: path.join(out, `t${t.toFixed(2)}.jpg`), quality: 82 });
}
if (errs.length) console.log('ERRORS:\n' + [...new Set(errs)].slice(0, 12).join('\n'));
await browser.close();
