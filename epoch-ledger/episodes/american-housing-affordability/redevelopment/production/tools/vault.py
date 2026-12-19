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
    vault.py verify [REMOTE_REL ...]          re-check entries against the remote (default: all)
    vault.py restore REMOTE_REL DEST          download the parts, join them, check SHA-256, write DEST
    vault.py status [PREFIX]                  list manifest entries
    vault.py has REMOTE_REL                   exit 0 if the manifest has a verified entry for it

Manifest: ep006-housing/redevelopment/finalA/MANIFEST.json in the renders repository (and a local copy in
/dev/shm/w/vault_manifest.json). A future session reads it to restore verified files instead of re-rendering them.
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
BRANCH = 'claude/pensive-darwin-9kc9yq'
RR = os.environ.get('VAULT_CLONE', '/dev/shm/w/rr')
TMP = os.environ.get('VAULT_TMP', '/dev/shm/w/tmp')
MANIFEST = 'ep006-housing/redevelopment/finalA/MANIFEST.json'
LOCAL_MANIFEST = '/dev/shm/w/vault_manifest.json'
PART = 90 * 1024 * 1024
TRAILER = ('\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n'
           'Claude-Session: https://claude.ai/code/session_01M6wjYrAn2gzx2o8v331nr1\n')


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


def git(*args, input=None, extra=None, check=True, allow_growth=0):
    """git in the clone, with lazy fetching of missing blobs switched off (remote.origin.promisor=false): a step that
    would need a blob the clone does not have fails instead of downloading the repository. A size guard backs that up."""
    before = git_size()
    r = subprocess.run(['git', '-C', RR, '-c', 'remote.origin.promisor=false', *args], input=input, capture_output=True, env=env(extra))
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
        return {'about': 'Recovery manifest for EP006 section A (native 2560x1440). Each entry: SHA-256 of the whole file, '
                         'its parts (path, bytes, git blob SHA-1) in the renders repository, the commit that added it, '
                         'and when it was verified. Restore with production/tools/vault.py restore.', 'files': {}}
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
        idx = os.path.join(TMP, 'vault_index_%d' % os.getpid())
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


def _commit_manifest(man, message):
    for attempt in range(5):
        tip = remote_tip()
        cur = read_manifest(tip)
        for k, v in man['files'].items():          # merge, in case another push landed in between
            if v.get('verified') or k not in cur['files']:
                cur['files'][k] = v
        mj = json.dumps(cur, indent=1, sort_keys=True).encode()
        od, oex = opdir_env('manifest')
        msha = git('hash-object', '-w', '--stdin', input=mj, extra=oex).stdout.decode().strip()
        idx = os.path.join(TMP, 'vault_index_%d' % os.getpid())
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
    for rel, ent in man['files'].items():
        if not ent.get('verified'):
            continue
        for p in ent['parts']:
            f = os.path.join(RR, '.git', 'objects', p['git_sha1'][:2], p['git_sha1'][2:])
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
