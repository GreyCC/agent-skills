"""Disposable CPU fixtures. Nothing runs the command in a packet or contacts a scheduler."""
import copy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from bootstrap import bootstrap
from check_project import check as check_records
from evidence import fingerprint, handoff, screen
from preflight import check, scope_digest

HERE = Path(__file__).resolve().parent
NOW = datetime(2026, 1, 1, tzinfo=timezone.utc)


def cli(script, *args):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", str(HERE / script), *args],
                          text=True, encoding="utf8", capture_output=True, timeout=20)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Fixture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def write(self, name, text):
        path = self.root / name
        path.write_text(text, encoding="utf8")
        return path


class ProjectRecords(Fixture):
    def setUp(self):
        super().setUp()
        self.config = self.write("settings", "synthetic")
        self.snapshot = self.write("checkpoint.md", f"""# Current state

| Field | Value |
|---|---|
| Plan | P1 |
| Task | T1 |
| Stage | S1 |
| Revision | r1 |
| Config SHA256 | {sha(self.config)} |
| Owner | Dev |
| State | BLOCKED |
| Execution authority | None |
| Next action | Check inputs |

[Plan](research_decision.md)
""")
        self.plan = self.write("research_decision.md", "| Field | Value |\n|---|---|\n| Plan | P1 |\n")

    def test_consistent_read_only(self):
        before = {p.name: sha(p) for p in self.root.iterdir()}
        self.assertEqual(check_records(self.root), (2, 2))
        self.assertEqual(before, {p.name: sha(p) for p in self.root.iterdir()})

    def test_broken_link_with_location(self):
        self.write("README.md", "# Scope\n[Results](missing.csv)")
        with self.assertRaisesRegex(ValueError, "README.md:2"):
            check_records(self.root)

    def test_code_and_encoded_paths(self):
        self.write("space here.csv", "a")
        self.write("README.md", "```md\n[Bad](bad)\n```\n`[Bad](bad)`\n[Data](space%20here.csv#row)")
        self.assertEqual(check_records(self.root), (3, 2))

    def test_conflicting_plan(self):
        self.plan.write_text(self.plan.read_text().replace("P1", "P2"))
        with self.assertRaisesRegex(ValueError, "conflicting Plan"):
            check_records(self.root)

    def test_duplicate_state_field(self):
        self.write("task.md", "| Field | Value |\n|---|---|\n| Plan | P1 |\n| Plan | P2 |")
        with self.assertRaisesRegex(ValueError, "Duplicate field"):
            check_records(self.root)

    def test_active_task_and_mode(self):
        self.write("handoff.md", "| Field | Value |\n|---|---|\n| Task | T2 |\n| Mode | GUESS |")
        with self.assertRaisesRegex(ValueError, "unknown Mode"):
            check_records(self.root)
        with self.assertRaisesRegex(ValueError, "conflicting Task"):
            check_records(self.root)

    def test_external_checks(self):
        result = cli("check_project.py", self.root, "--plan", "P1", "--revision", "r1", "--config", "settings")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.config.write_text("different")
        result = cli("check_project.py", self.root, "--revision", "r2", "--config", "settings")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Revision", result.stderr)
        self.assertIn("Config SHA256", result.stderr)

    def test_on_demand_preview_and_preservation(self):
        other = self.root / "requested records"
        self.assertEqual(cli("bootstrap.py", other, "--only", "task", "handoff").returncode, 0)
        self.assertFalse(other.exists())
        for _ in range(2):
            result = cli("bootstrap.py", other, "--apply", "--only", "task", "handoff")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(sorted(f.name for f in other.iterdir()), ["handoff.md", "task.md"])
            if _ == 0:
                (other / "task.md").write_text("user content")
        self.assertEqual((other / "task.md").read_text(), "user content")

    def test_unknown_template(self):
        self.assertRaises(ValueError, bootstrap, self.root, True, ["other"])


class Packet(Fixture):
    def setUp(self):
        super().setUp()
        inputs = {key: {"path": key, "sha256": sha(self.write(key, key))}
                  for key in ("source", "evaluator", "checkpoint", "transform", "split")}
        self.p = dict(author="Engineer", operator="Runner", plan="P7", task="T2", stage="S3", run="R2",
                      hypothesis="H2", prediction="Lower error", seed=7, revision="a"*40,
                      config="config", config_sha256=sha(self.write("config", "{}")), split="split",
                      inputs=inputs, mode="EXECUTE", command="synthetic-command", host="lab",
                      resource="gpu", device="device1", memory_mib=80, stop_rule="Stop at budget",
                      scheduler="Synthetic", max_age_seconds=30,
                      requested_seconds=120, budget_seconds=600, spent_seconds=30)
        key = scope_digest(self.p)
        self.p.update(
            gate=dict(plan="P7", reviewer="External", verdict="GO", scope_sha256=key),
            authorization=dict(owner="Owner", reference="A1", verdict="APPROVED",
                               expires_utc="2026-01-01T01:00:00Z", scope_sha256=key),
            allocation=dict(scheduler="Synthetic", lease="L1", operator="Runner", host="lab",
                            device="device1", status="HELD", idle=True, scope_sha256=key, memory_mib=96,
                            observed_utc="2025-12-31T23:59:59Z",
                            expires_utc="2026-01-01T00:10:00Z"),
            smoke=dict(verdict="PASS", log="smoke", sha256=sha(self.write("smoke", "ok")), scope_sha256=key))
        self.snapshot = self.write("checkpoint.md", f"""| Field | Value |
|---|---|
| Plan | P7 |
| Task | T2 |
| Stage | S3 |
| Owner | Runner |
| Revision | {self.p['revision']} |
| Config SHA256 | {self.p['config_sha256']} |
| State | READY |\n| Blocker | NONE |\n| Next action | Verify live state |
| Execution authority | A1 |
""")

    def rebind_fixture(self):
        for field in ("gate", "authorization", "smoke", "allocation"):
            if field in self.p:
                self.p[field]["scope_sha256"] = scope_digest(self.p)

    def blocked(self, packet, expected):
        with self.assertRaises((ValueError, KeyError)) as err:
            check(self.root, packet, NOW)
        self.assertIn(expected, str(err.exception))

    def test_complete_packet(self):
        self.assertEqual(check(self.root, self.p, NOW), scope_digest(self.p))

    def test_cpu_case_no_model(self):
        self.p.update(resource="cpu", device="cpu", scheduler="LOCAL", max_age_seconds=0)
        del self.p["allocation"]
        for key in ("transform", "checkpoint"):
            self.p["inputs"][key] = {"na": "No model in the simulation"}
        self.rebind_fixture()
        self.assertEqual(check(self.root, self.p, NOW), scope_digest(self.p))

    def test_scheduled_cpu_cannot_drop_allocation(self):
        self.p.update(resource="cpu", device="slot5")
        self.p["allocation"]["device"] = "slot5"
        self.rebind_fixture()
        self.assertEqual(check(self.root, self.p, NOW), scope_digest(self.p))
        del self.p["allocation"]
        self.blocked(self.p, "allocation")
        self.blocked(dict(self.p, scheduler="LOCAL", max_age_seconds=0), "gate")

    def test_scheduler_policy_in_scope(self):
        self.blocked(dict(self.p, max_age_seconds=3600), "gate")
        self.blocked(dict(self.p, scheduler="LOCAL", max_age_seconds=0), "LOCAL")
        self.p["allocation"]["scheduler"] = "unrelated"
        self.blocked(self.p, "Allocation mismatch")

    def test_no_launch_from_other_modes(self):
        for mode in ("REVIEW ONLY", "PLAN ONLY", "MONITOR", "IMPLEMENT ONLY", "FULL WORKFLOW"):
            self.blocked(dict(self.p, mode=mode), "EXECUTE")

    def test_reviewer_cannot_operate(self):
        self.p["gate"]["reviewer"] = " runner "
        self.blocked(self.p, "Reviewer cannot launch")

    def test_missing_records(self):
        for key in ("allocation", "authorization", "smoke", "gate"):
            self.blocked({k: v for k, v in self.p.items() if k != key}, key)

    def test_missing_manifest(self):
        self.p["split"] = self.p["inputs"]["split"]["path"] = "missing.csv"
        with self.assertRaises(FileNotFoundError):
            check(self.root, self.p, NOW)

    def test_mutations_same_path(self):
        for key in ("checkpoint", "transform", "evaluator", "source", "split"):
            with self.subTest(key=key):
                self.write(key, "changed")
                self.blocked(self.p, "Changed input: " + key)
                self.write(key, key)

    def test_missing_reason(self):
        self.p["inputs"]["checkpoint"] = {"na": "TODO"}
        self.blocked(self.p, "provisional")

    def test_extra_files_bound(self):
        self.p["inputs"]["dependency"] = dict(path="dep", sha256=sha(self.write("dep", "old")))
        self.rebind_fixture()
        self.write("dep", "modified")
        self.blocked(self.p, "Changed input: dependency")

    def test_scope_changed(self):
        for key, value in (("stage", "S4"), ("command", "other"), ("budget_seconds", 800),
                           ("task", "T3"), ("device", "device2"), ("seed", 3)):
            self.blocked(dict(self.p, **{key: value}), "gate")

    def test_rejected_or_expired_approval(self):
        for edit, error in ((dict(verdict="NO"), "authorization"), (dict(scope_sha256="bad"), "authorization"),
                            (dict(expires_utc="2026-01-01T00:01:00Z"), "Authorisation"),
                            (dict(expires_utc="2026-01-01T00:03:00"), "Time zone")):
            self.blocked(dict(self.p, authorization=self.p["authorization"] | edit), error)

    def test_smoke(self):
        self.write("smoke", "changed")
        self.blocked(self.p, "smoke log")

    def test_budget(self):
        for spent in (481, -1, True):
            self.blocked(dict(self.p, spent_seconds=spent), "budget")

    def test_allocation(self):
        for change, why in ((dict(idle=False), "Occupied"), (dict(status="UNCERTAIN"), "lease"),
                            (dict(host="other"), "mismatch"), (dict(memory_mib=79), "memory"),
                            (dict(observed_utc="2025-12-31T23:00:00Z"), "Stale"),
                            (dict(observed_utc="2026-01-01T00:10:00Z"), "window"),
                            (dict(expires_utc="2026-01-01T00:00:01Z"), "window")):
            self.blocked(dict(self.p, allocation=self.p["allocation"] | change), why)

    def test_blocked_checkpoint(self):
        self.snapshot.write_text(self.snapshot.read_text().replace("READY", "BLOCKED"))
        self.blocked(self.p, "checkpoint: State")

    def test_changed_assignment(self):
        self.write("task.md", "| Field | Value |\n|---|---|\n| Plan | P7 |\n| Task | T2 |\n"
                   "| Owner | Other |\n| Stage | S3 |\n| State | BLOCKED |")
        self.blocked(self.p, "conflicting Owner")
        self.blocked(self.p, "conflicting State")

    def test_handoff_downgraded(self):
        self.write("handoff.md", self.snapshot.read_text() + "| Mode | REVIEW ONLY |\n")
        self.blocked(self.p, "conflicting Mode")

    def test_clear_blocker_required(self):
        self.snapshot.write_text(self.snapshot.read_text().replace("NONE", "Conflict"))
        self.blocked(self.p, "checkpoint: Blocker")

    def test_plan_owner_may_differ(self):
        self.write("research_decision.md", "| Field | Value |\n|---|---|\n| Plan | P7 |\n| Owner | CTRL |")
        self.assertEqual(check(self.root, self.p, NOW), scope_digest(self.p))

    def test_recovery(self):
        self.p.update(mode="RECOVER", parent_run="R2", recovery_action="Resume the preserved state")
        self.blocked(self.p, "new attempt")
        self.p.update(parent_run="R1")
        self.rebind_fixture()
        self.assertEqual(check(self.root, self.p, NOW), scope_digest(self.p))

    def test_digest_only_never_permits_execution(self):
        del self.p["authorization"]
        path = self.write("run.json", json.dumps(self.p))
        result = cli("preflight.py", path, "--scope-digest")
        self.assertEqual(result.stdout.strip(), scope_digest(self.p))
        result = cli("preflight.py", path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("authorization", result.stderr)

    def test_legacy_and_strict(self):
        legacy = {k: v for k, v in self.p.items() if k != "inputs"}
        handoff(self.root, legacy)
        self.assertRaises(ValueError, handoff, self.root, legacy, True)

    def test_same_run_can_support_multiple_consistent_claims(self):
        r = dict(self.p, claim="C1", log="smoke", metric="error", metrics="metrics",
                 text="Synthetic", status="verified", writer="Writer")
        self.write("metrics", '{"error": 3, "time": 2}')
        other = dict(r, claim="C2", metric="time")
        path = self.write("results.json", json.dumps([r, other]))
        result = cli("evidence.py", path, "fingerprint", "--strict")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 2)
        other["seed"] += 1
        self.write("results.json", json.dumps([r, other]))
        result = cli("evidence.py", path, "fingerprint", "--strict")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Conflicting records", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_strict_evidence_review(self):
        r = dict(self.p, claim="C1", log="smoke", metric="error", metrics="metrics",
                 text="Synthetic", status="verified", writer="Writer")
        self.write("metrics", '{"error": 3}')
        r["g2"] = dict(reviewer="Reader", rationale="Synthetic", verdict="GO",
                       checks=dict.fromkeys(("baseline", "rate", "checkpoint", "split", "controls",
                                             "uncertainty", "selection"), "PASS"),
                       fingerprint=fingerprint(self.root, r))
        self.assertEqual(len(list(screen(self.root, [r], "draft", True))), 1)
        second = dict(r, claim="C2", seed=21)
        second["g2"] = dict(r["g2"], fingerprint=fingerprint(self.root, second))
        with self.assertRaisesRegex(ValueError, "Conflicting records"):
            list(screen(self.root, [r, second], "draft", True))
        changed = copy.deepcopy(r)
        changed["inputs"]["evaluator"]["sha256"] = sha(self.write("evaluator", "v2"))
        with self.assertRaisesRegex(ValueError, "stale G2"):
            list(screen(self.root, [changed], "draft", True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
