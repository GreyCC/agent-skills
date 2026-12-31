# Agent Skills

A unified, cross-machine research workflow skill library following **Plan C**: three core research pillars backed by independent planning, evidence and publication reviews and a single source of truth for style, academic integrity, and bilingual routing.

## Research engineering, transfers and continuity

The current library provides nine skills and six logical roles. Engineering and Experiment can share a worker. The [playbook](shared/playbook.md) assigns ownership. Earlier [v2.2 deployment notes](V2.2.md) describe the original seven-skill layout.

For a small change, follow the existing project layout and run the smallest relevant checks. For a substantial change map each requirement to an operation, independent test and failure control. [Engineering](skills/02-experiment-runner/references/engineering.md), [debugging](skills/02-experiment-runner/references/debugging.md), [test selection](skills/02-experiment-runner/references/testing.md) and [stage decisions](skills/02-experiment-runner/references/execution.md) cover numerical, data, systems and learning tasks.

Use [agent-prompt](skills/agent-prompt/SKILL.md) to brief another worker. Use [project-markdown](skills/project-markdown/SKILL.md) for current state and historical records. The following examples preview individual templates and check completed records using paths relative to a separate project. Add --apply to bootstrap only for an authorised setup. Omitting --only keeps the existing full bootstrap. The [input and preflight guide](shared/evidence.md) describes the separate JSON contracts.

```text
python scripts/bootstrap.py PROJECT --only implementation_plan task handoff
python scripts/check_project.py PROJECT --plan P1 --config configs/run.json
python scripts/preflight.py PROJECT/run.json --scope-digest
python scripts/preflight.py PROJECT/run.json
python scripts/evidence.py PROJECT/evidence.json fingerprint --strict
```

These checks never issue approvals, submit jobs or change scheduler state. Human or independent review and live checks remain essential.

## Coordination

[Default coordination, Windows CLI and rollback](V2.2.md). Run python scripts/controller.py to preview the managed research policy and add --apply to install it for the current Codex user. The skill installers still manage links only. The project bootstrap uses the same policy for missing AGENTS.md files.

Start with one plain-language goal. CTRL routes skills, reviews and plugins internally. For mixed requests or resumption, the existing `$ideation-battle` skill is the explicit entrypoint. See the [v2.1 templates and earlier migration notes](V2.1.md). Re-run the installer after adding skills. Existing links pick up file edits immediately. Open a fresh session for discovery.

Use the [playbook](shared/playbook.md) for assignments and example prompts, the [evidence contract](shared/evidence.md) for resuming a project, and the [migration report](MIGRATION.md) for historical v2 migration details. Plan → independent gate → execute → verify. Keep the three-line Fast-Pass for minor edits.

| Request | Primary owner | Boundary or handoff |
|---|---|---|
| Chat and work language | bilingual-response-routing | Traditional Chinese chat, English deliverables unless directed otherwise |
| Correspondence | match-my-writing-style | Personal tone only. Avoid a second automatic style pass |
| Gates and formal referee reports | first-principles-reviewer | Independent GO, REVISE or STOP. No self-approval |
| Literature, hypotheses, alternatives | ideation-battle | CTRL locks research_decision.md after review |
| Code, debugging, ablations, monitoring and recovery | experiment-runner | Trace intent, integrate checks, preserve existing scheduler ownership |
| Bounded task prompts and handoffs | agent-prompt | Copy-ready instructions only, unless separate work is requested |
| Engineering Markdown and continuity | project-markdown | Scoped updates, one authoritative record per fact |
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
python -B scripts/test_engineering.py
python -B scripts/test_install.py
./scripts/install.ps1 -Profile windows -Targets codex -DryRun
./scripts/install.ps1 -Profile windows -Targets codex
```

```bash
python3 scripts/validate.py
python3 -B scripts/smoke.py
python3 -B scripts/regression.py
python3 -B scripts/test_controller.py
python3 -B scripts/test_engineering.py
python3 -B scripts/test_install.py
bash scripts/install.sh --profile linux-research --targets codex,antigravity --dry-run
bash scripts/install.sh --profile linux-research --targets codex,antigravity
```

Full profiles include nine skills. Minimal includes seven, excluding manuscript writing and documentary. Targets default to codex and antigravity. To include Gemini CLI, run `./scripts/install.ps1 -Targets codex,gemini,antigravity -DryRun` in PowerShell or `bash scripts/install.sh --targets codex,gemini,antigravity --dry-run` on Unix. Remove the preview flag after checking paths. These targets use ~/.codex/skills, ~/.gemini/skills and ~/.gemini/config/skills respectively. Select agents alone for ~/.agents/skills. CODEX_HOME and ANTIGRAVITY_CONFIG_HOME override their respective default homes for both links and routing.

For optional global routing preview `python scripts/controller.py --host HOST` for each of codex, gemini and antigravity. Add --apply to install or refresh the marked section in ~/.codex/AGENTS.md, ~/.gemini/GEMINI.md or ~/.gemini/config/rules/research-ctrl.md respectively. Use --remove to preview removal. Unrelated instructions stay in place. Where both Gemini and Antigravity read the same policy, apply it once.

Inspect any conflicting links or alternate registrations by frontmatter name before installing. The installers preserve existing directories and reject conflicting destinations. Restart the host or open a fresh session to refresh discovery.

`python scripts/validate.py --export-flat dist/flat` generates one Markdown file per skill including local references and relevant shared rules. Keep the reviewer available for major gates. Flat exports omit executable scripts and require manual checks where tools are absent. Review content and licence terms before any external transfer.

Personal research workflow. The included Best-Paper Writing material retains its upstream licences and attribution.
