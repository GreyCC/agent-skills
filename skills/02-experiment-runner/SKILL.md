---
name: experiment-runner
description: >-
  Implement clean flat-structured research codebases, run fail-fast smoke tests, launch and monitor experiments, and generate honest structured experiment reports. Supports both Local Execution mode and Remote/Antigravity Agent Prompt handoff mode. Always enforces the flat codespace layout (max 1 subfolder level, runnable entrypoints at root) and calls first-principles-reviewer (gate-experiment.md) after planning and before major coding or GPU runs.
---

# 02: Coding, Engineering & Experiment Runner

Resolve the physical skill folder first (follow junctions or symlinks). At the repository ancestor containing shared/ and skills/, read shared/playbook.md and shared/evidence.md before research decisions. In flat exports use the embedded policies.

Execute engineering plans from `research_decision.md` (or direct user tasks) cleanly, reproducibly, and honestly.

Follow shared/reliability.md locally and in remote prompts. Freeze G1 kill criteria and all applicable domain protocols before launch. Stop and log a breached limit, never expand a budget automatically. Request independent G2 after results. Pass the decision and evidence IDs to CTRL for research_knowledge.md and checkpoint.md.

Before comparing any checkpoint, reconcile the exact saved transform, resolved configuration, code revision and evaluator. A conflicting transform blocks comparison. Record what must be restored. A busy device or uncertain lease stays with the existing scheduler. Do not launch or create a competing queue.

## Dual Operating Modes

1. **Local Execution Mode**: Directly edit code, run smoke tests, execute experiments, monitor logs, and write `experiment_report.md` in the active workspace.
2. **Handoff Prompt Mode** (for remote Linux GPU / Google Antigravity / Cline / Codex): Read [antigravity-handoff.md](references/antigravity-handoff.md) and emit a self-contained, execution-ready prompt enforcing every guardrail below.

## Mandatory Flat Codespace Rule

Read [flat-codespace-spec.md](references/flat-codespace-spec.md). Key invariants:

- **Maximum 1 subfolder level** (strictly forbid 2+ nested folder levels such as `src/models/blocks/` or `src/engine/runners/`).
- **Runnable entrypoints always at the repository root**: `main.py`, `train.py` (or `trainer.py`), `validate.py`, `eval.py`, `demo.py`.
- All variants and ablations controlled via `configs/` flags, never duplicated `train_v2.py` scripts.

## Workflow

1. **Inspect & Plan**: Check workspace layout, hardware (GPU/VRAM), data paths, existing logs, and checkpoints. Draft `implementation_plan.md` and `task.md`.
2. **Shared Reviewer Gate (Mandatory Before Major Coding or Training)**:
   - Call `first-principles-reviewer` with `references/gate-experiment.md`.
   - For minor bug fixes or single config tweaks, run the 3-line Fast-Pass check.
   - Do not launch full training until the verdict is `GO`.
3. **Implement & Smoke-Test (Fail-Fast)**:
   - Verify forward/backward tensor shapes (explicitly documenting `[B,C,T,H,W]` vs `[B,T,C,H,W]`), finite gradients, NaN guard, VRAM footprint, split independence, and 1-to-4 sample overfit sanity check.
   - Verify `--dry-run`, `--max-steps`, and `--seed` controls.
4. **Run, Monitor & Profile**:
   - Record exact CLI command, resolved config, seed, git/code version, checkpoint path, runtime, and peak VRAM.
   - Measure real end-to-end metrics (e.g., actual bitstream bytes for coding, PSNR/SSIM/LPIPS/FID/BD-rate, latency/FPS).
5. **Report Honestly**:
   - Read [experiment-report.md](references/experiment-report.md) and generate `experiment_report.md` plus structured JSON/CSV metrics and PNG visual comparison grids for `03-documentary`.

Record each selection, rejected alternative, trade-off and run ID in experiment_decisions.md. Apply the evidence contract and single GPU scheduler rule to both local and remote execution.
