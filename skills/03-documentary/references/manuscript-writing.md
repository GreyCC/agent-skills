# Manuscript Writing & Dual-Format Export

Produce the requested edition for its venue. Respect the approved outline, author voice and excluded sources. For text changes use bestpaper-writing. For exhibits apply [journal figures and tables](journal-figures.md).

## Evidence-Driven Writing Rules

1. **Match support to the claim.** Trace measurements to verified records and prior work to primary citations. Check derivations against stated assumptions. Keep pending items in internal notes only.
2. **Explain After the Experiment**: Order analysis paragraphs as: (1) setup & protocol, (2) exact measured result vs. baseline, (3) observed behaviour (including unfavourable findings), (4) explanation (evidence-backed or explicitly marked `we hypothesise`), (5) design decision (`kept` / `changed` / `limitation`).
3. **Design decisions.** State the question, settings held fixed, absolute values and meaningful changes. Record adverse cases and trade-offs. Refer changes of default to the experiment owner. Keep historical settings bound to the run that produced them.

## Notation & Figure Hygiene

- **Zero Symbol Overloading**: One meaning per symbol across the entire manuscript. Use mnemonic subscripts (`G_last`, `r_grad`, `K_D`) and prune one-off symbols.
- **Compact Notation Summary Table**: For symbol-heavy methods, place a compact notation table where useful. Define symbols at first use.
- **Visible operations.** Follow the same case across related panels or figures to explain a transformation. Use distinct cases for diversity. Verify provenance and selection separately.
- **No Slide Chrome in Manuscript Figures**: Pure white background, thin borders, journal typography (`Times New Roman`), zero `[Fig. X]` title banners, zero duplicate caption boxes, concise 2–6 word labels + `Eq. (X)` cross-refs, effective print size ≥ 6–7.5 pt, and native DrawingML superscript/subscript runs (`baseline="-20000"` / `"30000"`).

## Final reading

Inspect the complete rendered edition at actual size. Record page-specific observations including column flow, author space when applicable, unused space, legibility of figures, equations, captions and tables, and total pages including references. Rebuild and recheck after corrections. Preserve approved content. Report any unverified layout or reader check and withhold that clearance. Deliver only the requested outputs.

## Dual Word Export (Windows, formerly `output-2`)

Only when a pair is requested, generate two non-destructive editions from the approved manuscript `.docx`:
1. `<stem>_Supervisor_Printout.docx` (12 pt body, 1.5x line spacing, 1-inch margins for paper review).
2. `<stem>_IEEE_TIP_Format.docx` (10 pt single-spaced two-column layout with full-width wide tables).

Use a fresh versioned stem or unused suffixes because the exporter overwrites existing output names. Run from PowerShell using a relative path to the skill directory:
```powershell
powershell -File "<SKILL_DIR>/scripts/export_dual_docx.ps1" -InputDocx "<ABS_PATH_TO_DOCX>"
```
Optional parameters: `-VenueName`, `-SupervisorSuffix`, `-TipSuffix`, `-ExtraBannedTerms @("term1","term2")`.

**Cross-Platform Fallback**: On Linux/macOS without Microsoft Word COM, build and verify `.docx` via `python-docx` and render previews with LibreOffice + `pymupdf`, noting potential font-metric differences vs. desktop Word.
