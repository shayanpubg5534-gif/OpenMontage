#!/usr/bin/env node
// Render storyboard pages to PNG at 2560×1440 (1920×1080 css × 4/3), waiting for the page's window.__done.
//   node shoot.mjs out_dir page1.html [page2.html …]
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [out, ...pages] = process.argv.slice(2);
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'] });
for (const f of pages) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 4 / 3 });
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(pathToFileURL(path.resolve(f)).href, { waitUntil: 'load' });
  await p.waitForFunction(() => window.__done === true, null, { timeout: 600000 });
  await p.evaluate(async () => { await document.fonts.ready; });
  await p.waitForTimeout(400);
  const o = path.join(out, path.basename(f, '.html') + '.png');
  await p.screenshot({ path: o, clip: { x: 0, y: 0, width: 1920, height: 1080 } });
  console.log('wrote', o, errs.length ? 'ERRORS: ' + errs.join(' | ') : '');
  await p.close();
}
await b.close();
