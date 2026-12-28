# Agent Skills

A unified, cross-machine research workflow skill library following **Plan C**: three core research pillars backed by independent planning, evidence and publication reviews and a single source of truth for style, academic integrity, and bilingual routing.

## Research Agent System v2.2

[Default coordination, Windows CLI and rollback](V2.2.md). Run python scripts/controller.py to preview the managed research policy and add --apply to install it for the current Codex user. The skill installers still manage links only. The project bootstrap uses the same policy for missing AGENTS.md files.

Start with one plain-language goal. CTRL routes skills, reviews and plugins internally. For mixed requests or resumption, the existing `$ideation-battle` skill is the explicit entrypoint. See the [v2.1 templates and earlier migration notes](V2.1.md). No additional skill registration is needed.

Use the [playbook](shared/playbook.md) for assignments and example prompts, the [evidence contract](shared/evidence.md) for resuming a project, and the [migration report](MIGRATION.md) for historical v2 migration details. Plan → independent gate → execute → verify. Keep the three-line Fast-Pass for minor edits.

| Request | Primary owner | Boundary or handoff |
|---|---|---|
| Chat and work language | bilingual-response-routing | Traditional Chinese chat, English deliverables unless directed otherwise |
| Correspondence | match-my-writing-style | Personal tone only. Avoid a second automatic style pass |
| Gates and formal referee reports | first-principles-reviewer | Independent GO, REVISE or STOP. No self-approval |
| Literature, hypotheses, alternatives | ideation-battle | CTRL locks research_decision.md after review |
| Code, ablations, GPU queue, remote prompt | experiment-runner | Flat code, experiment_report.md and experiment_decisions.md |
| Claim map, sections, figure plans, writing checks | bestpaper-writing | Local adapter for the pinned subset. No production authority |
| Supervisor review, IEEE dual Word, weekly First-Sight, talks | documentary | Independent blueprint gate, formatting, render checks and audience separation |
| Office files, PDF inspection and metrics tables | Codex Documents/Presentations/PDF/Spreadsheets; Antigravity read_file/gdocs/gdrive/scientific-literature (or local Word/PowerPoint) | Use available host tools under the corresponding research owner; disclose missing renderers |

There is no extra coordinator skill. Read shared policies from the resolved repository root. Only skills/ contains registered entrypoints. The [dependency manifest](dependencies.json) pins offline files in third_party/. Review upstream changes, compare each selected Git blob, refresh hashes and rerun all checks before updating. No package downloads or hooks during install.

## Install from this checkout

Run from the repository root with Python 3.10+ (use your interpreter's full path if necessary). Validate before linking. Keep the checkout in place. Check local changes before updating since links follow the current branch.

```powershell
python scripts/validate.py
python -B scripts/smoke.py
python -B scripts/regression.py
python -B scripts/test_controller.py
./scripts/install.ps1 -Profile windows -Targets codex -DryRun
./scripts/install.ps1 -Profile windows -Targets codex
```

```bash
python3 scripts/validate.py
python3 -B scripts/smoke.py
python3 -B scripts/regression.py
python3 -B scripts/test_controller.py
bash scripts/install.sh --profile linux-research --targets codex,antigravity --dry-run
bash scripts/install.sh --profile linux-research --targets codex,antigravity
```

Windows all/windows and Bash all/linux-research include seven skills. Minimal includes the original five core and research skills. Profiles only add missing links. Targets default to codex and antigravity. Choose agents instead of codex for hosts using the shared root. Target paths are ~/.codex/skills, ~/.gemini/config/skills and ~/.agents/skills respectively. Use PowerShell arrays for multiple targets. Inspect any conflicting links or alternate registrations by frontmatter name before installing. The installers preserve existing directories and reject conflicting destinations. Restart the host or open a fresh session to refresh discovery.

`python scripts/validate.py --export-flat dist/flat` generates one Markdown file per skill including local references and relevant shared rules. Keep the reviewer available for major gates. Flat exports omit executable scripts and require manual checks where tools are absent. Review content and licence terms before any external transfer.

Private personal workflow. The included Best-Paper Writing material retains its upstream licences and attribution.
