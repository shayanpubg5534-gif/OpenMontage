// Phase 8 · Task #98 · render wrapper for sequence D. WIN2.js (approved R3) is imported read-only and stays byte-identical.
// Before the first era (63.9 to 84.79 s) WIN2.js passes an empty credit text, which page.html draws as a blank white pill
// at the top right. This wrapper removes exactly that empty credit element from the overlay; every other element, the
// 3D frame and the sound list (window.SFX, set by WIN2.js) are WIN2.js's own. Rendered for frames 1897-2647 of Act 1 r2;
// from 2647 on the WIN2 chunks are used (identical overlays there).
import build from './WIN2.js';

const EMPTY = /<div class="credit(?: dark)?" style="opacity:[\d.]+"><\/div>/g;

export default async function () {
  const plan = await build();
  for (const s of plan.shots) if (s.ov) { const ov = s.ov.bind(s); s.ov = (...a) => ov(...a).replace(EMPTY, ''); }
  return plan;
}
