#!/usr/bin/env python3
"""Generate/check a product's pinned governance snapshot without network access."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

SOURCE = 'https://github.com/openUrain/.github'
FILES = ('CORE.md', 'ENGINEERING.md', 'SECURITY.md', 'DELIVERY.md', 'EXCEPTIONS.md')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha_ok(value):
    return isinstance(value, str) and re.fullmatch(r'[0-9a-f]{40}', value) is not None


def git(source, *args):
    return subprocess.check_output(['git', '--no-replace-objects', '-C', str(source), *args],
                                   stderr=subprocess.PIPE, env={**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_TERMINAL_PROMPT': '0'})


def source_files(source, commit):
    require(sha_ok(commit), 'Use a full lowercase 40-character commit SHA')
    require(git(source, 'cat-file', '-t', commit).strip() == b'commit', 'Not a commit')
    result = {}
    for name in FILES:
        path = 'governance/' + name
        entry = git(source, 'ls-tree', commit, '--', path).split(b'\t', 1)[0].split()
        require(len(entry) == 3 and entry[:2] == [b'100644', b'blob'], 'Not a regular source file: ' + path)
        data = git(source, 'cat-file', 'blob', entry[2].decode('ascii'))
        require(data and b'\r' not in data, 'Expected nonempty LF source: ' + path)
        data.decode('utf-8')
        result[name] = data
    return result


def safe_path(path):
    require(not path.is_symlink() and not getattr(path, 'is_junction', lambda: False)(), 'Linked path refused: ' + str(path))


def lock_for(commit, files):
    return {'schema': 1, 'source': SOURCE, 'commit': commit,
            'files': {name: digest(data) for name, data in files.items()}}


def load_local(root):
    folder, lock = root / '.governance', root / 'governance.lock'
    for path in (root, folder, lock):
        safe_path(path)
    require(folder.is_dir() and lock.is_file(), 'Snapshot or lock missing')
    meta = json.loads(lock.read_text(encoding='utf-8'))
    require(isinstance(meta, dict) and set(meta) == {'schema', 'source', 'commit', 'files'}, 'Invalid lock fields')
    require(type(meta['schema']) is int and meta['schema'] == 1 and meta['source'] == SOURCE and sha_ok(meta['commit']), 'Invalid lock version/source/commit')
    require(isinstance(meta['files'], dict) and set(meta['files']) == set(FILES), 'Invalid lock manifest')
    require({p.name for p in folder.iterdir()} == set(FILES), 'Missing or extra snapshot files')
    data = {}
    for name in FILES:
        path = folder / name
        safe_path(path)
        require(path.is_file(), 'Not a regular snapshot file: ' + name)
        data[name] = path.read_bytes()
    require(meta == lock_for(meta['commit'], data), 'Snapshot hash mismatch')
    return meta, data


def check(root, source=None, commit=None):
    meta, data = load_local(root)
    if commit is not None:
        require(sha_ok(commit) and commit == meta['commit'], 'Unexpected pinned commit')
    if source is not None:
        require(data == source_files(source, meta['commit']), 'Snapshot differs from pinned source')
    return meta['commit']


def replace_bytes(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staged = Path(temp.name)
        try:
            temp.write(data)
            temp.close()
            staged.replace(path)
        finally:
            staged.unlink(missing_ok=True)


def sync(root, source, commit):
    safe_path(root)
    require(root.is_dir(), 'Product directory missing')
    folder, lock = root / '.governance', root / 'governance.lock'
    safe_path(folder)
    safe_path(lock)
    if folder.exists() or lock.exists():
        check(root, source=source)  # Refuse damaged or locally rewritten snapshots.
    data = source_files(source, commit)
    folder.mkdir(exist_ok=True)
    # A partial write is detectable because the lock is written last. Restore via Git.
    for name, content in data.items():
        replace_bytes(folder / name, content)
    replace_bytes(lock, (json.dumps(lock_for(commit, data), indent=2, sort_keys=True) + '\n').encode('utf-8'))
    return check(root, source, commit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['sync', 'check'])
    parser.add_argument('--target', type=Path, required=True)
    parser.add_argument('--source', type=Path, help='Trusted local central Git checkout')
    parser.add_argument('--commit', help='Explicit full central commit SHA')
    args = parser.parse_args()
    try:
        if args.action == 'sync':
            require(args.source is not None and args.commit is not None, 'sync requires --source and --commit')
            result = sync(args.target, args.source, args.commit)
        else:
            result = check(args.target, args.source, args.commit)
        print(f'{args.action} OK: {result}')
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'governance: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
