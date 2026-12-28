---
name: documentary
description: >-
  Unified academic documentary engine for drafting/formatting IEEE Transactions manuscripts (including dual Word printout + two-column IEEE export), syncing revisions with peer reviews and code logs, updating supervisor weekly progress PowerPoint decks, and building low-density first-principles academic talk presentations. Always follows shared/style-dna.md and shared/academic-locks.md, enforces pure white backgrounds with black text on all PowerPoint slides (never coloured/dark backgrounds with white text), and invokes first-principles-reviewer (gate-documentary.md) after outlining/blueprinting and before building deliverables.
---

# 03: Documentary Engine

Resolve the physical skill folder first (follow junctions or symlinks). At the repository ancestor containing shared/ and skills/, read shared/playbook.md and shared/evidence.md before research decisions. In flat exports use the embedded policies.

Produce clear, professional, evidence-backed academic documents and presentations that share one unified Style DNA: **simple and direct, first-principles reasoning, real examples and authentic visuals, and strict mathematical rigor**.

Follow shared/reliability.md. For manuscripts use paper_blueprint.md from shared/templates/ and verify G2 claim records before production. Keep gate-documentary before file generation. Require G3 on the final edition before declaring submission readiness. Apply the matching audience check to supervisor and weekly releases.

For reviewed weekly decks, read the weekly guide before using Presentations. For a format-only edit with unchanged claims and structure, use the Fast-Pass. Inspect the rendered copy and check every slide including the cover for white canvas, black Calibri text and unchanged results. Never allow plugin defaults to replace the research brief.

## Shared Foundations (Read First)

- `shared/style-dna.md` (simple + direct, first principles, real examples, mathematical rigor)
- `shared/academic-locks.md` (British English, forbidden punctuation/words, evidence integrity)
- `shared/scholar-style-profile.md` (evolving baseline — update iteratively with the user)

## Non-Negotiable PPT Visual Lock (Applies to ALL Decks)

- **Always White Background + Black Text**: Every slide (including cover, section dividers, quotes, and closing slides) MUST use a pure white background (`#FFFFFF`) with black text (#000000). **Never** create dark or coloured slide backgrounds with white text.
- **First-Sight Visual Architecture**: Follow the clean, modern editorial style (uppercase black kicker, bold Calibri takeaway title and Calibri body (Calibri everywhere), soft light-tint borderless rounded cards, royal blue `#1D5CE6` and warm amber `#D97706` accents, real visual crops, native charts with right-hand KPI cards, and generous whitespace).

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

Use bestpaper-writing for scientific story, draft sections and figure plans. Documentary owns the outline gate and release. For supervisor review notes use peer-review-sync.md, map concerns to verified evidence, give decisions and open questions separately and omit unsupported claims. Weekly material cannot authorise paper claims.
