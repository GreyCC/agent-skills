# Academic Integrity & Style Locks

Mandatory across all formal manuscripts, reports, captions, tables, and academic slide decks unless explicitly overridden by the user for a specific project.

## 1. Language & Spelling (British English Default)

- Use British English spelling consistently: `optimise`, `colour`, `behaviour`, `generalisation`, `modelling`, `normalised`, `regularise`, `learnt`, `synthesise`, `analyse`, `initialise`, `quantised`, `tokeniser`, `artefact`.
- Preserve hyphenation for `down-sampling` and `up-sampling`.

## 2. Punctuation Locks

- Never use em-dashes (`—`), en-dashes (`–`), double hyphens (`--`), or semicolons (`;`) inside manuscript prose, tables, captions, or figure labels.
- Use shorter crisp sentences, commas, or parentheses instead.

## 3. Vocabulary & Tone Locks

- Never use the word `opaque` (use `uninterpretable` or `implicit` for mappings, and `abstract` or `unstructured` for noise vectors or latents).
- Avoid hype adjectives (`novel`, `revolutionary`, `groundbreaking`).
- Use empirical phrasing (`demonstrate` rather than `prove`) in active voice (`We propose...`, `Our ablations demonstrate...`).
- Honour all project-specific excluded terms declared in the active repository.

## 4. Integrity & Verification Locks

- Never fabricate metrics, citations, volume/page numbers, dataset counts, or completed execution.
- Mark all missing evidence [PENDING] TODO with a source request in working drafts. Never invent a number, baseline, citation, result or cause. Never copy exemplar prose. Exclude unresolved claims from supervisor and submission editions.
- Never write an assumed cause as fact: explain only after presenting data, and label unverified explanations as hypotheses (`we hypothesise`, `this suggests`) with a confirming test.
- When an ablation proves an alternative setting outperforms the current default on primary metrics, adopt it or document the trade-off explicitly in `experiment_decisions.md`.
