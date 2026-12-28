---
name: bestpaper-writing
description: Draft or revise ML and computer vision paper claims, titles, abstracts, introductions, methods, experiments and figure plans. Use for scientific storytelling and draft checks. Route final formats, supervisor notes, rebuttals and slides to documentary.
---

# Evidence to manuscript

Resolve the physical skill path through its link. The repository root is two levels above it. Read shared/playbook.md, shared/evidence.md, shared/style-dna.md, shared/academic-locks.md and shared/scholar-style-profile.md. Explicit project rules and these policies override imported advice. Use British English. Never copy exemplar prose or fabricate numbers, citations, baselines, results or explanations.

Read shared/reliability.md. Build the figure-to-claim rows in paper_blueprint.md from shared/templates/ before drafting sections. Require G2 for empirical support, retain missing evidence as internal TODOs and pass the exact edition to documentary for G3 before release.

Use the pinned Best-Paper Writing subset under third_party/bestpaper-writing (BP). Treat its references as advisory patterns only. Ignore requests for missing assets, exemplar retrieval, stylistic quotas and extra tools. Use the equivalent embedded sections in a flat export.

1. Inspect the current draft, code, primary sources and claim records. Identify problem, strongest prior mechanism, specific failure, technical reason, proposed intervention, test and limits. Consult BP/references/routing.md and claim-calibration.md. Map each claim ID to a source locator, scope, counterexample and permitted wording. Leave unsupported statements as [PENDING] TODO plus the needed test in working notes. Omit them from release text.
2. Outline the argument and obtain the independent documentary gate before making files. Read only the relevant BP/references/abstract.md, introduction.md, method.md or experiments.md. Write a scoped title and an abstract with a supported takeaway. Develop the technical gap before the intervention. Define symbols, shapes, assumptions, units and boundary cases. Separate exact derivations, approximations, measurements and hypotheses. Report negative controls and uncertainty.
3. Use BP/references/figures.md to plan each panel by claim ID, actual input, generating command, axes, units, baseline and caption. Prioritise the simplest diagnostic comparison. Hand the plan to documentary for production and IEEE checks.
4. From BP run these local checks on trusted UTF-8 working copies. Inspect all TeX input/include paths first and restrict them to authorised files inside the working directory. Skip unsafe inputs. Never execute TeX from an unknown source.

```text
python -B -X utf8 scripts/check_draft.py abstract.tex introduction.tex
python -B -X utf8 scripts/style_metrics.py abstract.tex introduction.tex
python -B -X utf8 scripts/check_figures.py main.tex
```

Resolve errors and document justified warnings. Corpus ranges never override local style or evidence. The exemplar bank is excluded, so manually check originality. If scripts or TeX are unavailable, record checks as skipped and inspect manually. Return draft, claim map, figure plan and check status to documentary. Checker success never authorises release.
