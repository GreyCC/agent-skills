"""Synthetic, CPU-only contract tests. No model, project or scheduler access."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from evidence import CHECKS, fingerprint, gate, handoff, screen

ROOT = Path(__file__).resolve().parents[1]
BP = ROOT / "third_party/bestpaper-writing"


class Workflow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        (self.root / "config.json").write_bytes(b"{}")
        self.r = dict(author="E", writer="W", plan="P1", hypothesis="H1", prediction="Synthetic decrease",
                      gate=dict(plan="P1", reviewer="R", verdict="GO"), seed=0, revision="a"*40,
                      config="config.json", config_sha256=hashlib.sha256(b"{}").hexdigest(),
                      split="synthetic", run="R1", status="pending", claim="C1", text="TODO",
                      scope="draft", approval=None, log="log", metrics="metrics.json", metric="toy")

    def test_ideation(self):
        gate(self.r)
        self.assertIn("research_decision.md", (ROOT / "skills/01-ideation-battle/SKILL.md").read_text(encoding="utf8"))
        self.r["prediction"] = "TODO"
        self.assertRaises(ValueError, gate, self.r)

    def test_handoff(self):
        handoff(self.root, self.r)
        (self.root / "config.json").write_bytes(b'{"changed":true}')
        self.assertRaises(ValueError, handoff, self.root, self.r)

    def test_rejection(self):
        for verdict, reviewer, plan in [("REVISE","R","P1"), ("STOP","R","P1"), ("GO","E","P1"), ("GO","R","P2")]:
            self.r["gate"].update(verdict=verdict, reviewer=reviewer, plan=plan)
            self.assertRaises(ValueError, handoff, self.root, self.r)

    def check_scope(self, scope):
        return list(screen(self.root, [self.r], scope))

    def test_missing(self):
        self.assertIn("TODO", self.check_scope("draft")[0])
        self.assertRaises(ValueError, self.check_scope, "paper")
        self.r.update(text="Synthetic", status="verified")
        self.assertRaises(OSError, self.check_scope, "supervisor")

    def test_audience(self):
        (self.root / "log").write_bytes(b"synthetic")
        (self.root / "metrics.json").write_text(json.dumps({"toy": 0}))
        self.r.update(status="verified", text="Synthetic only", scope="weekly")
        self.r["approval"] = dict(reviewer="R", verdict="GO", **{k:self.r[k] for k in ("claim","text","scope","run")})
        self.r["g2"] = dict(reviewer="R", verdict="GO", rationale="Synthetic fixture",
                            checks=dict.fromkeys(CHECKS, "PASS"), fingerprint=fingerprint(self.root, self.r))
        self.assertTrue(self.check_scope("weekly"))
        self.assertRaises(ValueError, self.check_scope, "paper")
        self.r["approval"]["reviewer"] = "W"
        self.assertRaises(ValueError, self.check_scope, "weekly")

    def test_routes(self):
        doc = ROOT / "skills/03-documentary"
        for route in ("weekly-report-ppt", "academic-talk-ppt", "manuscript-writing", "peer-review-sync"):
            link = f"references/{route}.md"
            self.assertIn(link, (doc / "SKILL.md").read_text(encoding="utf8"))
            self.assertTrue((doc / link).is_file())
        for title in ("First-Sight", "Calibri", "#FFFFFF", "#000000"):
            self.assertIn(title, (doc / "references/weekly-report-ppt.md").read_text(encoding="utf8"))

    def test_checkers(self):
        (self.root / "abstract.tex").write_text(r"\begin{abstract}We examine a synthetic sequence. We compare two fixed orders.\end{abstract}")
        (self.root / "main.tex").write_text(r"See Fig.~\ref{fig:a}." + "\n" + r"\begin{figure}" + "\n"
            + r"\caption{A synthetic ordering illustrates the two stages of the controlled test.}\label{fig:a}" + "\n" + r"\end{figure}")
        for script in ("check_draft", "style_metrics", "check_figures"):
            result = subprocess.run([sys.executable, "-B", "-X", "utf8", str(BP / f"scripts/{script}.py"),
                                     "main.tex" if script == "check_figures" else "abstract.tex"],
                                    cwd=self.root, capture_output=True, encoding="utf8", timeout=20)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue(result.stdout.strip())


if __name__ == "__main__":
    unittest.main(verbosity=2)
