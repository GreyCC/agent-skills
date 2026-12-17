# Academic Talk / Seminar / Defense PPT

Create minimalist, white-background, low-density academic presentations that teach complex methods from first principles.

## Two-Phase Workflow

### Phase 1: Slide-by-Slide Blueprint (Default First Step)

Always present the complete slide-by-slide blueprint and wait for user approval before generating `.pptx` (unless explicitly asked to skip planning). For each slide specify:
1. Slide number and motivating / question-led title.
2. Core message (1 focused idea, 2–4 concise bullets).
3. Visual, native-shape diagram, or annotated equation design.
4. Real example / intermediate tensor states / numerical toy example (`x = 10`, shapes like `[1, 3, 256, 256]`).
5. First-principles analogy (when applicable).

Explicitly invite the user to supply real dataset frames, intermediate outputs, or qualitative comparison grids before Phase 2.

### Phase 2: Editable `.pptx` Generation

Build 16:9 widescreen editable slides using `python-pptx` native shapes, rounded rectangles, and connectors (solid arrows for forward flow, dashed arrows for backprop/conditioning/skip). Prioritize embedded real images at generous sizes; use clean dashed placeholders only when real images are unavailable.

## Canonical Structure & Rules

- **Cover Slide**: Blank manual-entry metadata fields (`Speaker: [ ]`, `Affiliation / Title: [ ]`, `Supervisor(s): [ ]`, `Date / Venue: [ ]`).
- **Dual-Layer Module Deep-Dive**: Split each core module into **two spacious slides**:
  - **Slide A (Intuition)**: Plain-language goal, analogy, and real visual example.
  - **Slide B (Math)**: Annotated equations with directional callout labels, tensor dimensions, and concrete numerical substitution.
- **Separate Training Flow vs. Inference Flow**.
- **Low-Density Rule**: One idea per slide, ~30% open whitespace, body text `16pt+` (floor `14pt`), labels `12pt+` (floor `11pt`).
- **Soft Low-Saturation Palette**: `#DAE8FC` (inputs/features), `#D5E8D4` (trainable modules/winners), `#FFF2CC` (losses/conditioning), `#E6E6E6`/`#F2F2F2` (frozen/containers).
- **Default Exclusions**: Omit Q&A assignment slides and "My Reflection" slides unless requested.
- **IEEE References Slide**: Match all inline `[1]`, `[2]` citations accurately without fabricating entries.
