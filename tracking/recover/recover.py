"""Capture and restore reachable Git history. See RECOVERY.md for coverage and exclusions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def check(condition, message):
    if not condition:
        raise ValueError(message)


def clean_env():
    return {"PATH":os.environ["PATH"], "GIT_CONFIG_NOSYSTEM":"1",
            "GIT_CONFIG_GLOBAL":os.devnull, "GIT_NO_REPLACE_OBJECTS":"1",
            "GIT_NO_LAZY_FETCH":"1", "GIT_TERMINAL_PROMPT":"0", "LC_ALL":"C"}

def command(repo, *args):
    return ['git', '-C', str(repo), '-c', 'gc.auto=0', '-c', 'pack.threads=1', '-c', 'pack.window=0', '-c', 'core.packedGitLimit=64m', '-c', 'core.fsmonitor=false',
            '-c', f'core.hooksPath={os.devnull}', *map(str, args)]


def git(repo, *args):
    return subprocess.check_output(command(repo, *args), env=clean_env()).rstrip(b'\n')


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(256 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def inventory(repo):
    def direct_target(name):
        return git(repo, 'symbolic-ref', '--no-recurse', name).decode()

    head = direct_target('HEAD')
    git(repo, 'rev-parse', '--verify', 'HEAD^{commit}')
    rows = git(repo, 'for-each-ref', '--format=%(refname) %(objectname) %(symref)').decode()
    refs = {}
    for row in rows.split('\n'):
        name, oid, target = row.split(' ')
        # %(symref) follows a chain. Preserve each immediate edge.
        refs[name] = [oid, direct_target(name) if target else '']
    return {'HEAD': head, 'refs': refs}


def preflight(repo):
    bare = git(repo, 'rev-parse', '--is-bare-repository') == b'true'
    root = '--absolute-git-dir' if bare else '--show-toplevel'
    check(Path(os.fsdecode(git(repo, 'rev-parse', root))).resolve() == repo, 'supply repository root')
    check(git(repo, 'rev-parse', '--is-shallow-repository') == b'false', 'shallow repository')
    folder = Path(os.fsdecode(git(repo, 'rev-parse', '--absolute-git-dir')))
    keys = git(repo, 'config', '--name-only', '--list').lower().splitlines()
    check(not any(k.endswith((b'.promisor', b'.partialclone', b'.partialclonefilter')) for k in keys)
          and not any((folder / 'objects/pack').glob('*.promisor')), 'partial repository')
    for name in ('worktrees', 'commondir', 'objects/info/alternates', 'info/grafts',
                 'MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'rebase-merge',
                 'rebase-apply', 'sequencer', 'BISECT_START'):
        check(not (folder / name).exists(), 'unsupported Git state ' + name)
    if not bare:
        flags = git(repo, 'ls-files', '-v', '-z').split(b'\0')
        check(all(not f or f[:1] == b'H' for f in flags), 'hidden or nonstandard index state')
        check(not git(repo, 'status', '--porcelain', '--ignored', '--untracked-files=normal',
                      '--ignore-submodules=none'), 'dirty, untracked or ignored files')
    check(not git(repo, 'for-each-ref', 'refs/stash'), 'stash history requires separate capture')
    return inventory(repo)


def check_objects(repo):
    """Inspect every historical tree and blob, including files deleted in later commits."""
    width = len(git(repo, 'rev-parse', 'HEAD')) // 2
    with subprocess.Popen(command(repo, 'cat-file', '--batch', '--batch-all-objects', '--unordered'),
                          stdout=subprocess.PIPE, env=clean_env()) as proc:
        stream = proc.stdout
        try:
            for line in stream:
                _, kind, size = line.split()
                left = int(size)
                if kind == b'tree':
                    tree = stream.read(left)
                    pos = 0
                    while pos < left:
                        check(not tree.startswith(b'160000 ', pos), 'submodule history requires separate capture')
                        pos = tree.index(b'\0', pos) + 1 + width
                    left = 0
                while left:
                    block = stream.read(min(left, 65536))
                    check(block, 'truncated object')
                    if kind == b'blob' and left == int(size):
                        check(not block.startswith((b'version https://git-lfs.github.com/spec/',
                                                    b'version https://hawser.github.com/spec/')),
                              'LFS payloads require separate capture')
                    left -= len(block)
                check(stream.read(1) == b'\n', 'truncated object stream')
        finally:
            stream.close()
        check(proc.wait() == 0, 'Git object inspection failed')


def mirror(source, dest, expected):
    check(not dest.exists(), 'destination exists')
    dest.mkdir(mode=0o700)
    git(dest, 'clone', '--quiet', '--mirror', '--no-local', '--template=', '--', source, '.')
    git(dest, 'config', '--local', '--remove-section', 'remote.origin')
    # A bundle stores IDs but can lose symbolic reference targets.
    refs = inventory(dest)['refs']
    check({k: v[0] for k, v in refs.items()} == {k: v[0] for k, v in expected['refs'].items()},
          'reference IDs differ')
    for key, (_, target) in expected['refs'].items():
        if target:
            git(dest, 'symbolic-ref', key, target)
    git(dest, 'symbolic-ref', 'HEAD', expected['HEAD'])
    check(inventory(dest) == expected, 'restored references differ')
    git(dest, 'fsck', '--full', '--strict', '--no-reflogs')


def capture(repo, dest):
    expected = preflight(repo)
    git(repo, 'fsck', '--full', '--strict', '--no-reflogs')
    dest.mkdir(mode=0o700)
    copy = dest / 'mirror.git'
    mirror(repo, copy, expected)
    check_objects(copy)
    bundle = dest / 'full.bundle'
    git(copy, 'bundle', 'create', '--quiet', bundle, '--all')
    git(copy, 'bundle', 'verify', '--quiet', bundle)
    bundle_digest = sha256(bundle)
    with TemporaryDirectory(dir=dest) as scratch:
        mirror(bundle, Path(scratch) / 'trial.git', expected)
    check(preflight(repo) == expected, 'source changed during capture')
    check(sha256(bundle) == bundle_digest, 'bundle changed during capture')
    data = {'format': 'git-recovery-v1', 'inventory': expected, 'bundle_sha256': bundle_digest}
    manifest = dest / 'manifest.json'
    with manifest.open('x', encoding='utf-8') as file:
        json.dump(data, file, sort_keys=True, indent=2)
    print(sha256(manifest))


def restore(snapshot, dest, digest):
    raw = (snapshot / 'manifest.json').read_bytes()
    check(hashlib.sha256(raw).hexdigest() == digest, 'manifest differs from trusted digest')
    data = json.loads(raw)
    check(data['format'] == 'git-recovery-v1', 'unknown manifest format')
    bundle = snapshot / 'full.bundle'
    check(sha256(bundle) == data['bundle_sha256'], 'bundle digest mismatch')
    mirror(bundle, dest, data['inventory'])
    check(sha256(bundle) == data['bundle_sha256'], 'bundle changed during restore')
    print('Restored and checked all recorded Git references and objects.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['capture', 'restore'])
    parser.add_argument('source', type=Path)
    parser.add_argument('new_destination', type=Path)
    parser.add_argument('manifest_sha256', nargs='?')
    args = parser.parse_args()
    src, dest = args.source.resolve(strict=True), args.new_destination.resolve()
    check(not dest.is_relative_to(src), 'choose a separate destination')
    check(not args.new_destination.is_symlink() and not dest.exists(), 'destination exists')
    if args.action == 'capture':
        check(args.manifest_sha256 is None, 'capture takes two paths')
        capture(src, dest)
    else:
        check(args.manifest_sha256, 'supply the saved manifest digest')
        restore(src, dest, args.manifest_sha256)


if __name__ == '__main__':
    os.umask(0o077)
    for key in list(os.environ):
        if key.startswith('GIT_'):
            del os.environ[key]
    os.environ.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1',
                      GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1',
                      GIT_NO_LAZY_FETCH='1', GIT_ALLOW_PROTOCOL='file')
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f'Recovery stopped. {exc}')
