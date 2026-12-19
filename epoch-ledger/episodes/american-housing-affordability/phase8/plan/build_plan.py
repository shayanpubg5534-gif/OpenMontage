"""Phase 7D: build scene_plan.json (direction 2) from shots.py, anchored to the Revision 5.2 timing (Revision 5.1 plus the authorized c5_03.2 correction).

    python3 build_plan.py            → scene_plan.json, pacing_map.json, shot_table.md (this folder)
Then, from epoch-ledger/:
    python -m kit.scene_plan episodes/american-housing-affordability/phase7d/plan/scene_plan.json
    python -m kit.pacing plan episodes/american-housing-affordability/phase7d/plan/scene_plan.json --out episodes/american-housing-affordability/phase7d/plan/pacing
"""
import json, re, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from shots import SHOTS

EP = HERE.parent.parent
TM = json.load(open(EP / 'phase8' / 'narration_r52' / 'data' / 'timing.json'))   # Revision 5.2 (5.1 + the c5_03.2 correction)
WORDS = 'epoch-ledger/episodes/american-housing-affordability/phase8/narration_r52/artifacts/words.json'
norm = lambda w: re.sub(r'[^a-z0-9.]', '', w.lower()).strip('.')
MEDIUM = {'lightfx': '3d'}          # the pacing tool's vocabulary: a light or season change is a 3D development


def at(a):
    """'c1_03.1@23000#2+0.4' / 'c1_03.1^' / 'c1_03.1$-0.2' / number → seconds"""
    if isinstance(a, (int, float)): return float(a)
    m = re.fullmatch(r'([a-z0-9_.]+?)(?:@([^#+\-^$]+)(?:#(\d+))?|(\^)|(\$))([+-][0-9.]+)?', a)
    if not m: raise ValueError(f'bad anchor {a!r}')
    key, word, nth, hat, dol, off = m.groups()
    L = TM[key]; t = L['s'] if hat else L['e'] if dol else None
    if word is not None:
        ws = L['w']; n = int(nth or 1); hits = [w for w in ws if norm(w[2]) == norm(word)] or [w for w in ws if norm(w[2]).startswith(norm(word))]
        if len(hits) < n: raise ValueError(f'{a!r}: word not found in {key}: {[w[2] for w in ws]}')
        t = hits[n - 1][0]
    return round(t + float(off or 0), 3)


def line_text(t0, t1):
    return ' '.join(L_['w'][i][2] for L_ in TM.values() for i in range(len(L_['w'])) if t0 - .05 <= L_['w'][i][0] < t1)


LIGHT = dict(A='overcast daylight in the photograph, then cool 2025 morning in the kitchen', B='warm low sun for 1970; office fluorescents for the 1981 desk',
             C='flat print light: the brochure is lit as paper under a desk lamp', D='window daylight turning with the seasons; the sill in steady shade',
             E='early morning raking sun on the graded pad, long string shadows', F='as built in T7', G='paper under even light; the timeline is a printed object',
             H='room light falling on each calendar in its own era', I='archive copy-stand light, even and neutral', J='desk lamp on paper, then the flyer\'s gloss',
             K='2025 kitchen evening; the screen is the key light', L='neutral editorial chart light', M='paper and map light, even', N='paper plat under daylight; raking light for the low views',
             O='midday on the pad: hard shadows of strings and stakes', P='neutral editorial chart light', Q='2025 kitchen, late light; the photographs under even light')
COMP = {'scene3d': 'kit/scene3d.js sets and kit/plates.py plates', 'three_kit': 'kit/three_kit (r0.186.1, pinned)', 'lightfx': 'kit/lightfx.py',
        'kinetic-type': 'kit/motion.py ktext', 'photo-archive': 'kit/photo.js PH.move / PH.draw (rights-cleared records only)', 'diegetic': 'props built in the world (rule.js and new props)',
        'standalone-chart': 'kit charts (editorial palette)', 'diagram': 'kit diagram helpers', '2.5d': 'layered print planes (kit/depth.py)', 'map': 'kit map helpers'}


def first(s): return s.split('. ')[0].rstrip('.') + '.'


shots, events, texts, rows = [], [], [], []
for i, S in enumerate(SHOTS):
    t0, t1 = at(S['span'][0]), at(S['span'][1])
    assert t1 > t0, (S['id'], t0, t1)
    nxt = SHOTS[i + 1]['understand'] if i + 1 < len(SHOTS) else 'The film ends on the two real places, 1973 and 2022.'
    tx = [(x[0], at(x[1]), at(x[2]), x[3]) for x in S['texts']]
    ev = [(at(e[0]), e[1], e[2], e[3] if len(e) > 3 else '') for e in S['events']]
    gr = [{'kind': 'overlay' if r == 'key' else 'caption', 'what': x,
           'why': 'the figure or term the narration states, readable on a phone without sound' if r == 'key' else 'source, date or evidence class, so a model, illustration or record is never mistaken for another'}
          for x, _, _, r in tx]
    gr += [{'kind': 'diegetic', 'what': w} for _, m, w, _ in ev if m in ('prop', 'diagram')]
    gr += [{'kind': 'standalone', 'what': w} for _, m, w, _ in ev if m == 'data']
    shot = dict(id=S['id'], scene=S['seq'], sequence=S['seq'], status=S['status'],
                beat={'t': f'{t0:.2f}-{t1:.2f}', 'narration': line_text(t0, t1)},
                understanding=S['understand'], shot=S['size'], focal_point=first(S['picture']), technique=S['tech'],
                graphics=gr, rationale=S['why'], meaning={'what': S['understand'], 'why': S['why'], 'consequence': 'Leads to: ' + nxt},
                world=S['world'], transition_in={'motive': S['trans']}, pace=S['pace'], picture=S['picture'],
                on_screen_text=[x[0] for x in tx], evidence=S['evidence'], sources=S['sources'])
    cams = [f'{e[2]}' + (f' ({e[3]})' if e[3] and e[3] != '!held' else '') for e in ev if e[1] == 'camera']
    shot['camera'] = '; '.join(cams) if cams else 'locked; the picture develops inside the frame'
    shot['lighting'] = LIGHT.get(S['seq'], 'neutral editorial light, the world\'s own palette')
    shot['components'] = sorted({COMP[t] for t in S['tech'] if t in COMP})
    n_dev = sum(1 for e in ev if (e[1] != 'camera' or e[3]) and e[3] != '!held')
    if t1 - t0 > 6: shot['hold_reason'] = f'progressive build inside one composition: {n_dev} developments land on their words ({", ".join(e[2] for e in ev[:4])})'
    if S['size'] == 'insert': shot['insert_reason'] = 'a document or object read at close range: ' + first(S['picture'])
    shots.append(shot)
    for k, (t, m, w, mot) in enumerate(ev):
        e = {'id': f"{S['id']}-{k}", 't': t, 'medium': MEDIUM.get(m, m), 'shot': S['id'], 'what': w}
        if mot == '!held': e['held'] = True
        elif mot: e['motivated'] = mot
        events.append(e)
    for x, a, b, r in tx: texts.append({'text': x, 't0': a, 't1': b, 'role': r, 'shot': S['id']})
    rows.append((S['seq'], S['id'], t0, t1, S['pace'], S['status'], S['world'], S['size'], ', '.join(S['tech'])))

# continuity checks: no gaps or overlaps between consecutive shots
for a, b in zip(shots, shots[1:]):
    ea = float(a['beat']['t'].split('-')[1]); sb = float(b['beat']['t'].split('-')[0])
    assert abs(ea - sb) < 1e-6, (a['id'], b['id'], ea, sb)

plan = {'episode': 'american-housing-affordability', 'direction': 2,
        '_note': 'Phase 7D revised plan for approval. Every time is anchored to the Revision 5.2 narration (phase8/narration_r52/data/timing.json: Revision 5.1 with the one authorized c5_03.2 correction); status says what is kept from tests (built), kept with listed fixes (revise) or still to build (new).',
        'duration': 967.26 + 3, 'words': WORDS, 'shots': shots, 'events': events, 'text': texts}
json.dump(plan, open(HERE / 'scene_plan.json', 'w'), indent=1, ensure_ascii=False)
json.dump({'shots': [{'id': s['id'], 't0': float(s['beat']['t'].split('-')[0]), 't1': float(s['beat']['t'].split('-')[1]), 'pace': s['pace']} for s in shots],
           'events': events, 'text': texts, 'words': WORDS}, open(HERE / 'pacing_map.json', 'w'), indent=1, ensure_ascii=False)
with open(HERE / 'shot_table.md', 'w') as f:
    f.write('| seq | shot | from | to | pace | status | world | size | technique |\n|---|---|---|---|---|---|---|---|---|\n')
    for r in rows: f.write(f'| {r[0]} | {r[1]} | {r[2]:.1f} | {r[3]:.1f} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} |\n')
st = {k: sum(1 for s in SHOTS if s['status'] == k) for k in ('built', 'revise', 'new')}
print(len(shots), 'shots', len(events), 'events', len(texts), 'texts', st, f'{shots[0]["beat"]["t"]} … {shots[-1]["beat"]["t"]}')
