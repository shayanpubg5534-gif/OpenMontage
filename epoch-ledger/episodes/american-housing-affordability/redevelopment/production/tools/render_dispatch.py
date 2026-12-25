#!/usr/bin/env python3
"""Memory-aware 1440p chunk renderer with verified incremental backups and resume from the recovery manifest.

A chunk counts as complete only when its copy in the private renders repository is verified (tools/vault.py: push
accepted, remote branch at the new commit, remote blob SHA-1 and size equal to the local file's, SHA-256 in the manifest).
On start it reads the manifest: verified chunks missing locally are restored from the repository (not re-rendered),
local chunks without a verified backup are backed up, and only the rest are rendered.

Memory: the shell's cgroup (13.35 GiB here) counts /dev/shm files as well as processes, and two renders were OOM-killed on
Dec 19. One chunk per process; another process starts only if the cgroup has room for it; below the floor the newest
process is stopped and its chunk requeued. Backups run one at a time beside the renders.

    python3 tools/render_dispatch.py [--size 2560x1440] [--max 2] [--only 4,5] [--log FILE] [--chunk-dir DIR] [--plan]
                                     [--vault-dir REL] [--progress FILE] [--label TEXT] [--section b] [--drop-local 1]

--section b renders section_b.py (chapters 2 to 6) instead of section_a.py. --drop-local 1 removes each local chunk once
its backup is verified in the manifest (and does not restore verified chunks); assembly then restores them just in time.

--vault-dir picks where in the renders repository the chunks are backed up and looked for (default: r1's
finalA/1440p/chunks). A revision renders its changed chunks into a new folder (r2: finalA/1440p_r2/chunks), so no backup
of an earlier revision is ever overwritten; its unchanged chunks are restored from the earlier folder by running this
again with that folder and --only.
"""
import json
import os
import signal
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'tools'))
import importlib                                  # noqa: E402
_SEC = 'section_b' if '--section' in sys.argv and sys.argv[sys.argv.index('--section') + 1] == 'b' else 'section_a'
section_a = importlib.import_module(_SEC)         # noqa: E402  (the section being rendered; the name is kept)
import vault                                      # noqa: E402

GiB = 1 << 30
START_NEED = int(2.9 * GiB)     # free room needed to start one more 1440p process (peak RSS ~2.4 GB + its chunk + its backup)
FLOOR = int(0.8 * GiB)          # below this, stop the newest render process
POLL = 5.0
VAULT_DIR = 'ep006-housing/redevelopment/finalA/1440p/chunks'
PROGRESS = '/dev/shm/w/progress_A_1440p.json'


def cgroup_dir():
    for line in open('/proc/self/cgroup'):
        parts = line.strip().split(':')
        if len(parts) == 3 and parts[1] == 'memory':
            return '/sys/fs/cgroup/memory' + parts[2]
    raise SystemExit('no cgroup v1 memory controller found')


def headroom(cg):
    limit = int(open(os.path.join(cg, 'memory.limit_in_bytes')).read())
    st = dict(line.split() for line in open(os.path.join(cg, 'memory.stat')))
    used = int(st.get('total_rss', st.get('rss', 0))) + int(st.get('total_shmem', st.get('shmem', 0)))
    return limit - used


def main(argv):
    global VAULT_DIR, PROGRESS
    size, mx, only, logp, cdir, plan, label = '2560x1440', 2, None, None, None, False, ''
    drop_local = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--plan':
            plan = True; i += 1; continue
        v = argv[i + 1]
        if a == '--size':
            size = v
        elif a == '--max':
            mx = int(v)
        elif a == '--only':
            only = [int(x) for x in v.split(',')]
        elif a == '--log':
            logp = v
        elif a == '--chunk-dir':
            cdir = v
        elif a == '--vault-dir':
            VAULT_DIR = v.rstrip('/')
        elif a == '--progress':
            PROGRESS = v
        elif a == '--section':
            pass
        elif a == '--drop-local':
            drop_local = v == '1'
        elif a == '--label':
            label = v + ' '
        else:
            raise SystemExit(__doc__)
        i += 2
    W, H = [int(v) for v in size.split('x')]
    d = cdir or os.path.join(section_a.OUT, 'work', '%dx%d' % (W, H))
    os.makedirs(d, exist_ok=True)
    nchunks = (section_a.N + section_a.CHUNK - 1) // section_a.CHUNK
    chunks = list(only if only is not None else range(nchunks))
    log = open(logp, 'a') if logp else sys.stdout
    cg = cgroup_dir()

    def say(msg):
        log.write('%s  %s\n' % (time.strftime('%H:%M:%S', time.gmtime()), msg))
        log.flush()

    def local(c):
        return os.path.join(d, 'chunk_%04d.mp4' % (c * section_a.CHUNK))

    def rel(c):
        return '%s/chunk_%04d.mp4' % (VAULT_DIR, c * section_a.CHUNK)

    man = vault.manifest()['files']
    verified = {c for c in chunks if man.get(rel(c), {}).get('verified')}
    restore = [] if drop_local else [c for c in chunks if c in verified and not os.path.exists(local(c))]
    backup = [c for c in chunks if c not in verified and os.path.exists(local(c))]
    render = [c for c in chunks if c not in verified and not os.path.exists(local(c))]
    say('vault folder %s' % VAULT_DIR)
    say('plan: %d chunks; verified %d (restore %d), back up %d, render %d; up to %d processes'
        % (len(chunks), len(verified), len(restore), len(backup), len(render), mx))
    if plan:
        say('restore %s | back up %s | render %s' % (restore, backup, render))
        return
    for c in restore:
        vault.restore(rel(c), local(c))
        say('chunk %d restored from the vault (sha256 checked)' % c)
    src = subprocess.run(['git', '-C', HERE, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    state = {c: 'verified' for c in verified}

    def save():
        json.dump({'size': size, 'render_code': src, 'updated': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                   'chunks': {str(c): state.get(c, 'todo') for c in chunks}}, open(PROGRESS, 'w'), indent=1)

    save()
    todo, running, tries = list(render), [], {}
    bq, bproc, btries = list(backup), None, {}
    cap, cooldown, t0 = mx, 0.0, time.time()
    while todo or running or bq or bproc:
        # backups: one at a time
        if bproc is not None and bproc[0].poll() is not None:
            p, c = bproc
            bproc = None
            if p.returncode == 0:
                state[c] = 'verified'
                say('chunk %d BACKED UP and verified (%d of %d verified)' % (c, sum(v == 'verified' for v in state.values()), len(chunks)))
                if drop_local and vault.manifest()['files'].get(rel(c), {}).get('verified'):
                    os.remove(local(c))   # standing authorization: local temporary copy removed once its backup is verified
            else:
                btries[c] = btries.get(c, 0) + 1
                state[c] = 'rendered, backup failed'
                say('chunk %d backup FAILED (try %d): %s' % (c, btries[c], (p.stderr.read() or b'').decode(errors='replace')[-300:]))
                if btries[c] < 4:
                    bq.append(c)
            save()
        if bproc is None and bq:
            c = bq.pop(0)
            meta = json.dumps({'render_code': src, 'size': size, 'frames': min(section_a.CHUNK, section_a.N - c * section_a.CHUNK),
                               'first_frame': c * section_a.CHUNK})
            p = subprocess.Popen([sys.executable, os.path.join(HERE, 'tools', 'vault.py'), 'put', local(c), rel(c), '-m',
                                  'EP006 %s %s1440p: chunk_%04d (native %s, CRF %d)' % (_SEC, label, c * section_a.CHUNK, size, getattr(section_a, 'CRF', 12)), '--meta', meta],
                                 cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, start_new_session=True)
            bproc = (p, c)
            state[c] = 'backing up'
        # renders
        for p, c, ts in list(running):
            if p.poll() is not None:
                running.remove((p, c, ts))
                if p.returncode == 0 and os.path.exists(local(c)):
                    state[c] = 'rendered'
                    bq.append(c)
                    say('chunk %d rendered in %.0f s (%d to render, %d running)' % (c, time.time() - ts, len(todo), len(running)))
                else:
                    tries[c] = tries.get(c, 0) + 1
                    say('chunk %d render FAILED rc %s (try %d)' % (c, p.returncode, tries[c]))
                    if tries[c] < 3:
                        todo.insert(0, c)
                save()
        room = headroom(cg)
        if room < FLOOR and running:
            p, c, ts = running.pop()
            p.send_signal(signal.SIGTERM)
            try:
                p.wait(20)
            except subprocess.TimeoutExpired:
                p.kill()
            todo.insert(0, c)
            cap, cooldown = max(1, len(running)), time.time() + 600
            say('headroom %.2f GiB: stopped chunk %d, running %d, cap %d for 10 min' % (room / GiB, c, len(running), cap))
            continue
        if cooldown and time.time() > cooldown:
            cap, cooldown = mx, 0.0
        if todo and len(running) < cap and room > START_NEED:
            c = todo.pop(0)
            p = subprocess.Popen([sys.executable, os.path.join(HERE, _SEC + '.py'), 'chunks', str(W), str(H), '--only', str(c), '--jobs', '1'],
                                 cwd=HERE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
            running.append((p, c, time.time()))
            state[c] = 'rendering'
            save()
            say('chunk %d started (headroom %.2f GiB, running %d)' % (c, room / GiB, len(running)))
            time.sleep(20)
            continue
        time.sleep(POLL)
    n = sum(v == 'verified' for v in state.values())
    say('finished in %.0f s: %d of %d chunks verified in the vault' % (time.time() - t0, n, len(chunks)))


if __name__ == '__main__':
    main(sys.argv[1:])
