# Literature & Gap Audit

Expand beyond the user's seed references to stress-test novelty and avoid reinventing solved mechanisms.

## Search Strategy

1. **Task and Failure**: Combine the target task with the visible failure or deployment constraint (e.g., video coding + temporal drift / causal latency / memory bound).
2. **Mechanism Without Buzzwords**: Search synonyms, mathematical equivalents, and classical signal-processing methods that solve the same subproblem under older names.
3. **Contradiction Search**: Actively look for work that already resolves the alleged gap, negative results, or simpler baselines.

## Evidence Rules

- Verify title, authors, year, and publication status from primary sources.
- Record exact section, equation, table, or code location for every pivotal claim.
- Label claims clearly as `[PAPER_REPORTED]`, `[MEASURED]`, or `[PENDING]`.
- Preserve comparability: check degradation model, scale, color space, crop, temporal support, frame selection, and bitrate/step budgets.

## Compact Synthesis Table

| Source & Locator | Available at Inference | Core Operation & Objective | Tested Conditions & Evidence | Residual Gap / Threat |
|---|---|---|---|---|

## Gap Classification

Classify each candidate gap honestly:
- **Demonstrated failure** (measured/reported under controlled conditions)
- **Untested condition** (motivates an evaluation, not a failure claim yet)
- **Conflicting finding** (requires a discriminating test)
- **Hypothesised mechanism** (requires diagnostic validation before scaling)
