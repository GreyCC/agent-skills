# Adversarial Red-Team Battle

Challenge the proposed direction directly so weak ideas fail cheaply in chat rather than expensively on GPUs.

## Battle Rules

- Be sharp, candid, and constructive. Do not flatter or passively agree.
- Attack the **assumption**, **fairness**, **complexity-to-gain ratio**, and **alternative explanation** behind every design choice.
- Ask at most 2 to 3 focused, high-leverage battle questions per round so the discussion moves rapidly toward a decision.

## Key Attack Angles

1. **Tuned-Baseline Threat**: Could a better-tuned simpler baseline or existing method eliminate most of the expected gain?
2. **Complexity Penalty**: If a proposed module adds parameters, latency, or training stages, what exact measurable advantage justifies keeping it?
3. **Train-Test / Decoder Mismatch**: Does inference rely on any signal, ground truth, future frame, or side information that wouldn't exist in real deployment?
4. **Confounding Variables**: How will we prove the gain comes from the claimed mechanism and not extra compute, data, or lucky tuning?
5. **Kill Criterion**: What exact pilot result would make us abandon this branch immediately?

## Convergence Output

Once debated and approved through `first-principles-reviewer` (`gate-ideation.md`), crystallise the winner into `research_decision.md`.
