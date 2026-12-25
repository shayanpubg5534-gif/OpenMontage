#!/usr/bin/env node
// One clean frame of a shot page (no caption, badge, labels, vignette or fade): node freeze.mjs page.html t out.png
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [pg, t, out] = process.argv.slice(2);
const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist'] });
const p = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 4 / 3 });
await p.goto(pathToFileURL(path.resolve(pg)).href, { waitUntil: 'load' });
await p.waitForFunction(() => window.__ready === true || window.__err, null, { timeout: 900000 });
await p.evaluate(async t => { await document.fonts.ready; await window.frame(t);
  for (const id of ['cap', 'badge', 'labels', 'fade']) document.getElementById(id).style.visibility = 'hidden';
  [...document.body.children].forEach(e => { if ((e.getAttribute('style') || '').includes('radial-gradient(ellipse 75% 70%')) e.style.visibility = 'hidden'; }); }, +t);
await p.screenshot({ path: out, clip: { x: 0, y: 0, width: 1920, height: 1080 } });
await br.close(); console.log('ok', out);
