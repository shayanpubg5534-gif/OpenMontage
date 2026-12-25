#!/usr/bin/env node
// Text-boundary probe (QA): seeks the master timeline every --every s and lists every visible text run (SVG <text> and HTML
// text) that is partly outside the 2560x1440 frame. layout_check covers HTML overlay boxes; this covers SVG text drawn inside
// scene art and moved by the camera, which layout_check missed (s02e label, 2026-12 review).
//   node epoch-ledger/scripts/text_bounds.mjs WS/index.html [--start 0] [--end D] [--every 0.5] [--margin 0]
import { createRequire } from 'node:module';
import { SEEK, compositionURL } from './lib/frame_state.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const a = process.argv.slice(2); const file = a[0];
const opt = (k, d) => { const i = a.indexOf(k); return i > 0 ? +a[i + 1] : d; };
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 2560, height: 1440 } });
await page.goto(await compositionURL(file)); await page.waitForTimeout(2500);
const D = await page.evaluate(() => (window.__timelines && Object.values(window.__timelines)[0]?.duration()) || 0);
const start = opt('--start', 0), end = opt('--end', D), every = opt('--every', .5), m = opt('--margin', 0);
const hits = new Map();
for (let t = start; t <= end + 1e-6; t += every) {
  await page.evaluate(`(${SEEK.toString()})(${t})`); await page.waitForTimeout(60);
  const out = await page.evaluate((m) => {
    const W = innerWidth, H = innerHeight, res = [];
    const vis = el => { for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const s = getComputedStyle(e);
      if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < .05) return false; } return true; };
    const els = [...document.querySelectorAll('text')].concat([...document.querySelectorAll('body *')].filter(e =>
      !(e instanceof SVGElement) && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())));
    for (const e of els) { const r = e.getBoundingClientRect(); if (!r.width || !vis(e)) continue;
      if (r.right < 0 || r.left > W || r.bottom < 0 || r.top > H) continue;   // wholly off-frame: not a clip
      if (r.left < m || r.top < m || r.right > W - m || r.bottom > H - m)
        res.push(`${(e.textContent || '').trim().slice(0, 40)} @ [${r.left|0},${r.top|0},${r.right|0},${r.bottom|0}]`); }
    return res; }, m);
  for (const s of out) { const k = s.split(' @ ')[0]; if (!hits.has(k)) hits.set(k, [t, s]); }
}
for (const [k, [t, s]] of hits) console.log(`t=${t.toFixed(2)}  ${s}`);
console.log(`text_bounds: ${hits.size} text run(s) cross the frame edge in ${start}–${end}s`);
await browser.close();
