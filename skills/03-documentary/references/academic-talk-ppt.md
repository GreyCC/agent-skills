# Academic Talk / Seminar / Defense PPT

Create minimalist, pure-white-background, black-text, low-density academic presentations that teach complex methods from first principles.

## Hard Visual & Colour Locks

- **Always Pure White Background + Black Text (Zero Exceptions)**: Every slide — **including cover slides, section dividers, quote slides, and closing slides** — MUST use a pure white background (`#FFFFFF`) with black / near-black text (`#000000` / `#0F172A`). **Never** use coloured or dark slide backgrounds with white text (`dark=False` always).
- **Modern Editorial Clarity**: Pair an uppercase royal-blue kicker (`#1D5CE6`), bold `Calibri` takeaway title and `Calibri` body (`Calibri` everywhere), soft light-tint borderless rounded cards (`#F1F5F9` / `#EAF0F8`), and restrained royal-blue (`#1D5CE6`) + warm-amber (`#D97706`) accents. Rotate layouts across consecutive slides (KPI cards, chart + sidebar stats, exact comparison table, 3-panel real visual grid, two-panel comparison, split figure + bullets, 3-card breakdown) so every slide is clear at first sight.

## Two-Phase Workflow

### Phase 1: Slide-by-Slide Blueprint (Default First Step)

Always present the complete slide-by-slide blueprint and wait for user approval before generating `.pptx` (unless explicitly asked to skip planning). For each slide specify:
1. Slide number and motivating / answer-first title.
2. Core message (1 focused idea, 2-4 concise bullets).
3. Visual, native-shape diagram, chart, or annotated equation design.
4. Real example / intermediate tensor states / numerical toy example (`x = 10`, shapes like `[1, 3, 256, 256]`).
5. First-principles analogy (when applicable).

Explicitly invite the user to supply real dataset frames, intermediate outputs, or qualitative comparison grids before Phase 2.

### Phase 2: Editable `.pptx` Generation

Build 16:9 widescreen editable slides using `python-pptx` native shapes, rounded borderless cards, native charts, and connectors (solid arrows for forward flow, dashed arrows for backprop/conditioning/skip). Prioritize embedded real images at generous sizes; use clean dashed placeholders only when real images are unavailable.

## Canonical Structure & Rules

- **Cover Slide (White Background)**: Pure white `#FFFFFF` background with black text and blank manual-entry metadata fields (`Speaker: [ ]`, `Affiliation / Title: [ ]`, `Supervisor(s): [ ]`, `Date / Venue: [ ]`) unless the user provides them.
- **Dual-Layer Module Deep-Dive**: Split each core module into **two spacious slides**:
  - **Slide A (Intuition)**: Plain-language goal, analogy, and real visual example.
  - **Slide B (Math)**: Annotated equations with directional callout labels, tensor dimensions, and concrete numerical substitution.
- **Separate Training Flow vs. Inference Flow**.
- **Low-Density Rule**: One idea per slide (~50-85 words), generous open whitespace, body text `16pt+` on 13.33-inch canvas (`12pt+` on 10-inch `deck_kit` canvas), labels `11pt+`.
- **Soft Low-Saturation Diagram Palette**: `#DAE8FC` / `#EAF0F8` (inputs/features/cards), `#D5E8D4` (trainable modules/winners), `#FFF2CC` (losses/conditioning/highlights), `#F1F5F9` (frozen/containers), with `#1D5CE6` and `#D97706` accents.
- **Default Exclusions**: Omit Q&A assignment slides and "My Reflection" slides unless requested.
- **IEEE References Slide**: Match all inline `[1]`, `[2]` citations accurately without fabricating entries (always on pure white `#FFFFFF` background with black text).
