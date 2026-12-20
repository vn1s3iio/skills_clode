from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class TestInstall(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.skills = self.home / ".agents" / "skills"

    def run_installer(self, *args):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        return subprocess.check_output(
            [sys.executable, str(ROOT / "install_skill.py"), *args],
            cwd=self.home, env=env, text=True
        )

    def test_both_and_repeat(self):
        self.run_installer()
        for name in ("study-notes", "sync-folders"):
            guide = self.skills / name / "SKILL.md"
            self.assertEqual(guide.read_bytes(), (ROOT / ".agents/skills" / name / "SKILL.md").read_bytes())
        self.assertTrue((self.skills / "sync-folders/README.md").is_file())
        self.assertEqual((self.skills / "sync-folders/sync_folders.py").read_bytes(),
                         (ROOT / "sync_folders.py").read_bytes())
        self.assertEqual(self.run_installer().count("Already installed:"), 2)
        self.assertFalse(list(self.skills.parent.glob("*-backups")))

    def test_single_and_backup(self):
        self.run_installer("study-notes")
        self.assertFalse((self.skills / "sync-folders").exists())
        guide = self.skills / "study-notes/SKILL.md"
        guide.write_bytes(b"custom")
        self.run_installer("sync-folders")
        self.assertEqual(guide.read_bytes(), b"custom")
        self.run_installer("study-notes")
        backups = list(self.skills.parent.glob("study-notes-backups/*/SKILL.md"))
        self.assertEqual([p.read_bytes() for p in backups], [b"custom"])
        self.assertIn(b"name: study-notes", guide.read_bytes())
