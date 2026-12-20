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

    def run_installer(self, *args, root=ROOT):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        return subprocess.check_output(
            [sys.executable, str(root / "install_skill.py"), *args],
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
        self.assertEqual(self.run_installer().count("Already installed:"), len(list(self.skills.iterdir())))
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

    def test_new_skill_without_registry(self):
        repo = self.home / "repo"
        root = repo / ".agents/skills"
        folder = root / "paper-reading"
        (folder / "templates").mkdir(parents=True)
        (root / "unfinished").mkdir()
        (repo / "install_skill.py").write_bytes((ROOT / "install_skill.py").read_bytes())
        (folder / "SKILL.md").write_text("---\nname: paper-reading\ndescription: Read papers\n---")
        template = folder / "templates/note.md"
        template.write_bytes(b"first")
        self.run_installer(root=repo)
        installed = self.skills / "paper-reading/templates/note.md"
        self.assertEqual(installed.read_bytes(), b"first")
        self.assertFalse((self.skills / "unfinished").exists())
        template.write_bytes(b"updated")
        self.run_installer("paper-reading", root=repo)
        self.assertEqual(installed.read_bytes(), b"updated")
        self.assertIn("Already installed:", self.run_installer(root=repo))

    def test_manager(self):
        self.assertIn("Not installed: study-notes", self.run_installer("--check"))
        self.assertFalse(self.skills.exists())
        self.run_installer("skill-manager")
        self.run_installer("study-notes")
        guide = self.skills / "study-notes/SKILL.md"
        original = guide.read_bytes()
        guide.write_bytes(b"custom")
        check = self.run_installer("--check")
        self.assertIn("Current: skill-manager", check)
        self.assertIn("Different: study-notes", check)
        self.assertEqual(guide.read_bytes(), b"custom")
        self.run_installer("--update")
        self.assertFalse((self.skills / "sync-folders").exists())
        self.assertEqual(guide.read_bytes(), original)
        self.run_installer("--restore", "study-notes")
        self.assertEqual(guide.read_bytes(), b"custom")
        self.run_installer("--restore", "study-notes")
        self.assertEqual(guide.read_bytes(), original)
