# generative modelling

Freeze train, development and untouched test IDs, conditioning inputs, seeds, sample count, sampler steps, guidance, checkpoint selection and preprocessing. Match generation budgets across methods.
- Report FID with feature extractor, reference statistics and sample uncertainty. Pair with precision and recall under the same embedding and neighbourhood settings.
- Separate marginal coverage from conditional diversity. Generate multiple seeds per fixed condition, measure within-condition variation and verify condition adherence together.
- Audit nearest training neighbours and duplicates. Report held-out cross-dataset behaviour separately. A better FID alone cannot establish fidelity, diversity or absence of memorisation.
