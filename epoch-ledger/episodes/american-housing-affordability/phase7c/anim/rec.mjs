#!/usr/bin/env node
// Record frames [f0, f1) of a test page to an H.264 chunk at 2560×1440 / 30 fps (1920×1080 css × 4/3); frame f is
// narration time f/30 s. Encoding follows the series standard: libx264 crf 16, BT.709 matrix and tags, tv range.
//   node rec.mjs TEST f0 f1 out.mp4 [--png dir]      (the repo root must be served on 127.0.0.1:8765)
import { createRequire } from 'node:module';
import { spawn } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [test, a, b, out, flag, pdir] = process.argv.slice(2); const f0 = +a, f1 = +b;
const URL = `http://127.0.0.1:8765/epoch-ledger/episodes/american-housing-affordability/phase7c/anim/page.html?t=${test}${process.env.Q ? "&o=" + process.env.Q : ""}`;
const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await br.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 4 / 3 });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(URL, { waitUntil: 'load' });
await p.waitForFunction(() => window.__ready === true || window.__err, null, { timeout: 900000, polling: 500 });
const e0 = await p.evaluate(() => window.__err); if (e0) { console.error('SETUP ERROR', e0, errs.join(' | ')); process.exit(2); }
await p.evaluate(async () => { await document.fonts.ready; });
let ff = null;
if (out !== '-') ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-',
  '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p',
  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-r', '30', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
if (flag === '--png') fs.mkdirSync(pdir, { recursive: true });
const T = Date.now();
for (let f = f0; f < f1; f++) {
  await p.evaluate(t => window.frame(t), f / 30);
  const buf = await p.screenshot({ type: 'png', clip: { x: 0, y: 0, width: 1920, height: 1080 } });
  if (ff && !ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (flag === '--png') fs.writeFileSync(path.join(pdir, `f${f}.png`), buf);
  if ((f - f0) % 30 === 0) console.log(test, f, ((Date.now() - T) / 1000 / (f - f0 + 1)).toFixed(2) + ' s/frame', errs.length ? 'ERR ' + errs.slice(-2).join(' | ') : '');
}
if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
console.log('done', out, f1 - f0, 'frames', ((Date.now() - T) / 1000).toFixed(0) + ' s', errs.length ? 'ERRORS: ' + errs.join(' | ') : '');
await br.close();
if (errs.length) process.exit(3);
