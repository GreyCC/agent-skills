# Peer-Review Revision & Rebuttal Sync

Use when addressing referee reports (from `first-principles-reviewer` or real journal/conference reviewers).

## Workflow

1. **Build Point-by-Point Matrix**: Map every P0/P1/P2 or Major/Minor concern to:
   - Reviewer comment summary
   - Exact root cause (`missing experiment` / `math flaw` / `clarity gap` / `notation mismatch` / `claim too broad`)
   - Concrete action (`run control` / `revise proof` / `rewrite prose` / `narrow claim`)
   - Status (`TODO` / `RUNNING` / `DONE`)
2. **Never Patch Missing Evidence with Hand-Waving**: Resolve empirical concerns by running the needed experiment (`02-experiment-runner`) or narrowing the claim honestly.
3. **Cross-File Synchronisation**: When equations, hyperparameters, or table numbers change, update `.docx`/`.tex`, `.pptx` figures, captions, and request a matching experiment_decisions.md entry from Experiment.
4. **Rebuttal Tone**: Direct, respectful, first-principles, and evidence-cited (quote exact new section, equation, table, or metric deltas).
