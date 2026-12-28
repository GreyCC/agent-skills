# Antigravity & Remote Agent Handoff Prompt Spec

Use when generating an execution-ready prompt for **Google Antigravity**, Cline, Roo Code, or Codex running on a local or remote Linux GPU machine.

## Required Prompt Structure

1. **Role, Goal & Workspace Context**:
   - State the concrete engineering objective and explicit paths block (with clear placeholders only if unknown).
   - Instruct the agent to inspect the existing workspace and hardware (GPU/VRAM) first.
2. **Plan-First & Reviewer Gate**:
   - Require `implementation_plan.md` and live checklist `task.md` before major edits or long runs.
   - Instruct the agent to verify flat layout compliance and experimental fairness (`gate-experiment.md`) before executing.
3. **Flat Codespace Mandate**:
   - Embed the core rules from `flat-codespace-spec.md`: top-level `main.py` / `trainer.py` / `validate.py` / `demo.py`, **max 1 subfolder level**, config-driven variants.
4. **Fail-Fast Smoke-Test Gate**:
   - Require a quick smoke test (e.g., 5–10 steps forward/backward, tensor shape checks, finite gradients, NaN guard, VRAM profiling) in the terminal before full training.
   - Hard stop and diagnose if any check fails; never cascade bad runs.
5. **Required Deliverables & Artifacts**:
   - Structured metrics (`outputs/*.json` or `*.csv`).
   - Side-by-side visual verification grids (`outputs/*.png`) from real inputs.
   - Final `experiment_report.md` and Walkthrough artifact with exact CLI commands, trade-offs, hardware stats, and Go/No-Go recommendation.

## Gotchas

- Never write vague conversational prompts. Always give explicit file names, CLI commands, and pass/fail acceptance criteria.
- For ML / video coding / restoration tasks, require real end-to-end measurements (e.g., real bitstream byte counts, matched compute/parameter budgets, hardware VRAM/FPS) rather than proxy estimates alone.

Include the frozen plan ID, independent GO, config digest, baseline, split manifest, seeds, revision, evidence paths and experiment_decisions.md. Name one scheduler across machines. Require lease and live-job checks, time and VRAM limits, a stop rule and a log handback. Leave GPU execution blocked if approval, smoke success or resource ownership is missing.
