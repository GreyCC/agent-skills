# Gate: Ideation & Research Direction (`01-ideation-battle`)

Run after divergent proposals are drafted and **before** locking `research_decision.md`.

## Checklist

1. **Gap Authenticity**
   - Is the claimed limitation supported by evidence from primary sources, or merely an untested condition?
   - Name the strongest existing paper or simpler classical method that threatens the claimed gap.
2. **Causal Match**
   - Does the plan address the original question at the right level of generality? Identify any unacknowledged change of objective, proxy, input or constraint.
   - Independently reconstruct the decisive inference. Check its assumptions, dimensions and limits. Try a counterexample or an equivalent simpler construction. Where does the guarantee end and the empirical prediction begin?
   - Does the plain-language interpretation preserve the conditions of the derivation? Flag any stronger claim or unsupported step before locking the direction.
   - Does the proposed mechanism directly fix the diagnosed failure mode, or is there a disconnect between problem and fix?
   - Is there a simpler first-principles alternative that achieves most of the benefit?
3. **Falsifiability**
   - Does each hypothesis have a concrete, cheapest-possible experiment that can prove it wrong?
   - Are success and abort thresholds stated numerically or operationally?
4. **Scope & Feasibility**
   - Is the plan realistic for available compute (e.g., local 8GB VRAM GPU for pilots vs. remote GPU for full training), data, and timeline?
   - Are seed references accurately represented without hallucinated claims?

## Output Format

- **Verdict**: `GO` | `REVISE` | `STOP`
- **Strongest Threat**: One sentence naming the closest competing idea or simpler baseline.
- **Blocking Issues** (if any): Bullet list with exact flaw and minimum fix.
- **Recommended Convergence**: One concise recommendation for the user battle.
