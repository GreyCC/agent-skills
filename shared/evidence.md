# Project evidence contract

CTRL keeps evidence.json and checkpoint.md in the project root. Use one record per empirical claim and run, with unique claim IDs. Link all contributing records for aggregates. A run ID may support several metrics or claims only with the same plan, stage, revision, configuration digest, input bindings, command and seed. Assign distinct execution IDs to separate seeds. Paths are project-relative. Use immutable versioned files and a full Git commit plus a saved diff for any dirty run. A changed config, dataset, evaluator or code invalidates approval for the new run.

```json
{
  "hypothesis": "H1",
  "prediction": "TODO direction and falsifier",
  "plan": "P1",
  "author": "Experiment-A",
  "gate": {"plan":"P1","reviewer":"Reviewer-B","verdict":"REVISE"},
  "config": "configs/P1.json",
  "revision": "TODO",
  "split": "TODO manifest and selection protocol",
  "seed": 0,
  "run": "R1",
  "log": "outputs/R1.log",
  "metrics": "outputs/R1.json",
  "metric": "TODO key and unit",
  "claim": "C1",
  "text": "TODO",
  "status": "pending",
  "scope": "draft",
  "g2": null,
  "g3": null,
  "approval": null
}
```

Store records in a JSON array. Screen a separate candidate array for each release, selected from the master ledger with exact records and no edits. Include every empirical claim in that edition. For a verified record add writer (the drafting agent ID) and replace approval with an object containing reviewer, verdict, claim, run, text and scope. The last four fields must exactly match the record. Use an independent reviewer and GO only after inspection. Record the approved resolved config digest as config_sha256. Set metric to a key in the metrics JSON object and specify units in the claim. Store the exact command, environment, hardware, dataset version, checkpoint, per-seed measurements and aggregation in the run log. Verify the baseline and method share a protocol, including actual stream bytes, rate overlap and runtime boundaries for codecs. Check primary sources and page or table locators for [PAPER_REPORTED] claims separately. Keep derivations and assumptions distinct from observations.

- pending = [PENDING] TODO with the missing source or test. Draft only.
- exploratory = logged but provisional. Keep in working notes or a clearly labelled internal weekly draft.
- verified = [MEASURED] after independent verification against raw files, controls, split and reproduction criteria. Log the reviewer and scope. A measurement alone cannot establish causation.
- Bind approval to claim ID, exact wording, run, reviewer and scope (paper, weekly or supervisor). Never reuse weekly approval for paper. Recheck changed text or evidence. Exclude unsupported results from all release copies. Open work may appear as questions or planned tests.

For new runs use the bound inputs below. Run `python scripts/evidence.py PROJECT/evidence.json paper --strict` from the library to screen a candidate before release. It checks metadata and local inputs only. Independent review must confirm the metric interpretation, source authenticity, all comparisons and the final manuscript. Never infer approval from a successful script.

## Review fields for v2.1

The original gate is G1. For new verified empirical records run `python scripts/evidence.py PROJECT/evidence.json fingerprint --strict` on a candidate array with real run files. This prints each claim ID and a digest covering the reviewed claim, plan, G1, run metadata and actual log and metric bytes. The config is checked against config_sha256. Use a candidate file beside the master ledger when it also contains unfinished work. A digest never grants approval.

After independent inspection CTRL adds g2 with reviewer, verdict, rationale, fingerprint and checks. Record PASS or FAIL for baseline, rate, checkpoint, split, controls, uncertainty and selection. Only rate and checkpoint can be NA with a specific reason in exceptions under the same key. Missing, mismatched or unresolved checks block promotion. For a paper also add g3 with reviewer, verdict, rationale, fingerprint (same reviewed claim), edition (relative path to the final manuscript or a package of its files) and edition_sha256 (SHA-256 of those bytes). All records in a paper release must reference the same edition. Use separate candidate arrays for separate editions.

Keep approval for exact wording and audience in addition to these fields. Recheck changed evidence, edition or wording. G2 and G3 reviewers must be independent of the author and writer. Verify each reviewer identity and read the actual verdict. The script screens recorded judgements. It does not infer baseline fairness, assess novelty, authenticate records or check claims absent from the array.

## checkpoint.md template

- Decision ID, plan version, revision and accepted/rejected alternatives with reasons
- Independent gate, scope, reviewer, blockers and decision file
- Verified claim IDs and source paths by audience
- Exploratory observations and pending TODOs
- Scheduler, host, device, budget, job and last log or idle
- Next action, owner, exclusive path and prerequisite

Resume by checking the revision, config digest, files, latest live job and verdict before continuing. Mark inconsistent records pending and preserve previous history.

## Bound inputs for new runs

The example above illustrates the earlier metadata fields. For new comparisons set `split` to the relative path of the data selection manifest. For simulations describe the selected scenarios or fixtures there. Add an `inputs` object using the following shape. Replace sample paths and digests with inspected values.

```json
{
  "source": {"path": "solver.py", "sha256": "TODO"},
  "split": {"path": "inputs/selection.csv", "sha256": "TODO"},
  "evaluator": {"path": "score.py", "sha256": "TODO"},
  "checkpoint": {"na": "The simulation starts from the declared initial condition."},
  "transform": {"na": "There is no fitted transform in this simulation."}
}
```

Every entry binds a non-empty local file to its lowercase SHA-256. Only checkpoint and transform allow an explicit non-applicability reason. For a trained system use the actual saved files. Include additional named entries for other material code, changes, data or evaluation components. A manifest check covers the manifest itself. Separately verify referenced payloads, exact loaded code and actual Git state. Inspect the independent review whenever inputs, claims or evaluation conditions change.

Supplying inputs automatically enables their checks. Use --strict to reject records missing them. Bare legacy records remain readable with a warning for historical work. New fingerprint fields include the bindings, stage, command and any explicitly supplied source, checkpoint, evaluator or transform. Re-review legacy approvals if their fingerprint changes. Do not backfill invented evidence. Missing inputs block new comparisons.

## Read-only execution preflight

For consequential executable transfers use a separate proposed run packet at the project root. A simple prompt or small local edit needs no packet. Start from the reviewed facts. An executable synthetic example is in scripts/test_engineering.py. Never copy synthetic approvals, dates or thresholds into a project.

- Copy the record's author, plan, hypothesis, prediction, revision, config, config_sha256, split, inputs, seed and run. The revision is a full lowercase commit or immutable package digest. Add operator, task, stage (S0 to S7), mode (EXECUTE or RECOVER), exact command, host, resource (cpu or gpu), device, positive integer budget_seconds, requested_seconds and memory_mib, and stop_rule. Bind scheduler and max_age_seconds to the reviewed scope. Only for unscheduled local CPU work set scheduler to LOCAL and max_age_seconds to 0. Otherwise use the actual scheduler name and its positive integer freshness limit. A recovery also needs a distinct parent_run, recovery_action and real checkpoint. Use a fresh attempt ID.
- `python scripts/preflight.py PROJECT/run.json --scope-digest` calculates an identifier only, even before review. Preserve it with the source decision. The reviewer, owner and operator separately verify the exact proposed scope. Record gate with plan, independent reviewer, verdict GO and scope_sha256. Record authorization with owner, reference, verdict APPROVED, expires_utc and scope_sha256. Record smoke with verdict PASS, log path, sha256 of that log and scope_sha256. Use the real approved records only. Changing a reviewed field requires fresh checks.
- Set spent_seconds from accounting, including all attempts. In checkpoint.md match Plan, Task, Stage, Revision, Config SHA256, Owner (operator), Execution authority (exact reference) State READY, Blocker NONE and a concrete Next action. Keep active task and handoff records aligned with the current operator, task, stage and mode. Keep blocked work explicitly blocked.
- For GPU or another scheduled resource add allocation with scheduler, lease, operator, host, device, scope_sha256, status HELD, idle (boolean), memory_mib, observed_utc and expires_utc. Use ISO 8601 zoned timestamps. The lease and permission must cover the requested window. Leave execution blocked if a prerequisite cannot be established.
- Run `python scripts/preflight.py PROJECT/run.json`. It validates local bytes and recorded consistency only. It cannot authenticate the reviewer, owner, scheduler or command, check a live device, spend funds, run a shell command or grant any permission. Reconcile the actual source approvals, heartbeat, resource identity, live budget, scheduler policy and code before acting. Use the same checks manually when scripts are unavailable.
