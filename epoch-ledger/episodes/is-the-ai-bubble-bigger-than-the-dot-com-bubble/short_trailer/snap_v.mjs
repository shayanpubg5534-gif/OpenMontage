#!/usr/bin/env node
// Vertical storyboard stills: node snap_v.mjs page.html out.png t [hookJS] [capT] → 1080×1920 PNG
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [pg, out, t, hook, capT] = process.argv.slice(2);
const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] });
const p = await br.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(pathToFileURL(path.resolve(pg)).href, { waitUntil: 'load' });
await p.waitForFunction(() => window.__ready === true || window.__err, null, { timeout: 900000 });
const e0 = await p.evaluate(() => window.__err); if (e0) { console.error('SETUP ERROR', e0); process.exit(2); }
if (hook) await p.evaluate(hook);
await p.evaluate(async () => { await document.fonts.ready; });
await p.evaluate(([t, c]) => window.frame(t, c), [+t, capT === undefined ? undefined : +capT]);
await p.screenshot({ path: out });
console.log('ok', out, errs.length ? 'ERRORS: ' + errs.join(' | ').slice(0, 600) : '');
await br.close();
