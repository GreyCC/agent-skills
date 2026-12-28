"""Disposable controller installation and CLI launcher checks."""
from pathlib import Path
import os
import tempfile
import unittest
from unittest.mock import patch

from controller import update, START, END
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
