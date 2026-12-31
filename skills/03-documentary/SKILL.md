---
name: documentary
description: >-
  Produce and review academic manuscripts, editable scientific figures and tables, IEEE Word editions, response documents, supervisor reports and presentations across disciplines. Use for document production, visual explanation, revision and rendered quality checks.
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

## Production scope

Use the existing project document folder. Keep one working tree per publication. If no scheme exists, use docs/<publication>/ with 01_Current for requested outputs, 02_Production/<revision> for sources, evidence and internal proofs, 03_Archive/<revision> for older editions and 04_Comparison only if needed. Create folders on demand. Coordinate one destination across contributors. Preserve originals, avoid overwrites and check links after authorised moves. Never reorganise unrelated files or issue extra editions by default.

## PowerPoint appearance

Apply the following presentation layout to talk and report decks. For a manuscript plate composed in PowerPoint retain a white canvas and black text, and use the journal's typography and static layout. Follow explicit host and project requirements where they differ.

- **Always White Background + Black Text**: Every slide (including cover, section dividers, quotes, and closing slides) MUST use a pure white background (`#FFFFFF`) with black text (#000000). **Never** create dark or coloured slide backgrounds with white text.
- **First-Sight Visual Architecture**: Follow the clean, modern editorial style (uppercase black kicker, bold Calibri takeaway title and Calibri body (Calibri everywhere), soft light-tint borderless rounded cards, royal blue `#1D5CE6` and warm amber `#D97706` accents, real visual crops, native charts with right-hand KPI cards, and generous whitespace).

## Route by Deliverable Type

Load the references that match the requested outputs:

- **Journal or conference manuscripts** use [manuscript production](references/manuscript-writing.md). Use [dual export](scripts/export_dual_docx.ps1) only for requested paired Word editions.
- **Paper artwork and tables**, including standalone work, use [journal figures](references/journal-figures.md). Check the comparison before production and the rendered exhibit at its final width. Combine with manuscript production when relevant.
- **Peer-Review Revision & Rebuttal Sync**: [peer-review-sync.md](references/peer-review-sync.md)
- **Supervisor Weekly Progress Report PPT**: [weekly-report-ppt.md](references/weekly-report-ppt.md)
- **Academic Talk / Seminar / Defense PPT**: [academic-talk-ppt.md](references/academic-talk-ppt.md)

## Workflow

1. **Ground-Truth Sync**: Respect source permissions first. Check the relevant code, configuration, logs, derivations or primary sources against the approved brief. Keep excluded material closed.
2. **Outline / Blueprint**: Use the existing outline or draft the requested plan first. Record the intended reader takeaway and the evidence for each exhibit. Honour the author’s stopping point. (For academic talk PPTs, wait for user approval and invite real dataset frames before building.)
3. **Shared Reviewer Gate (Mandatory Before Generating Files)**:
   - Call `first-principles-reviewer` with `references/gate-documentary.md`.
   - For single-slide or typo updates, use the 3-line Fast-Pass check.
   - Proceed to generation only once the verdict is `GO`.
4. **Build & Verify**:
   - Generate real editable files (`.docx` / `.pptx` / PDF) using Windows Office COM where available, or clean Python (`python-docx` / `python-pptx` / `matplotlib`) fallback on Linux/cloud environments.
   - Run automated text/style/geometry checks and visually inspect rendered pages and exhibits before delivery. For substantial manuscript revisions carry the independent reading and visual checks from gate-documentary into final review. Record missing checks honestly.

Use bestpaper-writing for scientific story, draft sections and figure plans. Documentary owns the outline gate and release. For supervisor review notes use peer-review-sync.md, map concerns to verified evidence, give decisions and open questions separately and omit unsupported claims. Weekly material cannot authorise paper claims.
