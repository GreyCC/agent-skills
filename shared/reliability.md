# Scientific reliability

## Resume and remember

CTRL reads AGENTS.md, checkpoint.md, relevant experiment_decisions.md entries and research_knowledge.md before a new plan. Verify the revision, split, checkpoint compatibility, configs, logs and live jobs against the evidence ledger. If stale, mark affected work pending and recover the last consistent decision. Do not delete history. Only initialise missing files when project setup is requested. For on-demand records use project-markdown. For standalone assignments consult agent-prompt. Respect any prompt-only or discussion-only boundary.

- Working memory in checkpoint.md is a short, replaceable snapshot. Refresh after each handoff, gate or interruption. Record next owner and one unblocked action.
- Decision memory in experiment_decisions.md is append-only. Experiment records what changed, rejected alternatives, budget consumed, stop or pivot reason and gate references. CTRL links the entry from the checkpoint.
- Scientific memory in research_knowledge.md is append-only. CTRL records the precise proposition, domain, regime, boundary conditions, counterevidence and source IDs. Start HYPOTHESIS, use EXPLORATORY for preliminary observations. Only G2 can justify VERIFIED or FALSIFIED within tested conditions. A weak test or exhausted budget is inconclusive. Mark a replaced entry SUPERSEDED by linking to its successor and state why. Never generalise one failed architecture to its entire family. Reopen conflicting claims for review.

## G1 before experiments

For each hypothesis freeze the prediction, null, primary metric and unit, direction, minimum meaningful gain, uncertainty rule, matched baseline, cheapest discriminating test, seeds, split, maximum compute and time, early stop conditions and pivot. Record where thresholds came from. Do not invent a threshold. Unknown essentials block launch. Reject post-hoc threshold changes. Version a new plan for any pivot.

Choose every applicable file from shared/evaluation/ by task and mechanism. Record names and justified exclusions in research_decision.md. Apply the same checklist at G2. Outside these domains define explicit controls in the plan.

| Work | Protocol |
|---|---|
| Video codec | neural-video-coding.md plus image-compression.md for rate accounting |
| Image codec | image-compression.md |
| Generative synthesis | generative-modelling.md |
| Frequency transform | frequency-representation.md |
| Domain mapping | domain-transfer.md |

Keep both existing G1 reviews: gate-ideation before locking a direction and gate-experiment before major implementation or training. For a direct experiment request use the experiment gate with explicit hypothesis and controls. Run the cheapest authorised test first. Compare results at each planned interim check. Stop on a hard limit, invalid input, leakage or invalid numerics. Do not silently extend the budget. Record outcome and return to CTRL.

## Transfers and recovery

Use the scope, version, input bindings and current resource checks in shared/evidence.md. Preserve the working code path and baseline until the combined changes pass appropriate tests. Distinguish implementation from execution, and monitoring from recovery. After an interruption verify saved state, budget consumed, actual jobs and ownership again. No automatic restart or resource extension. A controlled small test may fail without disproving the research idea.

## G2 and G3

After results, apply first-principles-reviewer/references/gate-evidence.md before promotion. Keep negative findings. A GO for an honest null result never implies a successful intervention. CTRL links verdict to evidence.json and scientific memory. Recheck when inputs change.

For a manuscript, Writer fills paper_blueprint.md from the project template in shared/templates/ before drafting. In a flat export use the embedded template. Plan figures before prose. Keep missing support in internal TODOs. Retain gate-documentary for blueprints before production. After formatting use gate-publication.md for the exact paper edition before submission readiness. Weekly and supervisor editions require independent scope-specific approval and G2 for empirical claims. Never transfer approval between audiences.

For every review CTRL records the reviewer identity, plan or edition, verdict, source locators, scope, limitations, corrections and next action. Reject self-review. Scripts only check recorded evidence. No script or role label grants scientific approval.
