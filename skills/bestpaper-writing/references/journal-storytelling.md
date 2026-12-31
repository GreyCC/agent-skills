# From the author's question to a paper

Use the relevant parts for a section edit. For a new study, plan the argument before drafting. Keep the working notes inside the existing blueprint. Respect requests to stop at inventory, outline or comparison.

## Recover the author's intent

Read the brief first. Distinguish sources permitted for technical facts, sources permitted as style examples, private background and excluded materials. Do not open excluded drafts or their derivatives. Resolve a consequential ambiguity about an exclusion before reading. A later permission applies only to the specified material and purpose. Record exclusions as boundaries without transcribing private content.

State the central question in the author's terms. Preserve the meaning of technical nouns. If a label could denote several things, retain it verbatim until the source defines it. Do not infer a unit, axis or grouping from a count. Separate what prompted the work from what belongs in print. For an authorised revision, identify which sections, examples, notation and results to preserve. A strong earlier introduction and a clearer recent method can have different jobs in one revision. Trace the reasoning, write original prose and preserve approved passages where requested. Report a conflict with the evidence instead of silently substituting an easier research question.

## Five levels of explanation

| Level | Question | Illustrative example in resource scheduling |
|---|---|---|
| Research problem | What matters to the reader outside this test? | How can a service respond promptly when demand changes? |
| Research idea | What relationship does the author want to examine? | Use the cost of waiting to decide when to combine requests. |
| Approach | What information drives which decision? | Compare the oldest waiting time with the expected saving from a larger batch. |
| Implementation | What realises this approach here? | A queue, a timer and a configurable batch limit. |
| Verification | What would support or challenge the idea? | Compare delay distributions at matched load and throughput, including low demand. |

This is a hypothetical design, with no measured outcome. “A timer with a batch limit” names a mechanism but leaves the question unstated. A possible working title is “Delay-aware batching for services with variable demand”. If the timer itself is the contribution, justify that choice. For a proof, replace the implementation and test with the construction, assumptions, proof and counterexample. For a survey, explain the organising question, inclusion criteria and evidence synthesis.

**Check the scope.** Vary one incidental setting or remove the most striking example. Would the title and opening still describe the author's contribution? If the reader now thinks a diagnostic is the entire project, recover the research idea. If the question promises generality beyond the study, narrow the answer or specify the domain. Do not manufacture a universal problem.

## Draft in dependency order

1. Plan the argument, working title and figures or other evidence. In a full paper prefer a title that names the contribution and its setting. Respect an approved title. Give alternatives only when useful.
2. Start the introduction with a concrete engineering need at the right scale. Explain how the strongest relevant approach works and what it already achieves. Locate a specific difficulty or open question. Introduce the author's perspective, why it could help and what will be tested. Separate aims from demonstrated benefits.
3. Carry that question into related work. Group methods by what they do, what information they use and what remains uncertain. Compare the closest alternative fairly, citing primary sources at the point of use. End with the design choice the reader now needs to understand. Combine sections if the venue calls for it.
4. For each difficult operation, explain why it is needed, follow an input through the operation, then formalise it. Define symbols, dimensions, units, assumptions and the boundary case. A reader should be able to predict what changes when one input changes.
5. Organise each experiment around a decision. Name the comparison, what is held fixed and what varies. Give absolute values and a meaningful change where available. State direction, denominator, uncertainty and any reversal across conditions. Separate observation from explanation and show how the evidence affects the decision. Use a matched ablation for a component claim. Keep incomparable settings separate.
6. Return to the opening question in the conclusion. State what is learnt, under which conditions, the important trade-off and what remains open. Close with a discriminating next test where useful.
7. Write the abstract last for a full draft. Include the problem, idea, approach, evaluation setting and strongest supported finding with its limiting condition. For theory give assumptions and the precise guarantee. Recheck the title, opening, first figure and closing answer together. For an abstract-only request use the supplied evidence and stop there.

Prefer connected British English. Vary sentence length with the reasoning. Keep a short sentence for a decision or a change of direction. Replace a run of isolated facts with the relationship between them. Cut promotional and procedural filler. Corpus statistics can prompt a reread but never set a quota.
