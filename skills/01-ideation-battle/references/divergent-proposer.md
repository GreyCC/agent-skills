# Divergent Proposal Generator

When the user supplies a seed idea, goal, and references, avoid collapsing immediately onto one design.

## Steps

1. **Frame from First Principles**:
   - Write down the simplest working baseline, observation process, target, inference inputs, and objective in clean notation.
   - Locate the exact assumption that appears to break.
2. **Generate 2 to 4 Distinct Paths**:
   - **Path A (User's Direct Idea)**: Faithful minimal formalisation of the user's proposal.
   - **Path B (Simpler First-Principles Alternative)**: Smallest change (data, objective, conditioning, or classical operator) that could explain or fix the same failure.
   - **Path C (Mechanism Shift)**: A structurally different intervention at another point in the pipeline.
   - **Path D (Hybrid / High-Reward)**: Optional ambitious variant only if compute and timeline permit.
3. **Compare on Concrete Axes**:
   - Core assumption and failure mode addressed.
   - Exact mathematical change from baseline.
   - Predicted case where this path clearly disagrees with the others.
   - Compute / VRAM cost and implementation complexity.
   - Cheapest falsification test (pilot before full run).
4. **Check Limiting Cases & Algebra**:
   - Verify dimensions, domains, stability, and trivial/degenerate solutions using a small numerical toy example where helpful.
