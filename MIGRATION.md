# Research Agent System v2 | 28 December 2026

## Baseline and changes

The initial checkout was clean on main at `19202d9c10598f2a894e0896d41242e28c4ad08c`, one commit ahead of the local origin/main tracking ref. Migration branch `migration/research-v2` preserves that history. No remote push. The six existing Windows Codex junctions pointed to this checkout. No additional user skill links were found in the checked Gemini, Antigravity or shared agents roots.

The audit covered the tracked tree, six entrypoints, their reference guides, three shared policies, CI, installers, validator, dual Word export path, live junctions and configured plugins. The original validator passed six skills but treated a folded YAML marker as a description. The original Bash installer found zero skills in Git Bash because GROUPS is reserved. Original installers replaced links or renamed real folders in discovery roots. Both now retain matching links, reject conflicting paths and avoid installing into both Codex discovery roots by default. Existing installations under custom aliases still need a name check. Flat export now includes shared research rules. CI adds synthetic tests and Bash discovery.

- Plan C remains the organising structure. The [routing matrix](README.md) separates everyday voice, independent review, experiment reporting, manuscript drafting and final production. The prior single-agent persona switch could self-approve. Major gates now require independent review. The [playbook](shared/playbook.md) defines roles, concurrency, ownership and GPU scheduling. These are workflow instructions, not a daemon or distributed lock.
- The [evidence contract](shared/evidence.md) adds claim IDs, config checks, audience-specific approval and a resumable checkpoint. Use a candidate array per release. The checker cannot authenticate identities, prove provenance or detect unrecorded claims.
- Local policy wins over imported style guidance. The unseeded scholar profile remains untouched. Replace ambiguous numeric placeholders with TODO. Keep weekly and manuscript releases separate. Resolve previously conflicting coloured text instructions in favour of black Calibri, pure white slides and non-text accents. Preserve the First-Sight layout, dual IEEE Word exporter and non-destructive weekly workflow. Use unused Word output suffixes because the existing exporter copies with overwrite enabled.
- Documents, Presentations, PDF and Spreadsheets remain enabled. No plugin settings, hook permissions, user research projects or training jobs changed. No additional reviewers or orchestration frameworks installed.

## Dependency review

[Best-Paper Writing](https://github.com/gulucaptain/Best-Paper-Writing-Skill) at `f10ba78efb1f9b6c79799acd884e73ef4d4e1145` was read as Git objects. See [pinned file hashes](dependencies.json). The local entrypoint adapts the workflow with attribution under [CC BY 4.0](third_party/bestpaper-writing/LICENSE) and [MIT](third_party/bestpaper-writing/LICENSE-base-skill). See [upstream notice](third_party/bestpaper-writing/NOTICE.md). Fourteen upstream files are byte-preserved. Seven writing guides and corpus statistics support three Python standard-library checkers. Only the adapter registers. No second implicit invocation from upstream agents/openai.yaml.

The upstream installer recursively removes an existing destination. It was excluded and never executed. Also excluded were evaluation scripts, intake HTML and file-writing converter, retrieval code, third-party exemplar bank and optional Matplotlib/TeX templates. The retained guides may mention omitted assets or illustrate prose. Use structure only. Overlap detection against the omitted bank is unavailable. Draft and style checks read local text and statistics. Figure checking follows TeX includes, so inspect dependencies before running on trusted copies. No installer, package manager, remote endpoint or elevated runtime permission is needed by the three checkers.

[SWARM](https://github.com/flowwweb/swarm) was assessed from indexed project documentation only. The control task concept fits separate native worker assignments. A second runtime would add host-specific setup without verified benefit here. Git clone returned repository not found and the public repository API returned 404. No accessible revision, manifest, licence, scripts, dependency graph or permissions could be verified. The null revision explicitly excludes installation. Reassess only from an accessible pinned source, review permissions and data flows, and test in isolation before enabling. No claim of SWARM runtime compatibility.

## Verification

| Check | Observed result |
|---|---|
| Windows, Python 3.12.7 | Structural validation, local entrypoint links, pinned hashes, seven flat exports passed. Initial CRLF conversion was detected and corrected against Git blobs. Shell files use LF |
| Skill Creator quick validation | Seven entrypoints passed in the staging copy |
| PowerShell profiles | all/windows/minimal discovered 7/7/5. Live Codex install kept six junctions, added bestpaper-writing only. Repeated dry run kept all seven. Staging target conflict refused |
| Git Bash on Windows | all/linux-research/minimal discovered 7/7/5 for Antigravity dry runs |
| Fresh Codex CLI app-server | Local skills/list with forced reload returned six before and seven enabled afterwards, each once, no skill errors. Host emitted two icon path warnings. No model task sent |
| Synthetic smoke suite | Seven tests passed. Ideation eligibility, changed config rejection, REVISE/STOP/self/stale gate refusal, missing evidence, weekly isolation, documentary routes and three real checker invocations on synthetic TeX |

Untested: native Linux/macOS symlink creation, Gemini or Antigravity runtime discovery, cloud import, real model routing and independent judgement, SWARM, live GPU scheduling, Office rendering and hosted CI. No research performance conclusions follow from these tests.

## Rollback

Stop active work using these links. Check `git status --short` first. Preserve any new work in its own commit or backup before switching. Run from this repository root. Save these instructions outside the checkout before reverting. Only one new Windows link was installed here.

```powershell
$link = Join-Path $HOME '.codex\skills\bestpaper-writing'
$item = Get-Item -LiteralPath $link -Force
$expected = (Resolve-Path './skills/bestpaper-writing').Path
if ($item.LinkType -ne 'Junction' -or $item.Target -notcontains $expected) { throw 'Unexpected target' }
if (git status --porcelain) { throw 'Preserve local changes first' }
if ((git rev-parse main) -ne '19202d9c10598f2a894e0896d41242e28c4ad08c') { throw 'Inspect changed main first' }
[System.IO.Directory]::Delete($link, $false)
git switch main
```

The other six junctions follow the checkout. Verify them and refresh Codex. Keep the migration branch. To restore v2, switch back to it, validate, and rerun the Windows Codex install in README. On a later Linux install remove only newly created symlinks after checking `test -L` and the exact `readlink` target. Use `unlink` on those links alone. Do not recursively delete a target. No plugin rollback is required.
