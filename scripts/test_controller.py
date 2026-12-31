"""Disposable controller installation and CLI launcher checks."""
from pathlib import Path
import os
import tempfile
import unittest
from unittest.mock import patch

from controller import update, update_antigravity, START, END, AGY_FRONTMATTER
from research_cli import cli_environment


class Controller(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.target = self.home / "AGENTS.md"

    def test_roundtrip(self):
        old = b"# Custom\r\nDo not replace my rules.\r\n"
        self.target.write_bytes(old)
        update(self.home)
        self.assertEqual(self.target.read_bytes(), old)
        update(self.home, True)
        content = self.target.read_bytes()
        self.assertTrue(content.startswith(old))
        self.assertEqual(content.count(START), 1)
        self.assertEqual(content.count(END), 1)
        self.assertEqual(update(self.home, True), "Unchanged")
        self.assertEqual(next(self.home.glob("*.bak")).read_bytes(), old)
        update(self.home, True, True)
        self.assertEqual(self.target.read_bytes(), old)

    def test_conflicts(self):
        self.target.write_bytes(START)
        self.assertRaises(ValueError, update, self.home, True)
        self.assertEqual(self.target.read_bytes(), START)
        self.target.write_bytes(b"custom")
        (self.home / "AGENTS.override.md").touch()
        self.assertRaises(ValueError, update, self.home, True)
        self.assertEqual(self.target.read_bytes(), b"custom")

    def test_antigravity_roundtrip(self):
        rules_dir = self.home / "rules"
        rules_dir.mkdir()
        unrelated = rules_dir / "bilingual-response-routing.md"
        unrelated.write_bytes(b"---\ntrigger: always_on\n---\n# Keep me\n")
        target = rules_dir / "research-ctrl.md"
        self.assertTrue(update_antigravity(self.home).startswith(f"Preview {target}: 0 to "))
        self.assertFalse(target.exists())
        update_antigravity(self.home, True)
        content = target.read_bytes()
        self.assertTrue(content.startswith(AGY_FRONTMATTER))
        self.assertEqual(content.count(START), 1)
        self.assertEqual(content.count(END), 1)
        self.assertEqual(update_antigravity(self.home, True), "Unchanged")
        self.assertEqual(unrelated.read_bytes(), b"---\ntrigger: always_on\n---\n# Keep me\n")
        update_antigravity(self.home, True, True)
        self.assertFalse(target.exists())
        self.assertTrue(next(rules_dir.glob("research-ctrl.*.bak")).exists())
        self.assertEqual(unrelated.read_bytes(), b"---\ntrigger: always_on\n---\n# Keep me\n")

    def test_antigravity_conflicts(self):
        rules_dir = self.home / "rules"
        rules_dir.mkdir()
        target = rules_dir / "research-ctrl.md"
        target.write_bytes(b"custom unmanaged rule\n")
        self.assertRaises(ValueError, update_antigravity, self.home, True)
        self.assertEqual(target.read_bytes(), b"custom unmanaged rule\n")
        custom = AGY_FRONTMATTER + b"# Extra\n" + START + b"\n" + END + b"\n"
        target.write_bytes(custom)
        self.assertRaises(ValueError, update_antigravity, self.home, True, True)
        self.assertEqual(target.read_bytes(), custom)

    def test_gemini_roundtrip(self):
        target = self.home / "GEMINI.md"
        original = b"# Retain project conventions\n"
        target.write_bytes(original)
        self.assertTrue(update(self.home, gemini=True).startswith("Preview"))
        self.assertEqual(target.read_bytes(), original)
        update(self.home, True, gemini=True)
        self.assertEqual(update(self.home, True, gemini=True), "Unchanged")
        self.assertFalse(self.target.exists())
        self.assertEqual(target.read_bytes().count(START), 1)
        update(self.home, True, True, gemini=True)
        self.assertEqual(target.read_bytes(), original)

    def test_gemini_conflict(self):
        target = self.home / "GEMINI.md"
        target.write_bytes(END + START)
        self.assertRaises(ValueError, update, self.home, True, gemini=True)
        self.assertEqual(target.read_bytes(), END + START)

    def test_launcher(self):
        source = {"CODEX_WINDOWS_REGISTERED_CORE": "1", "CODEX_PERMISSION_PROFILE": "restricted",
                  "CODEX_SANDBOX_NETWORK_DISABLED": "1", "PATH": "test"}
        with patch.object(os, "name", "nt"):
            isolated = cli_environment(source)
        self.assertEqual(set(source) - set(isolated), {"CODEX_WINDOWS_REGISTERED_CORE"})
        self.assertTrue(all(source[k] == v for k, v in isolated.items()))
        with patch.object(os, "name", "posix"):
            self.assertEqual(cli_environment(source), source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
