---
name: experiment-runner
description: Design, implement, debug, test and integrate research software. Plan, execute, monitor, recover or compare authorised experiments locally or through a bounded handoff. Use for numerical, simulation, data, systems and ML work, including resource limits, evaluator compatibility and reproducibility.
---

# 02. Engineering and experiments

Resolve links to the physical skill directory. At the ancestor containing shared/ and skills/, read shared/playbook.md, shared/evidence.md and shared/reliability.md. Use embedded policies in flat exports. Keep the author's intended mechanism and approved baseline in view.

## Select the action

Distinguish inspection, planning, implementation, testing, execution, monitoring and recovery. A prompt request goes to agent-prompt and [experiment handoff](references/antigravity-handoff.md). Supply the requested prompt and stop. A monitoring task cannot restart a job. For working records use project-markdown. Preserve local equivalents. Do not create an entire project scaffold for one fix.

- **Engineering** owns assigned code, interface contracts, tests and the change report. Read [design and integration](references/engineering.md) and [layout](references/flat-codespace-spec.md) for substantive changes. For a failure use [debugging](references/debugging.md). Pass a reviewed implementation with its tests, revision, configuration and unresolved risks to Experiment.
- **Experiment** owns the protocol, runs, monitoring, evaluation and decisions. Use [staged execution and recovery](references/execution.md) and [experiment reporting](references/experiment-report.md) as relevant. One agent may perform both functions sequentially under the same limits. An independent reviewer evaluates the work. One existing scheduler retains resource control.

## Work in order

1. Check the approved question, current code, project rules, strongest relevant working baseline, inputs and revision. Map each important research requirement to an operation and a discriminating test. State what a passing result cannot establish. Use shared/templates/implementation_plan.md for major work and task.md for a live checklist when useful.
2. Before major implementation or training require independent G1 using first-principles-reviewer/references/gate-experiment.md for this version. Recheck material changes. For a minor local correction use the three-line Fast-Pass covering scope, integrity and regression. This cannot authorise a launch.
3. Implement the smallest faithful change. Use [test levels](references/testing.md) appropriate to the risk. Check the baseline, changed path and combined system. Separate proposed checks from executed results. Do not claim that a successful smoke test confirms a scientific mechanism.
4. For an authorised run freeze the applicable protocols, split, evaluator, resolved configuration, exact code revision, limits and stopping rule. Reconcile saved transform, checkpoint and evaluator before any comparison. Conflicts block comparison until corrected. Never start or resume on a busy device, an uncertain lease or an unverified approval. Never create another queue.
5. Record actual commands, outputs, adverse findings, runtime and resource use. Preserve failed trials. Stop at limits. Request independent G2 before promoting results. Pass evidence and decision IDs to CTRL. Keep reports, reproducible data and meaningful diagnostics proportional to the task.
