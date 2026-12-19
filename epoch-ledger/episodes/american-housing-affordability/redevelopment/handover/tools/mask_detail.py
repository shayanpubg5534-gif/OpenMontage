"""List the windows where the effects come within 8 dB of a clearly spoken narration, with the cues that sound there."""
import json

import numpy as np
import soundfile as sf

for name in ('opening', 'sheet'):
    d = '/dev/shm/pl_snd/%s/' % name
    nar, sr = sf.read(d + 'narration.wav', always_2d=True)
    eff, _ = sf.read(d + 'effects.wav', always_2d=True)
    cues = json.load(open(d + 'cues.json'))
    cl = cues['cues'] if isinstance(cues, dict) else cues
    n = min(len(nar), len(eff))
    nar, eff = nar[:n].mean(axis=1), eff[:n].mean(axis=1)
    win = sr // 10
    k = n // win
    rn = 20 * np.log10(np.sqrt((nar[:k * win].reshape(k, win) ** 2).mean(axis=1) + 1e-12))
    re = 20 * np.log10(np.sqrt((eff[:k * win].reshape(k, win) ** 2).mean(axis=1) + 1e-12))
    loud = rn > -30
    print('%s: clearly spoken windows %d; effects within 8 dB in %d, within 3 dB in %d; narration level in those windows median %.1f dBFS' % (
        name, int(loud.sum()), int((loud & (rn - re < 8)).sum()), int((loud & (rn - re < 3)).sum()), float(np.median(rn[loud]))))
    keys = list(cl[0].keys()) if cl else []
    print('  cue fields:', keys)
    for i in np.nonzero(loud & (rn - re < 8))[0]:
        t = i / 10.0
        near = [c for c in cl if abs(float(c.get('t', c.get('time', -99))) - t) < 0.35]
        print('  %5.1f s  voice %.1f  effects %.1f  gap %.1f   %s' % (t, rn[i], re[i], rn[i] - re[i], '; '.join(str(c.get('name', c.get('what', c.get('kind', ''))))[:40] for c in near)))
