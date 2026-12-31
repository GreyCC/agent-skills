# Select tests by risk

Choose the smallest set that could expose an incorrect implementation. The levels describe coverage, not a requirement to run every test on every edit. Use the existing test runner. Record each selected check, input, expected outcome, tolerance and reason, actual command, exit status and observation. Identify skipped and blocked tests. Never report an unrun check as passed.

| Level | Question | Check where applicable |
|---|---|---|
| L0 Environment | Can the task run here? | Interpreter, dependency versions, data and output access, memory and device constraints |
| L1 Unit | Is the operation correct in isolation? | Tiny known answer, invalid input, schema or boundary contract |
| L2 Mathematical | Does the operation embody the derivation? | Independent calculation, conservation, symmetry, round trip or limiting case only if required |
| L3 Integration | Do the parts exchange the intended information? | End-to-end fixture with units, axes, masks, shapes and failure propagation |
| L4 Numerical | Is the answer stable? | Range limits, precision comparison, finite differences where smooth, finite values and justified error bounds |
| L5 Smoke | Can a bounded workflow complete? | Minimal real path, logging, save and reload, deterministic control or bounded seed |
| L6 Behaviour | Does the intervention actually act? | Perturb one input, disable a component or remove information. Compare with the predicted change and a negative control |
| L7 Regression | What previously working case could break? | Replay baseline, disabled path, old supported format and the bug reproducer |
| L8 Reproduction | Can another session repeat it? | Pinned inputs, environment, fresh directory, independent replay and tolerance or distribution check |
| L9 Scientific | Does this evidence answer the question? | Frozen protocol, matched controls, uncertainty and independent G2 |

For training, check data split independence, explicit axis order, forward and backward paths, finite gradients, optimiser state, peak memory and a small-sample learning check when meaningful. For simulation, inspect conservation or convergence as resolution changes. For data systems, include duplicates, late records, empty input and interrupted writes. Do not require gradients or image grids without a reason.

If a development test uses synthetic data, name the untested real path. Verify that a failure control fails for the expected reason. A silent no-op can pass a shape check. A reproducible output can still be scientifically biased.
