"""Exercise public CLIs using disposable synthetic evidence and projects."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parent


def cli(script, *args):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", str(SCRIPTS / script), *args],
                          capture_output=True, encoding="utf8", timeout=15)


class Regression(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        for name, data in (("config", "{}"), ("run.log", "synthetic"), ("metrics", '{"score":1}'),
                           ("edition", "Synthetic manuscript")):
            (self.root / name).write_bytes(data.encode())
        self.ledger = self.root / "release.json"
        self.r = dict(author="Experiment", writer="Writer", plan="P1", hypothesis="H1",
                      prediction="Synthetic increase", gate=dict(plan="P1", reviewer="R", verdict="GO"),
                      seed=7, revision="a"*40, config="config", config_sha256=self.sha("config"),
                      split="synthetic", run="R1", status="verified", claim="C1", text="Synthetic result",
                      scope="paper", log="run.log", metrics="metrics", metric="score")
        self.r["approval"] = dict(reviewer="R", verdict="GO",
                                  **{k:self.r[k] for k in ("claim","run","text","scope")})
        result = self.check("fingerprint")
        self.assertEqual(result.returncode, 0, result.stderr)
        common = dict(reviewer="R", verdict="GO", rationale="Synthetic test", fingerprint=result.stdout.split()[1])
        self.r["g2"] = dict(**common, checks=dict.fromkeys(
            ("baseline","rate","checkpoint","split","controls","uncertainty","selection"), "PASS"))
        self.r["g3"] = dict(**common, edition="edition", edition_sha256=self.sha("edition"))

    def sha(self, name):
        return hashlib.sha256((self.root / name).read_bytes()).hexdigest()

    def check(self, scope="paper"):
        self.ledger.write_text(json.dumps([self.r]), encoding="utf8")
        return cli("evidence.py", self.ledger, scope)

    def blocked(self, reason):
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn(reason, result.stderr)
        self.assertFalse(result.stdout)

    def test_matching_paper(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_g2_unresolved(self):
        for key in ("baseline", "rate", "checkpoint", "split", "controls", "uncertainty", "selection"):
            with self.subTest(key=key):
                self.r["g2"]["checks"][key] = "FAIL"
                self.blocked("G2 unresolved: " + key)
                self.r["g2"]["checks"][key] = "PASS"

    def test_missing_evidence_draft(self):
        self.r.update(status="pending", text="Unsupported efficiency gain")
        draft = self.check("draft")
        self.assertEqual(draft.returncode, 0)
        self.assertIn("TODO", draft.stdout)
        self.assertNotIn("Unsupported efficiency gain", draft.stdout)
        self.blocked("No verified release")

    def test_weekly_only(self):
        self.r["scope"] = self.r["approval"]["scope"] = "weekly"
        del self.r["g3"]
        self.assertEqual(self.check("weekly").returncode, 0)
        self.blocked("No verified release")

    def test_self_approval(self):
        for stage in ("g2", "g3"):
            self.r[stage]["reviewer"] = " writer "
            self.blocked("Independent review")
            self.r[stage]["reviewer"] = "R"

    def test_old_ledger_requires_review(self):
        del self.r["g2"]
        self.blocked("Missing independent G2")

    def test_stale_metrics(self):
        (self.root / "metrics").write_bytes(b'{"score":2}')
        self.blocked("stale G2")

    def test_changed_revision(self):
        self.r["revision"] = "b"*40
        self.blocked("stale G2")

    def test_changed_edition(self):
        (self.root / "edition").write_bytes(b"Modified paper")
        self.blocked("stale G3")

    def test_unsupported_novelty(self):
        self.r["g3"].update(verdict="REVISE", rationale="Prior work overlaps")
        self.blocked("Blocked or stale G3")

    def test_project_adoption(self):
        project = self.root / "existing project"
        self.assertEqual(cli("bootstrap.py", project).returncode, 0)
        self.assertFalse(project.exists())
        project.mkdir()
        rules = project / "AGENTS.md"
        rules.write_bytes(b"custom")
        for _ in range(2):
            self.assertEqual(cli("bootstrap.py", project, "--apply").returncode, 0)
            self.assertEqual(rules.read_bytes(), b"custom")
            self.assertTrue((project / "outputs").is_dir())
            self.assertTrue((project / "configs").is_dir())
            self.assertEqual(json.loads((project / "evidence.json").read_bytes()), [])
            for name in ("research_knowledge", "paper_blueprint", "checkpoint",
                         "research_decision", "experiment_decisions"):
                self.assertTrue((project / (name + ".md")).stat().st_size)

    def test_conflict_preflight(self):
        (self.root / "outputs").write_bytes(b"existing")
        self.assertNotEqual(cli("bootstrap.py", self.root, "--apply").returncode, 0)
        self.assertFalse((self.root / "AGENTS.md").exists())
        self.assertEqual((self.root / "outputs").read_bytes(), b"existing")


if __name__ == "__main__":
    unittest.main(verbosity=2)
