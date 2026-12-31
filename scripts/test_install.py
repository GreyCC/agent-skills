"""Exercise the native installer on disposable user homes without touching active hosts."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parent
SKILLS = SCRIPTS.parent / "skills"
ROOTS = (".codex/skills", ".gemini/skills", ".gemini/config/skills")


class Install(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name).resolve() / "test home"
        self.home.mkdir()

    def run_installer(self, preview=False, **overrides):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        for key in ("CODEX_HOME", "ANTIGRAVITY_CONFIG_HOME"):
            env.pop(key, None)
        env.update(overrides)
        if os.name == "nt":
            command = ["pwsh", "-NoProfile", "-NonInteractive", "-Command",
                       "& ./install.ps1 -Targets codex,gemini,antigravity" + (" -DryRun" if preview else "")]
        else:
            command = ["bash", "install.sh", "--targets", "codex,gemini,antigravity"]
            if preview:
                command.append("--dry-run")
        return subprocess.run(command, cwd=SCRIPTS, env=env, text=True, capture_output=True,
                              encoding="utf8", errors="replace", timeout=60)

    def test_three_hosts(self):
        result = self.run_installer(preview=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("[DRY-RUN]"), 27)
        for root in ROOTS:
            self.assertFalse((self.home / root).exists())
        for tag in ("[LINKED]", "[KEEP]"):
            result = self.run_installer()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.count(tag), 27)
            for root in ROOTS:
                for source in SKILLS.rglob("SKILL.md"):
                    link = self.home / root / source.parent.name / "SKILL.md"
                    self.assertTrue(link.samefile(source))

    def test_late_conflict_does_not_partially_install(self):
        target = self.home / ROOTS[-1] / "project-markdown"
        target.mkdir(parents=True)
        old = target / "SKILL.md"
        old.write_text("Local version")
        result = self.run_installer()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Conflict", result.stderr)
        self.assertEqual(old.read_text(), "Local version")
        self.assertFalse((self.home / ROOTS[0]).exists())

    def test_custom_roots(self):
        codex, agy = self.home / "custom codex", self.home / "custom agy"
        result = self.run_installer(CODEX_HOME=str(codex), ANTIGRAVITY_CONFIG_HOME=str(agy))
        self.assertEqual(result.returncode, 0, result.stderr)
        for location in (codex, agy):
            self.assertTrue((location / "skills/project-markdown/SKILL.md").samefile(
                SKILLS / "project-markdown/SKILL.md"))
        self.assertFalse((self.home / ROOTS[0]).exists())
        self.assertFalse((self.home / ROOTS[2]).exists())

    def test_alias_conflict(self):
        target = self.home / ".agents/skills/agent-prompt"
        target.mkdir(parents=True)
        result = self.run_installer()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Duplicate", result.stderr)
        self.assertTrue(target.exists())
        self.assertFalse((self.home / ROOTS[1]).exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
