# Weekly Supervisor Progress Report & Diagnosis PPT

Prepare, update, and visually verify clear, first-sight-understandable `.pptx` decks non-destructively.

## Non-Destructive Workflow

1. Locate the latest prior `.pptx` in the project's weekly progress folder (when updating a recurring deck).
2. Check for `~$*.pptx` Office lock files; if open, stop and ask the user to close PowerPoint.
3. **Never overwrite** last week's file. Save to `YYYY-MM-DD_<Topic_or_Project>.pptx`.
4. Read project rules/decision logs first (`AGENTS.md`, `experiment_decisions.md`, `experiment_report.md`, `TODO.md`).

## Hard Visual & Colour Locks

- **Always Pure White Background + Black Text (Zero Exceptions)**: Every single slide, **including cover slides, section dividers, quote slides, and closing slides**, MUST have a pure white background (`#FFFFFF`) with black / near-black text (`#000000` or `#0F172A`). **Never** use dark navy, coloured full-bleed backgrounds, or white text on dark/coloured slide backgrounds.
- **Exact Deck Palette**:
  - Slide canvas: `#FFFFFF` (pure white) on all slides (`dark=False` always on `cover()`, `closing()`, `quote()`).
  - Soft borderless rounded cards / panels: `#F1F5F9` or `#EAF0F8` (very light cool tint, zero harsh borders).
  - Primary accent: `#1D5CE6` (royal blue — kickers, primary chart bars, hero stat highlights, icon discs).
  - Secondary accent: `#D97706` (warm amber — comparison chart series, subtle tag pills).
  - Optional callout emphasis: `#DC2626` (bold red text for one standout metric delta) or subtle yellow row highlight on a key table row when comparing levels.
- **Typography & Canvas**:
  - 16:9 widescreen (`10.0 x 5.625 in` or `13.33 x 7.50 in`), subtle bottom-right page number.
  - All text (titles, hero numbers, body, labels, tables, charts): `Calibri` (bold `Calibri` for answer-first 1–2 line takeaway headlines and hero numbers).
  - Kickers, subtitles, body, labels, tables: `Calibri` (tracked uppercase blue kicker above title; 1-line muted subtitle; body `>= 12 pt` on 10-inch canvas or `>= 16 pt` on 13.33-inch canvas).

## First-Sight Presentation Architecture (Signature Style)

Design every slide so a reader grasps the exact point in under 5 seconds (~50–85 words per content slide, generous whitespace, never repeat the same layout on consecutive slides):

1. **Cover (White Background)**: Clean editorial hairline grid on `#FFFFFF` with black Calibri title, muted subtitle, uppercase blue kicker, presenter/date line, and subtle palette accent dots (`dark=False`).
2. **Headline KPI Row (`kpi_row`)**: 3 rounded light-tint cards (Material icon disc + large bold figure + crisp label + 1-line detail) plus a 1-line blue italic takeaway callout along the bottom.
3. **Direct Chart + Sidebar Stats (`chart`)**: Native grouped column or horizontal bar chart (blue vs amber) paired with 2–3 stacked right-hand rounded stat cards showing exact side-by-side numbers.
4. **Exact Comparison Table (`table`)**: Clean header, aligned numeric columns (both KB and exact bit/byte counts when comparing file sizes), highlighted delta column or key row, and 1-line scope footnote.
5. **Real Visual Proof (`image_grid`)**: 3 rounded real dataset crops side by side (e.g., Baseline vs Learnt Output vs Magnified Difference) with 1-line captions and a right-hand plain-language callout highlighting the key measured delta.
6. **Two-Panel Mechanism Contrast (`comparison`)**: Two soft light-tint rounded panels side by side with icon badges and 3 concise bold-lead bullets each explaining *why* in plain terms.
7. **Split Visual + Takeaways (`split_image`)**: Clean chart or real figure on one side, 3 concise bold-lead bullets and 2 large blue headline stats on the other.
8. **3-Card Follow-Up / Diagnostic Breakdown (`cards`)**: 3 uniform light-tint cards with icon disc, small amber pill tag, bold title, and 2-line body.
9. **Takeaway Closing (White Background)**: 3 numbered takeaway bullets + right-hand "Next Step" soft-tint panel on a pure white `#FFFFFF` canvas with black text (`dark=False`).

## Language, Terminology & Evidence Rules

- **Plain-Language First**: Lead with straightforward, jargon-free phrasing when explaining concepts or presenting to non-specialists; move deep technical identifiers (model codenames, `q` indices, dataset splits, exact log paths) into speaker `notes=` when plain language is requested.
- **Exact User Terminology**: Keep the user's exact preferred domain terms (e.g., `Encoder` rather than inventing casual nicknames like `shrinker`).
- **Real-Code Visuals & Ground-Truth Sync**: Every number, chart, and image must trace directly to real code runs and logged measurements (`experiment_report.md`, JSON/CSV logs). Mark pending runs honestly as `[PENDING]`.
- **Academic Locks**: British English (`colour`, `learnt`, `optimise`, `neighbouring`), zero em-dashes/en-dashes/semicolons, zero hype adjectives.

## Build & Visual Verification

- On **Windows**: use `win32com.client` (`PowerPoint.Application`) with `DisplayAlerts = False` and clean `try...finally` teardown, or `python-pptx` via `deck_kit`.
- On **Linux/Cloud VM**: use `python-pptx` (`deck_kit`) with `dark=False` enforced on every slide + LibreOffice PDF/PNG export.
- Run automated validation (`0` errors) and visually inspect the rendered slide contact sheet to verify pure white backgrounds, black text, zero overlaps, and first-sight readability before delivery.
