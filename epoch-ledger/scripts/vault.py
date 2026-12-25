#!/usr/bin/env python3
"""Verified incremental backups to the private renders repository, a recovery manifest, and restore.

Every finished render chunk (and the mix, the masters, the review copy) is pushed to
shayanpubg5534-gif/openmontage-renders, branch claude/pensive-darwin-9kc9yq, as soon as it exists. A file counts as backed
up only after verification: the push is accepted, the branch on GitHub points at the new commit, and the remote tree
lists every part at the expected path with the same git blob SHA-1 and byte size (GitHub stores an object under the
SHA-1 of its content, so a matching SHA-1 proves the remote copy is the same bytes). The manifest also records each
file's SHA-256, which restore checks after downloading.

How the commit is made: plumbing on top of the remote branch's current tip (read-tree of the tip, add the new paths,
write-tree, commit-tree with the tip as parent, push the commit to the branch). Every existing file stays in the tree;
nothing is ever removed or rewritten, and the push is a fast-forward. The clone is shallow and blob-less, so only the
new files' objects are stored locally. GitHub refuses files over 100 MiB, so files are stored in parts of 90 MiB.

    vault.py put LOCAL REMOTE_REL [LOCAL REMOTE_REL ...] -m MESSAGE [--meta JSON]
    vault.py put-big LOCAL REMOTE_REL -m MESSAGE [--meta JSON] [--batch 6]
                                              a file over 2 GB (GitHub's push limit): parts pushed and verified in
                                              batches, each batch's local copy removed once recorded; resumable
    vault.py verify [REMOTE_REL ...]          re-check entries against the remote (default: all)
    vault.py restore REMOTE_REL DEST          download the parts, join them, check SHA-256, write DEST
    vault.py status [PREFIX]                  list manifest entries
    vault.py has REMOTE_REL                   exit 0 if the manifest has a verified entry for it

Set per episode: VAULT_MANIFEST, the manifest's path in the renders repository (for example ep007-topic/MANIFEST.json),
VAULT_BRANCH, VAULT_TRAILER (lines for the commit messages); VAULT_WORK is the local working folder (default /dev/shm/w).
The manifest also has a local copy, VAULT_WORK/vault_manifest.json. A future session reads it to restore verified files instead of re-rendering them.
"""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

REMOTE = 'https://github.com/shayanpubg5534-gif/openmontage-renders'
REPO = 'shayanpubg5534-gif/openmontage-renders'
BRANCH = os.environ.get('VAULT_BRANCH', 'claude/pensive-darwin-9kc9yq')
WORK = os.environ.get('VAULT_WORK', '/dev/shm/w')
RR = os.environ.get('VAULT_CLONE', os.path.join(WORK, 'rr'))
TMP = os.environ.get('VAULT_TMP', os.path.join(WORK, 'tmp'))
MANIFEST = os.environ.get('VAULT_MANIFEST', '')
if not MANIFEST and len(sys.argv) > 1 and __name__ == '__main__':
    sys.exit('set VAULT_MANIFEST to this episode\'s manifest path in the renders repository, for example ep007-topic/MANIFEST.json')
LOCAL_MANIFEST = os.path.join(WORK, 'vault_manifest.json')
PART = int(os.environ.get("VAULT_PART_BYTES", 90 * 1024 * 1024))   # override only for tests
TRAILER = os.environ.get('VAULT_TRAILER', '')
TRAILER = '\n\n' + TRAILER + '\n' if TRAILER else ''


def env(extra=None):
    e = dict(os.environ)
    e['TMPDIR'] = TMP
    e.pop('GIT_INDEX_FILE', None)
    if extra:
        e.update(extra)
    return e


def git_size():
    n = 0
    for root, _, files in os.walk(os.path.join(RR, '.git', 'objects')):
        for f in files:
            try:
                n += os.path.getsize(os.path.join(root, f))
            except OSError:
                pass
    return n


# video and FLAC do not compress: no deltas, no second compression. Without this a push of a 600 MB segment searched for
# deltas between its 90 MiB parts for many minutes and took up to 1 GB of memory (Episode 006); with it, about a minute.
MEDIA = ['-c', 'core.bigFileThreshold=8m', '-c', 'core.compression=0', '-c', 'pack.window=0', '-c', 'pack.threads=1']


def git(*args, input=None, extra=None, check=True, allow_growth=0):
    """git in the clone, with lazy fetching of missing blobs switched off (remote.origin.promisor=false): a step that
    would need a blob the clone does not have fails instead of downloading the repository. A size guard backs that up."""
    before = git_size()
    r = subprocess.run(['git', '-C', RR, '-c', 'remote.origin.promisor=false', *MEDIA, *args], input=input, capture_output=True, env=env(extra))
    grown = git_size() - before
    if grown > allow_growth + (64 << 20):
        raise RuntimeError('git %s grew the clone by %d MB: stopped (no repository downloads allowed)' % (args[0], grown >> 20))
    if check and r.returncode != 0:
        raise RuntimeError('git %s failed: %s' % (' '.join(args[:3]), r.stderr.decode(errors='replace')[-800:]))
    return r


def ensure_clone():
    if not os.path.isdir(os.path.join(RR, '.git')):
        os.makedirs(TMP, exist_ok=True)
        subprocess.run(['git', 'clone', '-q', '--filter=blob:none', '--depth', '1', '--sparse', '--branch', BRANCH, REMOTE, RR],
                       check=True, env=env())


def remote_tip():
    before = git_size()
    subprocess.run(['git', '-C', RR, 'fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', BRANCH], check=True, env=env())
    assert git_size() - before < (64 << 20), 'fetch downloaded blobs'
    return git('rev-parse', 'FETCH_HEAD').stdout.decode().strip()


def read_manifest(tip):
    r = subprocess.run(['gh', 'api', '-H', 'Accept: application/vnd.github.raw', 'repos/%s/contents/%s?ref=%s' % (REPO, MANIFEST, tip)],
                       capture_output=True)
    if r.returncode != 0:
        return {'about': 'Recovery manifest. Each entry: SHA-256 of the whole file, '
                         'its parts (path, bytes, git blob SHA-1) in the renders repository, the commit that added it, '
                         'and when it was verified. Restore with epoch-ledger/scripts/vault.py restore.', 'files': {}}
    return json.loads(r.stdout)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def gh(path, raw=False):
    cmd = ['gh', 'api', path]
    if raw:
        cmd[2:2] = ['-H', 'Accept: application/vnd.github.raw']
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError('gh api %s failed: %s' % (path, r.stderr.decode(errors='replace')[-400:]))
    return r.stdout if raw else json.loads(r.stdout)


def remote_entry(commit, path, cache):
    """(sha, size) of PATH in the remote tree of COMMIT, walking one directory at a time through the API."""
    tree = cache.get(('commit', commit))
    if tree is None:
        tree = gh('repos/%s/git/commits/%s' % (REPO, commit))['tree']['sha']
        cache[('commit', commit)] = tree
    parts = path.split('/')
    for i, name in enumerate(parts):
        key = ('tree', tree)
        if key not in cache:
            cache[key] = {e['path']: e for e in gh('repos/%s/git/trees/%s' % (REPO, tree))['tree']}
        e = cache[key].get(name)
        if e is None:
            return None
        if i < len(parts) - 1:
            tree = e['sha']
        else:
            return e['sha'], e.get('size')


class Lock:
    """One vault operation at a time on the clone (the dispatcher's chunk backups and manual backups share it)."""
    def __enter__(self):
        os.makedirs(TMP, exist_ok=True)
        self.f = open(os.path.join(TMP, 'vault.lock'), 'w')
        fcntl.flock(self.f, fcntl.LOCK_EX)
        return self

    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def put(pairs, message, meta=None):
    ensure_clone()
    with Lock():
        return _put(pairs, message, meta)


def opdir_env(tag):
    """A fresh object directory for one operation: the new blobs, trees and commit are written there (reading the
    clone's own objects through alternates), so once GitHub has verified them and the manifest records it, the whole
    folder, the only local temporary copy, can be removed without touching the clone itself."""
    d = os.path.join(TMP, 'vaultops', '%s_%d_%d' % (tag, os.getpid(), int(time.time() * 1000)))
    os.makedirs(os.path.join(d, 'info'), exist_ok=True)
    os.makedirs(os.path.join(d, 'pack'), exist_ok=True)
    return d, {'GIT_OBJECT_DIRECTORY': d, 'GIT_ALTERNATE_OBJECT_DIRECTORIES': os.path.join(RR, '.git', 'objects')}


def remove_verified_copy(d, what):
    """Remove an operation's temporary object folder: only called after remote verification and the manifest record
    (user's standing authorization of Dec 19: local temporary backup copies, once verified by checksum and size and
    recorded in the manifest). Logged."""
    n = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
    shutil.rmtree(d)
    with open(os.path.join(TMP, 'vault_cleanup.log'), 'a') as f:
        f.write('%s  removed local temporary copy %s (%d MB): %s\n' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), os.path.basename(d), n >> 20, what))


def _put(pairs, message, meta=None):
    od, oex = opdir_env('put')
    staged = []
    for local, rel in pairs:
        size = os.path.getsize(local)
        whole = sha256_file(local)
        parts = []
        with open(local, 'rb') as f:
            k = 0
            while True:
                data = f.read(PART)
                if not data and k > 0:
                    break
                path = rel if size <= PART else '%s.part%03d' % (rel, k + 1)
                sha = git('hash-object', '-w', '--stdin', input=data, extra=oex).stdout.decode().strip()
                parts.append({'path': path, 'bytes': len(data), 'git_sha1': sha})
                k += 1
                if size <= PART:
                    break
        staged.append((rel, {'bytes': size, 'sha256': whole, 'parts': parts, 'meta': meta or {}}))
    for attempt in range(5):
        tip = remote_tip()
        man = read_manifest(tip)
        idx = os.path.join(od, 'index')            # inside the operation folder, removed with it
        ex = dict(oex, GIT_INDEX_FILE=idx)
        git('read-tree', tip, extra=ex)
        for rel, ent in staged:
            for p in ent['parts']:
                git('update-index', '--add', '--cacheinfo', '100644,%s,%s' % (p['git_sha1'], p['path']), extra=ex)
        for rel, ent in staged:
            man['files'][rel] = dict(ent, verified=None)
        mj = json.dumps(man, indent=1, sort_keys=True).encode()
        msha = git('hash-object', '-w', '--stdin', input=mj, extra=oex).stdout.decode().strip()
        git('update-index', '--add', '--cacheinfo', '100644,%s,%s' % (msha, MANIFEST), extra=ex)
        tree = git('write-tree', '--missing-ok', extra=ex).stdout.decode().strip()
        commit = git('commit-tree', tree, '-p', tip, input=(message + TRAILER).encode(), extra=oex).stdout.decode().strip()
        r = git('push', '-q', '--no-verify', '--no-thin', 'origin', '%s:refs/heads/%s' % (commit, BRANCH), check=False, extra=oex)
        if r.returncode == 0:
            break
        time.sleep(2 ** attempt * 2)
    else:
        raise RuntimeError('push failed: ' + r.stderr.decode(errors='replace')[-800:])
    # verification against the remote
    out = git('ls-remote', 'origin', 'refs/heads/' + BRANCH).stdout.decode().split()
    assert out and out[0] == commit, ('remote branch is not at the pushed commit', out, commit)
    cache = {}
    for rel, ent in staged:
        for p in ent['parts']:
            got = remote_entry(commit, p['path'], cache)
            assert got is not None and got[0] == p['git_sha1'] and int(got[1]) == p['bytes'], ('remote mismatch', p, got)
    got = remote_entry(commit, MANIFEST, cache)
    assert got is not None and got[0] == msha, ('manifest mismatch', got, msha)
    # record verification in the manifest (a small follow-up commit), and keep a local copy
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    for rel, ent in staged:
        man['files'][rel]['verified'] = stamp
        man['files'][rel]['commit'] = commit
    _commit_manifest(man, 'vault: verified %s' % ', '.join(rel.split('/')[-1] for rel, _ in staged))
    remove_verified_copy(od, ', '.join(rel for rel, _ in staged))
    for rel, ent in staged:
        print('verified %s  %d bytes  sha256 %s  %d part(s)  commit %s' % (rel, ent['bytes'], ent['sha256'][:16], len(ent['parts']), commit[:10]))
    return commit


def put_big(local, rel, message, meta=None, batch=6):
    ensure_clone()
    with Lock():
        return _put_big(local, rel, message, meta, batch)


def _put_big(local, rel, message, meta, batch):
    """A file too large for one push (GitHub refuses pushes over 2 GB): its 90 MiB parts go up BATCH at a time, each
    batch in its own commit. After every batch the new parts are verified on GitHub (blob SHA-1 and size) and the manifest
    records the file as partial with the verified parts so far; only then is that batch's local temporary copy removed.
    So at most one batch (6 x 90 MiB) is ever held twice locally. The last step re-checks every part against the final
    branch tip and marks the file verified. A run that stops midway resumes after the last recorded part."""
    size = os.path.getsize(local)
    if size <= PART * batch:
        return _put([(local, rel)], message, meta)
    whole = sha256_file(local)
    nparts = (size + PART - 1) // PART
    prev = read_manifest(remote_tip())['files'].get(rel)
    done, commits = [], []
    if prev and prev.get('sha256') == whole:
        if prev.get('verified'):
            print('already verified %s' % rel)
            return prev.get('commit')
        done, commits = list(prev.get('parts', [])), list(prev.get('commits', []))
    entry = {'bytes': size, 'sha256': whole, 'meta': meta or {}, 'verified': None}
    with open(local, 'rb') as f:
        k = len(done)
        f.seek(k * PART)
        while k < nparts:
            od, oex = opdir_env('putbig')
            new = []
            for _ in range(batch):
                if k >= nparts:
                    break
                data = f.read(PART)
                sha = git('hash-object', '-w', '--stdin', input=data, extra=oex).stdout.decode().strip()
                new.append({'path': '%s.part%03d' % (rel, k + 1), 'bytes': len(data), 'git_sha1': sha})
                k += 1
            data = None
            for attempt in range(5):
                tip = remote_tip()
                idx = os.path.join(od, 'index')            # inside the operation folder, removed with it
                ex = dict(oex, GIT_INDEX_FILE=idx)
                git('read-tree', tip, extra=ex)
                for p in new:
                    git('update-index', '--add', '--cacheinfo', '100644,%s,%s' % (p['git_sha1'], p['path']), extra=ex)
                tree = git('write-tree', '--missing-ok', extra=ex).stdout.decode().strip()
                msg = '%s (parts %d to %d of %d)' % (message, k - len(new) + 1, k, nparts)
                commit = git('commit-tree', tree, '-p', tip, input=(msg + TRAILER).encode(), extra=oex).stdout.decode().strip()
                r = git('-c', 'core.bigFileThreshold=32m', 'push', '-q', '--no-verify', '--no-thin', 'origin',
                        '%s:refs/heads/%s' % (commit, BRANCH), check=False, extra=oex)
                if r.returncode == 0:
                    break
                time.sleep(2 ** attempt * 2)
            else:
                raise RuntimeError('push failed: ' + r.stderr.decode(errors='replace')[-800:])
            out = git('ls-remote', 'origin', 'refs/heads/' + BRANCH).stdout.decode().split()
            assert out and out[0] == commit, ('remote branch is not at the pushed commit', out, commit)
            cache = {}
            for p in new:
                got = remote_entry(commit, p['path'], cache)
                assert got is not None and got[0] == p['git_sha1'] and int(got[1]) == p['bytes'], ('remote mismatch', p, got)
            done += new
            commits.append(commit)
            stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
            ent = dict(entry, parts=done, commits=commits, partial='%d of %d parts verified %s' % (len(done), nparts, stamp))
            _commit_manifest({'files': {rel: ent}}, 'vault: %s, %d of %d parts verified' % (rel.split('/')[-1], len(done), nparts), force=(rel,))
            remove_verified_copy(od, '%s parts %d to %d' % (rel, k - len(new) + 1, k))
            print('  %s: parts %d to %d of %d verified (commit %s)' % (rel.split('/')[-1], k - len(new) + 1, k, nparts, commit[:10]), flush=True)
    assert sum(p['bytes'] for p in done) == size and len(done) == nparts
    tip = remote_tip()
    cache = {}
    for p in done:
        got = remote_entry(tip, p['path'], cache)
        assert got is not None and got[0] == p['git_sha1'] and int(got[1]) == p['bytes'], ('final check', p, got)
    stamp = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    ent = dict(entry, parts=done, commits=commits, commit=commits[-1], verified=stamp)
    _commit_manifest({'files': {rel: ent}}, 'vault: verified %s (%d parts)' % (rel.split('/')[-1], nparts), force=(rel,))
    print('verified %s  %d bytes  sha256 %s  %d part(s) in %d commits' % (rel, size, whole[:16], nparts, len(commits)))
    return commits[-1]


def _commit_manifest(man, message, force=()):
    for attempt in range(5):
        tip = remote_tip()
        cur = read_manifest(tip)
        for k, v in man['files'].items():          # merge, in case another push landed in between
            if v.get('verified') or k not in cur['files'] or k in force:
                cur['files'][k] = v
        mj = json.dumps(cur, indent=1, sort_keys=True).encode()
        od, oex = opdir_env('manifest')
        msha = git('hash-object', '-w', '--stdin', input=mj, extra=oex).stdout.decode().strip()
        idx = os.path.join(od, 'index')            # inside the operation folder, removed with it
        ex = dict(oex, GIT_INDEX_FILE=idx)
        git('read-tree', tip, extra=ex)
        git('update-index', '--add', '--cacheinfo', '100644,%s,%s' % (msha, MANIFEST), extra=ex)
        tree = git('write-tree', '--missing-ok', extra=ex).stdout.decode().strip()
        commit = git('commit-tree', tree, '-p', tip, input=(message + TRAILER).encode(), extra=oex).stdout.decode().strip()
        r = git('push', '-q', '--no-verify', '--no-thin', 'origin', '%s:refs/heads/%s' % (commit, BRANCH), check=False, extra=oex)
        if r.returncode == 0:
            open(LOCAL_MANIFEST, 'wb').write(mj)
            got = remote_entry(commit, MANIFEST, {})
            assert got is not None and got[0] == msha
            remove_verified_copy(od, 'manifest ' + message)
            return commit
        time.sleep(2 ** attempt * 2)
    raise RuntimeError('manifest push failed')


def prune_local():
    """Remove loose objects in the clone that are local temporary copies of verified manifest parts (left by backups made
    before per-operation folders). Only exact blob ids listed as verified; nothing else in the clone is touched."""
    man = manifest()
    n, b = 0, 0
    dirs = [os.path.join(RR, '.git', 'objects')]
    # operation folders left by a backup that stopped midway (its process is gone): only the part objects the manifest
    # lists as verified on GitHub are removed (a partial entry lists only verified parts); anything else stays
    ops = os.path.join(TMP, 'vaultops')
    for d in sorted(os.listdir(ops)) if os.path.isdir(ops) else []:
        try:
            os.kill(int(d.split('_')[1]), 0)
            continue                                   # still running
        except (ProcessLookupError, ValueError, IndexError):
            dirs.append(os.path.join(ops, d))
    for rel, ent in man['files'].items():
        if not (ent.get('verified') or ent.get('partial')):
            continue
        for p in ent['parts']:
            for od in dirs:
                f = os.path.join(od, p['git_sha1'][:2], p['git_sha1'][2:])
                if os.path.exists(f):
                    b += os.path.getsize(f)
                    os.remove(f)
                    n += 1
    with open(os.path.join(TMP, 'vault_cleanup.log'), 'a') as f:
        f.write('%s  pruned %d loose objects (%d MB), all verified manifest parts\n' % (time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), n, b >> 20))
    print('pruned %d verified local copies, %d MB' % (n, b >> 20))


def manifest():
    ensure_clone()
    return read_manifest(remote_tip())


def verify(rels=None):
    ensure_clone()
    tip = remote_tip()
    man = read_manifest(tip)
    cache, bad = {}, 0
    for rel, ent in sorted(man['files'].items()):
        if rels and rel not in rels:
            continue
        for p in ent['parts']:
            got = remote_entry(tip, p['path'], cache)
            ok = got is not None and got[0] == p['git_sha1'] and int(got[1]) == p['bytes']
            bad += not ok
            print('%s  %s' % ('ok ' if ok else 'BAD', p['path']))
    print('%d bad' % bad)
    return bad == 0


def restore(rel, dest):
    man = manifest()
    ent = man['files'].get(rel)
    if not ent or not ent.get('verified'):
        raise SystemExit('no verified entry for %s' % rel)
    part = dest + '.restore.part'
    h = hashlib.sha256()
    with open(part, 'wb') as f:
        for p in ent['parts']:
            data = gh('repos/%s/git/blobs/%s' % (REPO, p['git_sha1']), raw=True)
            assert len(data) == p['bytes'], ('short part', p['path'], len(data))
            gs = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
            assert gs == p['git_sha1'], ('part checksum', p['path'])
            h.update(data)
            f.write(data)
    assert h.hexdigest() == ent['sha256'], ('sha256 mismatch after restore', rel)
    os.replace(part, dest)
    print('restored %s -> %s  %d bytes  sha256 ok' % (rel, dest, ent['bytes']))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    cmd = a.pop(0)
    if cmd == 'put':
        msg, meta = 'vault backup', None
        if '-m' in a:
            i = a.index('-m'); msg = a[i + 1]; del a[i:i + 2]
        if '--meta' in a:
            i = a.index('--meta'); meta = json.loads(a[i + 1]); del a[i:i + 2]
        put(list(zip(a[0::2], a[1::2])), msg, meta)
    elif cmd == 'put-big':
        msg, meta, batch = 'vault backup', None, 6
        if '-m' in a:
            i = a.index('-m'); msg = a[i + 1]; del a[i:i + 2]
        if '--meta' in a:
            i = a.index('--meta'); meta = json.loads(a[i + 1]); del a[i:i + 2]
        if '--batch' in a:
            i = a.index('--batch'); batch = int(a[i + 1]); del a[i:i + 2]
        put_big(a[0], a[1], msg, meta, batch)
    elif cmd == 'verify':
        sys.exit(0 if verify(a or None) else 1)
    elif cmd == 'restore':
        restore(a[0], a[1])
    elif cmd == 'status':
        m = manifest()
        for rel, ent in sorted(m['files'].items()):
            if not a or rel.startswith(a[0]):
                print('%-70s %11d  %s  %s' % (rel, ent['bytes'], ent['sha256'][:12], ent.get('verified')))
    elif cmd == 'prune-local':
        with Lock():
            prune_local()
    elif cmd == 'has':
        e = manifest()['files'].get(a[0])
        sys.exit(0 if e and e.get('verified') else 1)
    else:
        raise SystemExit(__doc__)
