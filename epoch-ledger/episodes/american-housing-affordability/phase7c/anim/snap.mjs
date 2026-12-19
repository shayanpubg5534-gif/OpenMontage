#!/usr/bin/env node
// Review stills: node snap.mjs TEST "t1,t2,..." OUTDIR [scale]  (times in narration seconds; scale 0.5 = 960×540)
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [test, ts, out, scale = '0.5'] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: +scale });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(`http://127.0.0.1:8765/epoch-ledger/episodes/american-housing-affordability/phase7c/anim/page.html?t=${test}${process.env.Q ? '&' + process.env.Q : ''}`, { waitUntil: 'load' });
await p.waitForFunction(() => window.__ready === true || window.__err, null, { timeout: 900000, polling: 500 });
const e0 = await p.evaluate(() => window.__err); if (e0) { console.error('SETUP ERROR', e0, errs.join(' | ')); process.exit(2); }
await p.evaluate(async () => { await document.fonts.ready; });
for (const t of ts.split(',').map(Number)) {
  const id = await p.evaluate(t => window.frame(t), t);
  await p.screenshot({ path: `${out}/${test}_${t.toFixed(2).padStart(7, '0')}.png` });
  console.log(t, id, errs.length ? 'ERR ' + errs.slice(-1) : '');
}
if (process.env.SFX) fs.writeFileSync(process.env.SFX, JSON.stringify(await p.evaluate(() => window.SFX || [])));
await br.close();
