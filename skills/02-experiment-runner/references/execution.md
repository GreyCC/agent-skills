# Stage decisions, monitoring and recovery

Use stages as labels for the decision being made. Choose the relevant subset. Existing study IDs and milestones remain authoritative. A stage label confers no permission to progress.

| Stage | Decision | Minimum useful evidence |
|---|---|---|
| S0 Feasibility | Is the idea testable? | Assumptions, input availability, reference case, cost and falsifier |
| S1 Correctness | Was it implemented faithfully? | Oracle, interface, regression and smoke checks |
| S2 Mechanism | Does the intended operation change the predicted quantity? | Targeted perturbation, bypass and competing control |
| S3 Pilot | Is a larger test justified? | Bounded estimate, uncertainty, feasibility and cost |
| S4 Controlled comparison | What explains the difference? | Matched baseline, frozen ablation matrix and confounds |
| S5 Full study | How does it perform at the agreed scale? | Complete planned runs, failures and aggregation |
| S6 Robustness | Where does it fail or generalise? | Predeclared stress conditions and subgroup limits |
| S7 Reproduction | Can the finding be reconstructed? | Independent replay, saved inputs, raw evidence and G2 review |

Before each selected stage state the question, success, failure and inconclusive conditions, minimum useful test, maximum time, memory, money and compute where relevant, and allowed next action. Freeze thresholds and interim looks before results. No numerical cut-off without a defensible source.

## Preflight

Verify the reviewed version, owner authorisation, host, command, inputs, code changes, environment, smoke evidence, data selection, evaluator and remaining budget. For structured execution packets use the library's read-only scripts/preflight.py with the contract in shared/evidence.md. It cannot verify authority or reserve resources. Check the real scheduler and live jobs immediately before launch. Match the exact host, device, lease, expiry, job and authorised stage. A stale observation, missing approval, incompatible checkpoint, exhausted budget, occupied device or ambiguous ownership blocks launch. Never start a second scheduler.

## During a run

Record the job ID, scheduler, host, allocation, start time, next observation, progress unit, throughput, finite values, resource use and elapsed budget. Inspect the agreed heartbeat and progress at the agreed interval. A slow or silent log alone does not prove failure. Reconcile the process, scheduler and log before acting. Monitoring alone permits observation only. Escalate anomalies to the responsible owner. Stop safely within authority for a breached limit, invalid inputs or leakage. Retain the failed attempt and logs.

## After interruption

1. Reconcile job ID, last durable step, saved state and remaining allocation. If the job is running, resume observation. If uncertain, do not duplicate, kill or take over.
2. Verify the exact checkpoint bytes, code, resolved settings, dataset ordering, evaluator and saved transform. For training check optimiser, scheduler, sampler, precision and random state as applicable. A weights-only restart is a distinct run unless the protocol explicitly says otherwise.
3. Resume only with recovery and execution authority, a valid continuation point, new live checks and enough remaining budget. Use a distinct attempt ID linked to its parent. Preserve previous logs, count all attempts against the ceiling and avoid duplicate observations. No automatic retries outside the approved policy.
4. Confirm exit status, coverage and saved evidence. Release resources through the scheduler after exit and log preservation. Update the decision history and snapshot via their owners. Report incomplete trials as such. A failed execution is not evidence against a hypothesis.
