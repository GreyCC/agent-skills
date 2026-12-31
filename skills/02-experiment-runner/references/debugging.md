# Diagnose before changing behaviour

1. Capture the exact symptom, first relevant error, expected behaviour, command, revision, config, seed and recent change. Stop an affected run safely within authority on non-finite values, leakage or exceeded limits. Preserve the log and last known good state.
2. Reproduce on the smallest permitted fixture under the same relevant conditions. If intermittent, record the frequency and conditions. If reproduction is impossible, report the limit and propose targeted instrumentation.
3. Compare with a known good case. Follow one input and locate the first incorrect state. Check an interface on both sides. Distinguish loading, transformation, forward computation, update, persistence and evaluation.
4. Form competing explanations. For each give an observation that would rule it out. Change one factor at a time where practical. Use bounded diagnostics before an expensive rerun.
5. Correct the cause with the smallest reversible patch. Preserve the failing input as a regression test. Confirm the test failed before, passes after and the unaffected path still works. If several changes were inseparable, report that limit.
6. Report cause or remaining hypothesis, evidence, fix, tests, affected prior results and recovery status. Reopen affected claims and review material changes. Do not silently change the research question to get a green test.

For example, for non-finite training loss inspect the source sample, first invalid activation, loss reduction, gradients and update in order. Test numerical range or precision only where the first discrepancy warrants it. Changing optimiser settings, clipping and the objective together prevents attribution. A lower step size used for diagnosis is not a new approved default.

If the requested scope is read-only, give diagnostic observations and a proposed reproducer without executing it. Never clear unrelated outputs, overwrite a useful checkpoint or spend extra budget to hide a failure.
