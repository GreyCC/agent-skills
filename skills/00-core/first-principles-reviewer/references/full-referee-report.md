# Standalone Full Referee Report

Use when directly reviewing a completed paper, manuscript draft, or specific sections for flagship journals (IEEE TIP, TPAMI, TCSVT, TMM) or top-tier conferences (CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR).

## Workspace Inspection Protocol

1. Read the full target manuscript (`.tex`, `.md`, `.pdf`, `.docx`).
2. **Code-to-Manuscript Audit** (when code is present): Cross-check equations, constants, hyperparameters, normalisation ranges, and inference flow against actual source code. Flag any mismatch as a Major Concern.
3. **Mandatory Visual Figure Inspection**: Extract/render embedded figures to PNG and inspect them visually. Check effective DPI at target print width (`3.5"` single-column or `7.16"` double-column for IEEE TIP), legibility, slide-chrome clutter, and notation sync.

## Five-Dimension Evaluation Criteria

1. **Self-Contained Clarity & Jargon Accountability**: Undefined acronyms, buzzwords, black-box modules, hand-waving, or missing metric directions.
2. **Problem Motivation, Positioning & Claimed Novelty (From Text Alone)**: Clear failure mode of prior work, causal link to proposed fix, omitted competitors, overstated claims.
3. **First-Principles Conceptual & Mathematical Rigor**: Undefined symbols/domains before use, hidden approximations, cancelling terms, edge cases, degenerate solutions, logical leaps.
4. **Experimental Design, Controls & Fairness**: Apples-to-apples budgets/data, single-variable ablations for every claim, narrow dataset bias, missing efficiency/cost numbers, unsupported headline claims.
5. **Consistency, Structure & Presentation**: Cross-section contradictions, notation overloading, broken citations, grammar/spelling drift, and publication-grade figure/table hygiene.

## Required Report Format

### 1. Summary of the Manuscript
One concise jargon-free paragraph summarising problem, method, claims, and reviewed scope.

### 2. Overall Recommendation
- **Journal scale**: *Accept* | *Minor Revision* | *Major Revision* | *Reject*
- **Conference scale**: *Strong Accept* | *Accept* | *Borderline Accept* | *Borderline Reject* | *Reject*
- Justify in 2–3 candid, logically grounded sentences.

### 3. Strengths
Bullet points covering genuinely sound logic, clarity, or empirical evidence.

### 4. Major Concerns (Must Be Addressed for Acceptance)
Numbered list; for each include: **Critique** (with exact section/eq/table/code locator), **Why it matters**, and **Concrete revision / evidence required**.

### 5. Minor Concerns & Presentation Issues
Numbered list covering minor undefined terms, notation clutter, typos, citations, spelling, and layout polish.

### 6. Direct Questions for the Authors
3–5 sharp rebuttal-style questions probing missing definitions, assumptions, trade-offs, or fairness.

### 7. Prioritised Revision Roadmap
- **P0 (Blocker)**: Logical contradictions, math errors, undefined core concepts, train-test mismatches, fatal gaps.
- **P1 (Important)**: Missing background/positioning, architectural justifications, fairness upgrades, control ablations.
- **P2 (Polish)**: Notation cleanup, typos, citation order, figure/table sync.
