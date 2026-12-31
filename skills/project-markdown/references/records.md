# One owner and one source per fact

Use the project's equivalent names. The templates are starting points. Carry a stable plan, task or run ID across records. Link to the source instead of maintaining copies of the same decision.

| Record | Purpose and owner | Lifecycle |
|---|---|---|
| README.md | Project maintainer explains purpose, entry points, environment, one minimal example and where results live | Keep current |
| AGENTS.md | Project rules and authority boundaries | Change rules only when authorised |
| research_decision.md | CTRL records the reviewed question, alternatives, discriminating test and limits | Preserve each locked revision |
| implementation_plan.md | Engineering maps requirements to code, dependencies, tests and reversal | Version after a material change |
| task.md | Assigned owner tracks actionable work and acceptance evidence | Update on transitions |
| checkpoint.md | CTRL records the latest consistent state, scope, blocker and next owner | Replace only the snapshot |
| experiment_decisions.md | Experiment records decisions, alternatives, costs and reasons | Append a dated ID and link superseded decisions |
| research_knowledge.md | CTRL records propositions, conditions and counterevidence | Append, preserve scope and G2 status |
| experiment_report.md | Experiment records a run or campaign, including failed trials | Version per run or campaign |
| handoff.md | Dispatch owner specifies the next bounded assignment | Generate only for a durable transfer |

The ledger and original run files own measured values. A Markdown summary references them. A completed task is evidence of work, not evidence of a scientific claim. Keep verified conclusions separate from open hypotheses. If authors disagree, retain both readings and the check that will resolve them.

## Illustrative checkpoint excerpt

| Field | Value |
|---|---|
| Plan | P3 |
| Stage | S2 |
| State | BLOCKED |
| Task | T4 |
| Owner | Experiment |
| Execution authority | Pending |
| Blocker | Split manifest not yet verified |
| Next action | Compare the manifest with the registered sample IDs. |

In this example the previous implementation check can remain complete. The matched evaluation stays open. No unavailable measurement is implied.

## Consistency checks

Use the simple two-column fields in the templates for machine checks. The active snapshot, current assignment and plan must agree on shared identifiers. For a checkpoint use the real revision and config digest or record why that field is not applicable. Use Blocker NONE only for a genuinely unblocked READY checkpoint. For active records keep Owner, State, Stage and Mode consistent. A plan may have a different author. Keep older plans and completed tasks in their historical records. Do not rewrite a past verdict to remove a conflict. For remediation record the discrepancy, source inspected, corrective decision and owner.

The local checker covers ordinary relative inline file links outside code, standard active record fields and optional externally supplied plan, revision and configuration. Review anchors, reference-style links, non-standard syntax, time-sensitive state and external URLs separately. Inspect claims and permissions against original evidence even after a clean check.
