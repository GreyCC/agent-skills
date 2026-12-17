# Flat Codespace Specification (Mandatory)

Keep research codebases minimal, readable, and easy to navigate at a glance.

## Hard Layout Rules

1. **Runnable Entrypoints Always at Root**:
   Put every script a user launches directly in the top-level directory:
   - `main.py` (unified CLI dispatcher, optional if scripts are standalone)
   - `train.py` or `trainer.py`
   - `validate.py` / `eval.py`
   - `demo.py`
2. **Maximum 1 Subfolder Level**:
   Never create folders 2 or more levels deep inside source code (e.g., **forbidden**: `src/models/layers/`, `code/engine/utils/`, `experiments/run1/configs/`).

## Recommended Template

```text
project-root/
├── README.md
├── implementation_plan.md
├── task.md
├── experiment_decisions.md
├── main.py                # Unified entrypoint (optional)
├── trainer.py             # Training loop & checkpointing
├── validate.py            # Validation & ablation runner
├── demo.py                # Single-sample / qualitative visual demo
├── configs/               # YAML/JSON configs for all variants & ablations
├── models/                # Network architectures & losses (flat .py files)
├── data/                  # Dataset loaders & split checks (flat .py files)
├── utils/                 # Metrics, visualisation, profiling, seeds (flat .py files)
├── tests/                 # Fast CPU/GPU smoke tests (flat .py files)
└── outputs/               # Generated logs, JSON/CSV metrics, PNG grids, checkpoints
```

For very small prototypes (< 8 files), keep all `.py` files directly in `project-root/` with only `configs/` and `outputs/`.

## Code Hygiene Rules

- Use YAML/JSON config flags for ablations; never copy-paste `trainer_v2_final.py`.
- Keep modules focused and readable (prefer under ~350 lines per file where practical).
- Add explicit tensor shape comments at forward-pass boundaries and nontrivial ops.
- Support `--dry-run`, `--max-steps`, `--seed`, and `--config` on training and evaluation scripts.
