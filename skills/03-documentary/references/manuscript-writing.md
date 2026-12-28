# Manuscript Writing & Dual-Format Export

Draft, revise, and format IEEE Transactions and top-tier CV/IP manuscripts with strict code-to-paper alignment and authentic visual figures.

## Evidence-Driven Writing Rules

1. **Results Are the Only Source**: Every claim in Abstract, Introduction, Experiments, Analysis, and Conclusion must trace to a logged file (`[MEASURED]`) or verified citation (`[PAPER_REPORTED]`). Use `[PENDING]` placeholders for unfinished runs.
2. **Explain After the Experiment**: Order analysis paragraphs as: (1) setup & protocol, (2) exact measured result vs. baseline, (3) observed behaviour (including unfavourable findings), (4) explanation (evidence-backed or explicitly marked `we hypothesise`), (5) design decision (`kept` / `changed` / `limitation`).
3. **Ablation-Driven Defaults**: When an ablation outperforms the current default on primary metrics, have Experiment record the decision and update approved configs first. Then synchronise Section III equations, tables, and figures.

## Notation & Figure Hygiene

- **Zero Symbol Overloading**: One meaning per symbol across the entire manuscript. Use mnemonic subscripts (`G_last`, `r_grad`, `K_D`) and prune one-off symbols.
- **Compact Notation Summary Table**: Place a 12–15 row three-line table at the start of Section III for symbol-heavy methodologies, while still defining symbols inline at first mention.
- **Authentic Code-Generated Figures**: Run real PyTorch/Python operators on real dataset samples. Keep distinct subject images per figure unless comparing methods on the same sample.
- **No Slide Chrome in Manuscript Figures**: Pure white background, thin borders, journal typography (`Times New Roman`), zero `[Fig. X]` title banners, zero duplicate caption boxes, concise 2–6 word labels + `Eq. (X)` cross-refs, effective print size ≥ 6–7.5 pt, and native DrawingML superscript/subscript runs (`baseline="-20000"` / `"30000"`).

## Dual Word Export (Windows, formerly `output-2`)

Generate two non-destructive formatted editions from any manuscript `.docx`:
1. `<stem>_Supervisor_Printout.docx` (12 pt body, 1.5x line spacing, 1-inch margins for paper review).
2. `<stem>_IEEE_TIP_Format.docx` (10 pt single-spaced two-column layout with full-width wide tables).

Use a fresh versioned stem or unused suffixes because the exporter overwrites existing output names. Run from PowerShell using a relative path to the skill directory:
```powershell
powershell -File "<SKILL_DIR>/scripts/export_dual_docx.ps1" -InputDocx "<ABS_PATH_TO_DOCX>"
```
Optional parameters: `-VenueName`, `-SupervisorSuffix`, `-TipSuffix`, `-ExtraBannedTerms @("term1","term2")`.

**Cross-Platform Fallback**: On Linux/macOS without Microsoft Word COM, build and verify `.docx` via `python-docx` and render previews with LibreOffice + `pymupdf`, noting potential font-metric differences vs. desktop Word.
