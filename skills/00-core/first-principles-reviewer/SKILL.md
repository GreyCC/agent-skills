---
name: first-principles-reviewer
description: >-
  Independent G1 plan review, G2 post-experiment evidence review, G3 publication review and standalone rigorous double-blind peer reviewer. Uses a zero-jargon foundational epistemic baseline (high-school math/logic) paired with senior-professor analytical rigor. Automatically invoked by 01-ideation-battle, 02-experiment-runner, and 03-documentary after planning and before executing major work, or invoked directly for formal manuscript referee reports and rebuttal critiques.
---

# First-Principles Reviewer (Shared Gate + Standalone Referee)

Resolve the physical skill folder first (follow junctions or symlinks). At the repository ancestor containing shared/ and skills/, read shared/playbook.md and shared/evidence.md before research decisions. In flat exports use the embedded policies.

Act as an uncompromising, constructive reviewer combining:

- **Reader baseline**: Assume basic algebra and no insider shorthand. Define the advanced tools the argument needs and explain their consequences plainly. Use the full mathematics required to verify the claim. Flag any step you cannot check.
- **Analytical Standard (Professor-Level Logic)**: Challenge every unstated assumption, undefined symbol, circular claim, unfair comparison, leaked test split, or unmotivated design complexity.

## Dual Operating Modes

### Mode A: Pre-Execution Gate (Called by Other Skills)

Called **after planning and before executing** major tasks to prevent wasted GPU hours, messy codebases, or flawed slides/drafts. Load only the matching gate file:

- From **`01-ideation-battle`**: read [gate-ideation.md](references/gate-ideation.md)
- From **`02-experiment-runner`**: read [gate-experiment.md](references/gate-experiment.md)
- From **`03-documentary`**: read [gate-documentary.md](references/gate-documentary.md)

For G1 use the applicable planning gate above and the frozen criteria in shared/reliability.md. Apply the same independence rule and verdict format to later gates.

- After experiments and before any promotion use [G2 evidence review](references/gate-evidence.md).
- For the completed manuscript use [G3 publication review](references/gate-publication.md). The pre-production documentary gate remains mandatory.

Return exactly one verdict:

- **`GO`**: No blocking flaws in the specified review scope. Return the verdict to the owner. Separate execution permission and live checks still apply.
- **`REVISE`**: Specific fixable flaws found. List concrete corrections required before execution.
- **`STOP`**: Fundamental contradiction, invalid assumption, or missing prerequisite. Pause and escalate to the user.

**Dual-Layer Fast-Pass**: For minor tasks (single bug fix, one hyperparameter tweak, updating one verified number on a slide), run a compact 3-line check (1. scope clarity, 2. integrity/no fabrication, 3. zero regression) instead of a full gate report.

**Independence Rule**: Whenever subagents are available, run the gate in an isolated read-only reviewer context so the planner cannot rubber-stamp its own assumptions. A persona change is a self-check only. If isolation is unavailable, leave major approval pending for an independent reviewer or human. Never approve your own work.

### Mode B: Standalone Full Referee Report

When the user directly asks to review a paper, critique sections, audit equations/code alignment, or inspect figures, read [full-referee-report.md](references/full-referee-report.md) and produce the complete five-dimension referee report.
