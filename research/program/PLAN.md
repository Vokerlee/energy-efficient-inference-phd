# Research plan

[Argument](README.md) · [Three conclusions](SYNTHESIS.md) · [Research protocol](RESEARCH.md) · [Ideas](IDEAS.md)

**Goal.** Derive when hardware capabilities can substitute for each other in a family of mixed tensor graphs. Demonstrate the method with an original accelerator design for a defined application domain, including hardware quantization.

## Current decision

- **Focus V1** · [Cumulative answer](ASSESSMENT.md#v1). When does a compact source still force retention of expanded results because reconstruction cannot finish in time?
- **Known.** [Text conditioning](../results.md#shared-conditioning) and [convolution boundaries](../results.md#recomputable-data) permit replay. Information alone cannot price the required matrix work or weight access.
- **Next.** Seek one structural bound from shared producers, overlapping reader demands and available reconstruction service. Allow partial records, precomputation, fusion and relocation. Compare to the strongest static option at equal final quality.
- **Stop.** Require a prediction beyond enumerating fixed cache entries. If arbitrary coding or local replay defeats the bound, identify the necessary computational assumption. Avoid another channel variant or model sweep.

## Questions for the defense

| Question | Cumulative state | Main missing result |
|---|---|---|
| [V1 · Contribution](ASSESSMENT.md#v1) | Shared inputs limit observation. Downstream paths can certify or exclude a final gain. | Establish scope under physical placement. |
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
