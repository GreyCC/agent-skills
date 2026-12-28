# Project evidence contract

CTRL keeps evidence.json and checkpoint.md in the project root. Use one record per empirical claim and run, with unique claim IDs. Link all contributing records for aggregates. Paths are project-relative. Use immutable versioned files and a full Git commit plus a saved diff for any dirty run. A changed config, dataset, evaluator or code invalidates approval for the new run.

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

Run `python scripts/evidence.py PROJECT/evidence.json paper` from the skill library to screen empirical records before release. It checks metadata and local inputs only. Independent review must confirm the metric interpretation, source authenticity, all comparisons and the final manuscript. Never infer approval from a successful script.

## Review fields for v2.1

The original gate is G1. For any verified empirical record run python scripts/evidence.py PROJECT/evidence.json fingerprint on a candidate array with real run files. This prints each claim ID and a digest covering the reviewed claim, plan, G1, run metadata and actual log and metric bytes. The config is checked against config_sha256. Use a candidate file beside the master ledger when it also contains unfinished work. A digest never grants approval.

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
