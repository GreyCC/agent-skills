---
name: project-markdown
description: Maintain engineering and research Markdown for project setup, plans, task lists, checkpoints, decision histories, reproducibility and agent handoffs. Use for organising or resuming work across sessions and checking for stale state. Route manuscript prose and slide production to their existing specialists.
---

# 05. Project Markdown and continuity

Resolve a linked install to the ancestor containing shared/ and skills/. Read shared/playbook.md and shared/reliability.md. Use shared/templates/ for the requested record. In flat exports use embedded policies. Prefer English files unless the user requests otherwise.

- Read the existing index, project rules and relevant records first. Respect excluded sources. For a review or discussion, report findings without writing. For a scoped update edit the existing authoritative record. Do not initialise every template, reorganise a project or overwrite a user's version by default.
- Use [record ownership and examples](references/records.md) to choose the smallest appropriate set. Preserve local naming, history, relative paths and contributor changes. Only one writer owns each file at a time. Keep current status separate from historical evidence.
- State purpose and current decision first. Use ordered steps for procedures, tables for comparisons and checkboxes for verifiable work. Include evidence or an explicit gap for completion. Use stable IDs, unambiguous units and ISO dates with a time zone for events. Give the shell, working directory, dependencies and expected result for commands. Keep explanations of design decisions, omit chat transcripts and secrets.
- On resumption compare the snapshot to the active plan, revision, resolved configuration, live jobs, budget and latest evidence. Mark stale or conflicting state. Recover the last verified facts before assigning the next action. Do not infer permission or an idle device from a file.
- Verify affected local links and consistency. From the library use `python scripts/check_project.py PROJECT` for standard records, optionally with `--plan ID --revision REV --config RELATIVE_PATH` from an independent current source. For custom layouts pass explicit `--files` and inspect other fields manually. Report checks skipped. A passing lint does not approve work.
- For a ready-to-paste assignment use agent-prompt. Update live records after a real transition, review or interruption within scope. Archive by version only when authorised. Validate moved references. Leave research conclusions to independent evidence review.
