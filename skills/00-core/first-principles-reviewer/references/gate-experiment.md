# Gate: Engineering & Experiments (`02-experiment-runner`)

Run after writing `implementation_plan.md` and **before** implementing major modules or launching expensive training/benchmark runs.

## Checklist

1. **Flat Codespace Compliance**
   - Are all runnable entrypoints (`main.py`, `train.py` / `trainer.py`, `validate.py`, `demo.py`, `eval.py`) placed directly at the repository root?
   - Are folders capped at **maximum 1 subfolder level** (no `src/engine/runners/` or 2+ nested directories)?
   - Are variants controlled via `configs/` flags instead of duplicated scripts?
2. **Experimental Fairness & Leakage**
   - Are dataset splits strictly separated by source image, video, or scene (zero patch/clip leakage)?
   - Do baselines and proposed models share matched data, compute/parameter/step budgets, crop/color rules, and metric implementations?
   - Is the held-out test set protected from hyperparameter tuning?
3. **Fail-Fast Smoke Test Gate**
   - Does the plan mandate a short smoke test (forward/backward shape check, finite gradients, NaN guard, VRAM check, 1-to-4 sample overfit sanity check) before full training?
   - Are resume checkpoints, seeds, and exact CLI commands logged?
4. **Honest Evidence & Resource Envelope**
   - Are local vs. remote resource limits respected (no unapproved paid compute)?
   - Will outputs be saved as structured JSON/CSV metrics + visual PNG grids for downstream reporting?

## Output Format

- **Verdict**: `GO` | `REVISE` | `STOP`
- **Layout Check**: `PASS` or exact offending nested path(s).
- **Blocking Issues** (if any): Concrete flaw + required plan edit before coding or GPU launch.
- **Required Smoke-Test Gate**: Exact verification command/criterion.
