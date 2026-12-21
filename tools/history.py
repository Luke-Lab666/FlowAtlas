"""Compute local, reversible release diffs for the website and the replay tool."""
import argparse
import io
import json
import re
import subprocess
import tarfile
from pathlib import Path

import check

BASELINES = {
    'v2.2.0': '97d6678746da9583ca2807a49772ca33a516ead5',
    'v2.1.1': 'e7f82636a3d7ede3dd5312f695bf1ec48e118772',
}
FOLDERS = ('Surge', 'Specific', 'Bundles', 'Regions/APNIC')


def read_version(root, ref):
    if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_./-]*', ref):
        raise ValueError('无效版本标识')
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=root, stderr=subprocess.DEVNULL)
    commit = git('rev-parse', '--verify', ref + '^{commit}').decode().strip()
    archive = git('archive', '--format=tar', commit, '--', *FOLDERS)
    with tarfile.open(fileobj=io.BytesIO(archive), mode='r:') as tar:
        files = {p.name: tar.extractfile(p).read() for p in tar if p.isfile() and p.name.endswith('.list')}
    return commit, files


def canonical(data):
    return [s.strip() for s in data.decode('ascii').splitlines() if s.strip() and not s.startswith(('#', ';', '//'))]


def changes(old, new):
    records = {}
    for path in sorted(old.keys() | new.keys()):
        if old.get(path) == new.get(path):
            continue
        before = canonical(old.get(path,b''))
        after = canonical(new.get(path,b''))
        a, b = set(before), set(after)
        if a == b:
            continue
        status = 'added' if path not in old else 'removed' if path not in new else 'changed'
        records[path] = dict(status=status, before=len(a), after=len(b),
                             plus=sorted(b-a), minus=sorted(a-b))
    return records


def site_history(root, current):
    if not (root / '.git').exists():
        return []
    result = []
    for version, ref in BASELINES.items():
        try:
            commit, previous = read_version(root, ref)
        except subprocess.CalledProcessError:
            # A source archive or shallow CI clone may lack the selected releases.
            continue
        result.append(dict(version=version, commit=commit, changes=changes(previous, current)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base')
    parser.add_argument('head', nargs='?', default='HEAD')
    args = parser.parse_args()
    base, before = read_version(check.ROOT, args.base)
    head, after = read_version(check.ROOT, args.head)
    print(json.dumps(dict(base=base, head=head, changes=changes(before, after)), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
