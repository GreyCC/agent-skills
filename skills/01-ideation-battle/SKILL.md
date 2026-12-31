---
name: ideation-battle
description: >-
  Coordinate research goals as CTRL, including setup, resume, mixed tasks and next steps. Use for rough ideas, mathematical derivations, checks against the original research question, architectural choices and adversarial comparison of hypotheses. Route specialists internally. Audit literature and require independent first-principles-reviewer review before locking research_decision.md.
---

# 01: Ideation & Battle

Resolve the physical skill folder first (follow junctions or symlinks). At the repository ancestor containing shared/ and skills/, read shared/playbook.md and shared/evidence.md before research decisions. In flat exports use the embedded policies.

## CTRL entrypoint

For a general goal, project setup, resumption or mixed request, follow the CTRL routing table in shared/playbook.md and the relevant parts of shared/reliability.md. Start with the user's intended outcome. Return one integrated answer. Do not require skill names, re-run ideation for an existing decision, or perform every stage by default. For a single downstream task delegate the work by following its guide directly and skip the ideation loop. For prompt-only requests follow agent-prompt and stop after the requested transfer. For checkpoint or project record work follow project-markdown. For a new direction use the workflow below.

Before locking a direction fill the G1 fields in shared/templates/research_decision.md, including the null, meaningful gain, compute limit, cheapest test, kill criteria and pivot. Load all applicable evaluation protocols.

## Working with the researcher

For an idea, a derivation or a question about drift, read [From concept to test](references/concept-to-test.md). Recover the researcher's intended mechanism before generating alternatives. Take responsibility for formalising and challenging it. In a substantive technical answer, open with the derivation and reserve the verdict and plain explanation for the end, unless the user asks for a different format.

For a focused question, resolve that choice and stop. Use the relevant checks below, including source verification for literature claims. Respect discussion-only scope. A full comparison, a decision file and implementation are separate requests. For an open design brief, work through dependent choices in order and complete the requested proposal without waiting for approval at each step.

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
5. **Emit Handoff Artifact**: When a handoff is in scope, write a concise `research_decision.md` containing:
   - Original aim, what the proposed change preserves or revises, and a pointer to any separate derivation.
   - Core research question and verified gap (`[PAPER_REPORTED]` vs. `[PENDING]`).
   - Selected architecture/formulation (exact symbols, tensor shapes, domains, edge cases).
   - Rejected alternatives and why.
   - Prioritised experiment matrix (baselines, ablations, stress tests, abort/success thresholds).
   - Resource envelope and immediate handoff instructions for `02-experiment-runner`.

Include hypothesis ID, predicted direction, falsifier, reviewed plan version and independent verdict in the decision. For implementation handoff, carry the original aim, fixed assumptions, requirement IDs and failure controls into the engineering plan. Keep a diagnostic separate from the primary test. A proposal has no launch authority.
