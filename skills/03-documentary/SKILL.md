---
name: documentary
description: >-
  Unified academic documentary engine for drafting/formatting IEEE Transactions manuscripts (including dual Word printout + two-column IEEE export), syncing revisions with peer reviews and code logs, updating supervisor weekly progress PowerPoint decks, and building low-density first-principles academic talk presentations. Always follows shared/style-dna.md and shared/academic-locks.md, and invokes first-principles-reviewer (gate-documentary.md) after outlining/blueprinting and before building deliverables.
---

# 03: Documentary Engine

Produce clear, professional, evidence-backed academic documents and presentations that share one unified Style DNA: **simple and direct, first-principles reasoning, real examples and authentic visuals, and strict mathematical rigor**.

## Shared Foundations (Read First)

- `shared/style-dna.md` (simple + direct, first principles, real examples, mathematical rigor)
- `shared/academic-locks.md` (British English, forbidden punctuation/words, evidence integrity)
- `shared/scholar-style-profile.md` (evolving baseline — update iteratively with the user)

## Route by Deliverable Type

Load **only** the matching reference guide:

- **Journal / Conference Manuscript & Dual `.docx` Export**: [manuscript-writing.md](references/manuscript-writing.md) + [scripts/export_dual_docx.ps1](scripts/export_dual_docx.ps1)
- **Peer-Review Revision & Rebuttal Sync**: [peer-review-sync.md](references/peer-review-sync.md)
- **Supervisor Weekly Progress Report PPT**: [weekly-report-ppt.md](references/weekly-report-ppt.md)
- **Academic Talk / Seminar / Defense PPT**: [academic-talk-ppt.md](references/academic-talk-ppt.md)

## Workflow

1. **Ground-Truth Sync**: Inspect actual source code, YAML configs, JSON/CSV experiment logs, and `experiment_report.md` before drafting.
2. **Outline / Blueprint**: Draft the section outline, notation table, or slide-by-slide blueprint first. (For academic talk PPTs, wait for user approval and invite real dataset frames before building.)
3. **Shared Reviewer Gate (Mandatory Before Generating Files)**:
   - Call `first-principles-reviewer` with `references/gate-documentary.md`.
   - For single-slide or typo updates, use the 3-line Fast-Pass check.
   - Proceed to generation only once the verdict is `GO`.
4. **Build & Verify**:
   - Generate real editable files (`.docx` / `.pptx` / PDF) using Windows Office COM where available, or clean Python (`python-docx` / `python-pptx` / `matplotlib`) fallback on Linux/cloud environments.
   - Run automated text/style/geometry checks and visually inspect rendered PNGs before delivery.
