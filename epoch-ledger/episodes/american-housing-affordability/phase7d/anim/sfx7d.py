"""Phase 7D sound for the photo-first opening test (T1o): the Phase 7C builder (../../phase7c/anim/sfx7c.py), imported
read-only, pointed at this folder's events (data/sfx/T1o.json, from the page's window.SFX) and the 7D audio folder.
Same synthesised effects (no samples, nothing licensed), same locked Revision 5.1 narration, no music.

    python3 sfx7d.py T1o   → projects/american-housing-affordability/phase7d/audio/T1o_mix.wav (48 kHz stereo)
"""
import importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sfx7c', HERE.parent.parent / 'phase7c' / 'anim' / 'sfx7c.py')
S7C = importlib.util.module_from_spec(spec); spec.loader.exec_module(S7C)
S7C.HERE = HERE
S7C.OUT = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7d/audio')
S7C.SPANS['T1o'] = {'f0': 0, 'f1': 300, 't0': 0.0, 't1': 10.0}

if __name__ == '__main__':
    for T in sys.argv[1:]: S7C.build(T)
