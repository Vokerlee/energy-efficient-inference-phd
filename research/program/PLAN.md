# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V2** · [Cumulative answer](ASSESSMENT.md#v2). Which part of the recovery cost remains when the whole source is accessible but matrix and vector work must still finish on time?
- **Known.** [Limited reads](../results.md#limited-reconstruction) can force expansion. Wide ports and early knowledge may remove that restriction. [Shared conditioning](../results.md#shared-conditioning) and [boundary replay](../results.md#recomputable-data) make this a practical distinction.
- **Next.** Separate access to data from the cost of using it. Seek a common criterion across projection reuse and spatial reuse. Require a real restriction on legal operations and compare precomputation, changes of basis and fusion.
- **Stop.** Identify a decision that survives the best bypass or delimit the claim to the read model. Avoid more support examples or counts of nominal MACs.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Late read limits can force storage beyond source size. | Separate physical access from computation limits. |
| [V2 · Unity](ASSESSMENT.md#v2) | Physical inputs and deadlines bound coded prefetch. | Verify the separation and final demand on a domain graph. |
| [V3 · Prediction](ASSESSMENT.md#v3) | Conditional failures and archive counterexamples exist. | Independently test a frozen consequence of the general rule. |
| [V4 · Originality](ASSESSMENT.md#v4) | Fixed-set placement reduces to caching and joint storage. | Distinguish the graph-dependent rule from search bounds. |
| [V5 · Application](ASSESSMENT.md#v5) | A common caption rules out independent LTX refinement planes. | Compare retention with the cost of regeneration. |

## Route through the work

1. **Foundation, V1–V2.** Establish the mathematical claim, assumptions, construction and counterexample. Compare the nearest method under V4 as soon as the claim is precise.
2. **Prediction, V3.** Determine what changes on a structurally different graph before opening its measurements.
3. **Application, V5.** Derive a candidate design for local image or video generation. Compare at matched quality, resource limits and a strong static baseline.
4. **Return.** Revisit all affected answers, especially if the evidence contradicts the prediction. Reopen an old branch only when its recorded condition changes.

This plan records scientific direction. It does not start jobs or authorize experiments.
