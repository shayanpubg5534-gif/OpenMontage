"""How far under the narration do the effects sit while someone is speaking? 100 ms windows, RMS, both pilots."""
import numpy as np
import soundfile as sf

for name in ('opening', 'sheet'):
    d = '/dev/shm/pl_snd/%s/' % name
    nar, sr = sf.read(d + 'narration.wav', always_2d=True)
    eff, sr2 = sf.read(d + 'effects.wav', always_2d=True)
    mix, sr3 = sf.read(d + 'mix.wav', always_2d=True)
    assert sr == sr2 == sr3, (sr, sr2, sr3)
    n = min(len(nar), len(eff), len(mix))
    nar, eff, mix = nar[:n].mean(axis=1), eff[:n].mean(axis=1), mix[:n]
    win = sr // 10
    k = n // win
    rn = np.sqrt((nar[:k * win].reshape(k, win) ** 2).mean(axis=1) + 1e-12)
    re = np.sqrt((eff[:k * win].reshape(k, win) ** 2).mean(axis=1) + 1e-12)
    speech = rn > 10 ** (-40 / 20)
    gap = 20 * np.log10(rn[speech] / re[speech])
    worst = np.argsort(gap)[:5]
    ts = np.nonzero(speech)[0][worst] / 10.0
    # the mix should be the narration plus the effects, nothing else
    resid = np.abs(mix.mean(axis=1) - (nar + eff)).max()
    # clicks: the largest sample-to-sample jump in the effects
    jump = np.abs(np.diff(eff)).max()
    print('%s: %d Hz, %.2f s, speech in %.0f%% of windows' % (name, sr, n / sr, 100 * speech.mean()))
    print('  narration over effects while speaking: median %.1f dB, 5th percentile %.1f dB, smallest %.1f dB at %s s' % (np.median(gap), np.percentile(gap, 5), gap.min(), ', '.join('%.1f' % t for t in ts)))
    print('  windows where the effects come within 10 dB of the voice: %d of %d' % (int((gap < 10).sum()), int(speech.sum())))
    print('  effects peak %.1f dBFS, largest step between samples %.4f, mix minus (narration + effects) max %.6f' % (20 * np.log10(np.abs(eff).max() + 1e-12), jump, resid))
