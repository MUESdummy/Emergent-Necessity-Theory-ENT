"""Offline black-box tests using disposable repositories."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class Recovery(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / 'source'
        self.snapshot = self.root / 'snapshot'
        self.restored = self.root / 'restored.git'
        self.repo.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1')
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'Example')
        self.git('config', 'user.email', 'test@example.invalid')
        (self.repo / 'سؤال').write_bytes('نَعَمْ ≠ بَلَى\r\n'.encode())
        self.commit()
        self.git('tag', '-a', 'v1', '-m', 'archive')
        self.git('branch', 'duplicate')
        self.git('update-ref', 'refs/remotes/test/main', 'HEAD')
        self.git('symbolic-ref', 'refs/remotes/test/HEAD', 'refs/remotes/test/main')
        (self.repo / 'data.bin').write_bytes(bytes(range(256)) * 512)
        self.commit()
        self.git('notes', 'add', '-m', 'note')

    def git(self, *args, repo=None):
        return subprocess.check_output(['git', *args], cwd=repo or self.repo, env=self.env)

    def commit(self):
        self.git('add', '.')
        self.git('commit', '-qm', 'sample')

    def cli(self, *args, reject=None):
        result = subprocess.run([sys.executable, Path(__file__).with_name('recover.py'), *args],
                                capture_output=True, text=True, env=self.env)
        if reject is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(reject, result.stderr)
        return result.stdout.strip()

    def capture(self, **kwargs):
        return self.cli('capture', self.repo, self.snapshot, **kwargs)

    def test_large_bundle_digest(self):
        # Exercise the real CLI on a Git bundle spanning several reads.
        (self.repo / 'binary').write_bytes(os.urandom(524289))
        self.commit()
        self.capture()
        manifest = json.loads((self.snapshot / 'manifest.json').read_bytes())
        bundle = (self.snapshot / 'full.bundle').read_bytes()
        self.assertGreater(len(bundle), 524288)
        self.assertEqual(manifest['bundle_sha256'], hashlib.sha256(bundle).hexdigest())

    def test_round_trip(self):
        self.git('branch', 'same-tip')
        self.git('symbolic-ref', 'refs/heads/alias', 'refs/heads/main')
        self.git('symbolic-ref', 'refs/heads/nested', 'refs/heads/alias')
        digest = self.capture()
        self.assertEqual(digest, hashlib.sha256((self.snapshot / 'manifest.json').read_bytes()).hexdigest())
        self.cli('restore', self.snapshot, self.restored, digest)
        for repo in [self.snapshot / 'mirror.git', self.restored]:
            for command in [('show-ref', '--head', '-d'), ('symbolic-ref', 'HEAD'),
                            ('symbolic-ref', '--no-recurse', 'refs/heads/nested'),
                            ('symbolic-ref', 'refs/remotes/test/HEAD'), ('show', 'HEAD:سؤال'),
                            ('show', 'HEAD:data.bin'), ('notes', 'show')]:
                self.assertEqual(self.git(*command, repo=repo), self.git(*command))
            self.assertEqual(self.git('remote', repo=repo), b'')

    def test_tamper_and_overwrite(self):
        digest = self.capture()
        self.capture(reject='exists')
        self.cli('restore', self.snapshot, self.restored, '0' * 64, reject='manifest')
        with (self.snapshot / 'full.bundle').open('ab') as file:
            file.write(b'changed')
        self.cli('restore', self.snapshot, self.restored, digest, reject='bundle')
        self.assertFalse(self.restored.exists())

    def test_dirty(self):
        self.git('config', 'status.showUntrackedFiles', 'no')
        (self.repo / 'unsaved').write_text('data')
        self.capture(reject='dirty')
        (self.repo / '.git/info/exclude').write_text('unsaved\n')
        self.capture(reject='dirty')
        (self.repo / 'unsaved').unlink()
        (self.repo / 'data.bin').write_bytes(b'lost')
        self.capture(reject='dirty')
        self.git('update-index', '--assume-unchanged', 'data.bin')
        self.capture(reject='hidden')

    def test_old_lfs(self):
        path = self.repo / 'previous'
        path.write_text('version https://git-lfs.github.com/spec/v1\noid sha256:' + 'a'*64 + '\nsize 2\n')
        self.commit()
        path.unlink()
        self.commit()
        self.capture(reject='LFS')
        self.assertFalse((self.snapshot / 'manifest.json').exists())

    def test_old_gitlink(self):
        self.git('update-index', '--add', '--cacheinfo', '160000',
                 self.git('rev-parse', 'HEAD').strip().decode(), 'child')
        self.git('commit', '-qm', 'link')
        self.git('update-index', '--force-remove', 'child')
        self.git('commit', '-qm', 'remove')
        self.capture(reject='submodule')

    def test_bare(self):
        bare = self.root / 'bare.git'
        self.git('clone', '--mirror', '-q', self.repo, bare)
        digest = self.cli('capture', bare, self.snapshot)
        self.cli('restore', self.snapshot, self.restored, digest)
        self.assertEqual(self.git('show-ref', repo=bare), self.git('show-ref', repo=self.restored))

    def test_hidden_refs(self):
        self.git('config', 'uploadpack.hideRefs', 'refs/tags/')
        self.capture(reject='reference IDs differ')

    def test_stash(self):
        (self.repo / 'data.bin').write_bytes(b'stash')
        self.git('stash', '-q')
        self.capture(reject='stash')

    def test_missing_blob(self):
        oid = self.git('rev-parse', 'HEAD:data.bin').strip().decode()
        (self.repo / '.git/objects' / oid[:2] / oid[2:]).unlink()
        self.capture(reject='Recovery stopped')
        self.assertFalse((self.snapshot / 'manifest.json').exists())

    def test_shallow(self):
        shallow = self.root / 'shallow'
        self.git('clone', '-q', '--depth=1', self.repo.as_uri(), shallow)
        self.cli('capture', shallow, self.snapshot, reject='shallow')

    def test_partial(self):
        self.git('config', 'remote.test.promisor', 'true')
        self.capture(reject='partial')


if __name__ == '__main__':
    unittest.main()
