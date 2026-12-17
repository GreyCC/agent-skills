# Gate: Documentary Blueprint (`03-documentary`)

Run after completing a manuscript outline, section plan, or slide-by-slide PPT blueprint, and **before** generating `.docx`, `.pptx`, or PDF deliverables.

## Checklist

1. **Style DNA Compliance (`shared/style-dna.md`)**
   - Is the narrative simple, direct, and grounded in first principles without sacrificing mathematical rigor?
   - Does every abstract mechanism have a concrete real example, real dataset frame, intermediate tensor state, or toy numerical calculation planned?
2. **Notation & Acronym Accountability**
   - Are all symbols, Greek letters, subscripts, hyperparameters, and acronyms defined on or before first appearance?
   - Is there zero symbol overloading across sections, equations, tables, and diagrams?
3. **Evidence Traceability (`shared/academic-locks.md`)**
   - Does every planned quantitative claim trace to a logged `[MEASURED]` file or verified `[PAPER_REPORTED]` citation (or explicit `[PENDING]` placeholder)?
   - Are unfavourable/unexpected results included honestly rather than hidden?
4. **Format Hygiene**
   - For **Manuscripts**: Are figure schematics free of slide-deck banners, duplicate captions, and wall-of-text boxes?
   - For **Weekly Report PPT**: Is the latest prior `.pptx` duplicated non-destructively (not overwritten), and are result images sized cleanly to maximum canvas fit?
   - For **Academic Talk PPT**: Is the one-concept-per-slide rule respected (dual-layer Intuition slide + Math slide for core modules, blank cover metadata fields)?

## Output Format

- **Verdict**: `GO` | `REVISE` | `STOP`
- **Style & Rigor Check**: `PASS` or specific missing intuition/math/example item.
- **Blocking Issues** (if any): Exact section or slide number + required fix before building files.
