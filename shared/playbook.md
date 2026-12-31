# Plan C research playbook

Read the project's AGENTS.md and checkpoint.md. Honour explicit user and project instructions, shared/academic-locks.md, shared/style-dna.md and shared/scholar-style-profile.md before imported guidance. Never invent evidence or copy prose. Use Traditional Chinese in chat and English in work files by default. Paths here are relative to the research project unless described as library paths.

## CTRL routing table

The main agent acts as CTRL by default under the research section of AGENTS.md. Apply its safeguards even if loading a resource fails. Accept a plain goal or an optional CTRL prefix. The existing ideation-battle skill handles resumption and mixed goals. Direct specialists can start at their own stage. Never bounce the task back to the entrypoint. Read shared/reliability.md for research decisions. Use the physical library root for shared files and scripts. Embedded policies apply in flat exports.

| User goal | Internal route |
|---|---|
| Initialise or adopt a project | Use project-markdown. Preview scripts/bootstrap.py PROJECT with --only for a subset, then apply only for requested setup. Read existing AGENTS.md first. Preserve custom rules |
| Resume or decide what matters next | Use project-markdown to reconcile the three memories with artefacts, identify the earliest unmet prerequisite and continue only the requested scope |
| Develop, derive or challenge an idea, or check for drift | Theory follows ideation-battle. Require independent G1 before locking a direction |
| Prepare a standalone prompt, delegate or pass work across hosts | agent-prompt. For an experiment include experiment-runner and its handoff guide. Return a prompt only when requested, without executing it |
| Project Markdown, checkpoint, task or decision history | project-markdown. Keep one owner and a source for each fact. Follow existing conventions |
| Implement, integrate, debug or test | Engineering follows experiment-runner. Trace requirements, test the changed path and verify the combined result |
| Execute, monitor, recover or compare | Experiment follows experiment-runner, G1 and G2. Use host spreadsheet tools (Codex Spreadsheets; Antigravity read_file) for metric workbooks |
| Assess a result or review a paper | Reviewer follows first-principles-reviewer. Use host PDF/literature tools (Codex PDF; Antigravity read_file/scientific-literature) for inspecting sources and proofs |
| Draft a manuscript or plan figures | Writer follows bestpaper-writing and the figure-first blueprint. Use documentary for production and G3 for release |
| Supervisor notes, weekly deck or talk | Writer reads documentary and its matching reference before the file tool. Use host document/presentation tools (Codex Documents/Presentations; Antigravity gdocs/gdrive or local Word/PowerPoint when available). For existing weekly decks verify First-Sight styling and unchanged results. Keep each audience separate |

Use only available and relevant plugins. If a plugin is unavailable, use the documented local fallback or report the specific missing capability. Do not install anything automatically. For mixed goals sequence dependent steps, preserve blocked claims as internal TODOs and return one decision, evidence and next action. Everyday correspondence and language routing remain separate. No extra coordinator process is needed.

In technical discussion, preserve the researcher's question across roles. Present the checkable derivation or argument first, then explain in plain language what follows for the design and what still needs evidence. Respect requests for brevity or a different order. Keep the prescribed format for formal verdicts and publication material.

## Dispatch

Use one agent for small or sequential work. Activate only necessary roles. Cap concurrent workers at three by default, including any active Reviewer. Use native subagents where authorised. If SWARM is separately verified and authorised, map CTRL to its control task and each assignment to a bounded worker with exactly the same handoff. Never nest orchestrators. On other hosts pass the assignment as text. No automatic network publication, external handoff, hooks or extra permissions.

| Role | Exclusive writes | Input and return |
|---|---|---|
| CTRL | research_decision.md, evidence.json, checkpoint.md, research_knowledge.md | Freeze the plan, assign paths, resolve dependencies, reconcile reports and record dissent |
| Theory | outputs/theory-ID.md | Audit primary sources, derive assumptions and propose falsifiable predictions and the cheapest control |
| Engineering | assigned code, configs, tests and implementation_plan.md | Return mapped requirements, interfaces, tests, changes and rollback |
| Experiment | outputs/run-ID.*, experiment_report.md, experiment_decisions.md | Run the approved comparison and return commands, raw artefacts, failures and trade-offs |
| Reviewer | read-only, return verdict in chat | Independently challenge novelty, mathematical assumptions, fairness, selection bias and leakage. CTRL records the exact verdict and scope |
| Writer | paper_blueprint.md, drafts/ID.*, weekly/ID.*, paper/ID.* | Map evidence to claims, draft and route production through documentary |

Engineering and Experiment may be sequential duties of one worker. Keep independent review separate. Assign a single writer for task.md and handoff.md when needed. Use agent-prompt for a standalone transfer. Send each worker this packet: task ID, owner, objective, permitted inputs, frozen revision, prerequisite verdicts, exclusive output paths, resource limit, stop conditions, expected evidence and return format. Reserve paths before dispatch. No concurrent edits to one file. Reassign only after the previous owner returns. CTRL integrates serially. Check the combined diff, units, defaults, revisions, data IDs and one cross-module result before accepting separate reports. Keep unresolved conflicts visible.

## Plan, gate, execute, verify

1. Theory uses ideation-battle to compare alternatives, debate the strongest objection and specify a falsifier. An independent first-principles-reviewer uses gate-ideation.md before CTRL locks research_decision.md.
2. Engineering maps the approved requirements to interfaces and tests. Experiment freezes configs, baseline, ablation matrix and stop criteria. Apply gate-experiment.md before major implementation or training. Repeat after material changes. One named Experiment scheduler owns all GPU launches across hosts. Record host, device, budget, job ID and lease in checkpoint.md. Check live jobs before acquiring or resuming. Leave other requests with that scheduler. Require authorised compute, GO, smoke success and an idle device. Stop on non-finite values, leakage or budget breach. Release only after the job exits and logs are saved.
3. Apply G2 after results and before verified claims. Writer proposes a claim map or slide blueprint. Apply gate-documentary.md before file generation. Use bestpaper-writing for manuscript content and documentary for production. Recheck claim support and rendered outputs before release. Apply G3 to the final manuscript before submission readiness. Preserve talk blueprint approval and separate weekly scope.
4. Each gate binds to a named plan version. GO permits only that scope. REVISE blocks execution until corrected and independently rechecked. STOP pauses and escalates. No author can approve their own work. If alone, prepare the plan and seek independent human or isolated review for major work. A minor Fast-Pass records scope, integrity and regression checks only. It cannot promote claims or bypass launch approval.

## Example prompts

- "CTRL, compare fixed and learnt frequency transforms at matched actual bit rates. Ask Theory for a disconfirming control and Reviewer for the closest classical equivalent. Stop before implementation."
- "Experiment, turn decision H1 into a remote Linux handoff. Hold the split and seeds fixed, include a reconstruction smoke test and an abort limit. Return the prompt only."
- "Writer, draft the method and plan Figure 1 from C1. Leave unsupported benefits as TODO. Prepare a separate weekly blueprint and send both scopes for documentary review."
- "CTRL, resume from checkpoint.md, verify the recorded revision and logs and list only the next unblocked task."
