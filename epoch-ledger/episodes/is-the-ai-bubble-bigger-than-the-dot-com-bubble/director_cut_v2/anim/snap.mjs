#!/usr/bin/env node
// Review stills: node snap.mjs page.html out_prefix t1 t2 … → out_prefix_<t>.png (2560×1440)
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [pg, pre, ...ts] = process.argv.slice(2);
const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'] });
const p = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 4 / 3 });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(pathToFileURL(path.resolve(pg)).href, { waitUntil: 'load' });
await p.waitForFunction(() => window.__ready === true || window.__err, null, { timeout: 900000 });
const e0 = await p.evaluate(() => window.__err); if (e0) { console.error('SETUP ERROR', e0); process.exit(2); }
await p.evaluate(async () => { await document.fonts.ready; });
for (const t of ts) { await p.evaluate(t => window.frame(t), +t); await p.screenshot({ path: `${pre}_${t}.png`, clip: { x: 0, y: 0, width: 1920, height: 1080 } }); }
console.log('ok', ts.length, errs.length ? 'ERRORS: ' + errs.join(' | ') : '');
await br.close();
