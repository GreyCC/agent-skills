# Agent Skills

A unified, cross-machine research workflow skill library following **Plan C**: three core research pillars backed by one shared pre-execution reviewer gate and a single source of truth for style, academic integrity, and bilingual routing.

## Workflow Architecture

```text
00-core/
  bilingual-response-routing    # English deliverables, Traditional Chinese chat
  match-my-writing-style        # Everyday correspondence and Workspace tone
  first-principles-reviewer     # Shared Reviewer Gate (pre-execution + full blind review)
         │
         ├──► 01-ideation-battle     # Divergent ideas, literature audit, adversarial battle -> research_decision.md
         ├──► 02-experiment-runner   # Flat codebase, smoke tests, local runs & remote prompts -> experiment_report.md
         └──► 03-documentary         # Manuscripts (dual .docx), weekly PPT, academic talk PPT
```

Every major step follows **Plan → Shared Reviewer Gate → Execute → Verify**. Minor fixes use a lightweight 3-line Fast-Pass check so velocity stays high.

## Repository Structure

```text
agent-skills/
├── shared/                     # Single source of truth referenced across skills
│   ├── style-dna.md            # Direct, first-principles, real-example, mathematically rigorous
│   ├── scholar-style-profile.md # Evolving personal writing baseline (updated iteratively)
│   └── academic-locks.md       # British English, punctuation, vocabulary, integrity locks
├── skills/
│   ├── 00-core/
│   ├── 01-ideation-battle/
│   ├── 02-experiment-runner/
│   └── 03-documentary/
├── scripts/
│   ├── install.ps1             # Windows Directory Junction installer
│   ├── install.sh              # Linux / macOS symlink installer
│   └── validate.py             # Structural, YAML, path-hygiene validator & flat exporter
└── .github/workflows/ci.yml    # Automated validation on push / PR
```

## Quick Install

### Windows (PowerShell, no admin required)

```powershell
git clone https://github.com/<your-username>/agent-skills.git
cd agent-skills
.\scripts\install.ps1 -Profile all
```

Supported profiles: `all`, `windows`, `minimal`.
Supported targets auto-detected (or pass `-Targets`): `codex` (`~/.codex/skills`), `antigravity` (`~/.gemini/antigravity/skills`), `agents` (`~/.agents/skills`).

### Linux / macOS

```bash
git clone https://github.com/<your-username>/agent-skills.git
cd agent-skills
chmod +x scripts/install.sh
./scripts/install.sh --profile linux-research
```

On Linux GPU workstations, `--profile linux-research` installs `00-core`, `01-ideation-battle`, and `02-experiment-runner` (plus `03-documentary` without Windows COM dependencies).

### Updating Across Machines

Because installers create Directory Junctions (Windows) or symlinks (Linux/macOS), every local agent immediately picks up updates after:

```bash
git pull
```

### Exporting Single-File Cloud Versions

```bash
python3 scripts/validate.py --export-flat dist/flat
```

## License

Private personal research workflow repository.
