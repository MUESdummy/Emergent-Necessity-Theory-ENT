"""Reconstruct the reviewed wiki tree. No network or publication."""
import argparse
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PARENT = 'c09af60f649f20764e9a5e08e978cb752e127cff'
BASE = 'd842038a3d6020c558bd5a9c50b20d7ed03d405d'
TARGET = '672054f8c1a56b55f1069579511df98a599c656f'


def git(folder, *args):
    return subprocess.check_output(['git', '--no-replace-objects', '-C', str(folder), *args]).decode().strip()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def stage(folder):
    record = json.loads((HERE / 'navigation.json').read_bytes())
    require((record['wiki_parent'], record['parent_tree'], record['reviewed_tree']) ==
            (PARENT, BASE, TARGET), 'edition mismatch')
    require(git(folder, 'rev-parse', 'HEAD') == PARENT and
            git(folder, 'rev-parse', 'HEAD^{tree}') == BASE, 'unexpected wiki parent')
    require(not git(folder, 'status', '--porcelain'), 'use a clean checkout')
    pages = {}
    for edit in record['changes']:
        name = edit['page']
        p = folder / name
        require(p.name == name and p.suffix == '.md' and not p.is_symlink(), 'invalid page')
        if name not in pages:
            pages[name] = p.read_bytes().decode('utf-8')
        before, after = edit['find'], edit['replace']
        require(before and before != after and pages[name].count(before) == edit['count'] == 1,
                'missing or ambiguous text in ' + name)
        pages[name] = pages[name].replace(before, after)
    require(len(pages) == 10 and len(record['changes']) == 15, 'different scope')
    for name, text in pages.items():
        (folder / name).write_bytes(text.encode('utf-8'))
    git(folder, 'add', '--', *pages)
    git(folder, 'diff', '--cached', '--check')
    require(git(folder, 'write-tree') == TARGET, 'unexpected result')
    print('15 changes on 10 pages and navigation files. Verified wiki tree', TARGET)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path, help='local ENT wiki clone containing the reviewed parent')
    parser.add_argument('--stage', action='store_true', help='stage in a disposable checkout at the exact parent')
    opts = parser.parse_args()
    source = opts.checkout.resolve()
    if opts.stage:
        stage(source)
    else:
        with TemporaryDirectory() as tmp:
            copy = Path(tmp) / 'wiki'
            git(tmp, 'clone', '--quiet', '--local', '--no-hardlinks', '--no-checkout', str(source), str(copy))
            git(copy, 'checkout', '--quiet', '--detach', PARENT)
            stage(copy)


if __name__ == '__main__':
    main()
