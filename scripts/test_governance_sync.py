import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import governance_sync as g


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.src = self.root / 'central'
        self.src.mkdir()
        self.target = self.root / 'product'
        self.target.mkdir()
        self.git('init', '--object-format=sha1', '-q')
        (self.src / 'governance').mkdir()
        for name in g.FILES:
            (self.src / 'governance' / name).write_bytes((name + '\n').encode())
        self.a = self.commit()
        (self.src / 'governance' / 'CORE.md').write_bytes(b'v2\n')
        self.b = self.commit()

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.src), *args], stderr=subprocess.PIPE)

    def commit(self):
        self.git('add', '.')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'fixture')
        return self.git('rev-parse', 'HEAD').decode().strip()

    def init(self):
        return g.sync(self.target, self.src, self.a)

    def test_init_repeat_offline_and_product_preserved(self):
        rules = self.target / 'AGENTS.md'
        rules.write_bytes(b'product rules')
        self.assertEqual(self.init(), self.a)
        lock = (self.target / 'governance.lock').read_bytes()
        self.assertEqual(self.init(), self.a)
        self.assertEqual(lock, (self.target / 'governance.lock').read_bytes())
        self.assertEqual(g.check(self.target), self.a)
        self.assertEqual(rules.read_bytes(), b'product rules')

    def test_upgrade_rollback(self):
        self.init()
        self.assertEqual(g.sync(self.target, self.src, self.b), self.b)
        self.assertEqual(g.sync(self.target, self.src, self.a), self.a)

    def test_missing(self):
        self.init()
        (self.target / '.governance' / 'CORE.md').unlink()
        with self.assertRaises(ValueError):
            g.check(self.target)
        with self.assertRaises(ValueError):
            self.init()

    def test_extra(self):
        self.init()
        (self.target / '.governance' / 'extra').touch()
        with self.assertRaises(ValueError):
            self.init()

    def test_tamper(self):
        self.init()
        p = self.target / '.governance' / 'CORE.md'
        p.write_bytes(b'changed')
        with self.assertRaises(ValueError):
            self.init()
        self.assertEqual(p.read_bytes(), b'changed')

    def test_coordinated_tamper(self):
        self.init()
        p = self.target / '.governance' / 'CORE.md'
        p.write_bytes(b'changed')
        lock = self.target / 'governance.lock'
        meta = json.loads(lock.read_text())
        meta['files']['CORE.md'] = g.digest(b'changed')
        lock.write_text(json.dumps(meta))
        self.assertEqual(g.check(self.target), self.a)
        with self.assertRaises(ValueError):
            g.check(self.target, self.src)
        with self.assertRaises(ValueError):
            self.init()

    def test_wrong_commit(self):
        self.init()
        with self.assertRaises(ValueError):
            g.check(self.target, commit=self.b)
        with self.assertRaises(ValueError):
            g.sync(self.target, self.src, 'main')

    def test_unmanaged_collision(self):
        (self.target / '.governance').mkdir()
        with self.assertRaises(ValueError):
            self.init()

    def test_symlink(self):
        try:
            (self.target / '.governance').symlink_to(self.src / 'governance', target_is_directory=True)
        except OSError as exc:
            self.skipTest(str(exc))
        with self.assertRaises(ValueError):
            self.init()

    def test_hardlink_not_overwritten(self):
        self.init()
        original = self.target / 'AGENTS.md'
        try:
            os.link(self.target / '.governance' / 'CORE.md', original)
        except OSError as exc:
            self.skipTest(str(exc))
        data = original.read_bytes()
        g.sync(self.target, self.src, self.b)
        self.assertEqual(original.read_bytes(), data)

    def test_invalid_source_commit(self):
        (self.src / 'governance' / 'CORE.md').unlink()
        broken = self.commit()
        with self.assertRaises(ValueError):
            g.sync(self.target, self.src, broken)
        self.assertFalse((self.target / '.governance').exists())


if __name__ == '__main__':
    unittest.main()
