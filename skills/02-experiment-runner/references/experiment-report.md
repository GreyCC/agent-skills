# Experiment Report Specification

Every completed experiment campaign produces `experiment_report.md` in a clean, evidence-first format ready to feed directly into `03-documentary`.

## Required Sections

1. **Summary & Verdict**: 2–3 direct sentences answering the hypothesis + `KEEP` / `REVISE` / `ABANDON` decision.
2. **Exact Protocol & Reproducibility**:
   - Exact CLI command, config file, code revision, seed(s), dataset split, resolution/crop, metric library.
   - Hardware device, precision (`fp32`/`fp16`/`bf16`), peak VRAM, training time, inference latency/throughput.
3. **Quantitative Results Table**:
   - Label every row clearly: `[MEASURED]`, `[PAPER_REPORTED]`, or `[PENDING]`.
   - Include metric direction (`↑` or `↓`) and baseline delta.
   - Never mix checkpoints or sample counts in the same comparison table.
4. **Qualitative & Failure Analysis**:
   - Link generated real PNG comparison grids / residual maps.
   - Show representative failure cases honestly, separating observed symptom from suspected cause (`hypothesis`).
5. **Ablation-Driven Decision Log**:
   - Update `experiment_decisions.md` whenever a measured ablation changes the winning default (old default, new default, evidence, date, files touched).
6. **Next Concrete Step / Handoff to `03-documentary`**:
   - List verified tables, PNGs, and pending runs remaining before submission.
