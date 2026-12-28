---
name: ideation-battle
description: >-
  Coordinate research goals as CTRL, including project setup, resume, mixed tasks and next steps. Route specialists and file tools internally. Explore research ideas divergently, audit seed and extended literature, and run structured adversarial peer-review debates ("battles") with the user to converge on the strongest engineering and experiment plan. Always invokes first-principles-reviewer (gate-ideation.md) before locking research_decision.md. Use when starting a new research project, refining a novel hypothesis, comparing architectural directions, or deciding what to build and test next.
---

# 01: Ideation & Battle

Resolve the physical skill folder first (follow junctions or symlinks). At the repository ancestor containing shared/ and skills/, read shared/playbook.md and shared/evidence.md before research decisions. In flat exports use the embedded policies.

## CTRL entrypoint

For a general goal, project setup, resumption or mixed request, follow the CTRL routing table in shared/playbook.md and the relevant parts of shared/reliability.md. Start with the user's intended outcome. Return one integrated answer. Do not require skill names, re-run ideation for an existing decision, or perform every stage by default. For a single downstream task delegate the work by following its guide directly and skip the ideation loop. For a new direction use the workflow below.

Before locking a direction fill the G1 fields in shared/templates/research_decision.md, including the null, meaningful gain, compute limit, cheapest test, kill criteria and pivot. Load all applicable evaluation protocols.

Turn a seed idea, goal, and optional references into a battle-tested `research_decision.md` ready for `02-experiment-runner`.

## Inputs From User

- Core idea / hypothesis (even rough).
- Goal / target venue / compute constraints.
- Seed references (if provided).

## Workflow

1. **Literature & Gap Audit**: Read [literature-audit.md](references/literature-audit.md). Search for the closest technical predecessor, classical equivalents, and contradicting papers that challenge the claimed gap.
2. **Divergent Proposal Generation**: Read [divergent-proposer.md](references/divergent-proposer.md). Propose 2 to 4 genuinely distinct candidate paths (including at least one simpler first-principles alternative) with falsifiable predictions and cheapest distinguishing tests.
3. **Adversarial Battle Loop**: Read [red-team-battle.md](references/red-team-battle.md). Debate the trade-offs candidly with the user. Do not sycophantically endorse weak assumptions.
4. **Shared Reviewer Gate (Mandatory Before Locking)**:
   - Call `first-principles-reviewer` with `references/gate-ideation.md` on the leading candidate plan.
   - If verdict is `REVISE` or `STOP`, resolve the blocking issue or re-battle with the user before locking.
5. **Emit Handoff Artifact**: Write a concise `research_decision.md` containing:
   - Core research question and verified gap (`[PAPER_REPORTED]` vs. `[PENDING]`).
   - Selected architecture/formulation (exact symbols, tensor shapes, domains, edge cases).
   - Rejected alternatives and why.
   - Prioritised experiment matrix (baselines, ablations, stress tests, abort/success thresholds).
   - Resource envelope and immediate handoff instructions for `02-experiment-runner`.

Include hypothesis ID, predicted direction, falsifier, reviewed plan version and independent verdict in the decision. A proposal has no launch authority.
