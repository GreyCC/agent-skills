# Weekly Supervisor Progress Report PPT

Prepare, update, and visually verify weekly supervisor `.pptx` decks non-destructively.

## Non-Destructive Workflow

1. Locate the latest prior `.pptx` in the project's weekly progress folder.
2. Check for `~$*.pptx` Office lock files; if open, stop and ask the user to close PowerPoint.
3. **Never overwrite** last week's file. Duplicate it to `YYYY-MM-DD <Project>-weekly-report.pptx`.
4. Read project rules/decision logs first (`AGENTS.md`, `experiment_decisions.md`, `TODO.md`).

## Visual & Content Standards

- **16:9 Widescreen** (`13.33 x 7.50 in`), pure white background, bottom-right slide number (`Aptos 12 pt`).
- **Typography**: Cover date (`Aptos Display 60 pt`), Section Headers (`60 pt`), Content titles (`34–44 pt`), Body (`18–28 pt`), Captions (`15–18 pt`), Dense tables (`14–15 pt`).
- **Visual-First, Maximum Canvas Fit**: One topic per slide. Enlarge result grids, trajectories, plots, and heatmaps to fill the 16:9 canvas cleanly with slim top title strip (`0.62 in`) and minimal margins (`0.25–0.35 in`).
- **Real-Code Walkthroughs**: Before showing quantitative tables or final grids for a non-obvious module/protocol, add a visual walkthrough generated from real code runs (input -> intermediate state -> output).
- **Publication-Grade Math**: Zero raw ASCII math (`x_tilde`, `<=`, `->`). Use 300-DPI Matplotlib `mathtext` cards for display equations and Unicode symbols + true subscript/superscript spans inline.
- **Deck-Wide First-Use Audit**: Define every symbol, Greek letter, hyperparameter, and acronym on or before first occurrence.

## Ground-Truth Sync & Build

- Cross-check slides against latest manuscript, active code, YAML configs, and local result logs. Mark pending remote server runs honestly as `[PENDING]`.
- On **Windows**: use `win32com.client` (`PowerPoint.Application`) with `DisplayAlerts = False` and clean `try...finally` teardown. Clear old text highlights with `shape.TextFrame2.DeleteText()`. Fit PNGs via `PIL.Image.size` aspect ratio.
- On **Linux/macOS**: use `python-pptx` + LibreOffice PDF/PNG export fallback.

## Blind Virtual Supervisor Verification

Export modified/new slides to PNG (`1280x720`) and run blind visual review via `first-principles-reviewer` (inspecting PNGs only, no code/log peeking) to catch undefined jargon, missing intuition, cramped figures, or layout collisions. Run up to 3 polish loops for major decks until `0` compliance issues remain.
