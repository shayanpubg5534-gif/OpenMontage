#!/usr/bin/env node
// Record trailer frames [f0, f1) of a trailer page at 1080×1920 / 30 fps (frame f is trailer time f/30 s).
//   node rec_v.mjs page.html f0 f1 out.mp4            → H.264 chunk (crf 8, BT.709 tags; re-encoded once at assembly)
//   node rec_v.mjs page.html f0 f1 - --png DIR [JS]   → DIR/f<f>.png only (stills; optional JS run once before the frames)
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import { spawn } from 'node:child_process';
import path from 'node:path';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [pg, a, b, out, flag, pdir, extra] = process.argv.slice(2); const f0 = +a, f1 = +b;
const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] });
const p = await br.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(pathToFileURL(path.resolve(pg)).href, { waitUntil: 'load' });
await p.waitForFunction(() => window.__ready === true || window.__err, null, { timeout: 900000 });
const e0 = await p.evaluate(() => window.__err); if (e0) { console.error('SETUP ERROR', e0, errs.join(' | ')); process.exit(2); }
await p.evaluate(async () => { window.__trailerHook(); await document.fonts.ready; });
if (extra) await p.evaluate(extra);
let ff = null; if (out !== '-') ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-',
  '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '8',
  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-r', '30', out], { stdio: ['pipe', 'inherit', 'inherit'] });
const T = Date.now();
for (let f = f0; f < f1; f++) {
  await p.evaluate(tt => window.tframe(tt), f / 30);
  const buf = await p.screenshot({ type: 'png' });
  if (ff && !ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (flag === '--png') fs.writeFileSync(path.join(pdir, `f${f}.png`), buf);
  if ((f - f0) % 30 === 0) console.log(path.basename(out), f, ((Date.now() - T) / 1000 / (f - f0 + 1)).toFixed(2) + ' s/frame', errs.length ? 'ERR ' + errs.slice(-2).join(' | ') : '');
}
if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
console.log('done', out, f1 - f0, 'frames', ((Date.now() - T) / 1000).toFixed(0) + ' s', errs.length ? 'ERRORS: ' + errs.join(' | ').slice(0, 800) : '');
await br.close();
