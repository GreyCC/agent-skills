# Report what the experiment established

For a campaign use shared/templates/experiment_report.md or the project's equivalent. For a small engineering check return the observation and evidence inline unless a file is requested.

1. State the question, stage and narrow outcome. Separate execution status from support for the hypothesis. Distinguish supported, contradicted, inconclusive, blocked and untested. Give the keep, revise, stop or pivot recommendation separately.
2. Record the bound inputs described in shared/evidence.md, exact command, resolved configuration and digest, code revision and local changes, input manifests, environment, applicable seeds, split, evaluator, saved state, timing boundary and resources consumed. Preserve original outputs and failed attempts by run ID.
3. Retain structured metrics with units, direction, absolute values, comparator, paired changes where valid, aggregation, uncertainty and sample counts. Label measured, literature and pending evidence in internal records. Keep incompatible protocols separate. Include traces, failure examples, residuals or visual grids only when informative. Disclose selection.
4. Record what was observed, what remains a hypothesis, any alternative explanation and the cheapest distinguishing test. A single run does not establish broad generality. Do not silently promote a changed default or discard a losing trial.
5. Append decisions and rejected alternatives to experiment_decisions.md. Provide CTRL with evidence paths and G2 status. Distinguish reusable evidence from pending work. A report alone cannot authorise another run or publication.
