# From research intent to correct software

## Preserve the experiment

Start from the last relevant working version. Reproduce a small reference result if permitted. Record the requested change, strongest competing explanation, inputs available at use time and conditions that must remain fixed. Distinguish a mathematical guarantee, a design choice, an implementation detail and an empirical prediction. Keep private context out of a transfer.

For each consequential requirement use the implementation plan to identify the derivation or invariant, code location, observable effect and independent oracle. An oracle can be an exact calculation, an established implementation, a reference limit or a deliberate counterexample. Prefer at least one test that fails when the proposed mechanism is bypassed.

| Illustrative requirement | Contract | Verification |
|---|---|---|
| Conserve mass in a closed simulation | Update adjacent cells with opposite fluxes, use volume-weighted totals | Two unequal cells with zero boundary flow. Compare the total with a hand calculation and reverse one sign as a failing control |
| No future observations | Predictor consumes only records up to the forecast time | Change future records. Earlier outputs must stay fixed under the same random state |
| Coupled learning | Both objectives reach the shared state in one training step | Inspect each gradient path separately on a non-degenerate input and test the combined update |
| Stable output when disabled | With the new feature off, preserve baseline semantics | Replay a fixed input against the previous version under a justified tolerance |

## Define the interface

Trace one input to the output. Name the shape or schema, axes, data type, units, valid range, missing values and ownership of mutable state at each meaningful boundary. State training versus deployment dependencies, fixed and learnt components, environment, expected cost, error behaviour and rollback point. Check conditioning, preprocessing, randomness, precision and evaluation boundaries for accidental changes.

Prefer the simplest operation that preserves the intended information flow. Avoid extra supervision, capacity, preprocessing or branches without recording them as experimental factors. Document irreducible assumptions. If an approximation changes the objective, stop that comparison and return the decision to its owner.

## Integrate and return

Agree on the interface and an example before splitting work. Assign distinct writable paths, one integration owner, a frozen baseline and return checks. Contributors return exact revisions, changed paths, command outcomes, dependencies and unresolved conflicts. Nobody edits a shared file concurrently.

The integration owner reconciles version, units, defaults, shapes, dataset IDs and metric definitions. Inspect the combined diff, run a cross-boundary example plus baseline and regression checks, then reconcile the final revision and resolved settings. Passing component tests alone leaves integration unverified. Preserve contributor changes, isolate any failure and hand back a concise report including rollback instructions for this change only.
