// node shot.mjs <url> <out.png> [scale]: waits for window.__done (set after the 3D render), then screenshots 1920x1080 x scale.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const [url, out, scale = '1'] = process.argv.slice(2);
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: +scale });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(url, { waitUntil: 'load' });
try { await p.waitForFunction(() => window.__done || window.__err, null, { timeout: 300000, polling: 500 }); } catch (e) { errs.push('timeout'); }
await p.evaluate(async () => { await document.fonts.ready; });
await p.waitForTimeout(300);
await p.screenshot({ path: out });
await b.close();
console.log('wrote', out, errs.length ? 'ERRORS: ' + errs.join(' | ') : '');
