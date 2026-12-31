"""Test the offline installer using temporary directories only."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from install_skills import install


class InstallerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "repo"
        self.dest = Path(self.tmp.name) / "destination"
        self.root.mkdir()
        for name in ("one-skill", "two-skill"):
            folder = self.root / name
            folder.mkdir()
            (folder / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: Test skill.\n---\n# Test\n", encoding="utf-8")
            (folder / "reference.md").write_text("reference", encoding="utf-8")
        self.output = contextlib.redirect_stdout(io.StringIO())
        self.output.__enter__()
        self.addCleanup(self.output.__exit__, None, None, None)

    def test_install_only_selected_and_idempotent(self):
        first = install(self.root, self.dest, ["one-skill"])
        self.assertEqual(first[0][0], "install")
        self.assertTrue((self.dest / "one-skill" / "reference.md").exists())
        self.assertFalse((self.dest / "two-skill").exists())
        self.assertEqual(install(self.root, self.dest, ["one-skill"])[0][0], "unchanged")

    def test_preview_does_not_write(self):
        self.assertEqual(len(install(self.root, self.dest, None, dry_run=True)), 2)
        self.assertFalse(self.dest.exists())

    def test_existing_changes_are_not_overwritten_or_partial_install_started(self):
        folder = self.dest / "two-skill"
        folder.mkdir(parents=True)
        path = folder / "SKILL.md"
        path.write_text("custom", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Refusing to replace"):
            install(self.root, self.dest, None)
        self.assertEqual(path.read_text(encoding="utf-8"), "custom")
        self.assertFalse((self.dest / "one-skill").exists())

    def test_unknown_skill_fails_before_writing(self):
        with self.assertRaisesRegex(ValueError, "Unknown skill"):
            install(self.root, self.dest, ["one-skill", "missing"])
        self.assertFalse(self.dest.exists())

    def test_wrong_metadata_fails(self):
        (self.root / "one-skill" / "SKILL.md").write_text(
            "---\nname: wrong-name\n---\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing matching"):
            install(self.root, self.dest, None)


if __name__ == "__main__":
    unittest.main()
