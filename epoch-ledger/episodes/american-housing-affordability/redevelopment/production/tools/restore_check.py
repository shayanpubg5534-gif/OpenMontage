#!/usr/bin/env python3
"""Restore test of a vaulted file without writing a second copy (the memory limit counts /dev/shm).

Downloads every part of the vault entry exactly as vault.py restore does (GitHub's blob API), checks each part's git
SHA-1 and size, streams all bytes through SHA-256 and compares the result with the manifest, and with a local copy
when one is given. The same procedure as the r1 master's check (qc/master_restore_check.txt).

    restore_check.py REMOTE_REL [LOCAL_COPY]
"""
import hashlib
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vault  # noqa: E402


def main(rel, local=None):
    ent = vault.manifest()['files'][rel]
    assert ent.get('verified'), 'entry not verified'
    h, n, t0 = hashlib.sha256(), 0, time.time()
    for i, p in enumerate(ent['parts']):
        data = vault.gh('repos/%s/git/blobs/%s' % (vault.REPO, p['git_sha1']), raw=True)
        assert len(data) == p['bytes'], ('short part', p['path'])
        assert hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest() == p['git_sha1'], ('part checksum', p['path'])
        h.update(data)
        n += len(data)
        print('part %d/%d ok  %d bytes  %.0f s' % (i + 1, len(ent['parts']), len(data), time.time() - t0), flush=True)
        del data
    assert n == ent['bytes'], ('total bytes', n, ent['bytes'])
    assert h.hexdigest() == ent['sha256'], 'sha256 mismatch'
    also = ''
    if local:
        assert vault.sha256_file(local) == ent['sha256'], 'local copy differs from the vault'
        also = ' and to the local copy'
    print('RESTORE CHECK PASSED: %s, %d bytes, sha256 %s, identical to the manifest%s (%.0f s)' %
          (rel, n, ent['sha256'], also, time.time() - t0), flush=True)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
