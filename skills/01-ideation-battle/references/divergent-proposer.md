# Divergent Proposal Generator

Use this full comparison when exploring an open direction. For a focused choice, compare the live alternatives without inventing branches to fill a quota.

## Steps

1. **Frame from First Principles**:
   - Write down the observation process, target, inference inputs and objective. Include both the relevant working incumbent and a simple control when they answer different questions.
   - Locate the exact assumption that appears to break.
2. **Generate 2 to 4 Distinct Paths**:
   - **Path A (User's Direct Idea)**: Faithful minimal formalisation of the user's proposal. Identify any extra assumptions introduced to make it executable.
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
